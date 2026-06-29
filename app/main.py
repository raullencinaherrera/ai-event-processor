from fastapi import FastAPI, Request
import json

from app.normalizers.grafana import normalize_grafana_event
from app.clients.engine_client import send_to_engine

app = FastAPI(title="AI Event Processor")


@app.get("/health")
def health():
    return {"status": "ok", "service": "ai-event-processor"}


@app.post("/webhooks/grafana")
async def grafana_webhook(request: Request):
    raw_payload = await request.json()
    normalized_payload = normalize_grafana_event(raw_payload)

    print("=" * 80)
    print("NORMALIZED PAYLOAD")
    print(json.dumps(normalized_payload, indent=2))
    print("=" * 80)

    try:
        engine_response = send_to_engine(normalized_payload)
    except Exception as exc:
        engine_response = {
            "status": "engine_unavailable",
            "error": str(exc),
        }

    print("ENGINE RESPONSE")
    print(json.dumps(engine_response, indent=2))
    print("=" * 80)

    return {
        "status": "accepted",
        "payload": normalized_payload,
        "engine_response": engine_response,
    }