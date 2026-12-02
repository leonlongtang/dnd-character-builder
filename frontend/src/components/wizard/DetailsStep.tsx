import type { WizardStepProps } from "../../types/wizard";
import PlaceholderStep from "./PlaceholderStep";

export default function DetailsStep({ state, update, errors }: WizardStepProps) {
  const fillDefaults = () =>
    update({ name: state.name || "Temporary Hero", details: { ...(state.details ?? {}), alignment: "Neutral" } });
  return (
    <PlaceholderStep title="Details" errors={errors} onTempDefaults={fillDefaults}>
      Name, alignment, languages and concept come in a later ticket. Temporary defaults set a placeholder name.
    </PlaceholderStep>
  );
}
