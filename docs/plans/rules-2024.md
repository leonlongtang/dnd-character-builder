# Plan: D&D 2024 rules on Open5e v2 (feature:rules-2024)

## Goal

The character builder follows the 2024 rules (SRD 5.2). It uses Open5e v2 as the only data source and supports
creating characters at levels 1–20 and levelling them up. Character stats come from the player's choices, worked out
by one backend rules service that has tests. The finished sheet shows what a player reads at the table: AC,
initiative, HP, saves, skills, passive Perception, spell DC and attack, slots and spells.

## Non-goals

- Combat, real auth (`X-User-Id` stays), deployment.
- Multiclassing, level-down, rolled HP, rolled ability scores.
- Third-party Open5e sources and any 2014 data. Existing 2014 characters and drafts are not migrated.
- DM restrictions, buying gear with gold, inventory management, weapon mastery picks, extra gold or magic items for
  starting above level 1.
- Weapon attack rows. Weapons show as equipment text.
- Mechanical effects of Eldritch Invocations, Metamagic, Alert-style numeric feat bonuses and subclass
  always-prepared spells. These show on the sheet as text.
- Session tracking: temp HP, death saves, slots used, hit dice spent. This is a follow-up.
- A join-campaign screen. It is filed as a separate issue outside this feature.

## Data source

- Use `https://api.open5e.com/v2/` with `document__key=srd-2024`, except `items/`, which ignores that filter and
  needs `document__key__in=srd-2024`. Pass `limit=500`, which returns each list in one page, but still follow `next`.
- Keys are stored as-is (`srd-2024_wizard`).
- Resources and what we use from each:
  - `species/` (9): traits, and SIZE/SPEED traits.
  - `classes/` (12 base + 12 subclasses, linked by `subclass_of`):
    - `hit_dice` and `saving_throws`
    - `CLASS_TABLE_DATA` features: cantrips, prepared spells, weapon mastery count. Their lists are unsorted and
      repeat levels, so dedupe them.
    - `SPELL_SLOTS` features
    - the `CORE_TRAITS_TABLE` text, which holds the skill choice and equipment options
    - `gained_at` on features
  - `backgrounds/` (4): `benefits[]`, tagged by type (`ability_score`, `feat`, `skill_proficiency`,
    `tool_proficiency`, `equipment`). Values are text, and the feat link is in `crossreferences`.
  - `feats/` (17): `type` is Origin, General, Fighting Style or Epic Boon.
  - `spells/` (339): `classes[].key`, `level`, `school`. Class spell lists are built from these.
  - `items/` (203): `armor` is structured (`ac_base`, `ac_add_dexmod`, `ac_cap_dexmod`) and is used for AC.
- Text parsing lives in `app/dnd_seed/parsers.py`. It is pure functions, tested on saved Open5e JSON in
  `tests/fixtures/open5e/`, and fails loudly if the format changes. It parses:
  - the class skill choice ("Choose 2: …, or …"), with the source typo "In sight" normalized to Insight
  - equipment options, as an option letter plus the raw text for each option
  - background fields

## Contracts (pinned first, shared by every ticket)

- `app/services/rules/contracts.py` holds the Pydantic models every other ticket builds on:
  - Parsed reference shapes: `RefSpecies`, `RefClass` (with per-level tables, skill choice, equipment options),
    `RefBackground`, `RefFeat`, `RefSpell`, `RefArmor`.
  - Choices: `Level1Choices`, `LevelChoices` (one entry per level 2..N), `SpeciesChoices`, `Details`.
  - Results: `Sheet`, `RuleError {path, code, message}`, `PendingChoices` (what the next level asks for).
- The seed writes reference `data` with `model_dump`, and the rules service reads it with `model_validate`.
- Drafts store the same choice models with every field optional.
- The frontend mirrors these types in `src/types/rules.ts`, taken from the OpenAPI schema.

## Design

### Database

- Fresh start: delete migrations 001–007 and write one explicit `001_initial` using `op.create_table`, with no
  `create_all`. The README says to drop any old database.
- Reference tables, each with `key` (PK), `name` and `data` JSON:
  - `ref_species`, `ref_classes` (subclasses included, plus a `subclass_of` column), `ref_backgrounds`, `ref_feats`,
    `ref_spells`, `ref_items`
  - `ref_class_spells` (class key → spell keys), derived from spells
- `characters` stores choices only:
  - `name`, `campaign_id`, `user_id`
  - `class_key`, `subclass_key` (nullable), `background_key`, `species_key`, `species_choices`
  - `ability_method`, `base_scores`, `background_bonus`
  - `level_1_choices` (JSON)
  - `levels` (JSON list)
  - `details` (JSON)
  - `hp_lost` (int, default 0). Current HP is max minus `hp_lost`, so level-ups and CON changes never leave HP stale.
- `level` is `1 + len(levels)`.
- `character_drafts` stays (one per campaign and user) and holds the wizard state in the contract shape.
- The ticket that resets the schema also deletes the old 2014 code (`dnd_client.py`, old character, draft and
  validation services, and the old routes). The character and draft endpoints are gone from master until the
  character API ticket lands. Master stays importable and the tests stay green.

### Rules service (`app/services/rules/`), the deep module

- **`derive.py`, `derive_sheet(character, ref) -> Sheet`** works out:
  - final scores (base + background bonus + ASIs and boons, cap 20, or 30 with boons)
  - modifiers, proficiency bonus, initiative, passive Perception
  - HP: average, max die at level 1, then die/2+1 + CON per level
  - saves, skills (with expertise), tool proficiencies
  - AC: armor and shield from the chosen equipment option, plus Unarmored Defense (Barbarian, Monk) and the
    Defense fighting style
  - feats and features by level (as text)
  - spell slots, cantrips, prepared spells, spellbook, spell save DC and spell attack
  - equipment text
- **`validate.py`, `validate(character, ref) -> list[RuleError]`** is built from per-level validators that are also
  used by `pending.py`. Each error has a `path` (for example `level_1_choices.skills` or `levels[2].asi`), so the
  wizard can point at the step. It checks:
  - standard array or point buy (27 points, base 8–15)
  - the background bonus is +2/+1 or +1/+1/+1, only on the background's three abilities
  - skill counts and lists
  - species choices
  - origin feat sub-choices:
    - Magic Initiate: spell list, 2 cantrips and a level-1 spell
    - Skilled: 3 skills or tools
  - subclass at level 3
  - ASI or General feat at the class's feat levels, taken from `gained_at`
  - Epic Boon at 19
  - class options
  - spell counts and the highest spell level against the class tables; for Wizards, prepared spells must come from
    the spellbook
- **`pending.py`, `pending_choices(character, ref) -> PendingChoices`** says what the next level asks for: HP gain,
  subclass, ASI or feat, boon, new cantrips and spells with their max level, and class options. The level-up screen
  and wizard step 5 render only what it returns, so the UI never encodes rules.
- **Missing references**: a missing reference key raises a clear `RuleError` (`code: missing_ref`) instead of
  crashing. The seed only upserts and never deletes reference rows.
- **Hand-written tables**, one module per concern under `rules/tables/`:
  - `species.py`:
    - Dragonborn ancestry, Elf lineage, Gnome lineage, Goliath ancestry, Tiefling legacy
    - Human size, Skillful skill and Versatile origin feat
  - `class_options.py`:
    - Expertise, Fighting Style, Divine/Primal Order and the spellbook change numbers.
    - Invocations and Metamagic are picks from a name list, with counts per level, and are shown as text.
  - `equipment.py`: armor and shield per class and background equipment option.
  - `misc.py`: alignments, and the standard languages (Common plus 2).
- Creating at level N goes through the same code as a level-1 build plus N−1 level entries.
- **Tests**: pytest, set up by the schema ticket (`backend/tests/conftest.py`, in-memory SQLite, and a run command in
  the README).
  - Rules and validation are tested with in-memory reference fixtures built from the contract models.
  - Seed parsers are tested on saved Open5e JSON.
  - API contract tests cover character create, preview, get, level-up and the campaign `join_code`.
  - One test checks that an ASI to CON raises max HP retroactively.

### API

- `/dnd/*` reads the new tables: species, classes (with subclasses), backgrounds, feats, spells (filterable by
  class and level), items. Routers stay thin.
- `POST /characters/preview` takes draft choices and returns `{sheet, errors}` without saving. The wizard uses it on
  every step.
- `POST /characters` validates through the rules service and returns 400 with `RuleError[]`.
- `GET /characters/{id}` returns the stored choices, the derived `sheet` and `pending` (the next level's choices).
- `POST /characters/{id}/level-up` takes one `LevelChoices`, validates the whole character and saves it.
- `PATCH /characters/{id}` changes only name, details and `hp_lost`. The UI edits current HP, and the server
  converts it to `hp_lost` and clamps it.
- Campaigns: `join_code` is returned only when the caller (`X-User-Id`) is the DM: on create, list and get. You
  approved this in the grill, which is the owner sign-off CLAUDE.md asks for.

### Frontend

- Wizard steps, one component per step in `src/components/wizard/`:
  1. Class (with skills, and the starting level)
  2. Background (with origin feat choices)
  3. Species (with its choices)
  4. Ability Scores (method, then the background bonus)
  5. Level choices (only if the starting level is above 1)
  6. Spells (only for casters)
  7. Equipment (option A, B or C for the class and the background)
  8. Details (name, alignment, languages, concept)
  9. Review
- Each step calls preview and shows the errors whose `path` belongs to it. Review shows the whole sheet.
- The subclass and feat pickers carry a visible "SRD content only" note.
- Build order: level-1 creation first, then level-up, then wizard step 5 (start above level 1). Step 5 is a loop over
  the level-up component.
- The level-up flow is a "Level up" button on the character page that renders `pending`, one level at a time.
- The character detail page renders the server `sheet`, so `characterSheet.ts` no longer computes rules. The edit page
  covers name, details and current HP.
- `ClassesPage` reads from the API. The hard-coded `classDescriptions.ts` and `subclassDescriptions.ts` are deleted.
- All calls go through `src/lib/api.ts`. This stays inside the existing Tailwind look, so there is no design ticket.
- UI tickets are checked in the running app (backend seeded, frontend dev server), with screenshots in the PR. The
  first wizard ticket is the first end-to-end run.

### Seed

- `python -m app.dnd_seed.run` fetches each resource, retrying 3 times with backoff on network errors and 5xx.
- Parsing goes through `parsers.py` and the contract models.
- Each resource is upserted in its own transaction, then `ref_class_spells` is built.
- The seed exits non-zero and prints the failed resources if any resource fails.
- It is idempotent and never deletes rows.

## Risks

- **Open5e text format changes** break the parsers. They fail loudly, and fixture tests pin the expected format.
- **Rules scope across levels 1–20 is large.** The hand-written tables cover the gaps, and anything not in them shows
  as text. The rules service is the place to look when a rule is wrong.
- **The SRD has one subclass per class and few feats.** This is accepted, and the UI labels it.
- **Master is without character endpoints** between the schema ticket and the character API ticket. This is accepted,
  because nobody uses the app in between.

## Open questions

None.

## Run settings

- Workers: cloud-auto
- Merge gate: auto
- Max parallel workers: 3
- needs-local: none. Cloud workers run the app for UI tickets and post screenshots on `screenshots/<n>`. If the cloud
  environment can't reach `api.open5e.com`, the live seed check in the seed-run ticket is run locally instead.

## Architecture check (step 1b)

The area has no tests, but this plan replaces it instead of building on it. The rules service is designed as a new
deep module with its own tests, and characterization tests of the 2014 code would be thrown away. So there are no
refactor tickets. The contracts ticket pins the shapes so later tickets can run in parallel. The wizard is split into
one component per step by the first wizard ticket, which also registers every step and API function, so later UI
tickets touch separate files.
