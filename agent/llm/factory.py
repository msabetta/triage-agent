from agent.llm.anthropic import AnthropicProvider
from agent.llm.ollama import OllamaProvider

PROVIDERS = {
    "ollama": lambda cfg: OllamaProvider(cfg["model"], cfg.get("base_url", "http://ollama:11434")),
    "anthropic": lambda cfg: AnthropicProvider(cfg["model"], cfg.get("max_tokens", 1500)),
}


def build_llm(cfg: dict):
    name = cfg["provider"]
    if name not in PROVIDERS:
        raise ValueError(f"Provider LLM sconosciuto: {name}")
    return PROVIDERS[name](cfg)
