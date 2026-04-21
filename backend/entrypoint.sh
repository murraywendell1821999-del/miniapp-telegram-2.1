#!/usr/bin/env bash
set -e
# Wait for DB
while ! nc -z db 5432; do echo waiting for db; sleep 1; done
# Start backend and bot concurrently
uvicorn app.main:app --host 0.0.0.0 --port 8000 &
python -m backend.app.telegram_bot &
wait
