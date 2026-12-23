# Class image prompts

Prompts for the class art used on `/classes` and `/classes/:key` (plan: `docs/plans/class-pages.md`).
Generate each image with the Perchance fantasy image generator
(https://perchance.org/fantasy-image-generator-dnd).

## How to use

1. Paste a prompt into the prompt box and the shared negative prompt into the negative box.
2. Set the shape to wide **16:9** for every image. The character stands on the right side of the frame and the left half is
   empty, so the hero text can sit over it.
3. Keep trying until the character is whole (head not cropped) and the left half is clear.
4. Save the result as `frontend/public/classes/<shortKey>.webp`. The short key is the class or subclass key without the
   `srd-2024_` prefix (for example `rogue.webp`, `thief.webp`). A missing image falls back to the class icon, and a missing
   subclass image just means no banner.

### Replacing a class painting

The class pages animate the paintings, and the animation is placed by hand on the current files. After replacing one:

- Update its entry in `frontend/src/lib/classArt/scenes.ts` (where the fire, lights and character are) and its
  `CHARACTER_X` in `layout.ts`. Keep the size at 1376 x 768.
- `rogue-gone.webp` is `rogue.webp` with the character painted out, for her vanishing move. Redo it, or remove `vanishTo`
  from the rogue's scene.

Subclass images are not animated and need none of this.

## Structure

Every prompt reads: "wide cinematic fantasy scene, a `<race>` `<class>` standing on the right side of the frame,
`<look, gear, pose>`, `<setting>` stretching to the left, empty `<sky/space>` on the left half," then the shared style
ending "fantasy concept art, painterly, dramatic rim lighting, `<palette>`, highly detailed". Each class uses a different
race.

## Shared negative prompt

Use this for every image:

```
text, letters, watermark, signature, extra fingers, extra limbs, deformed hands, blurry, modern clothing, gun, multiple characters, cropped head
```

A prompt may add terms to it. Additions are noted under the prompt (only the rogue has one).

## File names

Classes (`frontend/public/classes/`):

- `barbarian.webp`
- `bard.webp`
- `cleric.webp`
- `druid.webp`
- `fighter.webp`
- `monk.webp`
- `paladin.webp`
- `ranger.webp`
- `rogue.webp`
- `sorcerer.webp`
- `warlock.webp`
- `wizard.webp`

Subclasses (optional, `frontend/public/classes/`):

- `champion.webp`
- `circle-of-the-land.webp`
- `college-of-lore.webp`
- `draconic-sorcery.webp`
- `evoker.webp`
- `fiend-patron.webp`
- `hunter.webp`
- `life-domain.webp`
- `oath-of-devotion.webp`
- `path-of-the-berserker.webp`
- `thief.webp`
- `warrior-of-the-open-hand.webp`

## Class prompts

### Barbarian (`barbarian.webp`, Half-orc)

```
wide cinematic fantasy scene, a half-orc barbarian standing on the right side of the frame, broad and heavily scarred, fur-trimmed leather harness, bare muscled arms with tribal paint, a huge two-handed axe resting on one shoulder, roaring into the wind, a storm-swept tundra of frozen rivers and distant snow peaks stretching to the left, empty grey sky on the left half, fantasy concept art, painterly, dramatic rim lighting, dusty red, ice blue and charcoal palette, highly detailed
```

### Bard (`bard.webp`, Halfling)

```
wide cinematic fantasy scene, a halfling bard standing on the right side of the frame, a charming grin, feathered cap, embroidered velvet jacket with a short cape, a lute slung across the back, one hand raised mid-flourish, a lantern-lit festival street of a hillside village, with bunting and drifting petals stretching to the left, empty dusk sky on the left half, fantasy concept art, painterly, dramatic rim lighting, warm gold, rose and plum palette, highly detailed
```

### Cleric (`cleric.webp`, Dwarf)

```
wide cinematic fantasy scene, a dwarf cleric standing on the right side of the frame, braided beard, polished chainmail under a white and gold tabard, a heavy mace in one hand, the other hand raised holding a glowing holy symbol, calm and resolute, a ruined stone chapel courtyard with shafts of golden light breaking through the clouds stretching to the left, empty bright misty sky on the left half, fantasy concept art, painterly, dramatic rim lighting, white, gold and warm amber palette, highly detailed
```

### Druid (`druid.webp`, Wood elf)

```
wide cinematic fantasy scene, a wood elf druid standing on the right side of the frame, earthy woven robes with leaf and bark details, antler circlet, a gnarled wooden staff wrapped in vines, bare feet, an ancient mossy forest with giant trees and sunbeams stretching to the left, empty green forest canopy and mist on the left half, fantasy concept art, painterly, dramatic rim lighting, deep emerald, moss green and amber palette, highly detailed
```

### Fighter (`fighter.webp`, Human)

```
wide cinematic fantasy scene, a human fighter standing on the right side of the frame, sturdy steel plate armor with a battered surcoat, a longsword in one hand and a round shield on the other arm, practical and battle-ready stance, a windswept battlefield hill at sunrise with a distant castle and banners stretching to the left, empty pale dawn sky on the left half, fantasy concept art, painterly, dramatic rim lighting, steel grey, crimson and soft gold palette, highly detailed
```

### Monk (`monk.webp`, Tiefling)

```
wide cinematic fantasy scene, a tiefling monk standing on the right side of the frame, lean and athletic, simple undyed robes with wrapped hands and forearms, small curved horns, bare feet, a calm focused martial arts stance with open hands, a misty mountain monastery with stone steps and hanging prayer flags stretching to the left, empty cloud-filled sky on the left half, fantasy concept art, painterly, dramatic rim lighting, saffron orange, slate blue and warm cream palette, highly detailed
```

### Paladin (`paladin.webp`, Dragonborn)

```
wide cinematic fantasy scene, a dragonborn paladin standing on the right side of the frame, gleaming plate armor engraved with sunburst patterns, a long white cloak, a broad sword planted point-down in front, scaled head held high, noble and steadfast, a vast sunlit cathedral plain with a distant white citadel stretching to the left, empty golden cloud-lit sky on the left half, fantasy concept art, painterly, dramatic rim lighting, radiant gold, ivory and royal blue palette, highly detailed
```

### Ranger (`ranger.webp`, Half-elf)

```
wide cinematic fantasy scene, a half-elf ranger standing on the right side of the frame, weathered green hooded cloak, leather armor, a longbow in one hand with a quiver on the back, a sharp watchful gaze scanning the distance, a rugged pine-covered mountain valley with a winding river and fog stretching to the left, empty hazy morning sky on the left half, fantasy concept art, painterly, dramatic rim lighting, forest green, slate grey and warm brown palette, highly detailed
```

### Rogue (`rogue.webp`, Elf)

```
wide cinematic fantasy scene, a elf rogue assassin standing on the right side of the frame, in light thief's clothing, a fitted dark cloth tunic, soft leather bracers, a short hooded cloak, a cloth mask pulled down around the neck, a pair of slim curved assassin's daggers held in reverse grip, the moonlit rooftops of a sprawling medieval city stretching to the left, empty night sky with a large moon on the left half, fantasy concept art, painterly, dramatic rim lighting, muted teal and deep purple palette, highly detailed
```

Add to the negative prompt: `heavy armor, plate armor`

### Sorcerer (`sorcerer.webp`, Aasimar)

```
wide cinematic fantasy scene, a aasimar sorcerer standing on the right side of the frame, wild untamed hair, short ornate tailored coat with glowing markings, crackling arcane energy swirling around raised hands, confident and a little reckless, a shattered crystal canyon lit by magical lightning stretching to the left, empty stormy violet sky on the left half, fantasy concept art, painterly, dramatic rim lighting, electric violet, magenta and cyan palette, highly detailed
```

### Warlock (`warlock.webp`, Gnome)

```
wide cinematic fantasy scene, a gnome warlock standing on the right side of the frame, dark hooded coat covered with strange sigils, a pact tome chained at the hip, one hand holding a floating eldritch flame, a shadowy hint of a patron looming behind, a gloomy cliffside ruin above a black sea under a ringed moon stretching to the left, empty dark stormy sky on the left half, fantasy concept art, painterly, dramatic rim lighting, deep crimson, black and sickly green palette, highly detailed
```

### Wizard (`wizard.webp`, Orc)

```
wide cinematic fantasy scene, an orc wizard standing on the right side of the frame, long layered blue robes with star embroidery, a pointed hat, a spellbook open in one hand, a tall staff topped with a glowing crystal, a faint aura of arcane runes, a towering candlelit library tower with floating books and winding stairs stretching to the left, empty starry night sky through tall windows on the left half, fantasy concept art, painterly, dramatic rim lighting, midnight blue, silver and warm candle gold palette, highly detailed
```

## Subclass prompts (optional)

Same format and the same shared negative prompt. Races are picked to differ from each other where possible and to be a different race from the parent class's image.

### Champion (`champion.webp`, Goliath)

```
wide cinematic fantasy scene, a goliath champion fighter standing on the right side of the frame, in scarred plate armor, a greatsword at the ready, a champion's pure athletic power, a roaring tournament arena at golden hour stretching to the left, empty clear evening sky on the left half, fantasy concept art, painterly, dramatic rim lighting, bronze, steel and crimson palette, highly detailed
```

### Circle of the Land druid (`circle-of-the-land.webp`, Firbolg)

```
wide cinematic fantasy scene, a firbolg druid of the Circle of the Land standing on the right side of the frame, in a cloak of leaves and flowers, a staff of living wood, one hand touching an ancient tree, a flower-filled mountain meadow after rain stretching to the left, empty soft rain clouds on the left half, fantasy concept art, painterly, dramatic rim lighting, spring green, lavender and earth brown palette, highly detailed
```

### College of Lore bard (`college-of-lore.webp`, Tabaxi)

```
wide cinematic fantasy scene, a tabaxi bard of the College of Lore standing on the right side of the frame, in scholar's finery, a rapier at the hip, a stack of scrolls and a quill in hand, a clever sly smile, an old stone academy courtyard with towering bookshelves open to the sky stretching to the left, empty warm evening sky on the left half, fantasy concept art, painterly, dramatic rim lighting, burgundy, parchment and gold palette, highly detailed
```

### Draconic Sorcery sorcerer (`draconic-sorcery.webp`, Dragonborn)

```
wide cinematic fantasy scene, a dragonborn draconic sorcerer standing on the right side of the frame, faint scales on the skin, glowing draconic eyes, dragon wings of pure magic spreading behind, flames curling around the hands, a volcanic mountain range with rivers of lava stretching to the left, empty smoky orange sky on the left half, fantasy concept art, painterly, dramatic rim lighting, molten orange, ember red and obsidian black palette, highly detailed
```

### Evoker wizard (`evoker.webp`, Dwarf)

```
wide cinematic fantasy scene, a dwarf evoker wizard standing on the right side of the frame, in scorched robes, a ball of fire in one hand and lightning arcing from the other, a smoking battlefield ridge split by a glowing chasm stretching to the left, empty ash-filled sky on the left half, fantasy concept art, painterly, dramatic rim lighting, fiery orange, electric blue and charcoal palette, highly detailed
```

### Fiend Patron warlock (`fiend-patron.webp`, Tiefling)

```
wide cinematic fantasy scene, a tiefling fiend-pact warlock standing on the right side of the frame, in black and crimson leathers, hellish brands glowing on the arms, a ring of infernal flame at the feet, a cracked volcanic wasteland with a distant infernal gate stretching to the left, empty blood-red sky on the left half, fantasy concept art, painterly, dramatic rim lighting, hellfire red, black and ember gold palette, highly detailed
```

### Hunter ranger (`hunter.webp`, Orc)

```
wide cinematic fantasy scene, an orc hunter ranger standing on the right side of the frame, in mottled hide armor, a heavy longbow drawn with an arrow nocked, trophies of bone at the belt, a golden grassland of tall dry grass with a distant herd stretching to the left, empty wide amber sky on the left half, fantasy concept art, painterly, dramatic rim lighting, tawny gold, olive and dusk orange palette, highly detailed
```

### Life Domain cleric (`life-domain.webp`, Halfling)

```
wide cinematic fantasy scene, a halfling life-domain cleric standing on the right side of the frame, in white and green robes with a healing staff, a warm green-gold light pouring from the raised hand, a sunlit healer's garden with a stone fountain and blossoming trees stretching to the left, empty bright morning sky on the left half, fantasy concept art, painterly, dramatic rim lighting, soft white, living green and warm gold palette, highly detailed
```

### Oath of Devotion paladin (`oath-of-devotion.webp`, Aasimar)

```
wide cinematic fantasy scene, an aasimar paladin of devotion standing on the right side of the frame, in shining silver-white plate armor with wing-like cape clasps, a glowing holy sword raised high, a misty sunlit hilltop with ancient standing stones stretching to the left, empty radiant dawn sky on the left half, fantasy concept art, painterly, dramatic rim lighting, silver, sky blue and bright gold palette, highly detailed
```

### Path of the Berserker barbarian (`path-of-the-berserker.webp`, Orc)

```
wide cinematic fantasy scene, an orc berserker barbarian standing on the right side of the frame, in a frenzy, wild bloodshot eyes, twin hand axes, a red haze of rage around the body, a burning village at the edge of a dark forest stretching to the left, empty smoke-filled red sky on the left half, fantasy concept art, painterly, dramatic rim lighting, blood red, soot black and fire orange palette, highly detailed
```

### Thief rogue (`thief.webp`, Halfling)

```
wide cinematic fantasy scene, a halfling thief rogue standing on the right side of the frame, in nimble dark leathers with many pouches, a coil of rope and a small crossbow, holding a stolen jeweled goblet with a cheeky grin, a moonlit merchant quarter with crowded market stalls and rooftops stretching to the left, empty night sky with scattered stars on the left half, fantasy concept art, painterly, dramatic rim lighting, midnight blue, silver and treasure gold palette, highly detailed
```

### Warrior of the Open Hand monk (`warrior-of-the-open-hand.webp`, Human)

```
wide cinematic fantasy scene, a human open-hand monk standing on the right side of the frame, in a plain gi with a sash, one open palm thrust forward, a shockwave rippling the air, a stone training courtyard above a waterfall stretching to the left, empty bright mountain sky on the left half, fantasy concept art, painterly, dramatic rim lighting, jade green, white and sunrise orange palette, highly detailed
```
