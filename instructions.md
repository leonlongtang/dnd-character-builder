# Technical Instructions: D&D Character Builder & Combat Tracker

## 1. Quick Context
- **Type:** Web app (SPA + REST API)
- **Phase:** MVP — campaigns (DM/player, join by code or open), lobby, 7-step character wizard, drafts, validation; combat deferred
- **Team Size:** Solo or small team

---

## 2. Architecture Overview

```text
[User] → [React SPA] → [FastAPI] → [PostgreSQL / SQLite]
                    ↑                    ↑
                    |                    |
              [Seed script] → [Open5e v2] (one-time or on-demand)
```

**Key decisions:**
- All SRD reference data lives in the DB; backend reads from DB at runtime. No live dependency on Open5e for reads.
- Seed job (script or CLI) fetches Open5e v2 (`srd-2024`) and upserts into reference tables. Run once per environment or when refreshing data.
- Clean architecture: models, services, views (routers) separate; no business logic in views.

---

## 3. Tech Stack

| **Layer**     | **Technology**         | **Version** | **Why**                    |
|:------------- |:-----------------------|:-----------:|:---------------------------|
| Backend       | Python                 | 3.11+       | Async, FastAPI ecosystem   |
| Framework     | FastAPI                | 0.100+      | Async, OpenAPI, WebSockets later |
| Database      | PostgreSQL (or SQLite) | 15 / 3      | JSONB (Postgres), portability (SQLite) |
| ORM           | SQLAlchemy 2 (async)   | 2.0+        | Async driver, migrations    |
| HTTP client   | httpx                  | 0.24+       | Async; used by seed only    |
| Frontend      | React                  | 18+         | SPA, component model       |
| Build         | Vite                   | 5+          | Fast dev, ESM              |
| Styling       | Tailwind CSS           | 3+          | Utility-first, no design system required |
| Testing       | pytest (backend), Vitest or React Testing Library (frontend) | — | Standard Python/JS testing |

---

## 4. Local Development Setup

### Prerequisites
- Python 3.11+
- Node 18+ and npm/pnpm
- PostgreSQL 15+ (or SQLite for dev)
- (Optional) Docker for Postgres

### First-Time Setup

```bash
# Clone the repo
git clone <REPO_URL>
cd DND

# Backend
cd backend   # or ./api, adjust to your structure
python -m venv .venv
.venv/Scripts/activate   # Windows; use source .venv/bin/activate on Unix
pip install -r requirements.txt
cp .env.example .env
# Edit .env: DATABASE_URL, etc.

# Create DB and run migrations
alembic upgrade head   # or: sqlalchemy-based migrations

# Seed reference data from Open5e v2
python -m app.dnd_seed.run   # or: python scripts/seed_dnd.py

# Start backend
uvicorn app.main:app --reload

# Frontend (new terminal)
cd frontend
npm install
cp .env.example .env
# Edit .env: VITE_API_URL=http://localhost:8000
npm run dev
```

### Common Commands

```bash
# Backend
uvicorn app.main:app --reload     # Dev server
pytest                            # Tests
alembic revision --autogenerate -m "desc"   # New migration
alembic upgrade head             # Run migrations
python -m app.dnd_seed.run       # Seed D&D data

# Frontend
npm run dev                       # Dev server
npm run build                     # Production build
npm run preview                   # Preview production build
npm run lint                      # Lint
```

---

## 5. Database Schema

### Reference tables (D&D SRD)

One table per Open5e resource. Same shape for all:

- `index` (TEXT, PK) — e.g. `fighter`, `elf`
- `name` (TEXT)
- `data` (JSONB) — full API response

Tables: `dnd_ability_scores`, `dnd_classes`, `dnd_races`, `dnd_subclasses`, `dnd_subraces`, `dnd_skills`, `dnd_equipment`, `dnd_equipment_categories`, `dnd_alignments`, `dnd_backgrounds`, `dnd_conditions`, `dnd_damage_types`, `dnd_feats`, `dnd_features`, `dnd_languages`, `dnd_magic_items`, `dnd_magic_schools`, `dnd_monsters`, `dnd_proficiencies`, `dnd_rules`, `dnd_rule_sections`, `dnd_spells`, `dnd_traits`, `dnd_weapon_properties`.

### App: users, campaigns, campaign_members, characters, character_drafts

```text
users
├── id (UUID, PK), username (UNIQUE), display_name, created_at, updated_at

campaigns
├── id (UUID, PK), name, dm_id (FK → users), join_code (UNIQUE NULL), is_open, status, created_at, updated_at

campaign_members
├── campaign_id (PK, FK), user_id (PK, FK), joined_at

characters
├── id (UUID, PK), name, campaign_id (FK NULL), user_id (FK NULL)
├── race_index, subrace_index, class_index, subclass_index, level
├── ability_scores (JSONB), skill_proficiencies (JSONB), starting_equipment_choices (JSONB)
├── (extend with background_index, spells, feature_choices as needed for 7-step wizard)
├── created_at, updated_at

character_drafts
├── id (UUID, PK), campaign_id (FK), user_id (FK), draft_data (JSONB), updated_at
```

### Relationships

```text
characters N──────0..1 campaigns (campaign_id)
characters N──────0..1 users (user_id)
characters N──────1 dnd_races (race_index)
characters N──────1 dnd_classes (class_index)
characters N──────0..1 dnd_subraces, dnd_subclasses
character_drafts N──1 campaigns, N──1 users
```

---

## 6. API Contracts

### GET /dnd/classes

**Purpose:** List all classes (for wizard step 2).

**Response (200):**
```json
{
  "success": true,
  "data": [
    { "index": "fighter", "name": "Fighter" },
    { "index": "wizard", "name": "Wizard" }
  ]
}
```

### GET /dnd/classes/{index}

**Purpose:** Get class detail (hit_die, proficiency_choices, starting_equipment_options, subclasses).

**Response (200):** `data` is the full object from DB (JSONB).

**Errors:** 404 if index not found.

### GET /dnd/races, GET /dnd/races/{index}

Same pattern as classes (list + detail).

### GET /dnd/subraces/{index}, GET /dnd/subclasses/{index}

Detail by index (for subrace/subclass picker).

### GET /dnd/skills, GET /dnd/ability-scores

List only (for proficiency and ability score steps).

### Campaigns and join

- **POST /campaigns** — Create campaign (name, join_code optional, is_open). Body: `{ "name", "join_code?", "is_open" }`. Returns campaign (dm_id from auth/session).
- **GET /campaigns** — List campaigns (e.g. open only for join list, or DM's campaigns). Query: `?open=true`.
- **POST /campaigns/join** — Join campaign (by code or campaign id). Body: `{ "join_code" }` or `{ "campaign_id" }`. Ensures campaign_members record; returns campaign.
- **GET /campaigns/{id}** — Campaign detail (for lobby: name, DM restrictions, member count).

### Characters (scoped to campaign/user)

- **GET /characters** — List characters. Query: `?campaign_id=`, `?user_id=` (or from session).
- **GET /campaigns/{id}/characters** — List characters in campaign (for lobby).
- **POST /characters** — Create character (finalize wizard). Body includes campaign_id, user_id, name, race_index, class_index, ability_scores, skills, equipment, etc. Validation service runs before persist. Returns 201 or 400 with validation errors.
- **GET /characters/{id}, PATCH /characters/{id}, DELETE /characters/{id}** — Standard retrieve, partial update, delete. 404 if not found.

### Character drafts (save/resume wizard)

- **POST /characters/draft** — Save draft. Body: `{ "campaign_id", "user_id", "draft_data" }` (draft_data = full wizard state JSON). Upsert one draft per (campaign_id, user_id). Returns draft id / updated_at.
- **GET /characters/draft** — Get draft for resume. Query: `?campaign_id=`, `?user_id=`. Returns draft_data or 404. Frontend offers "Resume" when present.
- **DELETE /characters/draft** — Clear draft (e.g. after finalize). Query: campaign_id, user_id.

---

## 7. File Structure

```text
DND/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app
│   │   ├── config.py            # Settings, DATABASE_URL
│   │   ├── db/
│   │   │   ├── base.py          # SQLAlchemy base, session
│   │   │   └── models.py        # User, Campaign, Character, CharacterDraft, reference models
│   │   ├── routers/
│   │   │   ├── dnd.py           # GET /dnd/* (read from DB)
│   │   │   ├── campaigns.py    # Campaign CRUD, join
│   │   │   └── characters.py   # CRUD /characters, /characters/draft
│   │   ├── services/
│   │   │   ├── campaign.py      # Create campaign, join logic
│   │   │   ├── character.py     # Create/update character, validation
│   │   │   └── draft.py        # Save/get/delete character draft
│   │   ├── schemas/
│   │   │   ├── campaign.py
│   │   │   ├── character.py
│   │   │   └── draft.py
│   │   └── dnd_seed/
│   │       ├── run.py           # Entry: fetch all resources, upsert
│   │       └── parsers.py       # Open5e JSON -> rules contract models
│   ├── alembic/
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   ├── pages/
│   │   │   ├── Lobby.tsx        # Campaign context, my characters, Create New / Template / Import
│   │   │   ├── CharacterCreate.tsx   # Method selection + 7-step wizard
│   │   │   └── CharacterList.tsx
│   │   ├── components/          # Wizard steps 1–7, cards, forms
│   │   ├── hooks/               # useClasses, useRaces, useCampaigns, useCharacterApi, useDraft
│   │   ├── lib/                 # api client, types
│   │   └── types/
│   ├── package.json
│   └── .env.example
├── prd.md
├── roadmap.md
├── instructions.md
└── CLAUDE.md
```

---

## 8. State Management Strategy

- **Server state:** Fetch D&D lists (classes, races, backgrounds, spells), campaign detail, campaign characters, and draft (for resume) via fetch or TanStack Query; cache by key.
- **Client state:** Lobby: current campaign, my characters. Wizard: step (1–7), creation method (Standard/Quick/Random), full wizard payload. Hold in React state until finalize or save draft.
- **Draft:** On wizard load, GET /characters/draft; if present, offer Resume. Auto-save via POST /characters/draft. On finalize, POST /characters; on success optionally DELETE draft.
- **URL state:** e.g. `/campaigns/:id/lobby`, `/campaigns/:id/characters/new`, `/campaigns/:id/characters/new/step/:step`, `/characters/:id`.

---

## 9. Environment Variables

```bash
# Backend
DATABASE_URL="postgresql+asyncpg://user:pass@localhost:5432/dnd"   # or sqlite+aiosqlite:///./dnd.db
OPEN5E_BASE="https://api.open5e.com/v2"   # For seed only

# Frontend
VITE_API_URL="http://localhost:8000"   # Backend base URL
```

**Where to get keys:** None required for MVP. Open5e is public, no API key.

---

## 10. Testing Strategy

| **Test Type** | **Tool**   | **Coverage** | **Focus**                    |
|:-------------:|:----------:|:------------:|:-----------------------------|
| Unit          | pytest     | Services, schemas | Character creation logic, validation |
| Integration   | pytest     | API + DB    | Routers, D&D read, character CRUD |
| E2E           | Playwright or Cypress | Critical paths | Create character flow |

### Test File Naming
- Backend: `test_*.py` or `*_test.py` next to module.
- Frontend: `*.test.tsx` or `*.spec.tsx`.

---

## 11. Deployment

### Staging
- **URL:** TBD
- **Branch:** `main` or `develop` (auto-deploy optional)
- **Provider:** Railway, Fly.io, or similar for API + DB; Vercel/Netlify for frontend

### Production
- **URL:** TBD
- **Branch:** `main`
- **Provider:** Same as staging when ready

### Deploy Checklist
- [ ] All tests passing
- [ ] DATABASE_URL and VITE_API_URL set
- [ ] Migrations run
- [ ] Seed run at least once (or automated on first deploy)
- [ ] CORS allows frontend origin

---

## 12. Troubleshooting

### Seed fails with 404 or timeout
- Cause: Open5e down or URL change.
- Fix: Check https://api.open5e.com/v2/classes/?document__key=srd-2024 in browser; retry seed; log failed resources.

### Frontend can’t reach backend
- Cause: CORS or wrong VITE_API_URL.
- Fix: Backend must allow frontend origin (FastAPI CORSMiddleware); ensure VITE_API_URL points to backend (e.g. http://localhost:8000).

### Migration conflicts
- Cause: Schema drift or multiple heads.
- Fix: `alembic heads`, resolve; avoid editing applied migrations; create new migration for changes.

### Logs & Debugging
- Backend: uvicorn logs to stdout; add logging in services.
- Frontend: Browser devtools Network tab for API calls; React DevTools for state.

---

## 13. Project-Specific Constraints

- Do not put business logic in routers; use services only.
- D&D reference data is read-only at runtime; only the seed script writes to reference tables.
- Character creation wizard is 7 steps (campaign & concept, race, class, abilities, background & skills, spells & features, equipment & review); must work with all SRD options (generic UI for proficiency_choices, starting_equipment_options, spell lists).
- Validation: run in a dedicated service before character create; validate ability score method, proficiencies, spell limits, equipment weight, and DM restrictions (allowed sources, banned options).
- Combat, WebSockets, and full auth are out of scope for MVP; minimal identity (e.g. username/session) is acceptable for campaign join and character ownership.
