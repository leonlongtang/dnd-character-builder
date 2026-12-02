import type { WizardStepProps } from "../../types/wizard";
import { MultiPick, SelectField, StepErrors, StepHeading } from "./ui";

export default function DetailsStep({ state, update, reference, errors }: WizardStepProps) {
  const misc = reference.options.misc ?? {};
  const alignments = misc.ALIGNMENTS ?? [];
  const standard = misc.STANDARD_LANGUAGES ?? [];
  const extra = misc.EXTRA_LANGUAGE_COUNT ?? 2;
  const details = state.details ?? {};
  const setDetails = (patch: Partial<typeof details>) => update({ details: { ...details, ...patch } });

  // Common is always known; the player picks `extra` more.
  const picked = (details.languages ?? []).filter((l) => l !== "Common");
  const choices = standard.filter((l) => l !== "Common");

  return (
    <div>
      <StepHeading title="Details">Name your character and fill in the rest of who they are.</StepHeading>
      <StepErrors errors={errors} />

      <label className="block mb-3">
        <span className="block text-sm font-medium mb-1">Name</span>
        <input
          type="text"
          value={state.name ?? ""}
          onChange={(e) => update({ name: e.target.value })}
          maxLength={80}
          className="w-full sm:w-80 min-h-11 border border-stone-400 rounded px-2 bg-white"
        />
      </label>

      <SelectField
        label="Alignment"
        value={details.alignment}
        onChange={(v) => setDetails({ alignment: v })}
        options={alignments.map((a) => ({ value: a, label: a }))}
      />

      <p className="text-sm mb-1">Common is always known.</p>
      <MultiPick
        label="Languages"
        options={choices}
        selected={picked}
        count={extra}
        onChange={(next) => setDetails({ languages: ["Common", ...next] })}
      />

      <label className="block mb-3">
        <span className="block text-sm font-medium mb-1">Concept</span>
        <textarea
          value={details.concept ?? ""}
          onChange={(e) => setDetails({ concept: e.target.value })}
          rows={3}
          maxLength={500}
          className="w-full sm:w-96 border border-stone-400 rounded px-2 py-1 bg-white"
        />
      </label>
    </div>
  );
}
