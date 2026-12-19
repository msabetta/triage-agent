import anthropic

from agent.llm.base import LLMProvider


class AnthropicProvider(LLMProvider):
    def __init__(self, model: str, max_tokens: int = 1500):
        self.client = anthropic.Anthropic()  # legge ANTHROPIC_API_KEY
        self.model, self.max_tokens = model, max_tokens

    def complete(self, system: str, user: str) -> str:
        msg = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        return "".join(b.text for b in msg.content if b.type == "text")
