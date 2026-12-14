# Secure FastAPI Service

A small REST API showing token authentication, ownership checks and strict input validation.

A demonstration project by [Dr. Peter Wainaina](https://github.com/dr-peterwainaina), created in 2026.

## Requirements

Python 3.10 or later

## Run

```bash
pip install -r requirements.txt
python -m pytest
API_TOKENS=dev-token:alice uvicorn app.main:app
```

## Scope

Notes are held in memory and tokens come from an environment variable.

## Licence

MIT
