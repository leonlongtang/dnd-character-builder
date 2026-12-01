import type { WizardStepDef } from "../../types/wizard";
import AbilityScoresStep from "./AbilityScoresStep";
import BackgroundStep from "./BackgroundStep";
import ClassStep from "./ClassStep";
import DetailsStep from "./DetailsStep";
import EquipmentStep from "./EquipmentStep";
import LevelChoicesStep from "./LevelChoicesStep";
import ReviewStep from "./ReviewStep";
import SpeciesStep from "./SpeciesStep";
import SpellsStep from "./SpellsStep";
import { STEP_TITLES } from "./stepTitles";

/**
 * All 9 steps, in order. A later ticket replaces its own step file and leaves this list alone.
 * Built: Class, Background, Species, Review. The rest render a placeholder.
 */
const COMPONENTS = [
  ["class", ClassStep],
  ["background", BackgroundStep],
  ["species", SpeciesStep],
  ["abilities", AbilityScoresStep],
  ["levels", LevelChoicesStep],
  ["spells", SpellsStep],
  ["equipment", EquipmentStep],
  ["details", DetailsStep],
  ["review", ReviewStep],
] as const;

export const WIZARD_STEPS: WizardStepDef[] = COMPONENTS.map(([id, Component], i) => ({
  id,
  number: i + 1,
  title: STEP_TITLES[i],
  Component,
}));
