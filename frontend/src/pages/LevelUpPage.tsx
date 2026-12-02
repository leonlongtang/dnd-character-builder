import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import LevelChoicesForm from "../components/LevelChoicesForm";
import { useUser } from "../contexts/UserContext";
import { fetchCharacter, fetchClasses, fetchFeats, fetchOptions, levelUpCharacter, type ApiError } from "../lib/api";
import type { CharacterView, DndOptions, LevelChoices, RefClass, RefFeat, RuleError } from "../types/rules";

interface Loaded {
  character: CharacterView;
  cls: RefClass;
  feats: RefFeat[];
  options: DndOptions;
}

export default function LevelUpPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const navigate = useNavigate();
  const { userId } = useUser();
  const [data, setData] = useState<Loaded | null>(null);
  const [value, setValue] = useState<LevelChoices>({});
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  const [saveError, setSaveError] = useState<string | null>(null);
  const [ruleErrors, setRuleErrors] = useState<RuleError[]>([]);
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    if (!characterId) return;
    let live = true;
    setLoading(true);
    setLoadError(null);
    Promise.all([fetchCharacter(characterId), fetchClasses(), fetchFeats(), fetchOptions()])
      .then(([character, classes, feats, options]) => {
        if (!live) return;
        const cls = classes.find((c) => c.key === character.choices.class_key);
        if (!cls) throw new Error("The class for this character is missing from the reference data.");
        setData({ character, cls, feats, options });
        setValue({ level: character.pending.next_level });
      })
      .catch((e) => live && setLoadError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => live && setLoading(false));
    return () => {
      live = false;
    };
  }, [characterId, attempt]);

  if (!characterId) return null;
  if (loading) return <p className="p-4 text-stone-500" role="status">Loading…</p>;
  if (loadError || !data) {
    return (
      <div className="p-4" role="alert">
        <p className="text-red-600 mb-3">{loadError ?? "Character not found."}</p>
        <button type="button" onClick={() => setAttempt((n) => n + 1)} className="min-h-11 px-4 rounded border border-stone-400 bg-white">
          Try again
        </button>
      </div>
    );
  }

  const { character, cls, feats, options } = data;
  const back = `/characters/${characterId}`;
  const owner = !!userId && character.user_id === userId;
  const next = character.pending.next_level;
  const name = character.sheet?.name ?? character.choices.name;

  if (!owner || next === null) {
    return (
      <div className="mx-auto max-w-2xl px-4 py-6">
        <Link to={back} className="text-sm text-amber-700 hover:underline">← Back</Link>
        <p className="mt-4 text-stone-700">
          {!owner ? "Only the character's owner can level it up." : `${name} is already at the maximum level.`}
        </p>
      </div>
    );
  }

  async function submit() {
    if (!characterId) return;
    setSaving(true);
    setSaveError(null);
    setRuleErrors([]);
    try {
      await levelUpCharacter(characterId, { ...value, level: next });
      navigate(back);
    } catch (e) {
      const err = e as ApiError;
      setSaveError(err instanceof Error ? err.message : "Level up failed");
      setRuleErrors(err.errors ?? []);
    } finally {
      setSaving(false);
    }
  }

  const ch = character.choices;
  const lv = ch.levels ?? [];
  const l1c = ch.level_1_choices;
  const split = (v?: string | null) => (v ?? "").split(",").filter(Boolean);
  const bookPicks = [...(l1c?.spellbook ?? []), ...lv.flatMap((l) => split(l.class_options?.other?.spellbook))];
  const taken = {
    expertise: [...(l1c?.class_options?.expertise ?? []), ...lv.flatMap((l) => l.class_options?.expertise ?? [])],
    known: [
      ...(l1c?.cantrips ?? []),
      ...(l1c?.prepared_spells ?? []),
      ...bookPicks,
      ...lv.flatMap((l) => [...(l.new_cantrips ?? []), ...(l.new_spells ?? [])]),
    ],
    spellbook: bookPicks.length > 0 ? bookPicks : null,
  };

  return (
    <div className="mx-auto max-w-2xl px-4 py-6">
      <Link to={back} className="text-sm text-amber-700 hover:underline">← Back</Link>
      <h1 className="mt-2 mb-4 text-2xl font-bold" style={{ fontFamily: "Georgia, serif" }}>
        Level up {name} to level {next}
      </h1>

      <LevelChoicesForm
        cls={cls}
        pending={character.pending}
        value={value}
        onChange={setValue}
        feats={feats}
        options={options}
        proficient={(character.sheet?.skills ?? []).filter((s) => s.proficient && !s.expertise).map((s) => s.name)}
        scores={character.sheet?.scores}
        hpIncludesCon
        expertiseHas={taken.expertise}
        known={taken.known}
        spellbook={taken.spellbook}
        errors={ruleErrors}
        disabled={saving}
      />

      {saveError && ruleErrors.length === 0 && (
        <p className="mb-3 text-sm text-red-600" role="alert">{saveError}</p>
      )}
      <div className="mt-4 flex gap-2">
        <button
          type="button"
          onClick={submit}
          disabled={saving}
          className="min-h-11 px-4 rounded bg-amber-600 text-white hover:bg-amber-700 disabled:opacity-50"
        >
          {saving ? "Levelling up…" : `Level up to ${next}`}
        </button>
        <Link to={back} className="min-h-11 px-4 inline-flex items-center rounded border border-stone-400 bg-white">
          Cancel
        </Link>
      </div>
    </div>
  );
}
