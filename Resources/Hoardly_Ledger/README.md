# Hoardly Ledger

The service that records every payment and refund made through Hoardly checkout. If a dragon asks "where did my coins go?", the answer lives here.

Motto: **Every coin counted. Exactly once.**

## What it does

- Stores payments from dragon-owned shops
- Lets support staff refund all or part of a payment
- Makes sure a retried refund request never refunds twice

## Getting started

```bash
pip install -r requirements.txt
python server.py
```

Then open http://localhost:8000/health.

## API

| Method | Path | What it does |
| --- | --- | --- |
| GET | `/health` | Is the service up? |
| GET | `/payments` | List payments |
| GET | `/payments/<id>` | One payment and its refunds |
| POST | `/payments/<id>/refunds` | Refund part or all of a payment |

## Team

Payments Integrity team. Questions go in #payments-integrity. Your onboarding buddy can add you.

New here? Read `docs/` before your first PR.
