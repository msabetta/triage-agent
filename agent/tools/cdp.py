import os

import requests

CM_URL = os.environ["CM_URL"]                      # es. https://cm.example.internal:7183
CM_USER = os.environ["CM_USER"]
CM_PASS = os.environ["CM_PASS"]
CM_VERIFY = os.environ.get("CM_CA_BUNDLE", True)   # path del CA interno
# Versione API da allineare alla documentazione REST della tua istanza (https://<cm-host>:7183/api/)
CM_API = os.environ.get("CM_API_VERSION", "v51")

ALLOWED_METHODS = {"GET"}  # solo lettura, applicato nel client


def _request(method: str, path: str, params: dict | None = None) -> dict:
    if method not in ALLOWED_METHODS:
        raise PermissionError(f"Metodo non consentito: {method}")
    r = requests.request(
        method, f"{CM_URL}/api/{CM_API}{path}",
        auth=(CM_USER, CM_PASS), params=params,
        timeout=20, verify=CM_VERIFY,
    )
    r.raise_for_status()
    return r.json()


def cm_get(path: str, params: dict | None = None) -> dict:
    return _request("GET", path, params)


def service_checks(cluster: str, service: str) -> dict:
    svc = cm_get(f"/clusters/{cluster}/services/{service}")
    return {
        "serviceState": svc.get("serviceState"),
        "healthSummary": svc.get("healthSummary"),
        "healthChecks": svc.get("healthChecks", []),
    }


def recent_events(cluster: str, limit: int = 20) -> dict:
    # Endpoint degli eventi di CM: verificare il path sulla tua versione API
    return cm_get(f"/clusters/{cluster}/events", params={"limit": limit})
