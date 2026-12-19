import requests

from agent.llm.base import LLMProvider


class OllamaProvider(LLMProvider):
    def __init__(self, model: str, base_url: str, timeout: int = 120):
        self.model, self.base_url, self.timeout = model, base_url, timeout

    def complete(self, system: str, user: str) -> str:
        r = requests.post(f"{self.base_url}/api/chat", json={
            "model": self.model,
            "stream": False,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }, timeout=self.timeout)
        r.raise_for_status()
        return r.json()["message"]["content"]
