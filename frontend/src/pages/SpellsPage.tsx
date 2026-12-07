import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { InkFilter, SpellCard } from "../components/SpellCard";
import { fetchCharacterSpells } from "../lib/api";
import type { SpellEntry, SpellsData } from "../types/rules";
import { ABILITY_LABELS, formatModifier } from "../lib/characterSheet";

function Header({ data }: { data: SpellsData }) {
  const sc = data.spellcasting;
  if (!sc) return null;
  return (
    <section className="mb-6 rounded-lg border border-line bg-card p-4" aria-label="Spellcasting">
      <dl className="flex flex-wrap gap-x-8 gap-y-2 text-sm">
        <div>
          <dt className="text-xs text-mute">Ability</dt>
          <dd>{ABILITY_LABELS[sc.ability]}</dd>
        </div>
        <div>
          <dt className="text-xs text-mute">Spell save DC</dt>
          <dd className="tabular-nums">{sc.save_dc}</dd>
        </div>
        <div>
          <dt className="text-xs text-mute">Spell attack</dt>
          <dd className="tabular-nums">{formatModifier(sc.attack_bonus)}</dd>
        </div>
      </dl>
      {data.slots.some((n) => n > 0) && (
        <ul className="mt-3 flex flex-wrap gap-2" aria-label="Spell slots">
          {data.slots.map((n, i) =>
            n > 0 ? (
              <li key={i} className="rounded-lg border border-line px-2 py-1 text-sm">
                Level {i + 1}: {n}
              </li>
            ) : null,
          )}
        </ul>
      )}
    </section>
  );
}

export default function SpellsPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const [data, setData] = useState<SpellsData | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!characterId) return;
    let live = true;
    setLoading(true);
    setError(null);
    fetchCharacterSpells(characterId)
      .then((d) => live && setData(d))
      .catch((e) => live && setError(e instanceof Error ? e.message : "Failed to load spells"))
      .finally(() => live && setLoading(false));
    return () => {
      live = false;
    };
  }, [characterId]);

  if (!characterId) return null;
  if (loading) return <p className="p-4 text-mute" role="status">Loading…</p>;
  if (error) return <p className="p-4 text-danger" role="alert">{error}</p>;
  if (!data) return <p className="p-4 text-mute">Spells not found.</p>;

  const levels = Array.from(
    new Set(data.spells.filter((s) => s.level !== null).map((s) => s.level as number)),
  ).sort((a, b) => a - b);
  const groups: { key: string; title: string; spells: SpellEntry[] }[] = levels.map((lvl) => ({
    key: String(lvl),
    title: lvl === 0 ? "Cantrips" : `Level ${lvl}`,
    spells: data.spells.filter((s) => s.level === lvl),
  }));
  const unleveled = data.spells.filter((s) => s.level === null);
  if (unleveled.length > 0) groups.push({ key: "other", title: "Other spells", spells: unleveled });

  return (
    <div className="mx-auto max-w-5xl">
      <Link to={`/characters/${characterId}`} className="text-sm text-accent hover:underline">
        ← Back to character
      </Link>
      <h1 className="mb-6 mt-3 text-2xl font-medium">Spells</h1>
      <InkFilter />
      <Header data={data} />
      {data.spells.length === 0 && <p className="text-sm text-mute">No spells.</p>}
      {groups.map((g) => (
        <section key={g.key} className="mb-8" aria-label={g.title}>
          <h2 className="mb-3 text-lg font-medium">{g.title}</h2>
          <ul className="grid gap-6 sm:grid-cols-2">
            {g.spells.map((s) => (
              <SpellCard key={s.key} spell={s} />
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
