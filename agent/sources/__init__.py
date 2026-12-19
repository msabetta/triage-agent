from agent.sources.alertmanager import AlertmanagerSource
from agent.sources.cloudera import ClouderaSource
from agent.sources.email import EmailSource
from agent.sources.generic import GenericSource

REGISTRY = {
    "alertmanager": AlertmanagerSource,
    "cloudera": ClouderaSource,
    "email": EmailSource,
}


def build_source(name: str, options: dict | None = None):
    if name == "generic":
        return GenericSource(**(options or {}))
    return REGISTRY[name]()
