import type { Ability, SpeciesOptionEntry } from "../../types/rules";
import type { WizardStepProps } from "../../types/wizard";
import { SKILL_NAMES } from "../../types/wizard";
import { ChoiceCard, SelectField, SrdNote, StepErrors, StepHeading } from "./ui";

const ABILITY_LABELS: Record<string, string> = { int: "Intelligence", wis: "Wisdom", cha: "Charisma" };

export default function SpeciesStep({ state, update, reference, errors }: WizardStepProps) {
  const { species, feats, options } = reference;
  const sp = species.find((s) => s.key === state.species_key);
  const choices = state.species_choices ?? {};
  const so = options.species ?? {};
  const tableEntry = sp ? so.SPECIES_OPTIONS?.[sp.name] : undefined;
  const field = tableEntry?.[0] ?? null;
  const table: Record<string, SpeciesOptionEntry> = tableEntry?.[1] ?? {};
  const chosen = field ? (choices as Record<string, string | null | undefined>)[field] : null;
  const chosenEntry = chosen ? table[chosen] : undefined;
  const isHuman = sp?.name === "Human";
  const spellAbilities = options.class_options?.SPELLCASTING_ABILITIES ?? ["int", "wis", "cha"];
  const setChoices = (patch: typeof choices) => update({ species_choices: { ...choices, ...patch } });

  const pick = (key: string) => {
    if (key !== state.species_key) update({ species_key: key, species_choices: {} });
  };

  return (
    <div>
      <StepHeading title="Species" />
      <StepErrors errors={errors} />

      <div className="grid grid-cols-2 sm:grid-cols-3 gap-2 mb-6" role="group" aria-label="Species">
        {species.map((s) => (
          <ChoiceCard key={s.key} selected={s.key === state.species_key} onClick={() => pick(s.key)} title={s.name}>
            {s.size ?? ""}
            {s.speed ? ` · Speed ${s.speed} ft` : ""}
          </ChoiceCard>
        ))}
      </div>

      {sp && (
        <section className="rounded border border-stone-300 bg-white p-3">
          <h3 className="font-medium mb-2">{sp.name}</h3>

          {field && (
            <SelectField
              label={field.charAt(0).toUpperCase() + field.slice(1)}
              value={chosen}
              onChange={(v) => setChoices({ [field]: v } as typeof choices)}
              options={Object.entries(table).map(([k, e]) => ({ value: k, label: e.name }))}
              hint={chosenEntry && <p className="text-xs text-stone-600 mt-1">{chosenEntry.text}</p>}
            />
          )}

          {chosenEntry && chosenEntry.spells.length > 0 && (
            <SelectField
              label="Spellcasting ability for lineage spells"
              value={choices.spellcasting_ability}
              onChange={(v) => setChoices({ spellcasting_ability: v as Ability | null })}
              options={spellAbilities.map((a) => ({ value: a, label: ABILITY_LABELS[a] ?? a }))}
            />
          )}

          {isHuman && (
            <>
              <SelectField
                label="Size"
                value={choices.size}
                onChange={(v) => setChoices({ size: v })}
                options={(so.HUMAN_SIZES ?? []).map((s) => ({ value: s, label: s }))}
              />
              <SelectField
                label="Skillful: one skill"
                value={choices.skill}
                onChange={(v) => setChoices({ skill: v })}
                options={SKILL_NAMES.map((s) => ({ value: s, label: s }))}
                hint={so.HUMAN_SKILLFUL && <p className="text-xs text-stone-600 mt-1">{so.HUMAN_SKILLFUL}</p>}
              />
              <SelectField
                label="Versatile: origin feat"
                value={choices.origin_feat}
                onChange={(v) => setChoices({ origin_feat: v })}
                options={feats.filter((f) => f.type === "origin").map((f) => ({ value: f.key, label: f.name }))}
                hint={
                  <>
                    {so.HUMAN_VERSATILE && <p className="text-xs text-stone-600 mt-1">{so.HUMAN_VERSATILE}</p>}
                    <SrdNote />
                  </>
                }
              />
            </>
          )}

          {sp.traits.length > 0 && (
            <details className="mt-3 text-sm">
              <summary className="cursor-pointer min-h-11 flex items-center">Traits ({sp.traits.length})</summary>
              <ul className="space-y-2 mt-1">
                {sp.traits.map((t) => (
                  <li key={t.name}>
                    <span className="font-medium">{t.name}.</span> <span className="text-stone-600">{t.text}</span>
                  </li>
                ))}
              </ul>
            </details>
          )}
        </section>
      )}
    </div>
  );
}
