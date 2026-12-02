import type { Ability } from "../../types/rules";
import type { WizardStepProps } from "../../types/wizard";
import { ABILITY_KEYS, ABILITY_NAMES } from "../../types/wizard";
import { ChoiceCard, StepErrors, StepHeading } from "./ui";

const POINT_BUY_COST: Record<number, number> = { 8: 0, 9: 1, 10: 2, 11: 3, 12: 4, 13: 5, 14: 7, 15: 9 };
const DEFAULT_ARRAY = [15, 14, 13, 12, 10, 8];

const btn =
  "min-h-11 min-w-11 px-3 rounded border border-stone-400 bg-white hover:bg-stone-100 disabled:opacity-40 disabled:cursor-not-allowed focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-600";

export default function AbilityScoresStep({ state, update, reference, errors, preview }: WizardStepProps) {
  const co = reference.options.class_options ?? {};
  const array = co.STANDARD_ARRAY ?? DEFAULT_ARRAY;
  const budget = co.POINT_BUY_BUDGET ?? 27;
  const method = state.ability_method ?? null;
  const base = state.base_scores ?? {};
  const bonus = state.background_bonus ?? {};
  const bg = reference.backgrounds.find((b) => b.key === state.background_key);

  const setMethod = (m: "standard_array" | "point_buy") => {
    if (m === method) return;
    update({
      ability_method: m,
      base_scores: m === "point_buy" ? Object.fromEntries(ABILITY_KEYS.map((a) => [a, 8])) : {},
    });
  };

  const setScore = (a: Ability, v: number | null) => {
    const next = { ...base };
    if (v === null) delete next[a];
    else next[a] = v;
    update({ base_scores: next });
  };

  // Standard array: each value can be used once (duplicates in the array are counted).
  const used = (ex: Ability) => {
    const pool = [...array];
    for (const a of ABILITY_KEYS) {
      const v = base[a];
      if (a === ex || v === undefined) continue;
      const i = pool.indexOf(v);
      if (i >= 0) pool.splice(i, 1);
    }
    return pool;
  };

  const spent = ABILITY_KEYS.reduce((t, a) => t + (POINT_BUY_COST[base[a] ?? 8] ?? 0), 0);
  const remaining = budget - spent;

  const bonusKeys = Object.keys(bonus) as Ability[];
  const bonusShape = [...Object.values(bonus)].sort((a, b) => b - a).join("/");
  const bonusMode = bonusKeys.length === 0 ? null : bonusShape === "1/1/1" ? "111" : "21";

  const setBonusMode = (mode: "21" | "111") => {
    if (!bg) return;
    const [x, y, z] = bg.abilities;
    update({ background_bonus: mode === "111" ? { [x]: 1, [y]: 1, [z]: 1 } : { [x]: 2, [y]: 1 } });
  };
  const setBonusAbility = (slot: "plus2" | "plus1", a: Ability) => {
    const cur = { ...bonus };
    const twos = bonusKeys.find((k) => cur[k] === 2);
    const ones = bonusKeys.find((k) => cur[k] === 1);
    let two = twos, one = ones;
    if (slot === "plus2") { two = a; if (one === a) one = bg?.abilities.find((x) => x !== a); }
    else { one = a; if (two === a) two = bg?.abilities.find((x) => x !== a); }
    update({ background_bonus: { ...(two ? { [two]: 2 } : {}), ...(one ? { [one]: 1 } : {}) } });
  };

  const final = (a: Ability) => (base[a] === undefined ? null : base[a]! + (bonus[a] ?? 0));
  const sheetScore = (a: Ability) => preview?.sheet?.scores?.[a];

  return (
    <div>
      <StepHeading title="Ability Scores">Pick a method, set your scores, then apply your background's bonus.</StepHeading>
      <StepErrors errors={errors} />

      <div className="grid sm:grid-cols-2 gap-2 mb-4" role="group" aria-label="Score method">
        <ChoiceCard selected={method === "standard_array"} onClick={() => setMethod("standard_array")} title="Standard array">
          {array.join(", ")}, each used once
        </ChoiceCard>
        <ChoiceCard selected={method === "point_buy"} onClick={() => setMethod("point_buy")} title="Point buy">
          {budget} points, scores 8 to 15
        </ChoiceCard>
      </div>

      {method && (
        <section aria-label="Base scores" className="mb-5">
          {method === "point_buy" && (
            <p className="mb-2 text-sm" aria-live="polite">
              Points spent: <strong>{spent}</strong> of {budget}{" "}
              <span className={remaining < 0 ? "text-red-700 font-medium" : "text-stone-600"}>({remaining} left)</span>
            </p>
          )}
          <ul className="space-y-2">
            {ABILITY_KEYS.map((a) => (
              <li key={a} className="flex items-center gap-3 flex-wrap">
                <span className="w-28 font-medium">{ABILITY_NAMES[a]}</span>
                {method === "standard_array" ? (
                  <select
                    aria-label={`${ABILITY_NAMES[a]} score`}
                    value={base[a] ?? ""}
                    onChange={(e) => setScore(a, e.target.value ? Number(e.target.value) : null)}
                    className="min-h-11 min-w-24 border border-stone-400 rounded px-2 bg-white"
                  >
                    <option value="">Choose…</option>
                    {[...new Set(array)].sort((x, y) => y - x).map((v) => (
                      <option key={v} value={v} disabled={!used(a).includes(v)}>{v}</option>
                    ))}
                  </select>
                ) : (
                  <span className="inline-flex items-center gap-2">
                    <button type="button" className={btn} aria-label={`Decrease ${ABILITY_NAMES[a]}`}
                      disabled={(base[a] ?? 8) <= 8} onClick={() => setScore(a, (base[a] ?? 8) - 1)}>−</button>
                    <span className="w-8 text-center tabular-nums" aria-label={`${ABILITY_NAMES[a]} score`}>{base[a] ?? 8}</span>
                    <button type="button" className={btn} aria-label={`Increase ${ABILITY_NAMES[a]}`}
                      disabled={(base[a] ?? 8) >= 15 || (POINT_BUY_COST[(base[a] ?? 8) + 1] - POINT_BUY_COST[base[a] ?? 8]) > remaining}
                      onClick={() => setScore(a, (base[a] ?? 8) + 1)}>+</button>
                  </span>
                )}
              </li>
            ))}
          </ul>
        </section>
      )}

      <section aria-label="Background bonus" className="mb-5">
        <h3 className="font-medium mb-1">Background bonus{bg ? ` (${bg.name})` : ""}</h3>
        {!bg ? (
          <p className="text-sm text-stone-600">Choose a background first (step 2) to set its bonus.</p>
        ) : (
          <>
            <div className="grid sm:grid-cols-2 gap-2 mb-3" role="group" aria-label="Bonus shape">
              <ChoiceCard selected={bonusMode === "21"} onClick={() => setBonusMode("21")} title="+2 and +1" />
              <ChoiceCard selected={bonusMode === "111"} onClick={() => setBonusMode("111")} title="+1, +1 and +1" />
            </div>
            {bonusMode === "21" && (
              <div className="flex gap-4 flex-wrap">
                {(["plus2", "plus1"] as const).map((slot) => (
                  <label key={slot} className="block text-sm">
                    <span className="block font-medium mb-1">{slot === "plus2" ? "+2 to" : "+1 to"}</span>
                    <select
                      value={bonusKeys.find((k) => bonus[k] === (slot === "plus2" ? 2 : 1)) ?? ""}
                      onChange={(e) => e.target.value && setBonusAbility(slot, e.target.value as Ability)}
                      className="min-h-11 min-w-40 border border-stone-400 rounded px-2 bg-white"
                    >
                      {bg.abilities.map((a) => <option key={a} value={a}>{ABILITY_NAMES[a]}</option>)}
                    </select>
                  </label>
                ))}
              </div>
            )}
            {bonusMode === "111" && (
              <p className="text-sm text-stone-600">+1 to {bg.abilities.map((a) => ABILITY_NAMES[a]).join(", ")}.</p>
            )}
          </>
        )}
      </section>

      <section aria-label="Final scores">
        <h3 className="font-medium mb-1">Final scores</h3>
        <ul className="grid grid-cols-3 sm:grid-cols-6 gap-2 text-center">
          {ABILITY_KEYS.map((a) => {
            const f = sheetScore(a) ?? final(a);
            return (
              <li key={a} className="rounded border border-stone-300 bg-white p-2">
                <span className="block text-xs text-stone-600">{ABILITY_NAMES[a].slice(0, 3).toUpperCase()}</span>
                <span className="block text-lg font-semibold tabular-nums">{f ?? "–"}</span>
                {f !== null && bonus[a] ? <span className="block text-xs text-stone-600">{base[a]} +{bonus[a]}</span> : null}
              </li>
            );
          })}
        </ul>
      </section>
    </div>
  );
}
