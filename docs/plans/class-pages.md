# Plan: Class pages for newcomers (feature:class-pages)

## Goal

Turn `/classes` into something the owner can send to friends who have never played D&D. `/classes` becomes a grid of
picture tiles. Each tile opens a page per class (`/classes/:key`) that leads with a full-screen illustration, the
class's story and plain-language tags. The full rules sit lower on the page.

## Non-goals

- Animations of any kind (the owner chose none).
- The class spell list. It becomes a follow-up ticket.
- Separate pages for subclasses.
- Generating images. The owner makes them with Perchance (perchance.org/fantasy-image-generator-dnd) and drops them in.
- New proficiency data (armour/weapons) in the seed.

## User decisions (settled in the grill, don't re-argue)

1. Pages: an index of picture tiles at `/classes`, plus one page per class at `/classes/:key`.
2. Subclasses are sections on their class page, not pages.
3. The audience is newcomers. Flavour comes first and rules are one click away.
4. No animations.
5. Pictures: the owner generates one per class. Until it exists, a fallback (the class's Lucide icon on a per-class
   colour) shows instead. All 12 share one art style, one wide 16:9 shape, and a different race each.
6. Class page hero: a full-viewport photo below the nav, with the character on the right third. The left side, over a
   dark gradient, holds the name, tagline, tags and flavour paragraph, plus a "scroll for rules" cue. On phones the
   image crops to the character and the text sits at the bottom.
7. The hero is on class pages only. Index tiles show a crop of the same image.
8. Base-class flavour text is original copy written by us, never PHB text. It lives in one frontend file,
   `frontend/src/data/classFlavour.ts`, with a tagline, a "what it's like to play" paragraph, a "pick this if you
   like…" line, and tags (role, difficulty, main stat). The owner edits the copy.
9. Subclass flavour comes from the SRD: the seed starts keeping open5e's subclass `desc`.
10. Subclass banner images are optional. A subclass shows a banner only when its image file exists, otherwise text only.
11. Wizard class step: each class gets a "What's this class like?" link to `/classes/:key`, opening in a new tab.
12. Spell list: not now.

## Current state (facts)

- `frontend/src/pages/ClassesPage.tsx` renders `DndClassCard` in a 2-column grid. Each card shows features up to
  level 3, cut to ~240 characters, with the subclasses inline.
- `GET /dnd/classes/{key}` already exists (`reference.get_class`) and returns one class with its subclasses. The
  frontend doesn't call it yet.
- The `RefClass` contract already has hit die, saves, skill choice, equipment options, spellcasting ability,
  cantrips, prepared spells, spell slots per level, all features (1–20, with `level`), and feat levels.
- Open5e `desc` is empty for all 12 base classes, and 200–720 characters for each of the 12 subclasses. The seed
  (`backend/app/dnd_seed/parsers.py`) currently drops it; the `RefClass` contract has no field for it.

## Architecture check (step 1b)

No signal: the touched files are small, `DndClassCard` is used only by `ClassesPage`, and the planned tickets don't
share files. One correction: `desc` needs no migration (see Backend design).
- `App.tsx` wraps routes in `<main className="px-4 py-8 sm:px-6">`. A full-bleed hero has to break out of that
  padding (for example with negative margins on the hero) without affecting other pages.
- No images in `frontend/public` besides `vite.svg`. No animation libraries.

## Design

### Backend: subclass description

- No DB column or migration: reference rows store the parsed contract as JSON in `data`
  (`dnd_seed/run.py` writes `parsed.model_dump()`), so a new contract field is stored automatically.
- Add `desc: str | None = None` to `RefClass` in `backend/app/services/rules/contracts.py`, and have the seed parser
  fill it from open5e `desc` (empty string becomes `None`).
- Add a test in `backend/tests/` that parses the `classes.json` fixture: a subclass gets its desc, and a base class
  gets `None`.
- The owner reseeds (`python -m app.dnd_seed.run`).
- Add `desc` to `RefClass` in `frontend/src/types/rules.ts`.

### Frontend: data

- `frontend/src/data/classFlavour.ts`: a map from class key to
  `{ tagline, flavour, pickIf, role, difficulty, mainStat, colour }`, covering all 12 classes. The copy is original
  and written for someone who has never played.
- Image paths follow a convention, so no config is needed: `/classes/<key>.webp`, where `<key>` is the class or
  subclass key with the `srd-2024_` prefix removed (for example `/classes/rogue.webp`, `/classes/thief.webp`). An image
  that fails to load falls back (`onError` → icon/colour, or no banner for subclasses).
- Keys: `classFlavour.ts` is keyed by the short key (the class key without the `srd-2024_` prefix, e.g. `rogue`), and
  exports `shortKey(key)` and `classImagePath(key)` (→ `/classes/<shortKey>.webp`). Checked against the fixture:
  subclass keys look like `srd-2024_thief`, so `thief.webp` holds.
- Move the icon map (`CLASS_ICONS`/`getClassIcon`) out of `DndClassCard.tsx` into `frontend/src/data/classFlavour.ts`
  in the data ticket, so the tile and page tickets both import it and neither touches `DndClassCard.tsx` except to
  delete it.
- Tags are written in plain words for newcomers ("Easy to learn", "Fights up close", "Main stat: Strength").

### Frontend: pages

- `/classes` (`ClassesPage.tsx`): a grid of tiles. Each tile has the image crop (`object-cover`) or the fallback, plus
  the name, tagline and role/difficulty tags. The whole tile links to `/classes/:key`.
- `/classes/:key` (new `ClassPage.tsx`, route in `App.tsx`): fetch through a new `fetchClass(key)` in `src/lib/api.ts`,
  with loading and error states. Sections, top to bottom:
  1. Hero (decision 6).
  2. "Your first levels": features for levels 1–3, full text.
  3. Subclasses: one section each, with an optional banner, the SRD desc and the features.
  4. "Full rules" in a `<details>`: a progression table (level, proficiency bonus, features, and for casters the
     cantrips, prepared spells and slots), every feature from 1 to 20, the skill choice and the starting equipment
     options.
- Images keep their box: a reserved 16:9 (`aspect-ratio`) area, so loading or failing never shifts layout. The
  fallback has the same text contrast as a real image. A subclass with no banner shows no gap.
- Hero height: `min-h-[100svh]` minus the nav (not `100vh`, not a fixed height), so the phone URL bar never hides the
  "scroll for rules" cue and long copy grows the hero instead of clipping.
- Hero breakout: the hero must span the full width without changing other pages. The worker picks negative margins on
  the hero or route-conditional padding in `App.tsx`; done when other pages' padding is unchanged.
- Contrast: hero and tile text reach 4.5:1, checked with a tool (not by eye) at 360px and desktop widths over the
  fallback and over one real test image. On phones the scrim runs bottom-up behind the text.
- Accessibility: one `h1` (class name), `h2` per section, `h3` for subclasses and features. Hero and tile images are
  decorative (`alt=""`) because the class name sits beside them. The progression table sits in a horizontally
  scrollable wrapper with a caption and `<th scope>`. `<details>` keeps a visible focus ring. Keyboard-only works
  from a tile to the class page to the rules.
- A "Back to all classes" link at the top of the class page (friends arrive from a shared link with no history).
- "Full rules" explains its jargon in place, one short line each (hit die, saving throws, cantrips, spell slots).
- `DndClassCard` is deleted if nothing else uses it after this change. Check with grep first.

### Wizard link

- `frontend/src/components/wizard/ClassStep.tsx`: a "What's this class like?" link for each class, pointing to
  `/classes/:key` with `target="_blank" rel="noopener"`, and "(opens in new tab)" in its accessible name.

### Image prompts

- `docs/class-image-prompts.md`: 12 Perchance prompts, one per class, each with a different race. Every prompt has
  the same structure: "wide cinematic fantasy scene, a <race> <class> standing on the right side of the frame,
  <look, gear, pose>, <setting> stretching to the left, empty <sky/space> on the left half," followed by the shared
  style ending "fantasy concept art, painterly, dramatic rim lighting, <palette>, highly detailed". Use one shared
  negative prompt: "text, letters, watermark, signature, extra fingers, extra limbs, deformed hands, blurry, modern
  clothing, gun, multiple characters, cropped head". Add optional subclass prompts in the same format. The reference
  prompt (rogue, already approved by the owner) is "an elf rogue assassin … light thief's clothing, fitted dark cloth
  tunic, soft leather bracers, short hooded cloak, cloth mask pulled down around the neck, a pair of slim curved
  assassin's daggers held in reverse grip, moonlit rooftops of a sprawling medieval city …, muted teal and deep
  purple palette", with "heavy armor, plate armor" added to its negative prompt.

## Tickets

The page shell (hero) ticket doubles as the design check: the owner approves its screenshots before the tile and
rules tickets start. Subclass sections and Full rules live in their own component files, so `ClassPage.tsx` only
mounts them.

1. Backend: subclass `desc` (contract, seed parser, test, frontend type). UI: none.
2. Flavour data: `classFlavour.ts` (copy, tags, colours, short-key and image-path helpers, the moved icon map). UI:
   none. The owner reviews the copy in the PR.
3. Image prompts doc. UI: none.
4. Class page shell: route, `fetchClass`, `ClassPage.tsx`, hero, back link, "Your first levels". UI: web. Blocked by 2.
5. Index tiles: `ClassesPage.tsx`, tile component, delete `DndClassCard.tsx`. UI: web. Blocked by 4.
6. Subclass sections and Full rules: `SubclassSection.tsx`, `ClassRules.tsx`, mounted in `ClassPage.tsx`. UI: web.
   Blocked by 1 and 4.
7. Wizard link. UI: web. Blocked by 4.

After ticket 1 merges, the orchestrator reseeds locally (`python -m app.dnd_seed.run`).

## Risks

- Text over photos: contrast differs between images. The gradient has to make the text readable over any image.
  Check it with the fallback and at least one real image.
- The hero has to break out of `<main>` padding without affecting other pages.
- Reseeding has to happen after ticket 1 merges (the orchestrator runs it locally). Until then `desc` is `None`, and the page must
  handle that.
- The flavour copy has to be original. Any text close to the PHB is a copyright problem.

- Until the owner drops the 12 images, every tile shows the fallback. Share the link after the images land.

## Open questions

None.

## Follow-ups (not in this feature)

- Class spell list in "Full rules".

## Run settings

- Workers: cloud-auto (status issue `Orchestrator: class-pages`).
- Merge gate: auto, with one exception: #45 (class page shell and hero) is the design check and waits for the owner's
  `merge-ok`.
- Max parallel workers: 3.
- After #42 merges, the owner's local session reseeds (`python -m app.dnd_seed.run` from `backend/`).
