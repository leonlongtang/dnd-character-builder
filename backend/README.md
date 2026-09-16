# D&D Character Builder API (Backend)

FastAPI backend for the D&D Character Builder & Combat Tracker. Reference data is seeded from dnd5eapi.co and stored in PostgreSQL or SQLite.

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

# Seed D&D SRD data from dnd5eapi.co
docker compose run --rm app python -m app.dnd_seed.run
```

## Local development (without Docker)

1. Create a venv and install deps: `pip install -r requirements.txt`
2. Set `DATABASE_URL` in `.env` (e.g. `sqlite+aiosqlite:///./dnd.db` or `postgresql+asyncpg://user:pass@localhost:5432/dnd`)
3. Run migrations: `alembic upgrade head`
4. Optional: seed data: `python -m app.dnd_seed.run`
5. Start the API: `uvicorn app.main:app --reload`
