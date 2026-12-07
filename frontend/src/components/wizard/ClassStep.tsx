import type { LevelChoices } from "../../types/rules";
import type { WizardStepProps } from "../../types/wizard";
import { shortKey } from "../../data/classFlavour";
import { ChoiceCard, MultiPick, SelectField, SrdNote, StepErrors, StepHeading } from "./ui";

const LEVELS = Array.from({ length: 20 }, (_, i) => i + 1);

/** Level entries 2..level, keeping what was already chosen for those levels. */
function levelEntries(level: number, old: LevelChoices[] | null | undefined): LevelChoices[] {
  return Array.from({ length: level - 1 }, (_, i) => old?.find((l) => l.level === i + 2) ?? { level: i + 2 });
}

export default function ClassStep({ state, update, reference, errors }: WizardStepProps) {
  const { classes, feats, options } = reference;
  const cls = classes.find((c) => c.key === state.class_key);
  const level = 1 + (state.levels?.length ?? 0);
  const l1 = state.level_1_choices ?? {};
  const co = options.class_options ?? {};
  const subclassLevel = co.SUBCLASS_LEVEL ?? 3;

  const pickClass = (key: string) => {
    if (key === state.class_key) return;
    // Everything below depends on the class, so start it over.
    update({
      class_key: key,
      subclass_key: null,
      levels: levelEntries(level, null),
      level_1_choices: {
        ...l1,
        skills: [],
        class_options: {},
        fighting_style: null,
        cantrips: [],
        prepared_spells: [],
        spellbook: [],
        class_equipment: null,
      },
    });
  };

  const setLevel = (n: number) => {
    const levels = levelEntries(n, state.levels);
    update({
      levels,
      subclass_key: n >= subclassLevel ? state.subclass_key : null,
    });
  };

  const setSubclass = (key: string | null) => {
    const levels = (state.levels ?? []).map((l) => (l.level === subclassLevel ? { ...l, subclass: key } : l));
    update({ subclass_key: key, levels });
  };

  const setL1 = (patch: NonNullable<typeof state.level_1_choices>) => update({ level_1_choices: { ...l1, ...patch } });
  const setClassOption = (patch: NonNullable<typeof l1.class_options>) =>
    setL1({ class_options: { ...(l1.class_options ?? {}), ...patch } });

  const fightingStyles = feats.filter((f) => f.type === "fighting_style");
  const label = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);

  return (
    <div>
      <StepHeading title="Class" />
      <StepErrors errors={errors} />

      <div className="grid grid-cols-2 sm:grid-cols-3 gap-2 mb-6" role="group" aria-label="Class">
        {classes.map((c) => (
          <div key={c.key} className="flex flex-col gap-1">
            <ChoiceCard selected={c.key === state.class_key} onClick={() => pickClass(c.key)} title={c.name}>
              Hit die d{c.hit_die ?? "?"}
              {c.spellcasting_ability ? " · Spellcaster" : ""}
            </ChoiceCard>
            {/* Sibling of the card, not inside it: a link can't nest in a button, and clicking it must not select. */}
            <a
              href={`/classes/${shortKey(c.key)}`}
              target="_blank"
              rel="noopener"
              className="text-xs text-accent underline px-1 py-2 focus:outline-none focus-visible:ring-2 focus-visible:ring-accent rounded"
            >
              What's this class like?<span className="sr-only"> (opens in new tab)</span>
            </a>
          </div>
        ))}
      </div>

      <SelectField
        label="Starting level"
        value={String(level)}
        placeholder="Level 1"
        onChange={(v) => setLevel(v ? Number(v) : 1)}
        options={LEVELS.map((n) => ({ value: String(n), label: `Level ${n}` }))}
        hint={level > 1 ? <p className="text-xs text-mute mt-1">Levels 2 to {level} get their choices in the Level choices step.</p> : undefined}
      />
      {cls && (
        <>
          {cls.skill_choice && (
            <MultiPick
              label="Class skills"
              options={cls.skill_choice.options}
              count={cls.skill_choice.count}
              selected={l1.skills ?? []}
              onChange={(skills) => setL1({ skills })}
            />
          )}

          {cls.name === co.DIVINE_ORDER_CLASS && (
            <SelectField
              label="Divine Order"
              value={l1.class_options?.divine_order}
              onChange={(v) => setClassOption({ divine_order: v })}
              options={(co.DIVINE_ORDERS ?? []).map((o) => ({ value: o, label: label(o) }))}
            />
          )}
          {cls.name === co.PRIMAL_ORDER_CLASS && (
            <SelectField
              label="Primal Order"
              value={l1.class_options?.primal_order}
              onChange={(v) => setClassOption({ primal_order: v })}
              options={(co.PRIMAL_ORDERS ?? []).map((o) => ({ value: o, label: label(o) }))}
            />
          )}
          {(co.FIGHTING_STYLE_CLASSES ?? []).includes(cls.name) && (
            <SelectField
              label="Fighting Style"
              value={l1.fighting_style}
              onChange={(v) => setL1({ fighting_style: v })}
              options={fightingStyles.map((f) => ({ value: f.key, label: f.name }))}
              hint={<SrdNote />}
            />
          )}

          {level >= subclassLevel && (
            <SelectField
              label="Subclass"
              value={state.subclass_key}
              onChange={setSubclass}
              options={(cls.subclasses ?? []).map((s) => ({ value: s.key, label: s.source ? `${s.name} (${s.source})` : s.name }))}
              hint={<SrdNote />}
            />
          )}
        </>
      )}
    </div>
  );
}
