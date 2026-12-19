from typing import Optional, TypedDict


class TriageState(TypedDict):
    alert: dict                  # NormalizedAlert serializzato
    context: dict                # dati raccolti dai tool in sola lettura
    diagnosis: Optional[str]     # ipotesi e comandi di verifica, mai eseguiti
