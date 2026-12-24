# Spell card art prompts

339 spells from `dnd2024.db`, grouped by level. Each prompt is self-contained:
copy one into an image generator and save the result as `frontend/public/spell-art/<slug>.jpg` (the spell key without
`srd-2024_`). Then, from `frontend/`, run:

```sh
pip install opencv-python-headless numpy
python scripts/spell_art_cutout.py
```

It lifts the ink off the paper, removes a frame if the generator drew one, centres the drawing, and replaces the raw file
with a transparent `<slug>.webp`. Cards only show `.webp` art.

Colors follow the card tint for the spell's school (see `.spell-card[data-school]` in `frontend/src/index.css`).


## Cantrips

### Acid Splash
*Evocation*

```text
A bubbling acid blob exploding into droplets that sizzle. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Chill Touch
*Necromancy*

```text
A ghostly skeletal hand with frosty wisps. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dancing Lights
*Illusion*

```text
Four little floating orbs of light bobbing in a dance. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Druidcraft
*Transmutation*

```text
A seed sprouting into a tiny flower, with a little weather cloud. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Eldritch Blast
*Evocation*

```text
A crackling purple beam of eldritch energy with an eye in the center. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Elementalism
*Transmutation*

```text
Four swirling elements: flame, droplet, stone, breeze around a hand. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fire Bolt
*Evocation*

```text
A streaking ball of fire with a flaming tail. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Guidance
*Divination*

```text
A hand on a shoulder with a small guiding star above. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Light
*Evocation*

```text
A small stone glowing brightly. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mage Hand
*Conjuration*

```text
A spectral floating hand lifting a key. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mending
*Transmutation*

```text
A broken teacup knitting back together with glowing threads. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Message
*Transmutation*

```text
A whisper traveling as a glowing ribbon from mouth to ear. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Minor Illusion
*Illusion*

```text
A sound bubble and a small shimmering illusory box. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Poison Spray
*Necromancy*

```text
A cloud of toxic green gas puffing out of a palm. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Prestidigitation
*Transmutation*

```text
Swirling music notes, a spark and a puff of colored smoke. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Produce Flame
*Conjuration*

```text
A small flame dancing in an open palm. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Ray of Frost
*Evocation*

```text
A beam of icy blue light with snowflakes. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Resistance
*Abjuration*

```text
A small shield glowing with a protective aura. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sacred Flame
*Evocation*

```text
A holy flame descending onto a target from above. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Shillelagh
*Transmutation*

```text
A wooden club glowing with nature energy. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Shocking Grasp
*Evocation*

```text
A hand crackling with lightning. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sorcerous Burst
*Evocation*

```text
A crackling burst of raw multicolor magic energy. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Spare the Dying
*Necromancy*

```text
A hand holding a flickering candle over a fallen figure. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Starry Wisp
*Evocation*

```text
A small glowing wisp of starlight with a trail. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Thaumaturgy
*Transmutation*

```text
A booming voice with trembling ground and flickering flames. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### True Strike
*Divination*

```text
A weapon striking with glowing precision. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Vicious Mockery
*Enchantment*

```text
A jester's mouth spewing insults shaped like daggers. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 1

### Alarm
*Abjuration*

```text
A small brass bell hovering by a door, with ringing sound lines. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Animal Friendship
*Enchantment*

```text
A fox resting its head in an open hand, small hearts above. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Bane
*Enchantment*

```text
Three wilting black flowers with a cracked sigil above. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Bless
*Enchantment*

```text
A gentle hand of light over three tiny shining stars. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Burning Hands
*Evocation*

```text
Two open hands with thumbs touching, fanning out a sheet of flame. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Charm Person
*Enchantment*

```text
A smiling face with heart eyes and swirls of pink mist. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Chromatic Orb
*Evocation*

```text
A glossy orb swirling with red, blue, green and yellow energy. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Color Spray
*Illusion*

```text
A burst of rainbow beams fanning out from a hand. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Command
*Enchantment*

```text
A pointing hand with a bold exclamation mark and sound lines. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Comprehend Languages
*Divination*

```text
An open book with strange runes turning into readable squiggles. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Create or Destroy Water
*Transmutation*

```text
A waterskin pouring water on one side, steam evaporating on the other. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Cure Wounds
*Abjuration*

```text
A glowing hand over a bandaged heart. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Detect Evil and Good
*Divination*

```text
An eye with a halo on one side and devil horns on the other. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Detect Magic
*Divination*

```text
An eye seeing glowing auras around a ring, a sword and a potion. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Detect Poison and Disease
*Divination*

```text
A magnifying glass over a goblet with a small skull in the liquid. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Disguise Self
*Illusion*

```text
A hand holding up a theatrical mask over a face. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dissonant Whispers
*Enchantment*

```text
Wavy discordant sound lines curling toward an ear. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Divine Favor
*Transmutation*

```text
A sword glowing with radiant light from above. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Divine Smite
*Evocation*

```text
A sword striking down with a burst of holy radiant light. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Ensnaring Strike
*Conjuration*

```text
A sword trailing thorny vines that wrap around a target. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Entangle
*Conjuration*

```text
Grasping vines bursting out of the ground and twisting together. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Expeditious Retreat
*Transmutation*

```text
Running boots with speed lines and dust clouds. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Faerie Fire
*Evocation*

```text
A cluster of glowing translucent cubes outlined in blue, green and violet. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### False Life
*Necromancy*

```text
A bony hand holding a glowing grey heart. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Feather Fall
*Transmutation*

```text
A person drifting down slowly among floating feathers. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Find Familiar
*Conjuration*

```text
A small owl, a cat and a frog around a summoning circle. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Floating Disk
*Conjuration*

```text
A flat glowing disk hovering with crates stacked on it. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fog Cloud
*Conjuration*

```text
A thick swirling cloud of fog. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Goodberry
*Conjuration*

```text
A handful of glowing magical berries with leaves. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Grease
*Conjuration*

```text
A slick puddle of grease with a boot slipping on it. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Guiding Bolt
*Evocation*

```text
A streak of brilliant radiant light shooting like a comet. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Healing Word
*Abjuration*

```text
A bouquet of pink roses and peonies with soft leaves. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hellish Rebuke
*Evocation*

```text
A burst of hellfire erupting with devil horns shape. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Heroism
*Enchantment*

```text
A brave figure with a glowing shield and a heart emblem. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hex
*Enchantment*

```text
A cursed sigil glowing above a target with dark wisps. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hideous Laughter
*Enchantment*

```text
A creature collapsed on the ground laughing uncontrollably. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hunter's Mark
*Divination*

```text
A crosshair target over a deer track with an arrow. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Ice Knife
*Conjuration*

```text
A shard of ice exploding into fragments. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Identify
*Divination*

```text
A magnifying glass over a glowing ring with sparkles. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Illusory Script
*Illusion*

```text
A scroll with writing that shifts into strange runes. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Inflict Wounds
*Necromancy*

```text
A hand crackling with dark energy reaching for a target. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Jump
*Transmutation*

```text
A frog-legged figure leaping high in an arc. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Longstrider
*Transmutation*

```text
A pair of boots taking a long stride with dust behind. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mage Armor
*Abjuration*

```text
A figure wrapped in shimmering translucent armor plates. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Magic Missile
*Evocation*

```text
Three glowing darts of force streaking forward. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Protection from Evil and Good
*Abjuration*

```text
A glowing protective sigil with a devil and angel turned away. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Purify Food and Drink
*Transmutation*

```text
A goblet glowing as dark smoke rises away from it. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Ray of Sickness
*Necromancy*

```text
A beam of sickly green magical energy shooting from a fingertip, with a queasy green face. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sanctuary
*Abjuration*

```text
A figure surrounded by a soft glowing protective dome. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Searing Smite
*Evocation*

```text
A sword blazing with fire as it strikes. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Shield
*Abjuration*

```text
A glowing hexagonal barrier blocking an arrow. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Shield of Faith
*Abjuration*

```text
A glowing shield with a holy symbol. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Silent Image
*Illusion*

```text
A floating illusion of a castle with no sound. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sleep
*Enchantment*

```text
A sleeping figure with floating z's and sand grains. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Speak with Animals
*Divination*

```text
A person chatting with a squirrel, speech bubbles between them. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Thunderwave
*Evocation*

```text
A booming shockwave blasting outward. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Unseen Servant
*Conjuration*

```text
A broom sweeping by itself with no one holding it. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 2

### Acid Arrow
*Evocation*

```text
A shimmering green arrow bursting into dripping acid splashes. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Aid
*Abjuration*

```text
Three small hearts linked by a glowing ribbon, rising upward. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Alter Self
*Transmutation*

```text
A face half-transforming, with gills on one side and claws reaching out. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Animal Messenger
*Enchantment*

```text
A little sparrow carrying a rolled scroll tied with string. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Arcane Lock
*Abjuration*

```text
A heavy padlock wrapped in glowing runic chains. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Arcanist's Magic Aura
*Illusion*

```text
A dagger with a shimmering false aura and a question mark of light. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Augury
*Divination*

```text
Three bone dice and a tarot card with an arrow pointing up and down. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Barkskin
*Transmutation*

```text
An arm covered in rough tree bark with a leaf sprouting. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Blindness/Deafness
*Transmutation*

```text
An eye covered by a black blindfold next to an ear crossed out with a bold red X. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Blur
*Illusion*

```text
A silhouette smeared into several blurry overlapping copies. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Calm Emotions
*Enchantment*

```text
A stormy scribble cloud turning into a calm smooth wave. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Continual Flame
*Evocation*

```text
A torch with an eternal steady magical flame, no smoke. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Darkness
*Evocation*

```text
A sphere of pure inky blackness with a few stars swallowed. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Darkvision
*Transmutation*

```text
A pair of glowing cat-like eyes in the dark. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Detect Thoughts
*Divination*

```text
Two heads with dotted thought bubbles connected. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dragon's Breath
*Transmutation*

```text
A small dragon head breathing a cone of fire. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Enhance Ability
*Transmutation*

```text
A strong arm, a cat and an owl around a glowing up-arrow. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Enlarge/Reduce
*Transmutation*

```text
A mushroom drawn big and small with arrows between them. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Enthrall
*Enchantment*

```text
A bard speaking with swirling words while eyes watch spellbound. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Find Steed
*Conjuration*

```text
A spectral warhorse rearing in glowing light. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Find Traps
*Divination*

```text
A magnifying glass over a tripwire and a hidden spike trap. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Flame Blade
*Evocation*

```text
A scimitar-shaped blade made entirely of fire. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Flaming Sphere
*Conjuration*

```text
A rolling ball of fire leaving a burning trail. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Gentle Repose
*Necromancy*

```text
A peaceful skull resting on a pillow surrounded by lilies. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Gust of Wind
*Evocation*

```text
A strong gust of wind with swirling leaves and lines. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Heat Metal
*Transmutation*

```text
A glowing red-hot sword hilt with steam. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hold Person
*Enchantment*

```text
A humanoid paralyzed mid-step with a glowing aura. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Invisibility
*Illusion*

```text
An empty cloak standing with the person fading out. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Knock
*Transmutation*

```text
A lock bursting open with a loud knock. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Lesser Restoration
*Abjuration*

```text
A vial of clear liquid with a cleansing sparkle. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Levitate
*Transmutation*

```text
A rock floating in the air with dotted lines below. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Locate Animals or Plants
*Divination*

```text
A compass with a paw print and a leaf. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Locate Object
*Divination*

```text
A dowsing rod pointing toward a buried key. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Magic Mouth
*Illusion*

```text
A pair of lips appearing on a wooden door, speaking. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Magic Weapon
*Transmutation*

```text
A sword glowing with arcane runes along the blade. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mind Spike
*Divination*

```text
A sharp glowing spike piercing into a head. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mirror Image
*Illusion*

```text
Three identical shimmering copies of a figure. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Misty Step
*Conjuration*

```text
Silvery mist swirling where a figure vanished and reappeared. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Moonbeam
*Evocation*

```text
A pale silver beam of moonlight shining down from a crescent moon. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Pass without Trace
*Abjuration*

```text
Footprints vanishing behind a cloaked figure. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Phantasmal Force
*Illusion*

```text
A terrifying illusory beast visible only to one victim. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Prayer of Healing
*Abjuration*

```text
Clasped praying hands surrounded by gentle light. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Protection from Poison
*Abjuration*

```text
A vial with a cross and a protective shield. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Ray of Enfeeblement
*Necromancy*

```text
A dark ray draining strength from a weakened arm. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Rope Trick
*Transmutation*

```text
A rope standing straight up into a hidden doorway. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Scorching Ray
*Evocation*

```text
Three fiery rays shooting from a fingertip. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### See Invisibility
*Divination*

```text
An eye revealing a hidden translucent figure. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Shatter
*Evocation*

```text
A crystal exploding into shards with sound waves. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Shining Smite
*Transmutation*

```text
A sword striking with blazing radiant light. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Silence
*Illusion*

```text
A crossed-out bell with sound waves fading. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Spider Climb
*Transmutation*

```text
A figure crawling up a wall like a spider. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Spike Growth
*Transmutation*

```text
Thorny spikes erupting from the ground. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Spiritual Weapon
*Evocation*

```text
A floating spectral warhammer. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Suggestion
*Enchantment*

```text
A person with a swirling hypnotic suggestion bubble. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Warding Bond
*Abjuration*

```text
Two hands linked by glowing rings. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Web
*Conjuration*

```text
A sticky spiderweb with a struggling figure. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Zone of Truth
*Enchantment*

```text
A glowing circle with a truth-telling face inside. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 3

### Animate Dead
*Necromancy*

```text
A skeletal hand clawing up out of a pile of bones and dirt. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Beacon of Hope
*Abjuration*

```text
A lighthouse beam shining over small hearts. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Bestow Curse
*Necromancy*

```text
A pointing finger releasing a dark wisp shaped like a skull. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Blink
*Transmutation*

```text
A figure half-faded, flickering in and out with dotted outlines. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Call Lightning
*Conjuration*

```text
A storm cloud striking jagged lightning bolts downward. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Clairvoyance
*Divination*

```text
A floating eye inside a crystal ball showing a distant tower. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Conjure Animals
*Conjuration*

```text
A pack of spectral wolves leaping out of a magic circle. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Counterspell
*Abjuration*

```text
A spell rune shattering against an open palm. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Create Food and Water
*Conjuration*

```text
A loaf of bread, a bowl of stew and a waterskin glowing softly. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Daylight
*Evocation*

```text
A radiant sun-orb pushing back shadows. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dispel Magic
*Abjuration*

```text
A magical sigil unraveling into loose threads. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fear
*Illusion*

```text
A figure running from a looming shadow with clawed hands. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fireball
*Evocation*

```text
A bead of flame blooming into a huge fiery explosion. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fly
*Transmutation*

```text
A figure soaring with arms outstretched, wind swirls under them. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Gaseous Form
*Transmutation*

```text
A figure dissolving into a wisp of mist. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Glyph of Warding
*Abjuration*

```text
A glowing magical rune carved on a stone floor. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Haste
*Transmutation*

```text
A pair of winged boots with speed lines and a lightning bolt. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hypnotic Pattern
*Illusion*

```text
A swirling rainbow spiral pattern. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Lightning Bolt
*Evocation*

```text
A straight crackling lightning bolt blasting forward. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Magic Circle
*Abjuration*

```text
A glowing magic circle with runes on the floor. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Major Image
*Illusion*

```text
A lifelike illusion of a dragon with shimmering edges. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mass Healing Word
*Abjuration*

```text
A chorus of glowing words with healing hearts floating out. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Meld into Stone
*Transmutation*

```text
A figure sinking into a stone wall. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Nondetection
*Abjuration*

```text
A scrying eye blocked by a grey veil. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Phantom Steed
*Illusion*

```text
A ghostly translucent horse with misty hooves. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Plant Growth
*Transmutation*

```text
A garden of plants bursting into rapid overgrowth. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Protection from Energy
*Abjuration*

```text
A shield deflecting fire, lightning and frost. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Remove Curse
*Abjuration*

```text
A dark sigil breaking apart into light. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Revivify
*Necromancy*

```text
A diamond glowing over a heart giving a spark of life. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sending
*Divination*

```text
A message bird made of light flying across the sky. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sleet Storm
*Conjuration*

```text
Icy rain falling from a dark storm cloud. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Slow
*Transmutation*

```text
A snail moving slowly with a ticking clock. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Speak with Dead
*Necromancy*

```text
A skull with a ghostly speech bubble. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Speak with Plants
*Transmutation*

```text
A talking tree with a face and speech bubbles. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Spirit Guardians
*Conjuration*

```text
Ghostly winged spirits circling around a figure. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Stinking Cloud
*Conjuration*

```text
A cloud of foul smelling yellow gas with stink lines. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Tiny Hut
*Evocation*

```text
A small glowing dome sheltering a campfire. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Tongues
*Divination*

```text
A mouth speaking with multiple language speech bubbles. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Vampiric Touch
*Necromancy*

```text
A pale hand draining red life energy from a target. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Water Breathing
*Transmutation*

```text
A figure underwater with bubbles and fish around. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Water Walk
*Transmutation*

```text
A figure walking on water with ripples beneath. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wind Wall
*Evocation*

```text
A swirling wall of wind with leaves and debris. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 4

### Arcane Eye
*Divination*

```text
A single floating eyeball with tiny glowing wings. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Aura of Life
*Abjuration*

```text
A glowing ring of sprouting leaves and small hearts. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Banishment
*Abjuration*

```text
A swirling portal swallowing a small demon. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Black Tentacles
*Conjuration*

```text
Black inky tentacles bursting up from the ground. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Blight
*Necromancy*

```text
A withering rose crumbling into dry petals and dust. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Charm Monster
*Enchantment*

```text
A big horned monster with heart-shaped eyes. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Compulsion
*Enchantment*

```text
A puppet figure pulled along by glowing strings. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Confusion
*Enchantment*

```text
A dizzy head with spirals, arrows pointing every direction. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Conjure Minor Elementals
*Conjuration*

```text
Four tiny elementals: a flame, a water drop, a pebble and a wisp of wind. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Conjure Woodland Beings
*Conjuration*

```text
A dryad and small forest sprites stepping out of leaves. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Control Water
*Transmutation*

```text
A whirlpool rising up into a column of water. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Death Ward
*Abjuration*

```text
A skull blocked by a glowing shield with a heart. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dimension Door
*Conjuration*

```text
A figure stepping through a glowing doorway outline into another one. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Divination
*Divination*

```text
A crystal ball with a star and a small temple inside. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dominate Beast
*Enchantment*

```text
A wolf with glowing spiral eyes and a leash of light. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fabricate
*Transmutation*

```text
Raw logs transforming into a finished wooden chest. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Faithful Hound
*Conjuration*

```text
A spectral ghostly guard dog sitting alert. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fire Shield
*Evocation*

```text
A figure wrapped in a cloak of flames on one side and frost on the other. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Freedom of Movement
*Abjuration*

```text
Broken chains falling off a pair of hands. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Giant Insect
*Conjuration*

```text
An oversized beetle towering beside a tiny figure. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Greater Invisibility
*Illusion*

```text
A sword and shield floating with no visible wielder. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Guardian of Faith
*Conjuration*

```text
A tall spectral guardian with a glaive and glowing eyes. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hallucinatory Terrain
*Illusion*

```text
A landscape where a desert dissolves into a forest illusion. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Ice Storm
*Evocation*

```text
Large hailstones crashing down from a dark cloud. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Locate Creature
*Divination*

```text
A magnifying glass over footprints leading to a silhouette. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Phantasmal Killer
*Illusion*

```text
A shadowy nightmare figure looming over a trembling target. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Polymorph
*Transmutation*

```text
A person spiraling into a frog with sparkles. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Private Sanctum
*Abjuration*

```text
A secluded room with magical wards on the walls. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Resilient Sphere
*Abjuration*

```text
A shimmering bubble enclosing a surprised figure. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Secret Chest
*Conjuration*

```text
A treasure chest fading into the ethereal plane. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Stone Shape
*Transmutation*

```text
A stone block being molded like clay into a door. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Stoneskin
*Transmutation*

```text
An arm covered in rocky stone plates. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Vitriolic Sphere
*Evocation*

```text
A sphere of bubbling green acid exploding. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wall of Fire
*Evocation*

```text
A wall of roaring flames. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 5

### Animate Objects
*Transmutation*

```text
A teapot, a chair and a book hopping around with little legs. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Antilife Shell
*Abjuration*

```text
A translucent bubble shield pushing back grasping claws. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Arcane Hand
*Evocation*

```text
A giant glowing spectral hand clenched into a fist. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Awaken
*Transmutation*

```text
A tree with a wise face opening its eyes, leaves swirling. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Cloudkill
*Conjuration*

```text
A rolling poisonous green-yellow fog cloud with a skull shape in it. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Commune
*Divination*

```text
A kneeling figure beneath a beam of light from the clouds. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Commune with Nature
*Divination*

```text
A hand on the ground with roots and leaves spreading out like veins. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Cone of Cold
*Evocation*

```text
A cone of icy wind blasting from a palm, full of ice shards and snowflakes. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Conjure Elemental
*Conjuration*

```text
A towering fire and stone elemental rising from a summoning circle. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Contact Other Plane
*Divination*

```text
A head with a cosmic spiral eye opening above it. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Contagion
*Necromancy*

```text
A hand with spreading sickly green spots and buzzing flies. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Creation
*Illusion*

```text
A hand weaving shimmering threads into a solid wooden chair. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dispel Evil and Good
*Abjuration*

```text
A glowing hand pushing a fiend back into a portal. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dominate Person
*Enchantment*

```text
A person with blank spiral eyes and a glowing crown of control. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dream
*Illusion*

```text
A sleeping crescent moon with a thought bubble of stars and a face. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Flame Strike
*Evocation*

```text
A pillar of holy fire crashing down from the sky. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Geas
*Enchantment*

```text
A glowing magical contract scroll bound with chains. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Greater Restoration
*Abjuration*

```text
A figure bathed in a golden spiral of restorative light. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hallow
*Abjuration*

```text
A sacred circle of holy light on consecrated ground. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Hold Monster
*Enchantment*

```text
A beast frozen in place wrapped in glowing bonds. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Insect Plague
*Conjuration*

```text
A swarm of buzzing locusts. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Legend Lore
*Divination*

```text
An ancient tome with a glowing legendary sword in its pages. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mass Cure Wounds
*Abjuration*

```text
A burst of healing light spreading over several small hearts. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mislead
*Illusion*

```text
A person stepping away invisibly while an illusory double stays behind. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Modify Memory
*Enchantment*

```text
A head with a memory bubble being erased and redrawn. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Passwall
*Transmutation*

```text
A glowing passage opening through a stone wall. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Planar Binding
*Abjuration*

```text
A demon chained within a glowing binding circle. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Raise Dead
*Necromancy*

```text
A body lifting from a bier in a column of light. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Reincarnate
*Necromancy*

```text
A soul spiraling into a new body of a different species. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Scrying
*Divination*

```text
A mirror showing a distant figure in rippling water. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Seeming
*Illusion*

```text
Several faces changing into different disguises. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Summon Dragon
*Conjuration*

```text
A dragon emerging from a glowing summoning circle. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Telekinesis
*Transmutation*

```text
Rocks and objects floating around a raised hand. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Telepathic Bond
*Divination*

```text
Several heads connected by glowing threads. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Teleportation Circle
*Conjuration*

```text
A glowing circle of runes on the floor. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Tree Stride
*Conjuration*

```text
A person walking into a tree trunk. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wall of Force
*Evocation*

```text
A shimmering invisible wall stopping a charging figure. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wall of Stone
*Evocation*

```text
A solid stone wall rising from the ground. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 6

### Blade Barrier
*Evocation*

```text
A spinning wall of whirling razor blades. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Chain Lightning
*Evocation*

```text
A lightning bolt zigzagging and branching between four points. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Circle of Death
*Necromancy*

```text
An expanding ring of black smoke with small skulls. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Conjure Fey
*Conjuration*

```text
A mischievous fey creature with butterfly wings and a sly grin. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Contingency
*Abjuration*

```text
An hourglass with a spell rune coiled inside, waiting. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Create Undead
*Necromancy*

```text
A ghoul rising from an open grave under a dark moon. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Disintegrate
*Transmutation*

```text
A thin green ray turning a figure into drifting dust. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Eyebite
*Necromancy*

```text
A single menacing eye radiating dark rays. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Find the Path
*Divination*

```text
A compass with a glowing dotted path winding away. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Flesh to Stone
*Transmutation*

```text
A figure turning to stone from the feet up, with cracks. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Forbiddance
*Abjuration*

```text
A temple floor with a glowing protective ward and a crossed-out door. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Freezing Sphere
*Evocation*

```text
A crackling orb of ice with frost spikes. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Globe of Invulnerability
*Abjuration*

```text
A shimmering dome deflecting little spell bolts. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Guards and Wards
*Abjuration*

```text
A castle door with locks, glyphs and spiderwebs of magic. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Harm
*Necromancy*

```text
A dark withered hand reaching out, draining life. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Heal
*Abjuration*

```text
A glowing heart with radiating beams of warm light. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Heroes' Feast
*Conjuration*

```text
A lavish banquet table with roast, goblets and fruit. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Instant Summons
*Conjuration*

```text
A sapphire gem with an object appearing beside a hand. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Irresistible Dance
*Enchantment*

```text
A figure dancing uncontrollably with musical notes. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Magic Jar
*Necromancy*

```text
A glowing jar containing a swirling soul. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mass Suggestion
*Enchantment*

```text
Several heads with swirling eyes following a single suggestion. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Move Earth
*Transmutation*

```text
A hill reshaping with dirt flowing like water. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Planar Ally
*Conjuration*

```text
A celestial being stepping through a planar rift. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Programmed Illusion
*Illusion*

```text
A clockwork gear triggering a shimmering illusion. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sunbeam
*Evocation*

```text
A brilliant beam of sunlight shooting from a hand. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Transport via Plants
*Conjuration*

```text
A figure stepping into one tree and out of another. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### True Seeing
*Divination*

```text
An eye glowing with clarity seeing through illusions. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wall of Ice
*Evocation*

```text
A massive wall of jagged ice. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wall of Thorns
*Conjuration*

```text
A dense wall of thorny vines. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wind Walk
*Transmutation*

```text
A figure turning into a cloud of wind. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Word of Recall
*Conjuration*

```text
A figure vanishing back to a glowing temple. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 7

### Arcane Sword
*Evocation*

```text
A spectral floating sword made of light, slicing the air. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Conjure Celestial
*Conjuration*

```text
A radiant winged angel descending in a pillar of light. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Delayed Blast Fireball
*Evocation*

```text
A glowing bead of fire with a ticking fuse, growing brighter. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Divine Word
*Evocation*

```text
An open mouth releasing a single glowing holy rune with shockwaves. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Etherealness
*Conjuration*

```text
A ghostly translucent figure walking through a wall. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Finger of Death
*Necromancy*

```text
A pointing finger shooting a black bolt of necrotic energy. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Fire Storm
*Evocation*

```text
A swirling column of roaring flames. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Forcecage
*Evocation*

```text
A glowing cage of shimmering force bars trapping a figure. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Magnificent Mansion
*Conjuration*

```text
A grand doorway opening into a palatial hall. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mirage Arcane
*Illusion*

```text
A vast shimmering landscape illusion of floating islands. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Plane Shift
*Conjuration*

```text
A forked tuning fork glowing with a planar swirl. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Prismatic Spray
*Evocation*

```text
Seven beams of different colored light fanning out. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Project Image
*Illusion*

```text
A translucent copy of a wizard standing far away. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Regenerate
*Transmutation*

```text
A hand regrowing fingers with glowing green light. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Resurrection
*Necromancy*

```text
A phoenix feather glowing over a rising figure. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Reverse Gravity
*Transmutation*

```text
Rocks and people falling upward into the sky. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sequester
*Transmutation*

```text
A figure sleeping in a stone sarcophagus hidden from view. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Simulacrum
*Illusion*

```text
A snow figure that is an exact copy of a wizard. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Symbol
*Abjuration*

```text
A glowing arcane symbol carved into stone. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Teleport
*Conjuration*

```text
A figure vanishing in a swirl of magical light. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 8

### Animal Shapes
*Transmutation*

```text
A wolf, a bear and an eagle silhouette swirling into each other. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Antimagic Field
*Abjuration*

```text
A sphere where sparkles and runes fade and crumble to dust at its edge. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Antipathy/Sympathy
*Enchantment*

```text
A magnet with hearts pulling in on one side and skulls pushing away on the other. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Befuddlement
*Enchantment*

```text
A head with tangled scribble thoughts and spinning stars. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Clone
*Necromancy*

```text
A glass vessel holding a sleeping copy of a person. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Control Weather
*Transmutation*

```text
A hand conducting clouds, sun and lightning above it. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Demiplane
*Conjuration*

```text
A shadowy door standing alone, opening into a starry room. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Dominate Monster
*Enchantment*

```text
A dragon head with glowing hypnotized eyes and puppet strings. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Earthquake
*Transmutation*

```text
Cracked ground splitting apart with falling rocks. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Glibness
*Enchantment*

```text
A smiling silver tongue with swirling persuasive words. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Holy Aura
*Abjuration*

```text
A glowing figure surrounded by a radiant halo of light. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Incendiary Cloud
*Conjuration*

```text
A cloud of swirling smoke filled with embers. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Maze
*Conjuration*

```text
A creature trapped inside a swirling labyrinth. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mind Blank
*Abjuration*

```text
A head with a sealed brain shielded by a blank glowing barrier. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Power Word Stun
*Enchantment*

```text
A single rune flashing with dizzy stars. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Sunburst
*Evocation*

```text
A blinding burst of radiant sunlight. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Tsunami
*Conjuration*

```text
A massive tidal wave crashing down. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```


## Level 9

### Astral Projection
*Necromancy*

```text
A ghostly figure floating up out of a sleeping body, connected by a silver cord. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Foresight
*Divination*

```text
A glowing third eye with faint future silhouettes. Color accents in the subject's own colors, with touches of dusty blue and silver-white. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Gate
*Conjuration*

```text
A huge circular portal opening onto another world. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Imprisonment
*Abjuration*

```text
A figure sealed inside a crystal gem. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Mass Heal
*Abjuration*

```text
An enormous wave of golden healing light over a crowd. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Meteor Swarm
*Evocation*

```text
Four meteors crashing from the sky with fiery tails. Color accents in the subject's own colors, with touches of fiery orange, ember red and yellow. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Power Word Heal
*Enchantment*

```text
A single glowing healing rune bursting with light. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Power Word Kill
*Enchantment*

```text
A single dark rune of death with a skull. Color accents in the subject's own colors, with touches of warm red and coral pink. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Prismatic Wall
*Abjuration*

```text
A shimmering wall of seven colored layers. Color accents in the subject's own colors, with touches of soft rose pink and pale gold. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Shapechange
*Transmutation*

```text
A figure morphing into a dragon. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Storm of Vengeance
*Conjuration*

```text
A massive roiling storm cloud with lightning and acid rain. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Time Stop
*Transmutation*

```text
A frozen hourglass with sand suspended. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### True Polymorph
*Transmutation*

```text
A figure transforming into a sword with swirling magic. Color accents in the subject's own colors, with touches of ochre gold and amber. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### True Resurrection
*Necromancy*

```text
A soul returning to a body in a blaze of light. Color accents in the subject's own colors, with touches of murky olive green, bone white and grey. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Weird
*Illusion*

```text
A group of nightmarish horrors looming over terrified figures. Color accents in the subject's own colors, with touches of pastel pink, lavender and sky blue. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```

### Wish
*Conjuration*

```text
A shooting star over an open hand. Color accents in the subject's own colors, with touches of violet and lilac with a little teal. Hand-drawn ink doodle illustration in the style of a handmade D&D spell card: bold, slightly wobbly black ink linework, loose watercolor and marker color accents, a few ink splatters and tiny sparkle/dot marks around it. Isolated on a plain white background, no text, no letters, no frame or border, no card. Square composition, subject centered with empty margin, so it can sit in the top-right corner of a parchment card.
```
