import type { WizardStepProps } from "../../types/wizard";
import PlaceholderStep from "./PlaceholderStep";

export default function SpellsStep({ errors }: WizardStepProps) {
  return (
    <PlaceholderStep title="Spells" errors={errors}>
      Cantrips and spells for casters come in a later ticket.
    </PlaceholderStep>
  );
}
