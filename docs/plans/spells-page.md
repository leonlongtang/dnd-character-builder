# Spells page

## Goal

The character sheet's Spellcasting section lists cantrips, prepared spells and the spellbook as bare names. Add a page
per character, `/characters/:characterId/spells`, that shows every spell the character can cast with what it does,
grouped by spell level, the same way `/characters/:characterId/equipment` does for starting equipment. The sheet keeps
its short lists and links to the page.

## Non-goals

- Editing: preparing or swapping spells, tracking used slots, casting from the page. The page is read-only.
- Per-spell math (damage with modifiers, upcast damage tables). The header shows the character's save DC and attack.
- Subclass always-prepared spells (domain, oath, circle spells). They are not modeled today; a later feature.
- Per-source spellcasting ability (Magic Initiate's or a species' own ability). The header shows the class's.

## Design

### Reference data (seed)

`parsers.parse_spell` keeps only key, name, level, school and class keys. Add a `RefSpellDetail(RefSpell)` contract
in `services/rules/contracts.py` with the Open5e v2 `spells/` fields the page shows: `desc`, `higher_level`,
`casting_time`, `range_text`, `verbal`, `somatic`, `material`, `material_specified`, `duration`, `concentration`,
`ritual` (component and marker booleans default False, strings None, and `parse_spell` fills them the same way). The
seed stores `RefSpellDetail` in `ref_spells.data`. `RefSpell` stays slim, and `_Model` forbids extra fields, so the two
readers that validate every spell row (`load_ref` in `services/character.py`, `list_spells` in
`services/reference.py`) build `RefSpell` from the row's slim fields only. That way derive and the wizard don't carry
the full text, and their output and tests stay unchanged. Reference data stays read-only at runtime; only the seed
writes it. The owner's local session reseeds after this lands.

### Species spells table

`services/rules/tables/species.py` stores only each option's level-1 cantrip (`spells`, names). The level 3 and 5
spells exist only in the option text. Add to `SpeciesOption` a field with the spell keys it grants and the character
level each unlocks at (`srd-2024_<slug>`, level 1 / 3 / 5), filled for every lineage and legacy that grants spells:
Drow, High Elf, Wood Elf, Forest Gnome (Minor Illusion at 1, Speak with Animals at 1), Rock Gnome, Abyssal, Chthonic,
Infernal. The existing `spells` names and option text stay as they are, so the sheet's feature text does not change.
The new field is a defaulted tuple of `(key, unlock_level)` on `SpeciesOption`, so existing `_o()` callers don't
change. A test pins the full key list and checks each key's name appears in the option's `spells` or text (the seeded
DB isn't available in tests).

### API

`GET /characters/{character_id}/spells`, same access rules as `GET /characters/{character_id}` and the equipment
endpoint. Thin router; a new service `app/services/spells.py` (shaped like `services/equipment.py`) collects:

- Class: level-1 cantrips, prepared spells and spellbook, plus each level-up's `new_cantrips`, `new_spells` and
  spellbook additions (`class_options.other[OTHER_SPELLBOOK]`, comma-separated). `derive.py` gathers these inline
  today; extract them into one pure helper in `rules/derive.py` (for example `class_spell_keys(character) ->
  (cantrips, prepared, spellbook)`) that derive and the service both call. Derive's output stays unchanged.
- Magic Initiate: `level_1_choices.origin_feat_choices.cantrips` and `.spell`. Only the background's origin feat has
  stored choices; a Human Versatile Magic Initiate has none, so it yields no spells (known gap, not this feature).
- Species: the new table field, only spells whose unlock level is at or below the character's level.

It merges by spell key: one entry per spell with a list of sources (`class` / `magic_initiate` / `species`) and a
`prepared` flag (true for class prepared spells and for every non-class spell; for a wizard, spellbook spells not in
the prepared list are `prepared: false`). It looks up `ref_spells` and returns
`{"success": true, "data": {"spellcasting": <ability, save_dc, attack_bonus or null>, "slots": [...], "spells": [...]}}`.
Header numbers come from the derived sheet (`spellcasting`, `spell_slots`), not recomputed. Each spell: key, name,
level, school, sources, prepared, and the reference fields above. The service reads `ref_spells` rows by key (`in_`, like `_items`
in `services/equipment.py`) and validates them as `RefSpellDetail`; a row that doesn't validate yet (seeded before
this change) or a key with no row comes back with its
name only where known (species spells) and null reference fields. One Pydantic response contract in `contracts.py`. The sheet
response gets `has_spells: bool`, computed in derive from the same keys (class helper, Magic Initiate, unlocked
species spells), so the sheet page needs no second call.
Tests cover: a wizard (spellbook spell not prepared), a non-caster with a species cantrip, a spell from two sources
(one entry, two sources), a species spell locked below its level, and the API contract.

### Frontend

New route and page `/characters/:characterId/spells` in the existing Tailwind style, matching `EquipmentPage.tsx`;
call in `src/lib/api.ts`; loading and error states. Header: spellcasting ability, save DC, spell attack, slots per
level (left out when `spellcasting` is null). Groups: Cantrips, Level 1, Level 2, ... (only levels with spells). A
spell card shows name, school, casting time, range, components (V, S, M with the material text), duration,
Concentration and Ritual markers, a "Prepared" badge, source tags, the description and "At Higher Levels", both
rendered as Markdown the way class rules already are. The sheet gets a "View spells →" link, shown when the sheet's new
`has_spells` field is true (any spell from any source, so a Fighter tiefling gets it too). Descriptions use the
existing `components/RulesText.tsx`. No new design system; no design ticket.

## Risks

- Seed change touches `ref_spells`, which the wizard and derive read: new fields must be optional so existing tests
  pass unchanged and old rows still validate.
- Species spell keys may differ from the names in SRD 2024: the worker checks each against Open5e and the test pins
  the key list.

## Open questions

none

## User decisions (settled)

- All spells the character can cast: class, Magic Initiate and species, each tagged with its source.
- Full spell card with description and At Higher Levels.
- Grouped by spell level.
- Wizard spellbook is one list with a "Prepared" badge, no duplicates.
- Header shows ability, save DC, spell attack and slots; no per-spell math.
- Read-only; sheet keeps its lists and gets a "View spells →" link when the character has any spell.
- Species spells unlocked at levels 3 and 5 are shown once the character reaches that level (new table field).
- Subclass always-prepared spells are out of scope.
- A spell from two sources is one card with both tags.

## Run settings

- Workers: cloud-auto (status issue `Orchestrator: spells-page`).
- Merge gate: auto, except the UI tickets #67 and #72: they wait for the owner's `merge-ok` after the screenshots.
- Max parallel workers: 3 (the tickets are serial: #65 → #66 → #67).
- After #65 merges, the owner's local session reseeds (`python -m app.dnd_seed.run` from `backend/`).
