# README.md
# Echo TMA Project

## Что это
Мини‑приложение Telegram‑мессенджер‑сервис с виртуальными спутниками. Основная идея – чат‑бот, использующий VseGPT, с балансом «монет» и простыми механиками монетизации.

## Стек
* **Backend** – FastAPI + SQLAlchemy + aiogram + VseGPT wrapper.
* **Frontend** – React + Vite + Telegram Web Apps API (скелет).
* **База** – PostgreSQL.
* **Контейнеризация** – Docker Compose.

## Запуск
```bash
docker compose up --build
```
После этого:
* Backend доступен по `http://localhost:8000/api/ping`.
* Telegram‑бот запущен и готов принимать сообщения.
* Frontend – `http://localhost` (пока простая панель проверки).

## Настройки
В файле `backend/.env` заданы:
* `TELEGRAM_BOT_TOKEN` – токен бота.
* `N8N_DOMAIN` – домен n8n.
* При необходимости можно задать `VSEGPT_ENDPOINT`, `VSEGPT_API_KEY` и модели.

## TODO
* Подключить полноценный механизмы персонажей.
* Реализовать работу по токенам.
* Добавить WebSocket‑чат.

---
