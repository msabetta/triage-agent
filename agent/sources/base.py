from abc import ABC, abstractmethod
from typing import Any, Optional

from pydantic import BaseModel, Field


class NormalizedAlert(BaseModel):
    source: str
    title: str
    severity: str = "unknown"          # critical | warning | info | unknown
    environment: Optional[str] = None  # prod | collaudo | test
    cluster: Optional[str] = None
    namespace: Optional[str] = None
    resource: Optional[str] = None
    host: Optional[str] = None
    description: str = ""
    raw: dict[str, Any] = Field(default_factory=dict)


class AlertSource(ABC):
    name: str

    @abstractmethod
    def parse(self, payload: dict) -> list[NormalizedAlert]:
        """Un payload può contenere più alert."""
