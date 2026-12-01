import type { WizardStepProps } from "../../types/wizard";
import { ABILITY_KEYS } from "../../types/wizard";
import PlaceholderStep from "./PlaceholderStep";

export default function AbilityScoresStep({ state, update, reference, errors }: WizardStepProps) {
  const fillDefaults = () => {
    const array = reference.options.class_options?.STANDARD_ARRAY ?? [15, 14, 13, 12, 10, 8];
    const bg = reference.backgrounds.find((b) => b.key === state.background_key);
    update({
      ability_method: "standard_array",
      base_scores: Object.fromEntries(ABILITY_KEYS.map((a, i) => [a, array[i]])),
      background_bonus: bg ? { [bg.abilities[0]]: 2, [bg.abilities[1]]: 1 } : {},
    });
  };
  return (
    <PlaceholderStep title="Ability Scores" errors={errors} onTempDefaults={fillDefaults}>
      Method and background bonus come in a later ticket. Temporary defaults use the standard array in score order and a +2/+1 bonus.
    </PlaceholderStep>
  );
}
