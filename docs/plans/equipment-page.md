# Equipment page

## Goal

The character sheet's Equipment section shows the starting-equipment option as one comma-separated string
("Chain Mail, Greatsword, Flail, 8 Javelins, Dungeoneer's Pack, and 4 GP"). Add a page per character,
`/characters/:characterId/equipment`, that lists each item with what it does: description, cost, weight, and for
weapons and armor their game stats. The sheet's Equipment section keeps its short list and links to the page.

## Non-goals

- Editing the inventory: adding, removing or buying items, changing quantities or gold. The page is read-only and
  shows only the starting equipment chosen in the wizard.
- Per-character attack bonus or damage (no STR/DEX, proficiency or Finesse math). Weapons show their own stats.
- Equipping, attunement, encumbrance, magic items.
- Resolving "of your choice" items (Musical Instrument, Artisan's Tools, Gaming Set) to a specific item.

## Design

### Reference data (seed)

Today the seed keeps only armor from Open5e `items/` (`parsers.parse_armor`). Seed every `srd-2024` item (about
203) into `ref_items`, parsed into a fuller contract: key, name, desc, category, cost (GP), weight (lb), plus
optional `weapon` (damage dice, damage type, simple/martial, range, properties each with name, type and rules
text, including Mastery) and optional `armor` (`ac_base`, `ac_add_dexmod`, `ac_cap_dexmod`, `is_shield`). The new item contract lives in
`services/rules/contracts.py`. Today two readers validate every `ref_items` row as `RefArmor`: `load_ref` in
`services/character.py` and `list_items` in `services/reference.py`. Both change to read only rows that have an
`armor` part and build `RefArmor` from the row's key, name and armor part, so `ref.armor` and `list_items`'s output
keep their current shape. Reference data stays read-only at runtime; only the seed writes it. Done when a reseed
works and the existing derive/validate tests pass unchanged. The owner's local session reseeds after this lands.

### Starting equipment table

Replace `services/rules/tables/equipment.py` (armor only) with one hand-written table: for every class and
background option letter, the list of `(item_key, quantity)` it grants, plus its gold. The options are fixed. Class options with
items: barbarian A, bard A, cleric A, druid A, fighter A and B, monk A, paladin A, ranger A, rogue A, sorcerer A,
warlock A, wizard A; background options with items: acolyte A, criminal A, sage A, soldier A. Every other letter is
gold only (barbarian B 75, bard B 90, cleric B 110, druid B 50, fighter C 155, monk B 50, paladin B 150, ranger B 150,
rogue B 100, sorcerer B 50, warlock B 100, wizard B 55, each background B 50). A test checks every one of these
letters (written as a list in the test, keys `srd-2024_<name>`) has a table entry. A second small table splits each equipment pack
(Burglar's, Dungeoneer's, Entertainer's, Explorer's, Priest's, Scholar's) into its contents with quantities, taken
from the pack's SRD description. `armor_keys()` returns the item keys the chosen options grant, and `derive.py` keeps
only those present in `ref.armor` (already loaded, so rules code stays pure, no DB call). AC uses the same table as
the page and its tests stay green. Items with no SRD entry (choice items such as "Musical Instrument of your choice", or anything the
SRD lacks) are entries with a name and no key; the page shows the name only. Gold-only options ("75 GP") grant just
gold.

### API

`GET /characters/{character_id}/equipment`, same access rules as `GET /characters/{character_id}`. Thin router; a
service in `app/services/` resolves the character's class and background option letters through the table, expands
packs, looks up `ref_items`, and returns `{"success": true, "data": {"gold": <int>, "items": [...]}}`. Each item:
name, quantity, source (`class` / `background`), pack it came from (or null), and the reference fields above (null
when there's no SRD entry). The shape is one Pydantic response contract in `contracts.py`. Same item from two
sources stays two rows (source matters), so a category group on the page can list an item twice; that is intended. Tests cover the
service (a martial class, a gold-only option, a pack split, a no-key item) and the API contract.

### Frontend

New route and page `/characters/:characterId/equipment` in the existing Tailwind style, call in `src/lib/api.ts`,
loading and error states. Gold is one line in the page header. Groups: Weapons, Armor, Gear (pack contents shown
under their pack name). A weapon
card shows damage dice and type, simple/martial, range, and each property with its rules text (Mastery marked). An
armor card shows AC and how DEX applies. Other items show description, cost and weight. The sheet's Equipment section
gets a "View equipment" link. No new design system; no design ticket.

## Risks

- Option text has OCR breaks ("Leather Ar mor", "20 Ar rows"): the table is hand-written by key, so it doesn't parse
  text, but a test should check every seeded option letter has a table entry.
- Some named items may be missing from SRD 2024 or named differently (Druidic Focus, Holy Symbol, Book, Spellbook):
  the worker checks each against the seeded keys and falls back to a no-key entry.
- Seed change touches the AC path: existing derive/validate tests must pass unchanged.

## Open questions

none

## User decisions (settled)

- Read-only details of starting equipment, not an editable inventory.
- Its own page, linked from the sheet.
- Weapon stats only, no per-character attack math.
- Packs are split into their contents, each with its own details.

## Run settings

- Workers: cloud-auto (status issue `Orchestrator: equipment-page`).
- Merge gate: auto, except #60 (equipment page, UI): it waits for the owner's `merge-ok` after the screenshots.
- Max parallel workers: 3 (the tickets are serial: #58 → #59 → #60).
- After #58 merges, the owner's local session reseeds (`python -m app.dnd_seed.run` from `backend/`).
