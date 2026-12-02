import { useState } from "react";
import LevelChoicesForm, { pendingForLevel } from "../LevelChoicesForm";
import type { LevelChoices } from "../../types/rules";
import type { WizardStepProps } from "../../types/wizard";
import { StepErrors, StepHeading } from "./ui";

/** Walks levels 2..N one at a time with the same form the level-up page uses. */
export default function LevelChoicesStep({ state, update, reference, errors, preview, previewing }: WizardStepProps) {
  const levels = state.levels ?? [];
  const [index, setIndex] = useState(0);
  const cls = reference.classes.find((c) => c.key === state.class_key);
  const co = reference.options.class_options ?? {};

  if (levels.length === 0) {
    return (
      <div>
        <StepHeading title="Level choices">Only needed when the starting level is above 1.</StepHeading>
        <p className="text-stone-600">Set a starting level above 1 in the Class step to choose for each level.</p>
      </div>
    );
  }
  if (!cls) {
    return (
      <div>
        <StepHeading title="Level choices" />
        <p className="text-stone-600">Choose a class first.</p>
      </div>
    );
  }

  const i = Math.min(index, levels.length - 1);
  const level = i + 2;
  const value: LevelChoices = { ...levels[i], level };
  const subclassLevel = co.SUBCLASS_LEVEL ?? 3;

  const change = (next: LevelChoices) => {
    const copy = levels.map((l, n) => (n === i ? next : l));
    // The subclass is stored on the character as well as on the level entry.
    update(level === subclassLevel ? { levels: copy, subclass_key: next.subclass ?? null } : { levels: copy });
  };

  // What can take Expertise: everything proficient so far, minus what already has it.
  const l1 = state.level_1_choices ?? {};
  const background = reference.backgrounds.find((b) => b.key === state.background_key);
  const has = new Set<string>([
    ...(l1.class_options?.expertise ?? []),
    ...levels.slice(0, i).flatMap((l) => l.class_options?.expertise ?? []),
  ]);
  const proficient = Array.from(
    new Set([
      ...(l1.skills ?? []),
      ...(background?.skills ?? []),
      ...(state.species_choices?.skill ? [state.species_choices.skill] : []),
      ...(l1.origin_feat_choices?.skills_or_tools ?? []),
    ]),
  ).filter((s) => !has.has(s));

  const mine = errors.filter((e) => e.path.startsWith(`levels[${i}]`));
  const otherErrors = (preview?.errors ?? []).filter((e) => e.path.startsWith("levels[") && !e.path.startsWith(`levels[${i}]`));
  const sheet = preview?.sheet;

  return (
    <div>
      <StepHeading title="Level choices">Choices for levels 2 to {levels.length + 1}, one level at a time.</StepHeading>
      <StepErrors errors={errors.filter((e) => !e.path.startsWith(`levels[${i}]`))} />

      <div className="mb-4 flex items-center justify-between gap-2">
        <button
          type="button"
          disabled={i === 0}
          onClick={() => setIndex(i - 1)}
          className="min-h-11 px-3 rounded border border-stone-400 bg-white disabled:opacity-40"
        >
          Previous level
        </button>
        <h3 className="text-lg font-semibold" aria-live="polite">
          Level {level} <span className="text-sm text-stone-500 font-normal">({i + 1} of {levels.length})</span>
        </h3>
        <button
          type="button"
          disabled={i === levels.length - 1}
          onClick={() => setIndex(i + 1)}
          className="min-h-11 px-3 rounded border border-stone-400 bg-white disabled:opacity-40"
        >
          Next level
        </button>
      </div>

      <LevelChoicesForm
        key={level}
        cls={cls}
        pending={pendingForLevel(cls, level, co)}
        value={value}
        onChange={change}
        feats={reference.feats}
        options={reference.options}
        proficient={proficient}
        scores={sheet ? sheet.scores : undefined}
        errors={mine}
      />

      <p className="mt-3 text-sm text-stone-600" aria-live="polite">
        {previewing
          ? "Checking…"
          : sheet
            ? `Preview at level ${sheet.level}: ${sheet.max_hp} HP, AC ${sheet.ac}.`
            : "Preview appears once the earlier steps are complete."}
        {otherErrors.length > 0 && ` ${otherErrors.length} choice(s) at other levels still need attention.`}
      </p>
    </div>
  );
}
