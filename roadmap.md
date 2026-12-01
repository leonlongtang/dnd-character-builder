# Roadmap: D&D Character Builder & Combat Tracker

## Legend
- 🚧 In Progress / partly built
- ✅ Complete
- ⏳ Blocked (reason in notes)
- 🧊 Icebox (future consideration)
- ⚠️ High Risk (uncertain estimate or complexity)

---

## Milestone 1: Foundation
**Goal:** Local dev environment, database schema (reference + users, campaigns, characters), seed job, basic backend and frontend shells

| Task | Status | Risk | Dependencies | Notes |
|------|--------|------|--------------|-------|
| Project setup (FastAPI + React + Tailwind) | ✅ | Low | — | Backend and frontend repos or monorepo |
| Database schema + migrations | ✅ | Low | Project setup | Reference tables + users, campaigns, campaign_members, characters |
| Seed script (dnd5eapi.co → DB) | ✅ | Medium | Database schema | Fetch list + detail per resource, upsert |
| Backend D&D routes (read from DB) | ✅ | Low | Seed script | GET /dnd/classes, /dnd/races, backgrounds, spells, etc. |
| Basic frontend layout + navigation | ✅ | Low | Project setup | Shell for lobby, wizard, and character list |

**Success Criteria:**
- [ ] Can run backend and frontend locally
- [ ] Seed populates reference tables; no runtime calls to dnd5eapi.co for reads
- [ ] GET /dnd/classes and GET /dnd/races return data from DB
- [ ] Frontend can call backend and show a simple page

**Risks:**
- Seed script must handle API rate limits or transient errors (retries, idempotent upserts)

---

## Milestone 2: Users & Campaigns
**Goal:** DMs can create campaigns; players can join by code or open list; characters tied to campaign and user

| Task | Status | Risk | Dependencies | Notes |
|------|--------|------|--------------|-------|
| User identity (minimal or anonymous for MVP) | ✅ | Low | M1 | Username + X-User-Id header |
| Campaign domain (models, service) | ✅ | Low | M1 | Create campaign: name, join_code, is_open, dm_id |
| Campaign REST API | ✅ | Low | Campaign domain | POST /campaigns, GET /campaigns (open list), POST join (by code or id) |
| Campaign members + character ownership | ✅ | Low | Campaign API | Membership not checked on character create |
| Character API scoped to campaign/user | ✅ | Low | — | GET /campaigns/{id}/characters or GET /characters?campaign_id= |

**Success Criteria:**
- [ ] DM can create a campaign (name, optional join code, open/closed)
- [ ] Player can join via code or from open campaign list
- [ ] Characters are created in context of campaign and user

**Risks:**
- Auth model (minimal vs anonymous) affects join flow

---

## Milestone 3: Lobby & 7-Step Wizard
**Goal:** Lobby with campaign context and entry points; method selection; full 7-step character creation flow

| Task | Status | Risk | Dependencies | Notes |
|------|--------|------|--------------|-------|
| Lobby page (campaign, my characters, Create New / Template / Import) | ✅ | Low | M2 | Template and Import post-MVP |
| Method selection (Standard / Quick / Random) | 🚧 | Low | Lobby | Standard only; Quick/Random not built |
| Wizard step 1: Campaign constraints + concept | 🚧 | Low | M2 | Name + concept; no DM restrictions; concept not saved on the character |
| Wizard step 2: Race + subrace | 🚧 | Low | D&D routes | Race only; no subrace picker or filters |
| Wizard step 3: Class + level + subclass | 🚧 | Low | D&D routes | Class, level, subclass; no starting equipment choices |
| Wizard step 4: Ability scores | 🚧 | Low | — | Standard array only; no point buy, roll or race bonuses |
| Wizard step 5: Background + skills/tools/languages | 🚧 | Medium | D&D routes | Skills only; background not selectable; no tools/languages |
| Wizard step 6: Spells + features | 🚧 | Medium | Class detail | Spells only; no feature choices or spell limits |
| Wizard step 7: Equipment + review | 🚧 | Medium | Class/background | Review + finalize; no equipment |
| Character list + detail (per campaign) | ✅ | Low | Character API | List and open saved character |

**Success Criteria:**
- [ ] User can reach lobby, choose method, complete all 7 steps
- [ ] Character persists with campaign_id and user_id; summary shows full build
- [ ] Basic error handling (validation, network errors)

**Risks:**
- Starting equipment and proficiency choices are nested; UI must be generic
- Quick/Random methods need clear rules (archetypes, randomization)

---

## Milestone 4: Drafts & Validation
**Goal:** Save/resume drafts; validate character against 5e rules and DM restrictions before finalize

| Task | Status | Risk | Dependencies | Notes |
|------|--------|------|--------------|-------|
| character_drafts table + migration | ✅ | Low | M1 schema | user_id, campaign_id, draft_data JSONB, updated_at |
| Draft API (save / get / delete) | ✅ | Low | — | POST /characters/draft, GET for resume, cleanup old drafts |
| Validation service (backend) | 🚧 | Medium | — | Required fields, level, standard-array sum, types; no index, proficiency, spell or equipment checks |
| DM restrictions in validation | 🧊 | Low | Campaign | Campaigns have no restriction fields yet |
| Frontend: resume draft, display validation errors | ✅ | Low | Draft API, validation | Draft auto-loads on step 1 |

**Success Criteria:**
- [ ] User can save draft mid-wizard and resume later
- [ ] Finalize runs full validation; invalid builds get clear error messages
- [ ] DM restrictions (when set) are enforced

**Risks:**
- Validation rules (multiclass, spell slots) can be complex

---

## Milestone 5: Polish & Launch
**Goal:** Production-ready, user-friendly MVP

| Task | Status | Risk | Dependencies | Notes |
|------|--------|------|--------------|-------|
| Error states & loading UI | 🚧 | Low | M4 | Some wizard load errors are silently ignored |
| README and setup docs | ✅ | Low | — | Env vars, seed command, run backend/frontend |
| Staging deploy (optional) | 🧊 | Low | All above | Backend + frontend + DB |
| Production deploy (optional) | 🧊 | Low | Staging | When ready to launch MVP |

**Success Criteria:**
- [ ] First-time user can follow README and run app locally
- [ ] No critical bugs in join to lobby to wizard to finalize flow
- [ ] Performance acceptable (list/save under target latency)
- [ ] Out of scope (combat, Template/Import) documented

**Risks:**
- Third-party (dnd5eapi.co) availability only affects seed, not runtime

---

## Milestone 6: Post-Launch (Backlog)
**Goal:** Iterate based on need; combat and real-time features later

| Feature | Priority | Notes |
|---------|----------|-------|
| Combat tracker (combats, combatants) | High | Add REST + WebSocket |
| Live combat (WebSockets, turn order, HP) | High | Depends on combat tracker |
| Use Template / Import (D&D Beyond JSON) | Medium | Wizard entry options |
| Full user accounts / auth | Medium | If multi-user or hosted |
| Monsters/spells/conditions UI | Medium | Data already in DB from seed |
| Export character (PDF/sheet) | Low | Nice-to-have |




## Current Focus

**Active Milestone:** 3 and 4 (finish the wizard and validation)

**Next:**
- Subrace, background and equipment in the wizard
- Fuller validation and tests
- Join-campaign UI (API exists, no frontend for it)

**Blockers:**
- None

**Notes for Cursor:**
- DB schema: reference tables + users, campaigns, campaign_members, characters, character_drafts. Combat tables for later.
- All D&D data from https://www.dnd5eapi.co/api/2014 (list + detail by index).

---

## Dependency Graph

```text
M1: Foundation
├── Project setup, DB schema (ref + users, campaigns, characters), seed, D&D routes, frontend shell
│
M2: Users & Campaigns (depends on M1)
├── User identity, campaign domain + API, join flow, character scoped to campaign/user
│
M3: Lobby & 7-Step Wizard (depends on M2)
├── Lobby, method selection, wizard steps 1–7, character list + detail
│
M4: Drafts & Validation (depends on M3)
├── character_drafts, draft API, validation service, DM restrictions
│
M5: Polish & Launch (depends on M4)
├── Error/loading UI, README, deploy (optional)
│
M6: Post-Launch
└── Combat, Template/Import, full auth, etc.
```

---

## Timeline Estimate

| Milestone | Estimated Duration | Target Date |
|-----------|-------------------|-------------|
| M1: Foundation | 1–2 weeks | TBD |
| M2: Users & Campaigns | 1–2 weeks | TBD |
| M3: Lobby & 7-Step Wizard | 2–3 weeks | TBD |
| M4: Drafts & Validation | 1–2 weeks | TBD |
| M5: Polish & Launch | ~1 week | TBD |

**Total to MVP:** ~6–10 weeks

⚠️ *Estimates assume part-time or flexible availability. Adjust if actual capacity differs.*
