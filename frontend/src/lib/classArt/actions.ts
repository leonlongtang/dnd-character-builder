import type { ClassKey } from "../../data/classFlavour";

/** Button label for each class's signature move. Kept apart from scenes.ts, which only loads with the animation. */
export const CLASS_ACTIONS: Record<ClassKey, string> = {
  barbarian: "Roar",
  bard: "Play a chord",
  cleric: "Call the light",
  druid: "Stir the forest",
  fighter: "Loose the volley",
  monk: "Flying kick",
  paladin: "Smite",
  ranger: "Loose an arrow",
  rogue: "Vanish",
  sorcerer: "Set it alight",
  warlock: "Wake the patron",
  wizard: "Cast a spell",
};
