import type { EquipmentOption } from "../../types/rules";
import type { WizardStepProps } from "../../types/wizard";
import { ChoiceCard, StepErrors, StepHeading } from "./ui";

function OptionGroup({
  legend,
  options,
  value,
  onChange,
}: {
  legend: string;
  options: EquipmentOption[];
  value: string | null | undefined;
  onChange: (letter: string) => void;
}) {
  return (
    <fieldset className="mb-5">
      <legend className="font-medium mb-2">{legend}</legend>
      {options.length === 0 ? (
        <p className="text-sm text-stone-600">No equipment options are listed.</p>
      ) : (
        <div className="grid gap-2">
          {options.map((o) => (
            <ChoiceCard key={o.letter} selected={value === o.letter} onClick={() => onChange(o.letter)} title={`Option ${o.letter}`}>
              {o.text}
            </ChoiceCard>
          ))}
        </div>
      )}
    </fieldset>
  );
}

export default function EquipmentStep({ state, update, reference, errors }: WizardStepProps) {
  const cls = reference.classes.find((c) => c.key === state.class_key);
  const bg = reference.backgrounds.find((b) => b.key === state.background_key);
  const l1 = state.level_1_choices ?? {};
  const set = (patch: Partial<typeof l1>) => update({ level_1_choices: { ...l1, ...patch } });

  return (
    <div>
      <StepHeading title="Equipment">Choose a starting equipment option for your class and your background.</StepHeading>
      <StepErrors errors={errors} />
      {!cls || !bg ? (
        <p className="text-sm text-stone-600">Choose a class (step 1) and a background (step 2) first.</p>
      ) : (
        <>
          <OptionGroup legend={`${cls.name} equipment`} options={cls.equipment_options} value={l1.class_equipment}
            onChange={(l) => set({ class_equipment: l })} />
          <OptionGroup legend={`${bg.name} equipment`} options={bg.equipment_options} value={l1.background_equipment}
            onChange={(l) => set({ background_equipment: l })} />
        </>
      )}
    </div>
  );
}
