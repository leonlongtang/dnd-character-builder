/** Wizard state for 7-step character creation */

export interface WizardState {
  // Step 1
  name: string;
  concept: string;
  partyRole: string;
  // Step 2
  raceIndex: string;
  subraceIndex: string | null;
  // Step 3
  classIndex: string;
  subclassIndex: string | null;
  level: number;
  // Step 4
  abilityScores: Record<string, number>;
  // Step 5
  backgroundIndex: string;
  skillProficiencies: string[];
  // Step 6 (spells - simplified for MVP)
  // Step 7 - starting_equipment_choices from class
  startingEquipmentChoices: Record<string, unknown>;
}

export const defaultWizardState: WizardState = {
  name: "",
  concept: "",
  partyRole: "",
  raceIndex: "",
  subraceIndex: null,
  classIndex: "",
  subclassIndex: null,
  level: 1,
  abilityScores: {},
  backgroundIndex: "",
  skillProficiencies: [],
  startingEquipmentChoices: {},
};

export const STANDARD_ARRAY = [15, 14, 13, 12, 10, 8];
export const ABILITY_KEYS = ["str", "dex", "con", "int", "wis", "cha"] as const;
