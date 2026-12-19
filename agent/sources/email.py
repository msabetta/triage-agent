from agent.sources.base import AlertSource, NormalizedAlert


class EmailSource(AlertSource):
    name = "email"

    def parse(self, payload: dict) -> list[NormalizedAlert]:
        return [NormalizedAlert(
            source=self.name,
            title=payload.get("subject", "email"),
            description=(payload.get("body") or "")[:4000],
            raw={"received_at": payload.get("received_at")},
        )]
