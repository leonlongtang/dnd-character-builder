import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { fetchCharacter, fetchOptions, updateCharacter } from "../lib/api";
import type { CharacterView, DndOptions } from "../types/rules";

const inputCls =
  "w-full rounded border border-stone-300 bg-white px-3 py-2";

/** Edits only name, details (alignment, languages, concept) and current HP. Everything else is rule-bound. */
export default function CharacterEditPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const navigate = useNavigate();
  const [character, setCharacter] = useState<CharacterView | null>(null);
  const [options, setOptions] = useState<DndOptions | null>(null);
  const [name, setName] = useState("");
  const [alignment, setAlignment] = useState("");
  const [languages, setLanguages] = useState("");
  const [concept, setConcept] = useState("");
  const [currentHp, setCurrentHp] = useState(0);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!characterId) return;
    Promise.all([fetchCharacter(characterId), fetchOptions().catch(() => null)])
      .then(([ch, opts]) => {
        setCharacter(ch);
        setOptions(opts);
        setName(ch.choices.name);
        setAlignment(ch.choices.details?.alignment ?? "");
        setLanguages((ch.choices.details?.languages ?? []).join(", "));
        setConcept(ch.choices.details?.concept ?? "");
        setCurrentHp(ch.sheet?.current_hp ?? 0);
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, [characterId]);

  async function handleSave() {
    if (!characterId) return;
    setSaving(true);
    setError(null);
    try {
      await updateCharacter(characterId, {
        name: name.trim(),
        details: {
          alignment: alignment || null,
          languages: languages.split(",").map((l) => l.trim()).filter(Boolean),
          concept: concept.trim() || null,
        },
        current_hp: currentHp,
      });
      navigate(`/characters/${characterId}`, { replace: true });
    } catch (e) {
      const err = e as { errors?: { message: string }[]; message?: string };
      setError(err.errors?.length ? err.errors.map((x) => x.message).join("\n") : (err.message ?? "Failed to save"));
    } finally {
      setSaving(false);
    }
  }

  if (!characterId) return null;
  if (loading) return <p className="text-stone-500" role="status">Loading…</p>;
  if (error && !character) return <p className="text-red-600" role="alert">{error}</p>;
  if (!character) return <p className="text-stone-500">Character not found.</p>;

  const alignments = options?.misc?.ALIGNMENTS ?? [];
  const maxHp = character.sheet?.max_hp;

  return (
    <div className="mx-auto max-w-2xl">
      <div className="mb-4">
        <Link to={`/characters/${characterId}`} className="text-sm text-amber-700 hover:underline">
          ← Back to character
        </Link>
      </div>
      <h1 className="mb-4 text-xl font-semibold">Edit character</h1>

      <div className="space-y-4">
        <label className="block">
          <span className="mb-1 block text-sm font-medium">Name</span>
          <input type="text" value={name} onChange={(e) => setName(e.target.value)} className={inputCls} />
        </label>
        <label className="block">
          <span className="mb-1 block text-sm font-medium">
            Current HP{maxHp != null ? ` (max ${maxHp})` : ""}
          </span>
          <input
            type="number"
            min={0}
            max={maxHp}
            value={currentHp}
            onChange={(e) => setCurrentHp(parseInt(e.target.value, 10) || 0)}
            className="w-28 rounded border border-stone-300 bg-white px-3 py-2"
          />
        </label>
        <label className="block">
          <span className="mb-1 block text-sm font-medium">Alignment</span>
          {alignments.length > 0 ? (
            <select value={alignment} onChange={(e) => setAlignment(e.target.value)} className={inputCls}>
              <option value="">—</option>
              {alignments.map((a) => (
                <option key={a} value={a}>{a}</option>
              ))}
            </select>
          ) : (
            <input type="text" value={alignment} onChange={(e) => setAlignment(e.target.value)} className={inputCls} />
          )}
        </label>
        <label className="block">
          <span className="mb-1 block text-sm font-medium">Languages (comma separated)</span>
          <input type="text" value={languages} onChange={(e) => setLanguages(e.target.value)} className={inputCls} />
        </label>
        <label className="block">
          <span className="mb-1 block text-sm font-medium">Concept</span>
          <textarea value={concept} onChange={(e) => setConcept(e.target.value)} rows={3} className={inputCls} />
        </label>
      </div>

      {error && <p className="mt-4 whitespace-pre-line text-sm text-red-600" role="alert">{error}</p>}

      <div className="mt-6 flex gap-3">
        <button
          type="button"
          onClick={handleSave}
          disabled={saving || !name.trim()}
          className="rounded bg-amber-600 px-4 py-2 text-white hover:bg-amber-700 disabled:opacity-50"
        >
          {saving ? "Saving…" : "Save changes"}
        </button>
        <Link
          to={`/characters/${characterId}`}
          className="rounded border border-stone-300 px-4 py-2 hover:bg-stone-50"
        >
          Cancel
        </Link>
      </div>
    </div>
  );
}
