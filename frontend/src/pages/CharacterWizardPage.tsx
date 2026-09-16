import { useCallback, useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { useUser } from "../contexts/UserContext";
import {
  deleteDraft,
  fetchDndBackgrounds,
  fetchDndClassSpells,
  fetchDndClasses,
  fetchDndRaces,
  fetchDndSkills,
  fetchDndSpells,
  getDraft,
  postCharacter,
  saveDraft,
  type ApiError,
  type CharacterCreatePayload,
  type DndSpellOption,
} from "../lib/api";

const STANDARD_ARRAY = [15, 14, 13, 12, 10, 8];
const ABILITY_KEYS = ["str", "dex", "con", "int", "wis", "cha"] as const;

function getSubclasses(classData: Record<string, unknown>): { index: string; name: string }[] {
  const raw = classData.subclasses;
  if (!Array.isArray(raw)) return [];
  return raw.map((s: { index?: string; name?: string; url?: string }) => {
    const name = s.name ?? "Unknown";
    const index = s.index ?? (typeof s.url === "string" ? s.url.split("/").pop() ?? name.toLowerCase().replace(/\s+/g, "-") : name.toLowerCase().replace(/\s+/g, "-"));
    return { index: String(index), name };
  });
}

type WizardState = {
  name: string;
  concept: string;
  race_index: string;
  subrace_index: string | null;
  class_index: string;
  subclass_index: string | null;
  level: number;
  ability_scores: Record<string, number>;
  skill_proficiencies: string[];
  starting_equipment_choices: Record<string, unknown>;
  spells: string[];
};

const emptyState: WizardState = {
  name: "",
  concept: "",
  race_index: "",
  subrace_index: null,
  class_index: "",
  subclass_index: null,
  level: 1,
  ability_scores: {},
  skill_proficiencies: [],
  starting_equipment_choices: {},
  spells: [],
};

export default function CharacterWizardPage() {
  const { campaignId, step: stepParam } = useParams<{
    campaignId: string;
    step: string;
  }>();
  const step = Math.max(1, Math.min(7, parseInt(stepParam || "1", 10) || 1));
  const navigate = useNavigate();
  const { userId } = useUser();
  const [state, setState] = useState<WizardState>(emptyState);

  // D&D data
  const [races, setRaces] = useState<{ index: string; name: string }[]>([]);
  const [classes, setClasses] = useState<{ index: string; name: string }[]>([]);
  const [skills, setSkills] = useState<{ index: string; name: string }[]>([]);
  const [backgrounds, setBackgrounds] = useState<{ index: string; name: string }[]>([]);
  const [spells, setSpells] = useState<DndSpellOption[]>([]);
  const [classSpellIndices, setClassSpellIndices] = useState<string[]>([]);
  const [classDetail, setClassDetail] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(true);
  const [submitError, setSubmitError] = useState<string | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [hasDraft, setHasDraft] = useState(false);

  // Load draft on mount (step 1 only) to offer resume
  useEffect(() => {
    if (!campaignId || step !== 1) return;
    getDraft(campaignId)
      .then((draft) => {
        if (draft?.draft_data && typeof draft.draft_data === "object") {
          setHasDraft(true);
          const d = draft.draft_data as Partial<WizardState>;
          setState((s) => ({
            ...s,
            name: typeof d.name === "string" ? d.name : s.name,
            concept: typeof d.concept === "string" ? d.concept : s.concept,
            race_index: typeof d.race_index === "string" ? d.race_index : s.race_index,
            subrace_index: d.subrace_index ?? s.subrace_index,
            class_index: typeof d.class_index === "string" ? d.class_index : s.class_index,
            subclass_index: d.subclass_index ?? s.subclass_index,
            level: typeof d.level === "number" ? d.level : s.level,
            ability_scores: d.ability_scores && typeof d.ability_scores === "object" ? d.ability_scores as Record<string, number> : s.ability_scores,
            skill_proficiencies: Array.isArray(d.skill_proficiencies) ? d.skill_proficiencies : s.skill_proficiencies,
            starting_equipment_choices: d.starting_equipment_choices && typeof d.starting_equipment_choices === "object" ? d.starting_equipment_choices as Record<string, unknown> : s.starting_equipment_choices,
            spells: Array.isArray(d.spells) ? d.spells : s.spells,
          }));
        }
      })
      .catch(() => {});
  }, [campaignId, step]);

  // Save draft when moving to next step or before finalize (called from handleNext / handleFinalize)
  const saveDraftForCampaign = useCallback(() => {
    if (campaignId) saveDraft(campaignId, state).catch(() => {});
  }, [campaignId, state]);

  useEffect(() => {
    Promise.all([
      fetchDndRaces(),
      fetchDndClasses(),
      fetchDndSkills(),
      fetchDndBackgrounds(),
      fetchDndSpells(),
    ])
      .then(([r, c, s, b, sp]) => {
        setRaces(r);
        setClasses(c);
        setSkills(s);
        setBackgrounds(b);
        setSpells(sp);
      })
      .catch(() => {})
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    if (!state.class_index) {
      setClassDetail(null);
      return;
    }
    fetch(`/dnd/classes/${state.class_index}`)
      .then((res) => res.json())
      .then((json) => json.data && setClassDetail(json.data))
      .catch(() => setClassDetail(null));
  }, [state.class_index]);

  // Load class spell list when we have a class (for step 6 filtering)
  useEffect(() => {
    if (!state.class_index) {
      setClassSpellIndices([]);
      return;
    }
    fetchDndClassSpells(state.class_index)
      .then(setClassSpellIndices)
      .catch(() => setClassSpellIndices([]));
  }, [state.class_index]);

  const update = useCallback((patch: Partial<WizardState>) => {
    setState((s) => ({ ...s, ...patch }));
  }, []);

  const canNext = useCallback(() => {
    switch (step) {
      case 1:
        return state.name.trim().length > 0;
      case 2:
        return state.race_index.length > 0;
      case 3:
        return state.class_index.length > 0;
      case 4: {
        const assigned = Object.values(state.ability_scores);
        return assigned.length === 6 && new Set(assigned).size === 6 && STANDARD_ARRAY.every((n) => assigned.includes(n));
      }
      case 5:
        return true;
      case 6:
        return true;
      case 7:
        return true;
      default:
        return false;
    }
  }, [step, state]);

  function handleNext() {
    if (step < 7) {
      saveDraftForCampaign();
      navigate(`/campaigns/${campaignId}/characters/new/step/${step + 1}`);
    }
  }

  function handleBack() {
    if (step > 1) navigate(`/campaigns/${campaignId}/characters/new/step/${step - 1}`);
  }

  async function handleFinalize() {
    const cid = campaignId;
    if (!cid || !userId) return;
    setSubmitting(true);
    setSubmitError(null);
    saveDraftForCampaign();
    const payload: CharacterCreatePayload = {
      name: state.name.trim(),
      campaign_id: campaignId,
      user_id: userId,
      race_index: state.race_index,
      subrace_index: state.subrace_index || undefined,
      class_index: state.class_index,
      subclass_index: state.subclass_index || undefined,
      level: state.level,
      ability_scores: state.ability_scores,
      skill_proficiencies: state.skill_proficiencies,
      starting_equipment_choices: state.starting_equipment_choices,
      spells: state.spells.length ? state.spells : undefined,
    };
    try {
      const created = await postCharacter(payload);
      await deleteDraft(cid);
      navigate(`/campaigns/${cid}/lobby`, { replace: true });
      void created;
    } catch (e) {
      const apiErr = e as ApiError;
      if (apiErr.errors?.length) {
        setSubmitError(apiErr.errors.join("\n"));
      } else {
        setSubmitError(apiErr instanceof Error ? apiErr.message : "Failed to create character");
      }
    } finally {
      setSubmitting(false);
    }
  }

  if (!campaignId) return null;
  if (loading && (step === 2 || step === 3 || step === 5 || step === 6)) {
    return <p className="text-stone-500">Loading options…</p>;
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="mb-4 flex items-center justify-between">
        {step === 1 ? (
          <Link
            to={`/campaigns/${campaignId}/characters/new`}
            className="text-amber-700 hover:underline text-sm"
          >
            ← Back
          </Link>
        ) : (
          <button
            type="button"
            onClick={handleBack}
            className="text-amber-700 hover:underline text-sm"
          >
            ← Back
          </button>
        )}
        <span className="text-stone-500 text-sm">Step {step} of 7</span>
      </div>

      {/* Step 1: Concept */}
      {step === 1 && (
        <div className="space-y-4">
          {hasDraft && (
            <p className="text-sm text-amber-700 bg-amber-50 px-3 py-2 rounded">
              Draft loaded. You can continue from here or change your choices.
            </p>
          )}
          <h1 className="text-xl font-semibold">Character concept</h1>
          <label className="block">
            <span className="block text-sm font-medium text-stone-700 mb-1">Name *</span>
            <input
              type="text"
              value={state.name}
              onChange={(e) => update({ name: e.target.value })}
              className="w-full px-3 py-2 border border-stone-300 rounded"
              placeholder="Character name"
            />
          </label>
          <label className="block">
            <span className="block text-sm font-medium text-stone-700 mb-1">One-sentence concept (optional)</span>
            <input
              type="text"
              value={state.concept}
              onChange={(e) => update({ concept: e.target.value })}
              className="w-full px-3 py-2 border border-stone-300 rounded"
              placeholder="e.g. A disgraced knight seeking redemption"
            />
          </label>
        </div>
      )}

      {/* Step 2: Race */}
      {step === 2 && (
        <div className="space-y-4">
          <h1 className="text-xl font-semibold">Race & ancestry</h1>
          <div className="grid grid-cols-2 gap-2">
            {races.map((r) => (
              <button
                key={r.index}
                type="button"
                onClick={() => update({ race_index: r.index, subrace_index: null })}
                className={`p-3 text-left border rounded ${state.race_index === r.index ? "border-amber-500 bg-amber-50" : "border-stone-200 hover:bg-stone-50"}`}
              >
                {r.name}
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Step 3: Class */}
      {step === 3 && (
        <div className="space-y-4">
          <h1 className="text-xl font-semibold">Class & level</h1>
          <label className="block">
            <span className="block text-sm font-medium text-stone-700 mb-1">Level</span>
            <input
              type="number"
              min={1}
              value={state.level}
              onChange={(e) => update({ level: parseInt(e.target.value, 10) || 1 })}
              className="w-20 px-2 py-1 border border-stone-300 rounded"
            />
          </label>
          <div className="grid grid-cols-2 gap-2">
            {classes.map((c) => (
              <button
                key={c.index}
                type="button"
                onClick={() => update({ class_index: c.index, subclass_index: null })}
                className={`p-3 text-left border rounded ${state.class_index === c.index ? "border-amber-500 bg-amber-50" : "border-stone-200 hover:bg-stone-50"}`}
              >
                {c.name}
              </button>
            ))}
          </div>
          {classDetail && getSubclasses(classDetail).length > 0 && (
            <div className="mt-4">
              <span className="block text-sm font-medium text-stone-700 mb-2">Subclass (optional)</span>
              <div className="flex flex-wrap gap-2">
                {getSubclasses(classDetail).map((s) => (
                  <button
                    key={s.index}
                    type="button"
                    onClick={() => update({ subclass_index: s.index })}
                    className={`px-3 py-1 border rounded text-sm ${state.subclass_index === s.index ? "border-amber-500 bg-amber-50" : "border-stone-200"}`}
                  >
                    {s.name}
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {/* Step 4: Ability scores (standard array) */}
      {step === 4 && (
        <div className="space-y-4">
          <h1 className="text-xl font-semibold">Ability scores</h1>
          <p className="text-stone-600 text-sm">Assign each number exactly once. Standard array: 15, 14, 13, 12, 10, 8.</p>
          <AbilityAssign
            scores={state.ability_scores}
            onChange={(ability_scores) => update({ ability_scores })}
          />
        </div>
      )}

      {/* Step 5: Background & skills */}
      {step === 5 && (
        <div className="space-y-4">
          <h1 className="text-xl font-semibold">Background & skills</h1>
          <p className="text-stone-600 text-sm">Pick a background (optional). Choose skill proficiencies from your class.</p>
          <div className="grid grid-cols-2 gap-2 mb-4">
            {backgrounds.slice(0, 12).map((b) => (
              <button
                key={b.index}
                type="button"
                onClick={() => {}}
                className="p-2 text-left border border-stone-200 rounded text-sm"
              >
                {b.name}
              </button>
            ))}
          </div>
          <label className="block">
            <span className="block text-sm font-medium text-stone-700 mb-2">Skill proficiencies (select from class list)</span>
            <div className="flex flex-wrap gap-2">
              {skills.map((s) => (
                <label key={s.index} className="inline-flex items-center gap-1">
                  <input
                    type="checkbox"
                    checked={state.skill_proficiencies.includes(s.index)}
                    onChange={(e) => {
                      const next = e.target.checked
                        ? [...state.skill_proficiencies, s.index]
                        : state.skill_proficiencies.filter((x) => x !== s.index);
                      update({ skill_proficiencies: next });
                    }}
                  />
                  <span className="text-sm">{s.name}</span>
                </label>
              ))}
            </div>
          </label>
        </div>
      )}

      {/* Step 6: Spells (class- and level-specific) */}
      {step === 6 && (
        <div className="space-y-4">
          <h1 className="text-xl font-semibold">Spells</h1>
          <p className="text-stone-600 text-sm">
            Choose spells for your character. Only spells available to your class ({state.class_index || "—"}) and at your level (level {state.level}) or lower are shown.
          </p>
          {!state.class_index ? (
            <p className="text-stone-500 text-sm">Pick a class in step 3 first.</p>
          ) : classSpellIndices.length === 0 ? (
            <p className="text-stone-500 text-sm">Your class doesn’t cast spells, or class spell list hasn’t been seeded. Run the seed script to load class spells.</p>
          ) : spells.length === 0 ? (
            <p className="text-stone-500 text-sm">No spells in database. Run the seed script to load spells.</p>
          ) : (() => {
            const allowed = spells.filter(
              (s) => classSpellIndices.includes(s.index) && s.level <= state.level
            );
            return allowed.length === 0 ? (
              <p className="text-stone-500 text-sm">No spells available for your class at level {state.level} yet.</p>
            ) : (
              <div className="space-y-4">
                {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((lvl) => {
                  const byLevel = allowed.filter((s) => s.level === lvl);
                  if (byLevel.length === 0) return null;
                  const label = lvl === 0 ? "Cantrips" : `Level ${lvl}`;
                  return (
                    <div key={lvl}>
                      <h2 className="text-sm font-medium text-stone-700 mb-2">{label}</h2>
                      <div className="flex flex-wrap gap-2">
                        {byLevel.map((s) => (
                          <label
                            key={s.index}
                            className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded border border-stone-200 bg-white hover:bg-stone-50 cursor-pointer"
                          >
                            <input
                              type="checkbox"
                              checked={state.spells.includes(s.index)}
                              onChange={(e) => {
                                const next = e.target.checked
                                  ? [...state.spells, s.index]
                                  : state.spells.filter((x) => x !== s.index);
                                update({ spells: next });
                              }}
                              className="rounded border-stone-300"
                            />
                            <span className="text-sm">{s.name}</span>
                          </label>
                        ))}
                      </div>
                    </div>
                  );
                })}
              </div>
            );
          })()}
        </div>
      )}

      {/* Step 7: Review & finalize */}
      {step === 7 && (
        <div className="space-y-4">
          <h1 className="text-xl font-semibold">Review & finalize</h1>
          <div className="p-4 bg-stone-50 rounded border border-stone-200 text-sm space-y-1">
            <p><strong>Name:</strong> {state.name || "—"}</p>
            <p><strong>Race:</strong> {state.race_index || "—"}</p>
            <p><strong>Class:</strong> {state.class_index || "—"} {state.subclass_index ? `(${state.subclass_index})` : ""} level {state.level}</p>
            <p><strong>Abilities:</strong> {Object.entries(state.ability_scores).map(([k, v]) => `${k} ${v}`).join(", ") || "—"}</p>
            <p><strong>Skills:</strong> {state.skill_proficiencies.length ? state.skill_proficiencies.join(", ") : "—"}</p>
            <p><strong>Spells:</strong> {state.spells.length ? state.spells.length + " selected" : "—"}</p>
          </div>
          {submitError && (
            <div className="text-red-600 text-sm">
              {submitError.split("\n").map((line, i) => (
                <p key={i}>{line}</p>
              ))}
            </div>
          )}
        </div>
      )}

      <div className="mt-8 flex gap-3">
        {step < 7 ? (
          <button
            type="button"
            onClick={handleNext}
            disabled={!canNext()}
            className="px-4 py-2 bg-amber-600 text-white rounded hover:bg-amber-700 disabled:opacity-50"
          >
            Continue
          </button>
        ) : (
          <button
            type="button"
            onClick={handleFinalize}
            disabled={submitting}
            className="px-4 py-2 bg-amber-600 text-white rounded hover:bg-amber-700 disabled:opacity-50"
          >
            {submitting ? "Creating…" : "Finalize character"}
          </button>
        )}
      </div>
    </div>
  );
}

function AbilityAssign({
  scores,
  onChange,
}: {
  scores: Record<string, number>;
  onChange: (scores: Record<string, number>) => void;
}) {
  const used = new Set(Object.values(scores));
  const available = STANDARD_ARRAY.filter((n) => !used.has(n));

  function assign(ability: string, value: number) {
    const next = { ...scores };
    next[ability] = value;
    onChange(next);
  }

  function clear(ability: string) {
    const next = { ...scores };
    delete next[ability];
    onChange(next);
  }

  return (
    <div className="space-y-3">
      {ABILITY_KEYS.map((key) => (
        <div key={key} className="flex items-center gap-2">
          <span className="w-10 text-sm font-medium uppercase">{key}</span>
          {scores[key] != null ? (
            <>
              <span className="px-2 py-1 bg-amber-100 rounded">{scores[key]}</span>
              <button
                type="button"
                onClick={() => clear(key)}
                className="text-stone-500 text-sm hover:underline"
              >
                Clear
              </button>
            </>
          ) : (
            <div className="flex gap-1">
              {available.map((n) => (
                <button
                  key={n}
                  type="button"
                  onClick={() => assign(key, n)}
                  className="px-2 py-1 border border-stone-300 rounded text-sm hover:bg-stone-100"
                >
                  {n}
                </button>
              ))}
            </div>
          )}
        </div>
      ))}
    </div>
  );
}
