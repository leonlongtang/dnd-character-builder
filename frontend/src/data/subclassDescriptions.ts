/**
 * Curated "how it feels" for each D&D 5e SRD subclass.
 * Official description (desc) comes from the API; this adds a short play-style blurb.
 */
export const SUBCLASS_FEEL: Record<string, string> = {
  berserker:
    "Pure offense. You trade exhaustion for extra attacks and terrify enemies. Simple and brutal.",
  champion:
    "No frills, just crits. You hit often and crit on 19–20. Straightforward and reliable.",
  devotion:
    "The classic paladin: radiant damage, immunity to charm, and a clear moral focus. Heroic and tanky.",
  draconic:
    "Your magic is tied to a dragon type. Extra HP, elemental damage, and eventually wings. The iconic sorcerer.",
  evocation:
    "Blast things without hurting friends. You sculpt spells and hit harder with damage. The artillery wizard.",
  fiend:
    "Power from a fiend. Temp HP on kills, dark one’s blessing, and fire. High risk, high reward.",
  hunter:
    "Ranger at its core: extra attack options, defensive tricks, and strong single-target damage.",
  land:
    "Druid with a terrain theme and more spell slots back on short rest. Flexible and nature-focused.",
  life:
    "The healer. Your healing spells are stronger and you keep the party standing. Reliable support.",
  lore:
    "More skills, more spells from any list, and cutting words. The ultimate skill-and-knowledge bard.",
  "open-hand":
    "Stunning Strike, quivering palm, and control over knockback. The classic martial-arts monk.",
  thief:
    "Fast hands, second-story work, and use magic device. The classic skill-and-cunning rogue.",
};

/** SRD subclass indices (from dnd5eapi.co). Used to fetch all subclass details once. */
export const SRD_SUBCLASS_INDICES = [
  "berserker",
  "champion",
  "devotion",
  "draconic",
  "evocation",
  "fiend",
  "hunter",
  "land",
  "life",
  "lore",
  "open-hand",
  "thief",
] as const;
