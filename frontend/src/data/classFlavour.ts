import type { LucideIcon } from "lucide-react";
import {
  Axe,
  Crosshair,
  GraduationCap,
  HandFist,
  HandHeart,
  Leaf,
  Music,
  Shield,
  Skull,
  Sparkles,
  Sword,
  VenetianMask,
  Wand2,
} from "lucide-react";

/**
 * Newcomer-facing copy for the 12 base classes. Original text written for people who have
 * never played; do not paste PHB or SRD wording here. The owner edits the copy.
 */
export interface ClassFlavour {
  /** One short line under the class name. */
  tagline: string;
  /** "What it's like to play" paragraph. */
  flavour: string;
  /** "Pick this if you like..." line. */
  pickIf: string;
  /** Plain-words tag: what the class does in a fight. */
  role: string;
  /** Plain-words tag: how hard it is to learn. */
  difficulty: string;
  /** Plain-words tag: the ability score that matters most. */
  mainStat: string;
  /** Dark per-class colour for the image fallback. White text on it reaches 4.5:1. */
  colour: string;
}

/** Keyed by short class key (the class key without `srd-2024_`). */
export const CLASS_FLAVOUR = {
  barbarian: {
    tagline: "Hit hard, shrug off the pain.",
    flavour:
      "You are the one who charges in first. When the fight starts you fly into a rage that makes you tougher and your blows heavier, and enemies tend to find you far harder to bring down than you look. There is very little to juggle: pick a target, swing, and keep swinging. You have no magic to track and few choices mid-fight, which leaves you free to enjoy the chaos and to be the wall your friends stand behind.",
    pickIf: "You like simple, powerful action and being the toughest person in the room.",
    role: "Fights up close",
    difficulty: "Easy to learn",
    mainStat: "Main stat: Strength",
    colour: "#8a2c1c",
  },
  bard: {
    tagline: "Charm, music and a little magic.",
    flavour:
      "You get by on talent and nerve. Your songs and stories nudge allies to do better, rattle enemies, and now and then bend the world with a spell. Away from the fighting you are the group's talker: the one who sweet-talks the guard, haggles with the merchant, or bluffs the duke. You know a bit of everything, which makes you handy in almost any situation, though you will want to think about what your party needs at each moment.",
    pickIf: "You like being the face of the party, helping friends shine, and having a trick for every occasion.",
    role: "Supports the team",
    difficulty: "Medium",
    mainStat: "Main stat: Charisma",
    colour: "#7a2a62",
  },
  cleric: {
    tagline: "A champion of the gods who heals and protects.",
    flavour:
      "Your power is lent to you by a god or a cause you believe in. You can mend wounds, ward your friends, and call down holy force on whoever stands against you, all while wearing sturdy armour and staying in the thick of things. You are the party's safety net, but you are no pushover. Which god you serve changes how you play, from a quiet healer to a loud battle priest.",
    pickIf: "You like keeping your friends alive and still want to hold your own in a scrap.",
    role: "Heals and supports",
    difficulty: "Medium",
    mainStat: "Main stat: Wisdom",
    colour: "#6b5a12",
  },
  druid: {
    tagline: "Nature's voice, with claws when needed.",
    flavour:
      "You draw on the wild: storms, thorns, beasts and old growth. You can heal, call up plants and weather, and even take the shape of an animal, so a single turn might see you as a bear in front of the party and a bird above it the next. There is a lot you can do, which is exciting and also means you have choices to weigh. Players who enjoy a toolbox and a bit of planning get a lot out of the druid.",
    pickIf: "You like nature, shapeshifting and having more than one way to solve a problem.",
    role: "Magic and transformation",
    difficulty: "Harder to learn",
    mainStat: "Main stat: Wisdom",
    colour: "#2f5d2a",
  },
  fighter: {
    tagline: "A trained warrior who is good with anything sharp.",
    flavour:
      "You are the master of the fight. You pick up any weapon, wear the heaviest armour, and out-last nearly everyone. You can strike several times in a turn and shake off a bad moment with a burst of second wind. Your options stay refreshingly plain, and as you grow you can become a hulking tank, a precise archer or a duelist with a quick blade. It is the friendliest way to learn how the game works.",
    pickIf: "You want a clear, dependable character and the freedom to shape how they fight.",
    role: "Fights up close or at range",
    difficulty: "Easy to learn",
    mainStat: "Main stat: Strength or Dexterity",
    colour: "#7a3b12",
  },
  monk: {
    tagline: "Fast fists and a calm mind.",
    flavour:
      "You need no sword. Years of training have turned your body into the weapon, and you dart around the battlefield landing a flurry of quick strikes, leaping gaps, and slipping out of danger. You gather a pool of inner energy that you spend on special moves, so you are always deciding which trick fits the moment. You are quick and slippery rather than heavily armoured, so you win by staying mobile.",
    pickIf: "You like speed, acrobatics and a character built around skill rather than gear.",
    role: "Fast close-range fighter",
    difficulty: "Medium",
    mainStat: "Main stat: Dexterity and Wisdom",
    colour: "#14606b",
  },
  paladin: {
    tagline: "A sworn knight with holy power.",
    flavour:
      "You have made a vow, and it gives you strength. In armour with a weapon in hand you fight like a front-line warrior, then add a flash of divine power when it counts, smiting a foe with radiant force or laying hands on an ally to heal them. Your presence also protects the people near you. You take the big moral stands in the story too, which is a fun challenge for anyone who likes to play a hero.",
    pickIf: "You like being a noble champion who can hit hard and look after others.",
    role: "Fights up close and protects",
    difficulty: "Medium",
    mainStat: "Main stat: Strength and Charisma",
    colour: "#2a4f8f",
  },
  ranger: {
    tagline: "A hunter and scout of the wilds.",
    flavour:
      "You are at home far from towns. You track what others lose, move quietly, and strike from a distance with a bow or at close quarters with a pair of blades. A touch of nature magic helps you hunt and find your way. You often single out one enemy and focus on it, and you are the person who knows which way is safe when the party is in unfamiliar land. It is a solid pick if you like a clear job and a good-looking outdoor kit.",
    pickIf: "You like bows, tracking, and being the expert in the wilderness.",
    role: "Fights at range and scouts",
    difficulty: "Medium",
    mainStat: "Main stat: Dexterity and Wisdom",
    colour: "#2c5a3e",
  },
  rogue: {
    tagline: "Sneaky, sharp and good at being unseen.",
    flavour:
      "You do things quietly. You pick locks, slip past guards, spot traps and hit enemies where they are not looking, for a lot of damage in a single strike. You are better at skills than almost anyone, so you often get to be the hero of the scene when the party hits a locked door or a tricky conversation. You are not built to trade blows for long, so you win through cleverness, timing and good positioning.",
    pickIf: "You like sneaking, scheming and doing a great deal with one well-placed strike.",
    role: "Sneaky, big single hits",
    difficulty: "Easy to learn",
    mainStat: "Main stat: Dexterity",
    colour: "#44505c",
  },
  sorcerer: {
    tagline: "Magic runs in your blood.",
    flavour:
      "You did not study magic; you were born with it. Spells burst out of you with raw force, and you can twist them as you cast, making them stronger, farther or harder to resist. You know fewer spells than a wizard but handle each one with real flair. You are a little fragile, so you rely on your friends to keep enemies off you while you light up the battlefield. Where your power comes from shapes how it looks and feels.",
    pickIf: "You like big, flashy magic and being a natural at it, with a short list to remember.",
    role: "Casts damaging spells",
    difficulty: "Medium",
    mainStat: "Main stat: Charisma",
    colour: "#8a2a3d",
  },
  warlock: {
    tagline: "You made a deal with something powerful.",
    flavour:
      "Something strange and mighty has given you power in return for your loyalty. Maybe it is a fiend, a fey lord or an ancient thing from beyond the stars. You cast fewer spells than other casters, but they are strong and you get them back after a short rest. A steady blast of force is always available when you run dry. Your patron is a ready-made story hook, so you have a built-in reason to chase adventure.",
    pickIf: "You like dark bargains, mysterious powers and a character with a secret.",
    role: "Casts spells and blasts foes",
    difficulty: "Medium",
    mainStat: "Main stat: Charisma",
    colour: "#4b2e83",
  },
  wizard: {
    tagline: "A scholar who bends the rules of reality.",
    flavour:
      "You studied magic like others study a craft, and your spellbook shows it. You can learn more spells than anyone, so you have an answer for nearly any problem if you prepare the right ones each day. In return you are fragile and must plan: what to bring, when to cast, and how to stay behind your friends. When it goes well you feel like the cleverest person at the table, which is a fine feeling.",
    pickIf: "You like planning ahead, collecting options and solving problems with brains.",
    role: "Casts a huge range of spells",
    difficulty: "Harder to learn",
    mainStat: "Main stat: Intelligence",
    colour: "#1f3f8f",
  },
} as const satisfies Record<string, ClassFlavour>;

export type ClassKey = keyof typeof CLASS_FLAVOUR;

/** Class index (e.g. "barbarian") -> icon for the card header */
export const CLASS_ICONS: Record<string, LucideIcon> = {
  barbarian: Axe,
  bard: Music,
  cleric: HandHeart,
  druid: Leaf,
  fighter: Sword,
  monk: HandFist,
  paladin: Shield,
  ranger: Crosshair,
  rogue: VenetianMask,
  sorcerer: Sparkles,
  warlock: Skull,
  wizard: GraduationCap,
};

/** "srd-2024_rogue" -> "rogue". Keys without the prefix pass through (lowercased). */
export function shortKey(key: string): string {
  return key.toLowerCase().replace(/^srd-2024_/, "");
}

/** Image path for a class or subclass key, e.g. "srd-2024_thief" -> "/classes/thief.webp". */
export function classImagePath(key: string): string {
  return `/classes/${shortKey(key)}.webp`;
}

export function getClassIcon(classIndex: string | undefined): LucideIcon {
  if (!classIndex) return Wand2;
  return CLASS_ICONS[shortKey(classIndex.replace(/^.*:/, ""))] ?? Wand2;
}
