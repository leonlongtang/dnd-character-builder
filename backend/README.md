# D&D Character Builder API (Backend)

FastAPI backend for the D&D Character Builder & Combat Tracker. Reference data (2024 rules, Open5e v2) is seeded and stored in PostgreSQL or SQLite.

## Docker

From the `backend/` directory:

```bash
# Build and run (API + PostgreSQL)
docker compose up --build

# Or run in background
docker compose up -d
```

- **API:** http://localhost:8000  
- **Docs:** http://localhost:8000/docs  

Ensure a `.env` file exists (optional; Compose sets `DATABASE_URL` to the Postgres service). To run migrations and seed reference data on a fresh database:

```bash
# Run migrations
docker compose run --rm app alembic upgrade head

# Seed D&D 2024 SRD data from Open5e v2 (needs network; safe to re-run)
docker compose run --rm app python -m app.dnd_seed.run
```

## Local development (without Docker)

1. Create a venv and install deps: `pip install -r requirements.txt`
2. Set `DATABASE_URL` in `.env` (e.g. `sqlite+aiosqlite:///./dnd.db` or `postgresql+asyncpg://user:pass@localhost:5432/dnd`)
3. Start from a fresh database. The schema was reset for the 2024 rules and old 2014 data is not migrated, so delete any existing `dnd.db` (or drop and recreate the Postgres database) first.
4. Run migrations: `alembic upgrade head` (`alembic downgrade base` undoes it)
5. Seed data: `python -m app.dnd_seed.run` (fetches from `OPEN5E_BASE`, default `https://api.open5e.com/v2`; upserts, never deletes, so it is safe to re-run; exits non-zero and lists failed resources if any fail)
6. Start the API: `uvicorn app.main:app --reload`

## Tests

From `backend/`: `python -m pytest`. Tests use an in-memory SQLite database; the migration test runs
`alembic upgrade head` then `downgrade base` on a temporary SQLite file.
