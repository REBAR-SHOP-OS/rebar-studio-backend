# rebar-studio-backend

Small FastAPI + Google Cloud Vision OCR service.

## Requirements

- **Python >= 3.9** (`python_requires >= 3.9`). The pinned dependencies
  (FastAPI, Pydantic 2, google-cloud-vision) are built/tested against Python 3.9+.
  Do **not** deploy on Python 3.8: the stack is not supported there.

## Setup

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 10000
```

## Environment variables

| Variable | Purpose | Default |
|---|---|---|
| `GOOGLE_APPLICATION_CREDENTIALS` | Path to the Google Vision service-account JSON key. If already set (e.g. Render secret mount via `render.yaml`), it is respected and never overridden. | `.env/vision_key.json` (dev only) |
| `CORS_ORIGINS` | Comma-separated list of allowed frontend origins. `allow_credentials=True` is only safe with explicit origins, never `*`. | `http://localhost:3000,http://localhost:5173` |

Set `CORS_ORIGINS` to your real production frontend origin(s) in Render, e.g.
`https://app.rebar-shop.com`. When unset, the service falls back to the safe
localhost defaults above.
