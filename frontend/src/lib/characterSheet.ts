/**
 * Character sheet utilities: ability modifiers, proficiency bonus, skill-to-ability
 * mapping, and skill modifier calculation. Used by CharacterDetailPage for the sheet view.
 */

/** Ability modifier from score: floor((score - 10) / 2). */
export function abilityModifier(score: number): number {
  return Math.floor((score - 10) / 2);
}

/** Proficiency bonus for level 1–20: 2 + floor((level - 1) / 4). */
export function proficiencyBonus(level: number): number {
  return 2 + Math.floor((level - 1) / 4);
}

/**
 * Max HP by D&D 5e rules: level 1 = max(1, hitDie + conMod);
 * levels 2+ add max(1, floor(hitDie/2) + 1 + conMod) per level.
 * hitDie is the die size (e.g. 6 for d6, 8 for d8).
 */
export function maxHpByRules(level: number, hitDie: number, conMod: number): number {
  const first = Math.max(1, hitDie + conMod);
  if (level <= 1) return first;
  const gain = Math.max(1, Math.floor(hitDie / 2) + 1 + conMod);
  return first + (level - 1) * gain;
}

/**
 * SRD skill index -> ability index (str, dex, con, int, wis, cha).
 * CON has no skills in 5e; only STR has one (athletics).
 */
export const SKILL_TO_ABILITY: Record<string, string> = {
  athletics: "str",
  acrobatics: "dex",
  "sleight-of-hand": "dex",
  stealth: "dex",
  arcana: "int",
  history: "int",
  investigation: "int",
  nature: "int",
  religion: "int",
  "animal-handling": "wis",
  insight: "wis",
  medicine: "wis",
  perception: "wis",
  survival: "wis",
  deception: "cha",
  intimidation: "cha",
  performance: "cha",
  persuasion: "cha",
};

/**
 * Skill indices in display order: STR (1), DEX (3), INT (5), WIS (5), CHA (4).
 * Matches the spec order for the skill checks block.
 */
export const ORDERED_SKILL_INDICES: string[] = [
  "athletics", // STR
  "acrobatics", // DEX
  "sleight-of-hand",
  "stealth",
  "arcana", // INT
  "history",
  "investigation",
  "nature",
  "religion",
  "animal-handling", // WIS
  "insight",
  "medicine",
  "perception",
  "survival",
  "deception", // CHA
  "intimidation",
  "performance",
  "persuasion",
];

/**
 * Skill modifier = ability modifier + (proficiency bonus if proficient, else 0).
 */
export function getSkillModifier(
  abilityScores: Record<string, number>,
  skillIndex: string,
  skillProficiencies: string[],
  level: number
): number {
  const abilityKey = SKILL_TO_ABILITY[skillIndex];
  if (!abilityKey) return 0;
  const score = abilityScores[abilityKey] ?? 10;
  const mod = abilityModifier(score);
  const proficient = skillProficiencies.includes(skillIndex);
  const profBonus = proficient ? proficiencyBonus(level) : 0;
  return mod + profBonus;
}

export const ABILITY_KEYS = ["str", "dex", "con", "int", "wis", "cha"] as const;

export function formatModifier(value: number): string {
  if (value >= 0) return `+${value}`;
  return String(value);
}
