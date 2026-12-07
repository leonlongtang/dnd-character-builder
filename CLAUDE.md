# DND

D&D 5e character builder and campaign app. FastAPI + async SQLAlchemy backend
(`backend/`), React + TypeScript + Vite + Tailwind frontend (`frontend/`).
Domain terms are in `CONTEXT.md`; scope and status in `prd.md` and `roadmap.md`.

## Commands

- Backend (from `backend/`): `uvicorn app.main:app --reload`
- Backend tests (from `backend/`): `python -m pytest`
- Seed reference data (from `backend/`): `python -m app.dnd_seed.run`
- Frontend (from `frontend/`): `npm run dev`, `npm run build`

## Rules

- Routers stay thin: parse, call a service, return. Business logic goes in
  `app/services/`. (`routers/dnd.py` reads reference tables directly.)
- Reference data is read-only at runtime. Only the seed script writes it and
  calls Open5e v2 (`srd-2024` data, plus converted third-party 2014 subclasses).
- Pydantic models for request bodies. Check that referenced indices exist before
  saving a character (not implemented yet).
- Successful responses are `{"success": true, "data": ...}`. Errors are
  FastAPI `HTTPException`.
- All frontend API calls belong in `src/lib/api.ts`. Handle loading and error
  states.
- Migrations: explicit `op` calls (never `create_all`), a working `downgrade`,
  and a `# DESTRUCTIVE:` comment on anything that drops data.
- Services and API contracts need tests (pytest is set up in `backend/tests/`).
- Secrets come from env vars only. Update the README when setup or env vars change.
- Ask before assuming a game rule (ability scores, equipment, spell limits).
- Security-sensitive changes need the owner's approval.

## Agent skills

### Issue tracker

Issues live in GitHub Issues (`leonlongtang/dnd-character-builder`). See `docs/agents/issue-tracker.md`.

### Triage labels

The five default role names. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
