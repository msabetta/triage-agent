from agent.sources.base import AlertSource, NormalizedAlert


class ClouderaSource(AlertSource):
    """
    Mapping basato su payload di TEST. Va allineato al payload reale
    catturato dal bridge in RAW_DIR prima di usarlo in produzione.
    """
    name = "cloudera"

    def parse(self, payload: dict) -> list[NormalizedAlert]:
        return [NormalizedAlert(
            source=self.name,
            title=payload.get("alertName") or payload.get("eventCode", "cdp-event"),
            severity=str(payload.get("severity", "unknown")).lower(),
            environment=payload.get("environment"),
            cluster=payload.get("clusterName"),
            resource=payload.get("serviceName") or payload.get("roleName"),
            host=payload.get("hostname"),
            description=payload.get("content", ""),
            raw=payload,
        )]
