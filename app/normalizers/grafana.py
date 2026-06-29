from datetime import datetime, timezone


def normalize_grafana_event(payload: dict) -> dict:
    alert = payload.get("alerts", [{}])[0]
    labels = alert.get("labels", {})
    status = payload.get("status") or alert.get("status")
    rule_name = labels.get("alertname") or labels.get("rulename") or "unknown_rule"

    event_type = "unknown_event"
    if "temperature" in rule_name.lower():
        event_type = "gpu_temperature_high"

    return {
        "input_type": "event",
        "source": "grafana",
        "event_type": event_type,
        "status": status,
        "severity": "critical" if status == "firing" else "info",
        "received_at": datetime.now(timezone.utc).isoformat(),
        "resource": {
            "site": labels.get("site", "sv11"),
            "rack": labels.get("rack", "unknown"),
            "node": labels.get("node", "gpu-cluster"),
            "component": labels.get("gpu", "gpu"),
        },
        "signal": {
            "metric": "nvidia_gpu_temperature_celsius",
            "condition": "max > 90",
            "rule_name": rule_name,
        },
        "links": {
            "dashboard_url": payload.get("dashboardURL"),
            "panel_url": payload.get("panelURL"),
            "generator_url": alert.get("generatorURL"),
            "silence_url": payload.get("silenceURL"),
        },
        "raw": payload,
    }