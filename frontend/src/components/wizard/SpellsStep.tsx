import { useEffect, useMemo, useState } from "react";
import { fetchSpells } from "../../lib/api";
import type { RefSpell } from "../../types/rules";
import type { WizardStepProps } from "../../types/wizard";
import ClassOptionsPicker, { classOptionNeeds } from "./ClassOptionsPicker";
import { StepErrors, StepHeading } from "./ui";

function useSpells(classKey: string | undefined, maxLevel: number) {
  const [spells, setSpells] = useState<RefSpell[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    if (!classKey) return;
    let live = true;
    setSpells(null);
    setError(null);
    fetchSpells({ classKey, maxLevel })
      .then((s) => live && setSpells(s))
      .catch((e) => live && setError(e instanceof Error ? e.message : "Could not load spells"));
    return () => {
      live = false;
    };
  }, [classKey, maxLevel, attempt]);
  return { spells, error, retry: () => setAttempt((n) => n + 1) };
}

/** Pick up to `count` spells from `spells` (checkbox list with a filter box). */
function SpellPick({
  label,
  spells,
  selected,
  count,
  onChange,
}: {
  label: string;
  spells: RefSpell[];
  selected: string[];
  count: number;
  onChange: (next: string[]) => void;
}) {
  const [q, setQ] = useState("");
  const full = selected.length >= count;
  const shown = spells.filter((s) => s.name.toLowerCase().includes(q.trim().toLowerCase()));
  return (
    <fieldset className="mb-5">
      <legend className="text-sm font-medium mb-1">
        {label} <span className="text-mute font-normal">({selected.length} of {count})</span>
      </legend>
      <input
        type="search"
        aria-label={`Filter ${label}`}
        placeholder="Filter by name"
        value={q}
        onChange={(e) => setQ(e.target.value)}
        className="w-full sm:w-64 min-h-11 border border-edge rounded-lg px-2 mb-2 bg-card"
      />
      <div className="flex flex-wrap gap-2 max-h-72 overflow-y-auto">
        {shown.length === 0 && <p className="text-sm text-mute">No spells match.</p>}
        {shown.map((s) => {
          const on = selected.includes(s.key);
          return (
            <label
              key={s.key}
              className={`inline-flex items-center gap-2 min-h-11 px-3 rounded-lg border cursor-pointer ${
                on ? "border-accent bg-accent-soft" : "border-line bg-card"
              } ${!on && full ? "opacity-50 cursor-not-allowed" : ""}`}
            >
              <input
                type="checkbox"
                checked={on}
                disabled={!on && full}
                onChange={() => onChange(on ? selected.filter((x) => x !== s.key) : [...selected, s.key])}
              />
              <span className="text-sm">
                {s.name}
                {s.school && <span className="text-xs text-mute"> · {s.school}</span>}
              </span>
            </label>
          );
        })}
      </div>
    </fieldset>
  );
}

const countAt1 = (rows: { level: number; count: number }[]) => rows.find((r) => r.level === 1)?.count ?? 0;

export default function SpellsStep({ state, update, reference, errors, preview }: WizardStepProps) {
  const cls = reference.classes.find((c) => c.key === state.class_key);
  const l1 = state.level_1_choices ?? {};
  const co = reference.options.class_options ?? {};

  const slots = cls?.spell_slots.find((r) => r.level === 1)?.slots ?? [];
  const maxLevel = slots.reduce((m, n, i) => (n > 0 ? i + 1 : m), 0);
  const spellbookTable = (co.SPELLBOOK_AT_LEVEL_1 as Record<string, number> | undefined) ?? {};
  const cantripCount = cls ? countAt1(cls.cantrips) : 0;
  const preparedCount = cls ? countAt1(cls.prepared_spells) : 0;
  const bookCount = cls ? spellbookTable[cls.name] ?? 0 : 0;

  const proficient = useMemo(() => {
    const bg = reference.backgrounds.find((b) => b.key === state.background_key);
    return [
      ...(l1.skills ?? []),
      ...(bg?.skills ?? []),
      ...(state.species_choices?.skill ? [state.species_choices.skill] : []),
      ...(l1.origin_feat_choices?.skills_or_tools ?? []),
    ];
  }, [reference.backgrounds, state.background_key, state.species_choices, l1.skills, l1.origin_feat_choices]);

  const needs = cls ? classOptionNeeds(cls, co, proficient) : null;
  const hasOptions = !!needs && (needs.invocations > 0 || needs.expertise > 0);
  const casts = cantripCount > 0 || preparedCount > 0 || bookCount > 0;

  const { spells, error, retry } = useSpells(casts ? cls?.key : undefined, maxLevel);
  // Spells picked at later levels (step 5 comes first) are left out, unless also picked here.
  const mine = new Set([...(l1.cantrips ?? []), ...(l1.prepared_spells ?? [])]);
  const later = new Set(
    (state.levels ?? []).flatMap((l) => [...(l.new_cantrips ?? []), ...(l.new_spells ?? [])]).filter((k) => !mine.has(k)),
  );
  const cantrips = (spells ?? []).filter((s) => s.level === 0 && !later.has(s.key));
  const leveled = (spells ?? []).filter((s) => s.level >= 1 && s.level <= maxLevel && !later.has(s.key));

  // Option errors have step 1 paths; show them here too since the pickers live on this step.
  const optionErrors = (preview?.errors ?? []).filter((e) => e.path.startsWith("level_1_choices.class_options"));
  const allErrors = [...errors, ...optionErrors.filter((e) => !errors.includes(e))];

  if (!cls) {
    return (
      <div>
        <StepHeading title="Spells" />
        <p className="text-sub">Choose a class first.</p>
      </div>
    );
  }
  if (!casts && !hasOptions) {
    return (
      <div>
        <StepHeading title="Spells" />
        <p className="text-sub">{cls.name} has no spells to choose at level 1. Continue to the next step.</p>
      </div>
    );
  }

  const set = (patch: NonNullable<typeof state.level_1_choices>) => update({ level_1_choices: { ...l1, ...patch } });
  const book = l1.spellbook ?? [];
  const setBook = (next: string[]) =>
    set({ spellbook: next, prepared_spells: (l1.prepared_spells ?? []).filter((k) => next.includes(k)) });
  const preparedPool = bookCount > 0 ? leveled.filter((s) => book.includes(s.key)) : leveled;

  return (
    <div>
      <StepHeading title="Spells">
        {casts ? `${cls.name} spells, up to level ${maxLevel}.` : undefined}
      </StepHeading>
      <StepErrors errors={allErrors} />

      {casts && error && (
        <div role="alert" className="mb-4 text-sm text-danger flex flex-wrap items-center gap-2">
          <span>Could not load spells: {error}</span>
          <button type="button" onClick={retry} className="min-h-11 px-3 rounded-lg border border-edge bg-card text-ink">
            Retry
          </button>
        </div>
      )}
      {casts && !error && spells === null && <p className="text-mute mb-4">Loading spells…</p>}

      {casts && spells && (
        <>
          {cantripCount > 0 && (
            <SpellPick label="Cantrips" spells={cantrips} count={cantripCount} selected={l1.cantrips ?? []} onChange={(cantrips) => set({ cantrips })} />
          )}
          {bookCount > 0 && (
            <SpellPick label="Spellbook" spells={leveled} count={bookCount} selected={book} onChange={setBook} />
          )}
          {preparedCount > 0 &&
            (bookCount > 0 && book.length === 0 ? (
              <p className="text-sm text-sub mb-5">Fill your spellbook first, then prepare spells from it.</p>
            ) : (
              <SpellPick
                label="Prepared spells"
                spells={preparedPool}
                count={preparedCount}
                selected={l1.prepared_spells ?? []}
                onChange={(prepared_spells) => set({ prepared_spells })}
              />
            ))}
        </>
      )}

      {needs && hasOptions && (
        <ClassOptionsPicker
          needs={needs}
          value={l1.class_options}
          onChange={(patch) => set({ class_options: { ...(l1.class_options ?? {}), ...patch } })}
        />
      )}
    </div>
  );
}
