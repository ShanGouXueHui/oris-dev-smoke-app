# oris-dev-smoke-app

Minimal FastAPI smoke app used to verify standalone ORIS-adjacent project setup.

## Endpoints

- `GET /health` returns `{"ok": true, "service": "oris-dev-smoke-app"}`
- `GET /version` returns the project name and version.

## Local setup

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Verification

```bash
python3 -m py_compile app/main.py
pytest -q
```
