# Ticket Management API

A FastAPI implementation of `openapi.yaml`, backed by SQLite and SQLAlchemy.

## Project structure

- `app/main.py`: application factory and router registration
- `app/database.py`: SQLAlchemy engine, session, base model, and database dependency
- `app/models.py`: `users`, `tickets`, and `comments` SQLAlchemy models
- `app/schemas.py`: Pydantic request and response models
- `app/routers/`: endpoint modules
- `app/errors.py`: HTTP 422 validation error handling
- `migrations/`: Alembic configuration and migration versions
- `scripts/seed.py`: synthetic seed data
- `scripts/export_openapi.py`: writes the generated OpenAPI document
- `tests/`: pytest/HTTPX integration tests using `test_ticket_api.db`

## Run

```powershell
uv sync
uv run alembic upgrade head
uv run uvicorn main:app --reload
```

The persistent SQLite database is `ticket_api.db` by default. Set
`TICKET_API_DATABASE_URL` to override it.

## Test

```powershell
uv run pytest
```

Tests use a separate SQLite file and replace the database dependency with isolated
sessions.

## Seed synthetic data

```powershell
uv run python scripts/seed.py
```

## Export OpenAPI JSON

```powershell
uv run python scripts/export_openapi.py
```

This creates `openapi.json` from the running FastAPI application's generated schema.