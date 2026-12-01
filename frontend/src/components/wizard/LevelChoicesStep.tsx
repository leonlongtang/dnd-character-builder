import type { WizardStepProps } from "../../types/wizard";
import PlaceholderStep from "./PlaceholderStep";

export default function LevelChoicesStep({ errors, state }: WizardStepProps) {
  const extra = state.levels?.length ?? 0;
  return (
    <PlaceholderStep title="Level choices" errors={errors}>
      {extra === 0
        ? "Only needed when the starting level is above 1."
        : `Choices for levels 2 to ${extra + 1} come in a later ticket.`}
    </PlaceholderStep>
  );
}
