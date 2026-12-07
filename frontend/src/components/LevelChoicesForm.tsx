import { useEffect, useState } from "react";
import { fetchSpells } from "../lib/api";
import type {
  Ability,
  ClassOptions,
  DndOptions,
  LevelChoices,
  PendingChoices,
  RefClass,
  RefFeat,
  RefSpell,
  RuleError,
} from "../types/rules";
import { ABILITY_KEYS, ABILITY_NAMES } from "../types/wizard";
import { ChoiceCard, MultiPick, SelectField, SrdNote } from "./wizard/ui";
import RulesText from "./RulesText";

type CO = NonNullable<DndOptions["class_options"]>;
type Table = Record<string, Record<string, number>>;

// ---------------------------------------------------------------- what a level asks for

function table(co: CO, name: string): Table {
  return (co[name] as Table | undefined) ?? {};
}

/** Value of a `{level: n}` step table at `level` (highest key at or below it). */
function totalAt(row: Record<string, number> | undefined, level: number): number {
  const keys = Object.keys(row ?? {})
    .map(Number)
    .filter((k) => k <= level)
    .sort((a, b) => b - a);
  return keys.length ? (row as Record<string, number>)[String(keys[0])] : 0;
}

function countAt(rows: { level: number; count: number }[], level: number): number {
  const best = rows.filter((r) => r.level <= level).sort((a, b) => b.level - a.level)[0];
  return best?.count ?? 0;
}

function maxSpellLevel(cls: RefClass, level: number): number {
  const row = cls.spell_slots.filter((r) => r.level <= level).sort((a, b) => b.level - a.level)[0];
  if (!row) return 0;
  return row.slots.reduce((m, n, i) => (n > 0 ? i + 1 : m), 0);
}

/** How many picks each class option asks for at `level` (increases over the previous level). */
export function optionCounts(cls: RefClass, level: number, co: CO) {
  const step = (name: string) =>
    Math.max(0, totalAt(table(co, name)[cls.name], level) - totalAt(table(co, name)[cls.name], level - 1));
  return {
    expertise: table(co, "EXPERTISE_AT_LEVEL")[cls.name]?.[String(level)] ?? 0,
    invocations: step("INVOCATIONS_BY_LEVEL"),
    metamagic: step("METAMAGIC_BY_LEVEL"),
    spellbook: (co.SPELLBOOK_PER_LEVEL as Record<string, number> | undefined)?.[cls.name] ?? 0,
  };
}

/**
 * What `level` asks for, worked out from the class reference tables. The character page uses the server's
 * `pending` instead; the wizard needs this because the server only reports a next level once level 1 is complete.
 */
export function pendingForLevel(cls: RefClass, level: number, co: CO): PendingChoices {
  const boonLevel = (co.BOON_LEVEL as number | undefined) ?? 19;
  const counts = optionCounts(cls, level, co);
  const fightingStyleAt = (co.FIGHTING_STYLE_AT_LEVEL as Record<string, number> | undefined)?.[cls.name];
  const grow = (rows: { level: number; count: number }[]) => Math.max(0, countAt(rows, level) - countAt(rows, level - 1));
  const classOptions = [
    fightingStyleAt === level ? "fighting_style" : null,
    counts.expertise ? "expertise" : null,
    counts.invocations ? "invocations" : null,
    counts.metamagic ? "metamagic" : null,
    counts.spellbook ? "spellbook" : null,
  ].filter((x): x is string => x !== null);
  return {
    next_level: level,
    hp_gain: Math.floor((cls.hit_die ?? 0) / 2) + 1,
    needs_subclass: level === (co.SUBCLASS_LEVEL ?? 3),
    asi_or_feat: cls.feat_levels.includes(level) && level !== boonLevel,
    boon: level === boonLevel,
    new_cantrips: grow(cls.cantrips),
    new_spells: grow(cls.prepared_spells),
    max_spell_level: maxSpellLevel(cls, level),
    class_options: classOptions,
  };
}

// ---------------------------------------------------------------- pieces

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="mb-5">
      <h3 className="text-base font-semibold mb-2">{title}</h3>
      {children}
    </section>
  );
}

/** Pick `count` spells by key; shows names. */
function SpellPick({
  label,
  spells,
  count,
  selected,
  onChange,
}: {
  label: string;
  spells: RefSpell[];
  count: number;
  selected: string[];
  onChange: (keys: string[]) => void;
}) {
  const byName = new Map(spells.map((s) => [s.name, s.key]));
  const byKey = new Map(spells.map((s) => [s.key, s.name]));
  return (
    <MultiPick
      label={label}
      options={spells.map((s) => s.name)}
      count={count}
      selected={selected.map((k) => byKey.get(k) ?? k)}
      onChange={(names) => onChange(names.map((n) => byName.get(n) ?? n))}
    />
  );
}

const abilityOptions = (scores?: Record<Ability, number>) =>
  ABILITY_KEYS.map((a) => ({
    value: a,
    label: scores ? `${ABILITY_NAMES[a]} (${scores[a]})` : ABILITY_NAMES[a],
  }));

// ---------------------------------------------------------------- the form

export interface LevelChoicesFormProps {
  /** The base class (not a subclass). */
  cls: RefClass;
  /** What this level asks for: the server `pending`, or `pendingForLevel(...)`. */
  pending: PendingChoices;
  value: LevelChoices;
  onChange: (value: LevelChoices) => void;
  feats: RefFeat[];
  options: DndOptions;
  /** Skills (and tools) that can take Expertise. */
  proficient?: string[];
  /** Expertise already taken, so the extra options (Thieves' Tools) can be left out. */
  expertiseHas?: string[];
  /** Cantrips and prepared spells already taken (not the spellbook), left out of the pickers. */
  known?: string[];
  /** Spellbook so far; when set, prepared picks come from it (plus spells copied at this level), and copy picks skip it. */
  spellbook?: string[] | null;
  /** Current ability scores, shown in the ASI pickers when known. */
  scores?: Record<Ability, number>;
  /** Errors from the server for this level. */
  errors?: RuleError[];
  disabled?: boolean;
  /** True when `pending.hp_gain` already includes the Constitution modifier (server pending). */
  hpIncludesCon?: boolean;
}

/** Renders one level's `PendingChoices` and returns a `LevelChoices` through `onChange`. */
export default function LevelChoicesForm({
  cls,
  pending,
  value,
  onChange,
  feats,
  options,
  proficient = [],
  expertiseHas = [],
  known = [],
  spellbook = null,
  scores,
  errors = [],
  disabled = false,
  hpIncludesCon = false,
}: LevelChoicesFormProps) {
  const co: CO = options.class_options ?? {};
  const level = pending.next_level ?? value.level ?? 2;
  const counts = optionCounts(cls, level, co);
  const [kind, setKind] = useState<"asi" | "feat">(value.feat ? "feat" : "asi");
  const [split, setSplit] = useState<boolean>(Object.keys(value.asi ?? {}).length === 2);
  const [picks, setPicks] = useState<Ability[]>(Object.keys(value.asi ?? {}) as Ability[]);

  // Spell lists for the class, fetched only when this level adds spells.
  const needsSpells = pending.new_cantrips > 0 || pending.new_spells > 0 || pending.class_options.includes("spellbook");
  const [spells, setSpells] = useState<RefSpell[]>([]);
  const [spellsError, setSpellsError] = useState<string | null>(null);
  const [spellsLoading, setSpellsLoading] = useState(false);
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    if (!needsSpells) return;
    let live = true;
    setSpellsLoading(true);
    setSpellsError(null);
    fetchSpells({ classKey: cls.key, maxLevel: pending.max_spell_level })
      .then((s) => live && setSpells(s))
      .catch((e) => live && setSpellsError(e instanceof Error ? e.message : "Could not load spells"))
      .finally(() => live && setSpellsLoading(false));
    return () => {
      live = false;
    };
  }, [needsSpells, cls.key, pending.max_spell_level, attempt]);

  const set = (patch: Partial<LevelChoices>) => onChange({ ...value, level, ...patch });
  const setOptions = (patch: Partial<ClassOptions>) => set({ class_options: { ...(value.class_options ?? {}), ...patch } });
  const setOther = (k: string, v: string | null) => {
    const other = { ...(value.class_options?.other ?? {}) };
    if (v) other[k] = v;
    else delete other[k];
    setOptions({ other });
  };

  const generalFeats = feats.filter((f) => f.type === "general");
  const boons = feats.filter((f) => f.type === "epic_boon");
  const fightingStyles = feats.filter((f) => f.type === "fighting_style");
  // Known spells are left out, except ones picked at this level: a hidden pick could not be unticked.
  const picked = new Set([...(value.new_cantrips ?? []), ...(value.new_spells ?? [])]);
  const knownSet = new Set(known.filter((k) => !picked.has(k)));
  const copied = (value.class_options?.other?.spellbook ?? "").split(",").filter(Boolean);
  const bookSet = spellbook ? new Set([...spellbook, ...copied]) : null;
  const cantripList = spells.filter((s) => s.level === 0 && !knownSet.has(s.key));
  const leveled = spells.filter((s) => s.level >= 1);
  const spellList = leveled.filter((s) => !knownSet.has(s.key));
  const preparedList = bookSet ? spellList.filter((s) => bookSet.has(s.key)) : spellList;
  const inBook = new Set(spellbook ?? []);
  const copyList = leveled.filter((s) => !inBook.has(s.key));
  const feat = feats.find((f) => f.key === value.feat);
  const grappler = !!feat && feat.name === co.GRAPPLER_FEAT;
  const grapplerAbilities = (co.GRAPPLER_ABILITIES as Ability[] | undefined) ?? ["str", "dex"];

  const emitAsi = (nextPicks: Ability[], nextSplit: boolean) => {
    const asi: Partial<Record<Ability, number>> = {};
    if (nextSplit) nextPicks.slice(0, 2).forEach((a) => (asi[a] = 1));
    else if (nextPicks[0]) asi[nextPicks[0]] = 2;
    set({ asi: Object.keys(asi).length ? asi : null, feat: null });
  };
  const changeKind = (next: "asi" | "feat") => {
    setKind(next);
    setPicks([]);
    set({ asi: null, feat: null });
  };
  const pickAt = (i: number, a: string | null) => {
    const next = [...picks];
    if (a) next[i] = a as Ability;
    else next.splice(i, 1);
    const clean = next.filter(Boolean);
    setPicks(clean);
    emitAsi(clean, split);
  };

  const nothing =
    !pending.needs_subclass &&
    !pending.asi_or_feat &&
    !pending.boon &&
    pending.new_cantrips === 0 &&
    pending.new_spells === 0 &&
    pending.class_options.length === 0;

  const label = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);

  return (
    <form
      onSubmit={(e) => e.preventDefault()}
      aria-label={`Level ${level} choices`}
      className={disabled ? "opacity-60 pointer-events-none" : ""}
    >
      <div className="mb-4 rounded-lg border border-line bg-card p-3 text-sm">
        <p>
          <span className="font-medium">Hit points:</span> +{pending.hp_gain}{" "}
          {hpIncludesCon ? "(average hit die, Constitution modifier included)" : "(average hit die, plus your Constitution modifier)"}
        </p>
        {nothing && <p className="text-sub mt-1">No choices at this level. You gain the class features automatically.</p>}
      </div>

      {errors.length > 0 && (
        <div role="alert" className="mb-4 rounded-lg border border-accent/40 bg-accent-soft p-3 text-sm text-ink">
          <ul className="list-disc pl-5 space-y-0.5">
            {errors.map((e, i) => (
              <li key={`${e.path}-${e.code}-${i}`}>{e.message}</li>
            ))}
          </ul>
        </div>
      )}

      {pending.needs_subclass && (
        <Section title="Subclass">
          <SelectField
            label="Subclass"
            value={value.subclass}
            onChange={(v) => set({ subclass: v })}
            options={(cls.subclasses ?? []).map((s) => ({ value: s.key, label: s.source ? `${s.name} (${s.source})` : s.name }))}
            hint={<SrdNote />}
          />
        </Section>
      )}

      {pending.asi_or_feat && (
        <Section title="Ability Score Improvement or feat">
          <div className="grid grid-cols-2 gap-2 mb-3" role="group" aria-label="Improvement type">
            <ChoiceCard selected={kind === "asi"} onClick={() => changeKind("asi")} title="Ability scores">
              +2 to one, or +1 to two
            </ChoiceCard>
            <ChoiceCard selected={kind === "feat"} onClick={() => changeKind("feat")} title="General feat">
              Take a feat instead
            </ChoiceCard>
          </div>
          {kind === "asi" ? (
            <>
              <div className="grid grid-cols-2 gap-2 mb-3" role="group" aria-label="Split">
                <ChoiceCard
                  selected={!split}
                  onClick={() => {
                    setSplit(false);
                    setPicks([]);
                    emitAsi([], false);
                  }}
                  title="+2 to one"
                />
                <ChoiceCard
                  selected={split}
                  onClick={() => {
                    setSplit(true);
                    setPicks([]);
                    emitAsi([], true);
                  }}
                  title="+1 to two"
                />
              </div>
              <SelectField
                label={split ? "First ability (+1)" : "Ability (+2)"}
                value={picks[0]}
                onChange={(a) => pickAt(0, a)}
                options={abilityOptions(scores)}
              />
              {split && (
                <SelectField
                  label="Second ability (+1)"
                  value={picks[1]}
                  onChange={(a) => pickAt(1, a)}
                  options={abilityOptions(scores).filter((o) => o.value !== picks[0])}
                />
              )}
            </>
          ) : (
            <>
              <SelectField
                label="General feat"
                value={value.feat}
                onChange={(v) => set({ feat: v, asi: null })}
                options={generalFeats.map((f) => ({ value: f.key, label: f.name }))}
                hint={<SrdNote />}
              />
              {feat && <RulesText text={feat.text} className="text-sm text-sub mb-3" />}
              {grappler && (
                <SelectField
                  label="Grappler: +1 to"
                  value={Object.keys(value.asi ?? {})[0]}
                  onChange={(a) => set({ asi: a ? { [a as Ability]: 1 } : null })}
                  options={abilityOptions(scores).filter((o) => grapplerAbilities.includes(o.value as Ability))}
                />
              )}
            </>
          )}
        </Section>
      )}

      {pending.boon && (
        <Section title="Epic Boon">
          <SelectField
            label="Epic Boon"
            value={value.boon}
            onChange={(v) => set({ boon: v })}
            options={boons.map((f) => ({ value: f.key, label: f.name }))}
            hint={<SrdNote />}
          />
          {feats.find((f) => f.key === value.boon) && (
            <RulesText text={feats.find((f) => f.key === value.boon)?.text ?? ""} className="text-sm text-sub mb-3" />
          )}
          <SelectField
            label="Boon ability bonus (+1, optional)"
            value={Object.keys(value.asi ?? {})[0]}
            onChange={(a) => set({ asi: a ? { [a as Ability]: 1 } : null })}
            options={abilityOptions(scores)}
          />
        </Section>
      )}

      {(pending.new_cantrips > 0 || pending.new_spells > 0 || counts.spellbook > 0) && (
        <Section title="Spells">
          {spellsLoading && <p className="text-sm text-mute" role="status">Loading spells…</p>}
          {spellsError && (
            <div role="alert" className="text-sm text-danger mb-2">
              {spellsError}{" "}
              <button type="button" onClick={() => setAttempt((n) => n + 1)} className="min-h-11 px-3 rounded-lg border border-edge bg-card text-ink">
                Retry
              </button>
            </div>
          )}
          {!spellsLoading && !spellsError && (
            <>
              {pending.new_cantrips > 0 && (
                <SpellPick
                  label="New cantrips"
                  spells={cantripList}
                  count={pending.new_cantrips}
                  selected={value.new_cantrips ?? []}
                  onChange={(k) => set({ new_cantrips: k })}
                />
              )}
              {counts.spellbook > 0 && (
                <SpellPick
                  label="Spells to copy into your spellbook"
                  spells={copyList}
                  count={counts.spellbook}
                  selected={(value.class_options?.other?.spellbook ?? "").split(",").filter(Boolean)}
                  onChange={(k) => setOther("spellbook", k.join(","))}
                />
              )}
              {pending.new_spells > 0 && (
                <SpellPick
                  label={`New prepared spells (up to level ${pending.max_spell_level})`}
                  spells={preparedList}
                  count={pending.new_spells}
                  selected={value.new_spells ?? []}
                  onChange={(k) => set({ new_spells: k })}
                />
              )}
            </>
          )}
        </Section>
      )}

      {pending.class_options.length > 0 && (
        <Section title="Class options">
          {pending.class_options.includes("fighting_style") && (
            <SelectField
              label="Fighting Style"
              value={value.class_options?.other?.fighting_style}
              onChange={(v) => setOther("fighting_style", v)}
              options={fightingStyles.map((f) => ({ value: f.key, label: f.name }))}
              hint={<SrdNote />}
            />
          )}
          {pending.class_options.includes("expertise") && (
            <MultiPick
              label="Expertise"
              options={Array.from(new Set([...proficient, ...((co.EXPERTISE_EXTRA as string[] | undefined) ?? []).filter((x) => !expertiseHas.includes(x))]))}
              count={counts.expertise}
              selected={value.class_options?.expertise ?? []}
              onChange={(expertise) => setOptions({ expertise })}
            />
          )}
          {pending.class_options.includes("invocations") && (
            <MultiPick
              label="Eldritch Invocations"
              options={(co.INVOCATION_NAMES as string[] | undefined) ?? []}
              count={counts.invocations}
              selected={value.class_options?.invocations ?? []}
              onChange={(invocations) => setOptions({ invocations })}
            />
          )}
          {pending.class_options.includes("metamagic") && (
            <MultiPick
              label="Metamagic"
              options={(co.METAMAGIC_NAMES as string[] | undefined) ?? []}
              count={counts.metamagic}
              selected={value.class_options?.metamagic ?? []}
              onChange={(metamagic) => setOptions({ metamagic })}
            />
          )}
          {pending.class_options.some((o) => !["fighting_style", "expertise", "invocations", "metamagic", "spellbook"].includes(o)) && (
            <p className="text-sm text-sub">
              Also needed: {pending.class_options.filter((o) => !["fighting_style", "expertise", "invocations", "metamagic", "spellbook"].includes(o)).map(label).join(", ")}.
            </p>
          )}
        </Section>
      )}
    </form>
  );
}
