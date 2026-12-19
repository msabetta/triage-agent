import hashlib
import hmac
import json
import os

import yaml
from fastapi import FastAPI, HTTPException, Request

from agent.graph import graph
from agent.sources import build_source

app = FastAPI()
CFG = yaml.safe_load(open("config.yaml"))
SECRET = os.environ["WEBHOOK_SECRET"].encode()


async def verify_signature(request: Request) -> dict:
    raw = await request.body()
    got = request.headers.get("X-Signature", "")
    expected = "sha256=" + hmac.new(SECRET, raw, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(got, expected):
        raise HTTPException(401, "Firma non valida")
    return json.loads(raw)


@app.post("/webhook/{source_name}")
async def webhook(source_name: str, request: Request):
    payload = await verify_signature(request)
    s_cfg = CFG["sources"].get(source_name, {})
    if not s_cfg.get("enabled"):
        raise HTTPException(404, "Sorgente non abilitata")
    source = build_source(source_name, {k: v for k, v in s_cfg.items() if k != "enabled"})
    results = []
    for alert in source.parse(payload):
        out = graph.invoke({"alert": alert.model_dump(), "context": {}, "diagnosis": None})
        results.append(out["diagnosis"])
    return {"count": len(results), "diagnoses": results}
