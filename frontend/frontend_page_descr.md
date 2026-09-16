I'll map out the complete character creation wizard flow, step by step, with clear decision points and data collection at each stage.
🧙 Character Creation Wizard Flow
plain
Copy

┌─────────────────────────────────────────────────────────────────────────────┐
│                         ENTRY POINTS                                         │
│                                                                              │
│  Path A: New Player          Path B: Existing Character    Path C: Import   │
│  ┌─────────────────┐         ┌─────────────────┐          ┌──────────────┐ │
│  │ "Create New"    │         │ "Use Template"  │          │ "Import JSON"│ │
│  │ from Lobby      │         │ (previous char) │          │ (D&D Beyond) │ │
│  └────────┬────────┘         └────────┬────────┘          └──────┬───────┘ │
│           │                           │                          │         │
│           └───────────────────────────┼──────────────────────────┘         │
│                                       ▼                                    │
│                         ┌─────────────────────────┐                        │
│                         │   METHOD SELECTION      │                        │
│                         │  [Standard] [Quick] [Random]                     │
│                         │  • Standard: Full control                        │
│                         │  • Quick: Pre-built archetypes                   │
│                         │  • Random: Let fate decide                       │
│                         └────────────┬────────────┘                        │
└──────────────────────────────────────┼──────────────────────────────────────┘
                                       ▼

📋 STEP 1: Campaign Constraints & Concept
Purpose: Set boundaries before creativity begins
plain
Copy

┌─────────────────────────────────────────────────────────────┐
│  STEP 1 of 7: Campaign Settings                 [Save & Exit]│
│  "The Mines of Moria" • Level 1-5 • Standard Array Only      │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  DM RESTRICTIONS (Read-only)                          │  │
│  │  • Allowed Sources: Player's Handbook, Xanathar's     │  │
│  │  • Starting Level: 3                                  │  │
│  │  • Ability Score Method: Standard Array or Point Buy  │  │
│  │  • Starting Equipment: Class + Background + 100gp     │  │
│  │  • Banned: Artificer, Twilight Domain, Lucky feat     │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  YOUR CHARACTER CONCEPT                               │  │
│  │                                                       │  │
│  │  Character Name: [________________]                   │  │
│  │  ☐ Use random name generator                          │  │
│  │                                                       │  │
│  │  One-Sentence Concept:                                │  │
│  │  [A disgraced knight seeking redemption...]           │  │
│  │                                                       │  │
│  │  Visual Reference: [Upload Image] [Generate AI]       │  │
│  │                                                       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  PARTY ROLE (Optional guidance)                       │  │
│  │  [Frontline] [Support] [Damage] [Control] [Skill]     │  │
│  │  Current party needs: Tank and Healer                 │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│                    [Continue →]  [Back to Lobby]            │
└─────────────────────────────────────────────────────────────┘

Data Collected:

    name (string, unique per campaign)
    concept (text, optional)
    portrait_url (string, optional)
    target_role (enum, for party balance hints)

Validation:

    Name unique in campaign?
    Concept length < 500 chars

📋 STEP 2: Race & Ancestry
Purpose: Foundational identity with mechanical impact
plain
Copy

┌─────────────────────────────────────────────────────────────┐
│  STEP 2 of 7: Ancestry                          [← Back] [?]│
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  SELECT RACE                                          │  │
│  │                                                       │  │
│  │  [Search...]  [Filter: Str] [Filter: Darkvision]      │  │
│  │                                                       │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐     │  │
│  │  │   HUMAN     │ │    ELF      │ │    DWARF    │     │  │
│  │  │  Versatile  │ │   Graceful  │ │   Resilient │     │  │
│  │  │  +1 All Stats│ │  +2 Dex     │ │  +2 Con     │     │  │
│  │  │             │ │  Darkvision │ │  Darkvision │     │  │
│  │  │  [Select]   │ │  [Select]   │ │  [Select]   │     │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘     │  │
│  │                                                       │  │
│  │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐     │  │
│  │  │   DRAGONBORN│ │    TIEFLING │ │   HALF-ORC  │     │  │
│  │  │   Draconic  │ │  Infernal   │ │   Savage    │     │  │
│  │  │   Ancestry  │ │  Legacy     │ │   Attacks   │     │  │
│  │  │  +2 Str +1 Cha│ │ +2 Cha +1 Int│ │ +2 Str +1 Con│   │  │
│  │  │  [Select]   │ │  [Select]   │ │  [Select]   │     │  │
│  │  └─────────────┘ └─────────────┘ └─────────────┘     │  │
│  │                                                       │  │
│  │  [View All 46 Races...]                               │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  SUBRACE SELECTION (if applicable)                    │  │
│  │                                                       │  │
│  │  Selected: ELF                                        │  │
│  │                                                       │  │
│  │  [High Elf]  [Wood Elf]  [Drow]  [Eladrin]  [Sea Elf] │  │
│  │                                                       │  │
│  │  High Elf: +1 Int, Elf Weapon Training, Cantrip       │  │
│  │  [✓ Selected]                                         │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  RACIAL TRAITS PREVIEW                                │  │
│  │  • Darkvision 60ft                                    │  │
│  │  • Keen Senses (Perception proficiency)               │  │
│  │  • Fey Ancestry (charm immune, magic can't sleep)     │  │
│  │  • Trance (4hr long rest)                             │  │
│  │  • High Elf: Fire Bolt cantrip, longsword proficiency │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│                    [Continue →]  [← Back]                   │
└─────────────────────────────────────────────────────────────┘

Data Collected:

    race (reference to races table)
    subrace (optional, reference)
    racial_traits (auto-populated from race)

Key Interactions:

    Hover/Click race card: Shows full trait details in sidebar
    Subrace selection: Dynamically updates ability score bonuses
    Search: Filters by name, ability bonus, or trait keyword

📋 STEP 3: Class & Level
Purpose: Core mechanics and progression path
plain
Copy

┌─────────────────────────────────────────────────────────────┐
│  STEP 3 of 7: Class & Level                     [← Back] [?]│
│  Starting Level: 3 (set by DM)                               │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  SELECT CLASS                                         │  │
│  │                                                       │  │
│  │  MARTIAL          CASTER           HYBRID            │  │
│  │  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  │  │
│  │                                                       │  │
│  │  [Barbarian]     [Bard]           [Artificer]        │  │
│  │  [Fighter]       [Cleric]         [Paladin]          │  │
│  │  [Monk]          [Druid]          [Ranger]           │  │
│  │  [Rogue]         [Sorcerer]       [Blood Hunter]     │  │
│  │  [Ranger]        [Warlock]                           │  │
│  │  [Paladin]       [Wizard]                            │  │
│  │                                                       │  │
│  │  [Filter by: Melee] [Ranged] [Magic] [Healing]       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  FIGHTER (Selected)                                   │  │
│  │  Master of martial combat                             │  │
│  │                                                       │  │
│  │  Hit Die: d10        Primary: Strength or Dexterity   │  │
│  │  Saving Throws: Strength, Constitution                │  │
│  │                                                       │  │
│  │  Level 3 Features:                                    │  │
│  │  • Martial Archetype: [Champion ▼] [Battle Master]    │  │
│  │    [Eldritch Knight] [Psi Warrior] [Rune Knight]      │  │
│  │                                                       │  │
│  │  Champion selected:                                   │  │
│  │  • Improved Critical (19-20)                          │  │
│  │  • Remarkable Athlete (half prof to Str/Dex/Con checks)│  │
│  │                                                       │  │
│  │  Starting Equipment:                                  │  │
│  │  [Chain mail] [Leather armor + longbow]               │  │
│  │  [Martial weapon + shield] [Two martial weapons]      │  │
│  │  [Light crossbow + 20 bolts] [Two handaxes]           │  │
│  │  [Dungeoneer's pack] [Explorer's pack]                │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  MULTICLASS PREVIEW (Optional)                        │  │
│  │  Current: Fighter 3                                   │  │
│  │  [Add Class] → Opens subclass selection               │  │
│  │  Note: Meet ability requirements (Str 13, Dex 13)     │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│                    [Continue →]  [← Back]                   │
└─────────────────────────────────────────────────────────────┘

Data Collected:

    class_levels (array: [{class: "fighter", level: 3, subclass: "champion"}])
    selected_equipment (from starting options)
    hit_points (calculated: max first die + avg subsequent + con mod)

Complex Logic:

    Multiclass validation: Check ability score prerequisites
    Spellcasting: If multiple classes, calculate spell slots (complex hybrid table)
    Proficiency bonus: Based on total character level, not class level

📋 STEP 4: Ability Scores
Purpose: Core numerical identity
plain
Copy

┌─────────────────────────────────────────────────────────────┐
│  STEP 4 of 7: Ability Scores                    [← Back] [?]│
│  Method: Standard Array (15, 14, 13, 12, 10, 8)              │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  METHOD SELECTION (DM allows: Standard, Point Buy)    │  │
│  │  [Standard Array ▼] [Point Buy] [Roll]                │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  RACIAL MODIFIERS APPLIED                             │  │
│  │  High Elf: +2 Dexterity, +1 Intelligence              │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  ASSIGN SCORES (Drag or Click to Assign)              │  │
│  │                                                       │  │
│  │  Available: [15] [14] [13] [12] [10] [8]              │  │
│  │                                                       │  │
│  │  STRENGTH     DEXTERITY   CONSTITUTION                │  │
│  │  [    8    ]  [   15   ]  [   14   ]                  │  │
│  │     -1          +2          +2                        │  │
│  │  [Fighter: Save] [Elf: +2]  [Fighter: Save]           │  │
│  │  [Athletics]  [Acrobatics][  -   ]                    │  │
│  │                                                       │  │
│  │  INTELLIGENCE   WISDOM      CHARISMA                  │  │
│  │  [   14    ]   [   10   ]  [   12   ]                 │  │
│  │     +2           +0          +1                       │  │
│  │  [Elf: +1]      [Perception] [  -   ]                 │  │
│  │  [Arcana]       [Insight]    [Persuasion]             │  │
│  │                                                       │  │
│  │  [Reset] [Optimize for Fighter] [Random]              │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  POINT BUY ALTERNATIVE (if selected)                  │  │
│  │  Points Remaining: 12/27                              │  │
│  │  STR  [8 ▲▼]  DEX  [15 ▲▼]  CON  [14 ▲▼]              │  │
│  │  Cost: 0      Cost: 9       Cost: 7                   │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  DERIVED STATISTICS                                   │  │
│  │  • HP: 28 (d10 +2 con × 3 levels)                     │  │
│  │  • AC: 16 (Chain mail) or 17 (Dex build)              │  │
│  │  • Initiative: +2 (Dex)                               │  │
│  │  • Passive Perception: 13 (10 + 0 wis + 3 prof)       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│                    [Continue →]  [← Back]                   │
└─────────────────────────────────────────────────────────────┘

Data Collected:

    ability_scores (object: {str: 8, dex: 17, con: 14, int: 14, wis: 10, cha: 12})
    modifiers (auto-calculated)
    derived_stats (HP max, AC, initiative, etc.)

Validation:

    All scores assigned?
    Racial bonuses applied correctly?
    Point buy within budget (if using that method)

📋 STEP 5: Background & Skills
Purpose: Character history and non-combat capabilities
plain
Copy

┌─────────────────────────────────────────────────────────────┐
│  STEP 5 of 7: Background & Skills               [← Back] [?]│
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  SELECT BACKGROUND                                    │  │
│  │                                                       │  │
│  │  [Acolyte] [Charlatan] [Criminal] [Entertainer]       │  │
│  │  [Folk Hero] [Guild Artisan] [Hermit] [Noble]         │  │
│  │  [Outlander] [Sage] [Sailor] [Soldier] [Urchin]       │  │
│  │  [Custom...]                                          │  │
│  │                                                       │  │
│  │  Selected: SOLDIER                                    │  │
│  │  "War has been your life for as long as you care to   │  │
│  │   remember. You trained as a youth, studied the use    │  │
│  │   of weapons and armor..."                            │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  BACKGROUND FEATURES                                  │  │
│  │                                                       │  │
│  │  Skill Proficiencies: Athletics, Intimidation         │  │
│  │  Tool Proficiencies: One gaming set, vehicles (land)  │  │
│  │  Equipment: Insignia of rank, trophy, bone dice,      │  │
│  │             common clothes, 10gp                      │  │
│  │  Feature: Military Rank                               │  │
│  │  "Soldiers loyal to your former organization still    │  │
│  │   recognize your authority..."                        │  │
│  │                                                       │  │
│  │  Personality: [Brave] [Reserved] [Aggressive]         │  │
│  │  Ideal: [Greater Good] [Nation] [Glory]               │  │
│  │  Bond: [I owe my life to a fellow soldier]            │  │
│  │  Flaw: [I have little respect for those not in        │  │
│  │         uniform]                                      │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  SKILL PROFICIENCIES (Class + Background + Race)      │  │
│  │                                                       │  │
│  │  Auto-assigned:                                       │  │
│  │  ✓ Athletics (Fighter)  ✓ Intimidation (Soldier)      │  │
│  │  ✓ Perception (Elf)     ✓ Acrobatics (Fighter opt)    │  │
│  │                                                       │  │
│  │  Choose 2 more (Fighter allows 2 from list):          │  │
│  │  [Animal Handling] [History] [Insight] [Survival]     │  │
│  │  [Selected: History] [Selected: Survival]             │  │
│  │                                                       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  TOOL & LANGUAGE PROFICIENCIES                        │  │
│  │                                                       │  │
│  │  Race: Common, Elvish                                 │  │
│  │  Background: Choose 1 gaming set [Dragonchess ▼]      │  │
│  │  Class: None (Fighter)                                │  │
│  │                                                       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│                    [Continue →]  [← Back]                   │
└─────────────────────────────────────────────────────────────┘

Data Collected:

    background (reference)
    personality_traits, ideal, bond, flaw (text or selected)
    skill_proficiencies (array, validated against class/background/race)
    tool_proficiencies (array)
    languages (array)

Validation:

    No duplicate proficiencies (if overlap, allow replacement per PHB rules)
    Correct number of selections made

📋 STEP 6: Spells & Features (If Applicable)
Purpose: Customize magical abilities and class features
plain
Copy

┌─────────────────────────────────────────────────────────────┐
│  STEP 6 of 7: Spells & Features                 [← Back] [?]│
│  Fighter (Eldritch Knight) - Spellcasting Unlocked           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  SPELLCASTING OVERVIEW                                │  │
│  │  Spellcasting Ability: Intelligence                   │  │
│  │  Spell Save DC: 13 (8 + 2 prof + 2 int)               │  │
│  │  Spell Attack Bonus: +5 (2 prof + 2 int + 1 item)     │  │
│  │                                                       │  │
│  │  Spell Slots:                                         │  │
│  │  Cantrips: 2 known    1st Level: 3 slots (2 known)    │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  CANTRIPS (2 of 6, unlimited use)                     │  │
│  │                                                       │  │
│  │  [✓] Fire Bolt        Ranged attack, 2d10 fire        │  │
│  │  [✓] Booming Blade    Weapon attack + thunder damage  │  │
│  │  [ ] Green-Flame Blade Weapon attack + fire jump      │  │
│  │  [ ] Mage Hand        5lb telekinesis                 │  │
│  │  [ ] Minor Illusion   5ft cube image/sound            │  │
│  │  [ ] Prestidigitation Minor tricks                    │  │
│  │                                                       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  1ST LEVEL SPELLS (2 prepared, 3 slots)               │  │
│  │                                                       │  │
│  │  Prepared:                                            │  │
│  │  [✓] Shield           Reaction, +5 AC                 │  │
│  │  [✓] Magic Missile    3 darts, auto-hit               │  │
│  │                                                       │  │
│  │  Spellbook (can swap on long rest):                   │  │
│  │  [ ] Burning Hands    15ft cone, 3d6 fire             │  │
│  │  [ ] Detect Magic     Ritual, sense magic             │  │
│  │  [ ] Feather Fall     Reaction, 5 creatures           │  │
│  │  [ ] Jump             Triple jump distance            │  │
│  │                                                       │  │
│  │  [View All 31 1st-Level Spells...]                    │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  CLASS FEATURE CHOICES                                │  │
│  │                                                       │  │
│  │  Fighting Style (Fighter 1):                          │  │
│  │  [Defense ▼] [Dueling] [Great Weapon] [Protection]    │  │
│  │  Selected: Defense (+1 AC while armored)              │  │
│  │                                                       │  │
│  │  Eldritch Knight Spell Selection:                     │  │
│  │  • Abjuration & Evocation spells only (restricted)    │  │
│  │  • Weapon bond: [Select 2 weapons to bond]            │  │
│  │   [Longsword +1] [Shield]                             │  │
│  │                                                       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│                    [Continue →]  [← Back]                   │
└─────────────────────────────────────────────────────────────┘

Data Collected:

    spells_known (array of spell references)
    spells_prepared (subset for prepared casters)
    feature_choices (object: {fighting_style: "defense", bonded_weapons: [...]})

Complex Logic:

    Spell slot calculation: Multiclass spellcaster table if applicable
    Restricted lists: Eldritch Knight only Abjuration/Evocation
    Preparation limits: Wizards (Int + Level), Clerics (Wis + Level), etc.

📋 STEP 7: Equipment & Final Review
Purpose: Gear up and validate everything
plain
Copy

┌─────────────────────────────────────────────────────────────┐
│  STEP 7 of 7: Equipment & Review                [← Back] [?]│
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  STARTING EQUIPMENT (Class + Background)              │  │
│  │                                                       │  │
│  │  Class (Fighter): Choose 1 of each                    │  │
│  │  [Chain mail ▼] [Leather + Longbow]                   │  │
│  │  [Martial Weapon + Shield ▼] [Two Martial Weapons ▼]  │  │
│  │  [Light Crossbow + 20 bolts ▼] [Two Handaxes ▼]       │  │
│  │  [Dungeoneer's Pack ▼] [Explorer's Pack ▼]            │  │
│  │                                                       │  │
│  │  Background (Soldier): Auto-granted                   │  │
│  │  • Insignia of rank, Trophy, Bone dice, Common clothes│  │
│  │  • 10gp                                               │  │
│  │                                                       │  │
│  │  Starting Gold (optional variant): [Use 125gp ▼]      │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  PURCHASE ADDITIONAL GEAR (Starting gold: 35gp)       │  │
│  │                                                       │  │
│  │  [Weapons] [Armor] [Gear] [Tools] [Mounts]            │  │
│  │                                                       │  │
│  │  Shopping Cart:                                       │  │
│  │  • Healer's Kit (5gp)                                 │  │
│  │  • Rope, silk (10gp)                                  │  │
│  │  • Torch x10 (1gp)                                    │  │
│  │  Remaining: 19gp                                      │  │
│  │                                                       │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  FINAL CHARACTER REVIEW                               │  │
│  │                                                       │  │
│  │  ┌─────────────┐  Thorin Ironbeard                    │  │
│  │  │   [IMG]     │  High Elf Fighter 3 (Champion)       │  │
│  │  │             │  Soldier background                  │  │
│  │  │             │                                       │  │
│  │  │  HP: 28/28  │  STR 8  DEX 17  CON 14               │  │
│  │  │  AC: 17     │  INT 14  WIS 10  CHA 12              │  │
│  │  │  Speed: 30  │                                       │  │
│  │  └─────────────┘  [View Full Sheet] [Export PDF]      │  │
│  │                                                       │  │
│  │  ⚠️ Warnings:                                         │  │
│  │  • Low Strength for Fighter (consider Dex build)      │  │
│  │  • No healing potions purchased                       │  │
│  │                                                       │  │
│  │  ✓ Validations Passed:                                │  │
│  │  • All required choices made                          │  │
│  │  • Equipment weight: 45/150 lbs                       │  │
│  │  • Spell slots calculated correctly                   │  │
│  └───────────────────────────────────────────────────────┘  │
│                                                              │
│  [Save Draft]  [← Back]  [FINALIZE CHARACTER →]             │
└─────────────────────────────────────────────────────────────┘

Final Actions:

    Save Draft: Stores partial data, returns to lobby
    Finalize: Validates all, creates character, joins campaign, redirects to Dashboard

🔄 State Management During Creation
plain
Copy

WIZARD STATE (Frontend)
├── step: 1-7 (current step)
├── campaign_id: "uuid" (immutable)
├── character_data: {
│   ├── name: "Thorin"
│   ├── race: { id: "high_elf", ... }
│   ├── classes: [{ class: "fighter", level: 3, subclass: "champion" }]
│   ├── ability_scores: { str: 8, dex: 17, ... }
│   ├── background: { id: "soldier", ... }
│   ├── skills: ["athletics", "intimidation", "history", "survival"]
│   ├── spells: { cantrips: ["fire_bolt"], level_1: ["shield", "magic_missile"] }
│   ├── equipment: [...],
│   └── choices: { fighting_style: "defense", ... }
└── validation_status: { step_1: true, step_2: true, ... }

AUTO-SAVE (Every 30s or on step change)
POST /api/characters/draft
→ Saves to character_drafts table (JSONB)
→ Returns draft_id for recovery

FINALIZE
POST /api/characters
→ Validates entire object against rules engine
→ Inserts to characters table (normalized)
→ Creates related records (spells, equipment, features)
→ WebSocket broadcast: "new_player_joined"
→ Redirects to /dashboard/{character_id}

🎯 Key Backend Challenges for Cursor
Validation Engine:

    "Create a validation service that checks character builds against D&D 5e rules. It should validate: ability score methods (standard array sums to 27, point buy max 27 points), skill proficiency limits (class + background + race can't overlap without replacement), spell selections (known vs prepared, level restrictions, subclass restrictions), and equipment weight limits. Return detailed error messages for each violation."

Draft State Management:

    "Implement a draft auto-save system. Create a character_drafts table with user_id, campaign_id, draft_data (JSONB), updated_at. Endpoint POST /characters/draft saves partial data. On character creation page load, check for existing draft and offer resume. Clean up drafts older than 30 days with background task."

Race/Class Data Structure:

    "Design a flexible data model for races and classes that supports: ability score bonuses (flat, choice of 2, floating +1), subraces that modify base traits, class features at specific levels with choices (fighting styles, subclasses), and spellcasting progression tables. Use JSONB for trait descriptions but normalized tables for mechanical effects."

Equipment Starting Packages:

    "Model starting equipment as decision trees. Fighter gives choice A OR B, then C OR D, etc. Some choices grant gold alternatives. Calculate total starting wealth if sold. Validate that selected equipment doesn't exceed carrying capacity (Str × 15)."