# D&D Character Builder & Combat Tracker

A full-stack app for building D&D 5e characters and running campaigns: a FastAPI backend seeded from the 2024 SRD via [Open5e v2](https://api.open5e.com/v2/), and a React frontend implementing a 7-step character creation wizard.

## What's built

- **Reference data**: backend seeds classes, races, and other SRD reference data from Open5e v2 (`OPEN5E_BASE`) into PostgreSQL/SQLite at setup time — no runtime calls to the external API.
- **Campaigns**: DMs can create campaigns (with optional join codes); players join via the API (no join screen yet) and create characters scoped to a campaign.
- **Character creation**: a 7-step wizard on the frontend, backed by a draft/resume flow (`character_drafts`) and a validation service for basic checks (required fields, level, standard array) before a character can be finalized.
- **Schema**: one explicit Alembic migration (`001_initial`) for the 2024-rules schema. The old 2014 data is not migrated; drop any old database. Run tests with `python -m pytest` from `backend/`.
- **Mid-migration**: the character and draft endpoints, the reference-data endpoints and the seed are removed until the 2024 rules tickets land, so the frontend errors at runtime for now.
- **Dockerized**: both backend and frontend ship with their own `Dockerfile`/`docker-compose.yml` for local or containerized runs.

## In progress

Per the project roadmap, combat tracking, full authentication, and template/import features are scoped as post-MVP (see `roadmap.md`).

## Tech stack

**Backend**: FastAPI, SQLAlchemy (async), Alembic, PostgreSQL/SQLite, Docker
**Frontend**: React, TypeScript, Vite, Tailwind CSS

## Structure

- `/backend` — FastAPI app, database models/migrations, D&D reference data seeding, campaign/character/validation services. See `backend/README.md` for setup.
- `/frontend` — React/TypeScript client (lobby, campaigns, 7-step character wizard). See `frontend/README.md` for setup.
- `prd.md`, `roadmap.md`, `instructions.md` — project planning docs.

## Development notes

Built with AI-assisted development (Claude Code), directed from an initial spec and iterated on against real behavior and test outcomes.
