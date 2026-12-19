from agent.sources.base import AlertSource, NormalizedAlert


class GenericSource(AlertSource):
    """Mapping configurabile da config.yaml, es. {"title": "event.name"}."""
    name = "generic"

    def __init__(self, mapping: dict[str, str]):
        self.mapping = mapping

    @staticmethod
    def _get(payload: dict, path: str):
        cur = payload
        for key in path.split("."):
            if not isinstance(cur, dict):
                return None
            cur = cur.get(key)
        return cur

    def parse(self, payload: dict) -> list[NormalizedAlert]:
        fields = {k: self._get(payload, v) for k, v in self.mapping.items()}
        fields = {k: v for k, v in fields.items()
                  if k in NormalizedAlert.model_fields and v is not None}
        return [NormalizedAlert(source=self.name, raw=payload, **fields)]
