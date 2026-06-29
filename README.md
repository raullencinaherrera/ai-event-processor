# AI Event Processor

An event ingestion and normalization service for AIOps platforms.

The AI Event Processor acts as an integration layer between monitoring systems and the AI Operations Engine. It receives events from multiple sources, transforms them into a common schema and forwards them to the decision engine.

This component contains **no business logic or AI reasoning**. Its responsibility is to normalize, enrich and route incoming data.

---

# Architecture

```text
                Monitoring Systems

      Grafana   Datadog   Prometheus
          │         │          │
          └─────────┼──────────┘
                    │
                    ▼
          AI Event Processor
                    │
     Payload normalization
     Metadata enrichment
     Routing
                    │
                    ▼
          AI Operations Engine
                    │
         Rules / LLM / Memory
                    │
                    ▼
       Automation / Recommendations
```

---

# Responsibilities

- Receive webhooks from monitoring platforms
- Normalize different payload formats
- Enrich events with metadata
- Produce a standard event schema
- Forward requests to AI Operations Engine
- Keep monitoring integrations independent from AI logic

---

# Current integrations

| Source | Status |
|---------|--------|
| Grafana Alerting | ✅ |
| Prometheus | Via Grafana |
| Datadog | Planned |
| Zabbix | Planned |
| ServiceNow | Planned |
| MQTT | Planned |
| Custom APIs | Planned |

---

# Project structure

```
ai-event-processor/
│
├── app/
│   ├── main.py
│   │
│   ├── clients/
│   │   └── engine_client.py
│   │
│   └── normalizers/
│       └── grafana.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/raullencinaherrera/ai-event-processor.git
cd ai-event-processor
```

Create a virtual environment

```powershell
py -3.13 -m venv .venv
```

Activate it

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies

```powershell
python -m pip install -r requirements.txt
```

---

# Running

Start the API

```powershell
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

Health endpoint

```
GET http://localhost:8080/health
```

---

# Example flow

```
Grafana Alert
      │
      ▼
Webhook
      │
      ▼
Normalize payload
      │
      ▼
Standard Event
      │
      ▼
AI Operations Engine
```

---

# Standard Event Schema

Example normalized payload

```json
{
  "input_type": "event",
  "source": "grafana",
  "event_type": "gpu_temperature_high",
  "status": "firing",
  "severity": "critical",
  "received_at": "2026-06-29T18:35:00Z",

  "resource": {
    "site": "sv11",
    "rack": "rack-a01",
    "node": "dgx-01",
    "component": "gpu-0"
  },

  "signal": {
    "metric": "nvidia_gpu_temperature_celsius",
    "condition": "max > 90",
    "rule_name": "GPU Temperature High"
  },

  "links": {
    "dashboard_url": "...",
    "panel_url": "...",
    "generator_url": "...",
    "silence_url": "..."
  }
}
```

---

# Design principles

- Stateless
- Extensible
- Vendor agnostic
- Event driven
- AI independent
- Easy to integrate
- Production friendly

---

# Ecosystem

This repository is part of the AI Operations ecosystem.

```
GPU AI Ops Lab
        │
        ▼
AI Event Processor
        │
        ▼
AI Operations Engine
        │
        ▼
Automation Platform
```

Repositories

- GPU AI Ops Lab
- AI Event Processor
- AI Operations Engine

---

# Roadmap

- Multiple webhook endpoints
- Datadog support
- Zabbix support
- ServiceNow support
- MQTT ingestion
- Log ingestion
- Troubleshooting requests
- Authentication
- Event enrichment plugins
- Event persistence
- Kafka support