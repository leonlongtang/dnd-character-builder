import { useCallback, useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  fetchDndSkills,
  getCharacter,
  patchCharacter,
  type CharacterFull,
  type CharacterUpdatePayload,
} from "../lib/api";

const STANDARD_ARRAY = [15, 14, 13, 12, 10, 8];
const ABILITY_KEYS = ["str", "dex", "con", "int", "wis", "cha"] as const;

export default function CharacterEditPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const navigate = useNavigate();
  const [character, setCharacter] = useState<CharacterFull | null>(null);
  const [skills, setSkills] = useState<{ index: string; name: string }[]>([]);
  const [name, setName] = useState("");
  const [level, setLevel] = useState(1);
  const [abilityScores, setAbilityScores] = useState<Record<string, number>>({});
  const [skillProficiencies, setSkillProficiencies] = useState<string[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!characterId) return;
    Promise.all([getCharacter(characterId), fetchDndSkills()])
      .then(([ch, sk]) => {
        setCharacter(ch);
        setName(ch.name);
        setLevel(ch.level);
        setAbilityScores(ch.ability_scores ?? {});
        setSkillProficiencies(ch.skill_proficiencies ?? []);
        setSkills(sk);
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, [characterId]);

  const updatePayload = useCallback((): CharacterUpdatePayload => {
    const payload: CharacterUpdatePayload = {};
    if (character && name !== character.name) payload.name = name.trim();
    if (character && level !== character.level) payload.level = level;
    if (character && JSON.stringify(abilityScores) !== JSON.stringify(character.ability_scores)) {
      payload.ability_scores = abilityScores;
    }
    const prevSkills = [...(character?.skill_proficiencies ?? [])].sort();
    const nextSkills = [...skillProficiencies].sort();
    if (character && JSON.stringify(prevSkills) !== JSON.stringify(nextSkills)) {
      payload.skill_proficiencies = skillProficiencies;
    }
    return payload;
  }, [character, name, level, abilityScores, skillProficiencies]);

  async function handleSave() {
    if (!characterId) return;
    const body = updatePayload();
    if (Object.keys(body).length === 0) {
      navigate(`/characters/${characterId}`, { replace: true });
      return;
    }
    setSaving(true);
    setError(null);
    try {
      await patchCharacter(characterId, body);
      navigate(`/characters/${characterId}`, { replace: true });
    } catch (e) {
      const err = e as { errors?: { message: string }[]; message?: string };
      setError(err.errors?.length ? err.errors.map((x) => x.message).join("\n") : (err.message ?? "Failed to save"));
    } finally {
      setSaving(false);
    }
  }

  if (!characterId) return null;
  if (loading) return <p className="text-stone-500">Loading…</p>;
  if (error && !character) return <p className="text-red-600">{error}</p>;
  if (!character) return <p className="text-stone-500">Character not found.</p>;

  const backLink = (
    <Link to={`/characters/${characterId}`} className="text-amber-700 hover:underline text-sm">
      ← Back to character
    </Link>
  );

  return (
    <div className="max-w-2xl mx-auto">
      <div className="mb-4">{backLink}</div>
      <h1 className="text-xl font-semibold mb-4">Edit character</h1>

      <div className="space-y-4">
        <label className="block">
          <span className="block text-sm font-medium text-stone-700 mb-1">Name</span>
          <input
            type="text"
            value={name}
            onChange={(e) => setName(e.target.value)}
            className="w-full px-3 py-2 border border-stone-300 rounded"
          />
        </label>
        <label className="block">
          <span className="block text-sm font-medium text-stone-700 mb-1">Level</span>
          <input
            type="number"
            min={1}
            value={level}
            onChange={(e) => setLevel(parseInt(e.target.value, 10) || 1)}
            className="w-20 px-2 py-1 border border-stone-300 rounded"
          />
        </label>
        <div>
          <span className="block text-sm font-medium text-stone-700 mb-2">Ability scores</span>
          <p className="text-stone-600 text-sm mb-2">Assign each number exactly once. Standard array: 15, 14, 13, 12, 10, 8.</p>
          <AbilityAssign scores={abilityScores} onChange={setAbilityScores} />
        </div>
        <div>
          <span className="block text-sm font-medium text-stone-700 mb-2">Skill proficiencies</span>
          <div className="flex flex-wrap gap-2">
            {skills.map((s) => (
              <label key={s.index} className="inline-flex items-center gap-1">
                <input
                  type="checkbox"
                  checked={skillProficiencies.includes(s.index)}
                  onChange={(e) => {
                    setSkillProficiencies(
                      e.target.checked
                        ? [...skillProficiencies, s.index]
                        : skillProficiencies.filter((x) => x !== s.index)
                    );
                  }}
                />
                <span className="text-sm">{s.name}</span>
              </label>
            ))}
          </div>
        </div>
      </div>

      {error && <p className="mt-4 text-red-600 text-sm">{error}</p>}

      <div className="mt-6 flex gap-3">
        <button
          type="button"
          onClick={handleSave}
          disabled={saving}
          className="px-4 py-2 bg-amber-600 text-white rounded hover:bg-amber-700 disabled:opacity-50"
        >
          {saving ? "Saving…" : "Save changes"}
        </button>
        <Link
          to={`/characters/${characterId}`}
          className="px-4 py-2 border border-stone-300 rounded hover:bg-stone-50"
        >
          Cancel
        </Link>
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
              <button type="button" onClick={() => clear(key)} className="text-stone-500 text-sm hover:underline">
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
