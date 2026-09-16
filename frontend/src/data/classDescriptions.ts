/**
 * Curated short descriptions and "feel" for each D&D 5e SRD class.
 * Use this to help players choose a class when creating characters.
 */
export interface ClassDescription {
  shortDescription: string;
  feel: string;
}

export const CLASS_DESCRIPTIONS: Record<string, ClassDescription> = {
  barbarian: {
    shortDescription:
      "A fierce warrior who channels primal fury in battle. You’re tough, hit hard, and get stronger when you Rage.",
    feel: "Straightforward and satisfying. You’re the one who runs in first, soaks damage, and hits back harder. Great if you want to keep turns simple and feel powerful without tracking spells.",
  },
  bard: {
    shortDescription:
      "A performer and jack-of-all-trades who uses music, words, and magic to inspire allies, hinder foes, and swing any situation.",
    feel: "Flexible and social. You buff friends, debuff enemies, and still contribute when magic isn’t the answer. Perfect for players who like options and being useful every session.",
  },
  cleric: {
    shortDescription:
      "A servant of a deity who wields divine magic. You heal, protect, and smite in your god’s name, and your domain shapes your playstyle.",
    feel: "The backbone of the party. You keep everyone standing and can still deal damage or control the field. Feels impactful and often essential—great for support-minded players.",
  },
  druid: {
    shortDescription:
      "A guardian of nature who draws on the elements and the wild. You cast spells, shapeshift into beasts, and adapt to any environment.",
    feel: "Versatile and thematic. You’re a full caster who can also turn into a bear. Best for players who love nature, transformation, and having an answer for almost every problem.",
  },
  fighter: {
    shortDescription:
      "A master of martial combat and tactics. You excel with weapons and armor and can specialize in defense, damage, or control of the battlefield.",
    feel: "Reliable and customizable. You hit things, take hits, and get extra attacks and feats. Simple to run but with real depth if you dig into subclasses and tactics.",
  },
  monk: {
    shortDescription:
      "A martial artist who combines strikes, mobility, and ki. You’re fast, unarmored, and use fists and discipline instead of heavy gear.",
    feel: "Mobile and stylish. You dart around the battlefield, stun enemies, and feel like an action hero. Suits players who want a martial class with a distinct, agile flavor.",
  },
  paladin: {
    shortDescription:
      "A holy warrior bound by an oath. You mix martial power with divine magic: smiting evil, healing allies, and standing firm when it matters.",
    feel: "Heroic and decisive. You have big moments—smites, auras, and lay on hands—and a clear identity. Ideal if you want to feel like the moral and mechanical anchor of the group.",
  },
  ranger: {
    shortDescription:
      "A skilled survivor and hunter who blends martial skill with nature magic. You excel in exploration, tracking, and picking off threats from range or up close.",
    feel: "The scout and striker. You handle travel, ambushes, and single-target damage. Fits players who like survival, archery or two-weapon fighting, and a dash of spells.",
  },
  rogue: {
    shortDescription:
      "A specialist in stealth, skills, and precision. You strike from the shadows, disarm traps, and deliver massive damage when the setup is right.",
    feel: "Sneaky and skill-heavy. You’re the one solving puzzles and landing critical hits. Great for players who enjoy positioning, skills, and one big moment per round.",
  },
  sorcerer: {
    shortDescription:
      "A spellcaster whose power comes from inner bloodline or raw talent. You cast fewer spells than a wizard but twist them with Metamagic.",
    feel: "Flexible casting with a personal twist. You customize how spells work (twin, quicken, etc.) and have a clear origin story. Best for players who love casting and customizing it.",
  },
  warlock: {
    shortDescription:
      "A spellcaster who gained power through a pact with a patron. You get fewer spell slots but they come back on a short rest, plus at-will and signature invocations.",
    feel: "Short-rest focused and highly customizable. You pick a patron and invocations that define your style. Suits players who want a caster that feels different every build.",
  },
  wizard: {
    shortDescription:
      "A scholar of magic who learns spells from a spellbook. You have the largest spell list and can prepare different spells each day to suit the situation.",
    feel: "The ultimate toolbox caster. You have an answer for almost everything and get stronger as you find more spells. Ideal for players who love options and planning.",
  },
};
