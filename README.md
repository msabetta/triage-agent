# triage-agent

**Read-only triage agent** for Cloudera CDP, Kubernetes and RHEL infrastructure.
It receives an alert, collects context with read-only tools, and produces a diagnosis with ranked hypotheses and verification commands. **It never executes changes.**

## Architecture

```
Alertmanager ─┐                       ┌─> collect_context (kubectl get/describe/logs)
Cloudera CM ──┼─> /webhook/{source} ──┤
Email/Generic ┘   (HMAC verified)     └─> diagnose (pluggable LLM, redaction before sending)
```

- **Sources** (`agent/sources/`): each source translates its own payload into a `NormalizedAlert`. Adding a source means adding one file and registering it in `agent/sources/__init__.py`.
- **Model** (`agent/llm/`): interface `LLMProvider.complete(system, user)`. Included providers: `ollama`, `anthropic`. Selected in `config.yaml`.
- **Tools** (`agent/tools/`): the only points of contact with the cluster. `k8s.py` allows only `get`, `describe`, `logs`. `cdp.py` allows only `GET` requests to the Cloudera Manager API.
- **Skills** (`skills/`): runbooks in `SKILL.md`, injected into the prompt based on the alert.
- **Redaction** (`agent/redaction.py`): masks IPs, passwords, tokens and JWTs before every call to the model.

## Structure

```
triage-agent/
├── agent/
│   ├── graph.py          # LangGraph graph: collect_context -> diagnose
│   ├── state.py
│   ├── prompts.py        # system prompt
│   ├── redaction.py
│   ├── sources/          # adapters: alertmanager, cloudera, email, generic
│   ├── llm/              # providers: ollama, anthropic + factory
│   └── tools/            # k8s.py, cdp.py (read-only)
├── bridge/
│   └── cm_bridge.py      # run by Cloudera Manager: saves raw payload, signs, forwards
├── skills/
│   ├── kubernetes-pod-crashloop/
│   │    └── SKILL.md
|   ├── cdp-hdfs-safemode/
│   │    └── SKILL.md
│   ├── cdp-ranger-policy-debug/
│   │    └── SKILL.md
│   └── rhel-systemd-service-failed/
│        └── SKILL.md
├── tests/
│   └── test_cloudera_source.py
├── api.py                # FastAPI, HMAC signature verification
├── config.yaml
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── .env.example
```

## Quick start

```bash
cp .env.example .env          # fill in the values
openssl rand -hex 32          # generate WEBHOOK_SECRET, put it in .env
docker compose up --build
```

For Ollama, pull the model once:

```bash
docker compose exec ollama ollama pull llama3.1
```

Parser tests:

```bash
pytest tests/
```

## Configuration

`config.yaml` controls the LLM provider and enabled sources:

```yaml
llm:
  provider: ollama      # ollama | anthropic
  model: llama3.1
sources:
  alertmanager: {enabled: true}
  cloudera: {enabled: true}
```

## Cloudera Manager integration

- The bridge `bridge/cm_bridge.py` is the script CM invokes when an event occurs (alert publisher or webhook, depending on the CM 7.13.4 configuration).
- Every payload is saved raw in `RAW_DIR` before processing: these are the real fields to use to align `agent/sources/cloudera.py`.
- The bridge signs the body with HMAC-SHA256 (`X-Signature`); the agent rejects unsigned requests with 401.

## Status

| Component | Status |
|---|---|
| Alertmanager source | Implemented |
| Cloudera source | Mapping to be **verified** against a real payload |
| Email / generic source | Skeleton |
| Ollama / Anthropic providers | Implemented |
| kubectl / CM tools (read-only) | Implemented, CM events endpoint to be verified |
| Redaction | Basic patterns, to be validated on real logs |
| Skills | One example (CrashLoopBackOff) |

## Known limitations

- The Cloudera test payload is not real: the parser must be aligned with captured data.
- The CM events path and the API version (`CM_API_VERSION`) must be verified on your instance.
- Regex-based redaction is not a guarantee: before using a cloud provider, validate it on historical logs.
- No user authentication on the diagnosis endpoint beyond the webhook HMAC signature.

## Security

- No secrets in the repository or in images: use `.env` or a secret manager.
- The kubeconfig is mounted read-only; it is better to use a ServiceAccount with RBAC limited to `get`, `list`, `watch` on the required namespaces.
- The bridge and the agent should communicate over the internal network with TLS.