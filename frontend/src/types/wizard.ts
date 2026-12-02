/** Wizard types shared by the shell and the step components in src/components/wizard/. */
import type { ComponentType } from "react";
import type { CharacterView, DndOptions, DraftChoices, PreviewResult, RefBackground, RefClass, RefFeat, RefSpecies, RuleError } from "./rules";

export const ABILITY_KEYS = ["str", "dex", "con", "int", "wis", "cha"] as const;
export const ABILITY_NAMES: Record<(typeof ABILITY_KEYS)[number], string> = {
  str: "Strength",
  dex: "Dexterity",
  con: "Constitution",
  int: "Intelligence",
  wis: "Wisdom",
  cha: "Charisma",
};

/** The 18 skills, for pickers where the backend gives no list (Skillful, Skilled). */
export const SKILL_NAMES = [
  "Acrobatics", "Animal Handling", "Arcana", "Athletics", "Deception", "History", "Insight", "Intimidation",
  "Investigation", "Medicine", "Nature", "Perception", "Performance", "Persuasion", "Religion",
  "Sleight of Hand", "Stealth", "Survival",
] as const;

/** Wizard state is the draft shape; it is what preview and the draft endpoints take. */
export type WizardState = DraftChoices;

/** Reference data every step may read. Loaded once by the shell. */
export interface WizardReference {
  classes: RefClass[];
  backgrounds: RefBackground[];
  species: RefSpecies[];
  feats: RefFeat[];
  options: DndOptions;
}

export interface WizardStepProps {
  state: WizardState;
  /** Shallow-merges the patch into the wizard state (top-level keys only). */
  update: (patch: WizardState) => void;
  reference: WizardReference;
  /** Errors from preview whose `path` belongs to this step. */
  errors: RuleError[];
  /** Latest preview result, or null before the first one returns. */
  preview: PreviewResult | null;
  previewing: boolean;
  campaignId: string;
  /** Jump to a step by number (1-9). */
  goToStep: (step: number) => void;
  /** The character once Create succeeded; lives in the shell so Back then Review cannot create twice. */
  created: CharacterView | null;
  /** Call before Create: stops draft autosave. */
  beginCreate: () => void;
  /** Call after Create: `true` on success (autosave stays off), `false` on failure (autosave resumes). */
  endCreate: (character: CharacterView | null) => void;
}

export interface WizardStepDef {
  id: string;
  number: number;
  title: string;
  Component: ComponentType<WizardStepProps>;
}
