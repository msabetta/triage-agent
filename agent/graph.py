import yaml
from langgraph.graph import END, StateGraph

from agent.llm.factory import build_llm
from agent.prompts import SYSTEM_PROMPT
from agent.redaction import redact
from agent.state import TriageState
from agent.tools.k8s import run_kubectl

with open("config.yaml") as f:
    CFG = yaml.safe_load(f)

llm = build_llm(CFG["llm"])


def collect_context(state: TriageState) -> TriageState:
    alert = state["alert"]
    ns = alert.get("namespace") or "default"
    pod = alert.get("resource")
    ctx = {}
    if pod:
        ctx["describe"] = run_kubectl("describe", ["pod", pod, "-n", ns])
        ctx["events"] = run_kubectl("get", ["events", "-n", ns,
                                            "--field-selector", f"involvedObject.name={pod}"])
        ctx["logs"] = run_kubectl("logs", [pod, "-n", ns, "--tail=200"])
    return {**state, "context": ctx}


def diagnose(state: TriageState) -> TriageState:
    user = f"ALERT:\n{redact(state['alert'])}\n\nCONTESTO:\n{redact(state['context'])}"
    return {**state, "diagnosis": llm.complete(SYSTEM_PROMPT, user)}


builder = StateGraph(TriageState)
builder.add_node("collect_context", collect_context)
builder.add_node("diagnose", diagnose)
builder.set_entry_point("collect_context")
builder.add_edge("collect_context", "diagnose")
builder.add_edge("diagnose", END)
graph = builder.compile()
