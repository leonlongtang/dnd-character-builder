# Spell art and all-spells gallery

## Goal

1. The parchment spell cards on `/characters/:id/spells` show each spell's art where a file exists.
2. A new `/spells` page shows every spell in the 2024 reference data (339) as the same cards, grouped by level,
   with a toggle to show only spells that have art.

## Non-goals

- No name search, class filter or school filter on `/spells` (owner's choice; art filter only).
- No new art. Art files are added separately (`docs/spell-art-prompts.md`); 54 of 339 exist today.
- No change to the slim `/dnd/spells` endpoint or its readers (the wizard uses it).

## Design

**Art files.** `frontend/public/spell-art/<slug>.jpg`, 1024x1024, about 240 KB each. Slug = spell key without
`srd-2024_` (`srd-2024_acid-splash` -> `acid-splash.jpg`).

**Art manifest.** A small node script (no new dependency) lists `public/spell-art/*.jpg` and writes the slugs to a
JSON file `frontend/src/data/spell-art.json` (a sorted array, so diffs stay quiet). It runs from `predev` and
`prebuild` npm scripts, so new art appears with no manual step. The JSON is **committed**, not gitignored: `tsc -b`
and `eslint` fail on a missing import, and not every path runs `prebuild`. `tsconfig.app.json` gets
`resolveJsonModule`. The frontend imports it as a `Set<string>`; `hasArt(key)` is the one check used by the card and the
filter. The card also keeps an `onError` that hides the image, so a stale manifest never shows a broken-image icon.

**Card.** `SpellCard` and `InkFilter` move out of `SpellsPage.tsx` into a shared component file
(`frontend/src/components/SpellCard.tsx`) used by both pages. Its helpers (`components`, `displayName`, `Fact`,
`inkKeyTerms`, `SOURCE_LABELS`) move with it; `SpellsPage` imports only `SpellCard` and `InkFilter`. The card's
`sources` and `prepared` become optional (the gallery has neither), and `types/rules.ts` gains a `RefSpellDetail`
interface for the new endpoint's rows. Art sits as a **full-width banner under the title**,
cropped to a wide strip (about 16:9, `object-fit: cover`), styled to sit on the parchment (inked border to match the
frame). `alt=""` (decorative; the title names the spell). `loading="lazy"` and explicit dimensions, since `/spells`
has up to 339 cards. No art -> no banner and no empty space.

**Backend.** `GET /dnd/spells/details` returns every `ref_spells` row as `RefSpellDetail` (full text), sorted by
(level, name), `{"success": true, "data": [...]}`. Rows that fail `RefSpellDetail` validation are skipped, as
`services/spells._spells` does. Logic in `app/services/reference.py` as `list_spell_details`, next to `list_spells`
and sharing its load and sort (no copy). Router stays thin and uses `_ok`. Public like the other
`/dnd/*` reference endpoints. pytest test in `backend/tests/test_api_dnd.py`.

**Gallery.** `/spells` route (public, like `/classes`), a "Spells" link in the top nav next to Classes. Fetch through
a new `fetchSpellDetails()` in `src/lib/api.ts`. Loading and error states. Grouped by level ("Cantrips",
"Level 1".."Level 9"), same grid as the character page. Checkbox "Only spells with art" filters through `hasArt`;
empty level groups are hidden. Gallery cards show no Prepared/source stamps.

## Architecture check (1b)

No signal: the only structural change is the card extraction, which the plan already does in the first UI ticket.

## Risks

- 339 lazy images on one page: fine with `loading="lazy"`; revisit with thumbnails if scroll gets heavy.
- A manifest that goes stale (art added without running dev/build): the card's `onError` still hides missing files;
  only the filter would lag until the next build.

## Judge round

Applied all five findings: optional `sources`/`prepared` and a `RefSpellDetail` TS type, helpers move with the card,
committed JSON plus `resolveJsonModule`, the backend reuses `list_spells`' load/sort, and `App.tsx` belongs to the
gallery ticket. Nothing rejected.

## Open questions

None.

## Run settings

- Workers: cloud-auto.
- Merge gate: auto, except the UI tickets: they wait for the owner's `merge-ok` after the screenshots.
- Max parallel workers: 3.
