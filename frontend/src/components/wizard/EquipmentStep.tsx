import type { WizardStepProps } from "../../types/wizard";
import PlaceholderStep from "./PlaceholderStep";

export default function EquipmentStep({ state, update, errors }: WizardStepProps) {
  const fillDefaults = () =>
    update({ level_1_choices: { ...(state.level_1_choices ?? {}), class_equipment: "A", background_equipment: "A" } });
  return (
    <PlaceholderStep title="Equipment" errors={errors} onTempDefaults={fillDefaults}>
      Equipment options for the class and background come in a later ticket. Temporary defaults pick option A for both.
    </PlaceholderStep>
  );
}
