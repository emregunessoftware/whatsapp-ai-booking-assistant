# WhatsApp & Instagram AI Booking Assistant

A lightweight **Python / FastAPI** automation service that handles 24/7 incoming customer messages from **WhatsApp Business Cloud API** and **Instagram DM**, qualifies buyer intent in under 1 second, logs voice/text operational notes, and books appointments automatically.

## Key Features
- **Instant Intent Routing:** Detects pricing, availability, location, and booking requests in Turkish & English.
- **24/7 Automated Slot Booking:** Validates open time slots and stores confirmed bookings in structured JSON/SQLite storage.
- **Voice & Text Note Logger:** Captures founder/staff operational notes via WhatsApp commands (`/not`).
- **Zero-Bloat Architecture:** Clean FastAPI webhook endpoint ready for Meta Cloud API verification and deployment.

## Architecture
```
[WhatsApp / Instagram DM] --> [FastAPI Webhook (/webhook)]
                                      |
                      +---------------+---------------+
                      |                               |
             [Intent Classifier]             [Note Logger (/not)]
                      |                               |
             [Slot Scheduler DB]              [ops_notes.json]
                      |
           [Instant Reply (< 1s)]
```

## Quick Start
```bash
pip install fastapi uvicorn pydantic
uvicorn app.main:app --reload --port 8000
```

## Author
**Emre Güneş** — Software Developer & Digital Advertising Specialist  
Portfolio: [emregunesdigital.com.tr](https://emregunesdigital.com.tr)