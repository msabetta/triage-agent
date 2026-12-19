from agent.sources.base import AlertSource, NormalizedAlert


class AlertmanagerSource(AlertSource):
    name = "alertmanager"

    def parse(self, payload: dict) -> list[NormalizedAlert]:
        alerts = []
        for a in payload.get("alerts", []):
            labels = a.get("labels", {})
            ann = a.get("annotations", {})
            alerts.append(NormalizedAlert(
                source=self.name,
                title=labels.get("alertname", "unknown"),
                severity=labels.get("severity", "unknown"),
                environment=labels.get("env"),
                cluster=labels.get("cluster"),
                namespace=labels.get("namespace"),
                resource=labels.get("pod") or labels.get("service"),
                host=labels.get("instance"),
                description=ann.get("description") or ann.get("summary", ""),
                raw=a,
            ))
        return alerts
