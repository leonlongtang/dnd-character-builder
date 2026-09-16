# PRD: D&D Character Builder & Combat Tracker

## 1. Overview

**Problem:** Players and DMs need a single place to create 5e characters using official SRD options (classes, races, abilities, equipment) within campaign boundaries—and later to run live combat—without depending on external APIs at runtime or juggling multiple tools.

**Solution:** A web app that stores all D&D 5e SRD data in its own database (seeded once from dnd5eapi.co), supports campaigns (DM-created, join by code or open list), a lobby, and a 7-step character creation wizard with method selection (Standard / Quick / Random), optional drafts, and DM-enforced restrictions. Characters belong to a campaign and a user. Combat tracking and real-time sync come in a later phase.

**Target User:** Tabletop players and DMs who run D&D 5e: DMs create campaigns and set restrictions; players join campaigns and create characters using SRD content (races, classes, backgrounds, skills, spells, equipment) within those rules.

**Success Metric:** A player can join a campaign (by code or open list), enter the lobby, choose a creation method, complete the 7-step wizard (or save a draft and resume), and finalize a character validated against campaign/DM rules; all options come from the app's DB (no live dependency on dnd5eapi.co for reads).

---

## 2. Core Features (MVP)

### Feature 1: Database and SRD seed
- **User Story:** As a developer, I want the app to have a DB with all SRD reference data (classes, races, skills, equipment, backgrounds, spells, etc.) so that the app works offline from the external API and stays fast.
- **Acceptance Criteria:**
  - Reference tables exist (one per dnd5eapi.co resource) with `index`, `name`, `data` (JSONB).
  - A seed script fetches dnd5eapi.co list + detail per resource and upserts into the DB.
  - Running the seed populates the DB; backend reads reference data from DB, not from the API at runtime.
- **Priority:** P0 (launch blocker)

### Feature 2: Users and campaigns
- **User Story:** As a DM, I want to create a campaign (name, optional join code, open/closed) so that players can join and create characters for it. As a player, I want to join a campaign by code or from an open list.
- **Acceptance Criteria:**
  - Users exist (e.g. username/identity; auth level TBD—minimal or anonymous for MVP).
  - DM can create campaign (name, join_code optional, is_open); campaign has dm_id.
  - Players can join via POST join (code or campaign id) or list open campaigns and join.
  - Campaign members (campaign_members) link users to campaigns; characters belong to campaign_id and user_id.
- **Priority:** P0 (launch blocker)

### Feature 3: Lobby and creation method
- **User Story:** As a player in a campaign, I want to see a lobby (campaign context, my characters, "Create New" / "Use Template" / "Import") and choose how to create (Standard full wizard, Quick archetypes, or Random) before entering the wizard.
- **Acceptance Criteria:**
  - Lobby shows campaign name, DM restrictions (read-only), list of my characters in this campaign, and entry points: Create New, Use Template (later), Import (later).
  - After "Create New", method selection: Standard (full 7-step control), Quick (pre-built archetypes), Random (randomized choices). Choice flows into the wizard.
- **Priority:** P0 (launch blocker)

### Feature 4: 7-step character creation wizard
- **User Story:** As a player, I want to build a character through seven steps (campaign & concept, race, class, abilities, background & skills, spells & features, equipment & review) so that the result is validated and saved to the campaign.
- **Acceptance Criteria:**
  - Step 1: Campaign constraints (read-only DM restrictions), character concept (name, one-sentence concept, optional portrait, party role).
  - Step 2: Race and subrace (from SRD, with filters/search).
  - Step 3: Class and level (starting level from DM), subclass, starting equipment choices.
  - Step 4: Ability scores (method from DM: standard array / point buy / roll), racial bonuses applied, assign scores.
  - Step 5: Background, skill/tool/language proficiencies (class + background + race).
  - Step 6: Spells and features (if applicable): cantrips, prepared spells, class feature choices (e.g. fighting style).
  - Step 7: Equipment and final review; optional "Save Draft" or "Finalize Character".
  - All options loaded from backend (DB). Finalize persists via POST /characters; character is tied to campaign and user.
- **Priority:** P0 (launch blocker)

### Feature 5: Drafts and validation
- **User Story:** As a player, I want to save a draft mid-wizard and resume later; and I want the app to validate my character against DM rules and 5e rules before finalizing.
- **Acceptance Criteria:**
  - Draft: POST /characters/draft (or similar) stores partial wizard state (e.g. campaign_id, user_id, draft_data JSONB). On wizard load, offer to resume if draft exists.
  - Validation: Ability score method (e.g. standard array sum, point buy budget), skill proficiency limits, spell known/prepared limits, equipment weight; DM restrictions (allowed sources, banned options) applied. Return clear errors per violation.
  - Finalize runs full validation; on success, create character and optionally clean up draft.
- **Priority:** P1 (important for MVP)

### Feature 6: Character list and detail
- **User Story:** As a player, I want to see my characters in the campaign (and my characters globally) and open one to view its summary.
- **Acceptance Criteria:**
  - List of characters (e.g. GET /campaigns/{id}/characters or GET /characters?campaign_id=) with name, race, class, level.
  - Detail view shows full summary (race, class, level, ability scores, proficiencies, spells, equipment).
- **Priority:** P1 (nice-to-have for MVP)

---

## 3. User Flows

```text
DM: Create campaign (name, join code, open/closed) → Share code or list campaign as open

Player: Join campaign (enter code or pick from open list) → Lobby
  → Create New → Method (Standard | Quick | Random)
  → Step 1: Campaign constraints + concept (name, concept, role)
  → Step 2: Race + subrace
  → Step 3: Class + level + subclass + starting equipment
  → Step 4: Ability scores (DM method)
  → Step 5: Background + skills/tools/languages
  → Step 6: Spells + features (if applicable)
  → Step 7: Equipment + review → [Save Draft] or [Finalize Character]
  → (If draft) Return to lobby; later: Resume draft → continue wizard → Finalize

Returning: Lobby → Character list → Select character → View summary
```

---

## 4. Tech Stack

- **Frontend:** React, TypeScript (or JavaScript), Tailwind CSS
- **Backend:** FastAPI (Python)
- **Database:** PostgreSQL (or SQLite for dev) via SQLAlchemy 2 async
- **Auth:** None in MVP
- **Hosting:** TBD (e.g. Railway, Fly.io for backend; Vercel or static for frontend)
- **State Management:** React state / context or TanStack Query for server state
- **UI Components:** Tailwind-only for MVP; no component library required

---

## 5. Data Models (High-level)

Reference data (one table per dnd5eapi.co resource): `index` (PK), `name`, `data` (JSONB). Tables: `dnd_classes`, `dnd_races`, `dnd_backgrounds`, `dnd_spells`, etc. See instructions.md for full schema.

```text
User
├── id (uuid), username, display_name, created_at, updated_at

Campaign
├── id (uuid), name, dm_id (FK → users), join_code (optional, unique), is_open, status, created_at, updated_at

CampaignMember
├── campaign_id (PK, FK), user_id (PK, FK), joined_at

Character
├── id (uuid), name, campaign_id (FK, nullable), user_id (FK, nullable)
├── race_index, subrace_index, class_index, subclass_index, level
├── ability_scores (jsonb), skill_proficiencies (jsonb), starting_equipment_choices (jsonb)
├── (extended: background_index, spells, feature_choices as needed for 7-step)
├── created_at, updated_at

CharacterDraft (for save/resume)
├── id (uuid), campaign_id (FK), user_id (FK), draft_data (jsonb), updated_at
```

---

## 6. Competitors & Alternatives

| Solution | Strengths | Weaknesses | Our Differentiator |
|----------|-----------|------------|---------------------|
| D&D Beyond | Official, full content | Paid, no self-host | Free SRD-only, own DB, optional combat later |
| Manual character sheets | Familiar | Error-prone, no validation | Guided wizard, SRD-backed options |
| dnd5eapi.co only | Free, no backend | Runtime dependency, rate limits | We seed once; app reads from our DB |

---

## 7. Assumptions

- [ ] Users are okay with SRD-only content (no full paid 5e content).
- [ ] dnd5eapi.co remains available for the seed job and returns stable structure.
- [ ] MVP can use minimal or anonymous identity for users (e.g. username-only or session-based) for campaign join and character ownership.
- [ ] DM creates campaign and optionally sets restrictions; players join one campaign at a time for the wizard flow.
- [ ] Character creation (7-step wizard + validation) is the primary goal before adding combat.

---

## 8. Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| dnd5eapi.co structure changes | Low | Medium | Seed script versioned; store raw JSON; adapt parser if needed |
| SRD data too large for SQLite | Low | Medium | Prefer PostgreSQL for production; SQLite for dev only |
| Wizard UX too complex | Medium | Medium | Keep steps linear; show progress; optional “back” between steps |

---

## 9. Dependencies

- **dnd5eapi.co**: Source for all SRD data (classes, races, monsters, spells, etc.). GET-only, no API key. Used only by the seed job, not at runtime for reads.

---

## 10. Constraints & Non-Functional Requirements

- **Performance:** List endpoints (classes, races) &lt; 200 ms; character save &lt; 500 ms.
- **Accessibility:** Semantic HTML, keyboard navigation for wizard; WCAG 2.1 AA when feasible.
- **Security:** Input validation and sanitization; no secrets in code (env vars only).
- **Browser Support:** Last 2 versions of Chrome, Firefox, Safari, Edge.
- **Mobile:** Responsive down to 375px for character creation.

---

## 11. Out of Scope (NOT in MVP)

- Combat tracker and live combat (WebSockets, turn order, HP, conditions).
- Full multi-tenant auth (MVP may use minimal identity or anonymous users for campaign join).
- Monsters/conditions as first-class UI (spells/equipment are in-wizard only).
- Full 5e content beyond SRD (only what dnd5eapi.co provides).
- Mobile native app.
- Use Template (clone previous character) and Import (e.g. D&D Beyond JSON) in wizard entry—document as post-MVP.

---

## 12. Open Questions

- [ ] Auth for MVP: minimal identity (username only) vs anonymous sessions vs full login; how to associate user to campaign join.
- [ ] DM restrictions: store as JSONB on campaign (allowed_sources, ability_score_method, starting_level, banned_options) or separate table; UI for DM to edit.
- [ ] Quick/Random methods: pre-built archetype list for Quick; Random rules (which steps are random, which fixed).
- [ ] Hosting: single deploy (backend + frontend) or separate (e.g. API on Railway, frontend on Vercel).

---

## 13. MVP Definition

**The absolute minimum to validate this idea:** A DM can create a campaign; a player can join (by code or open list), see the lobby, choose a creation method, complete the 7-step character wizard (with optional draft save/resume), pass validation against DM/5e rules, and finalize a character tied to the campaign and user. No combat; auth can be minimal (e.g. simple identity for DM/player).

**We can launch when:**
- [ ] Database schema is in place (reference tables, users, campaigns, campaign_members, characters, character_drafts) and seed script runs successfully.
- [ ] Backend exposes D&D reference routes, user/campaign APIs (create campaign, join, list open), and character CRUD plus draft save/resume; validation service for character finalize.
- [ ] Frontend implements lobby, method selection, 7-step wizard, draft resume, and finalize; character list and summary work per campaign.
- [ ] No runtime calls to dnd5eapi.co for normal reads (only seed job uses the API).
