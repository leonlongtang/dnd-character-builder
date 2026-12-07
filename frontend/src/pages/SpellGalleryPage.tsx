import { useEffect, useMemo, useState } from "react";
import { hasArt, InkFilter, SpellCard } from "../components/SpellCard";
import { fetchSpellDetails } from "../lib/api";
import type { RefSpellDetail } from "../types/rules";

export default function SpellGalleryPage() {
  const [spells, setSpells] = useState<RefSpellDetail[] | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [onlyArt, setOnlyArt] = useState(false);

  useEffect(() => {
    let live = true;
    fetchSpellDetails()
      .then((d) => live && setSpells(d))
      .catch((e) => live && setError(e instanceof Error ? e.message : "Failed to load spells"))
      .finally(() => live && setLoading(false));
    return () => {
      live = false;
    };
  }, []);

  const groups = useMemo(() => {
    const shown = (spells ?? []).filter((s) => !onlyArt || hasArt(s.key));
    const levels = Array.from(new Set(shown.map((s) => s.level))).sort((a, b) => a - b);
    return levels.map((lvl) => ({
      key: String(lvl),
      title: lvl === 0 ? "Cantrips" : `Level ${lvl}`,
      spells: shown.filter((s) => s.level === lvl),
    }));
  }, [spells, onlyArt]);

  if (loading) return <p className="p-4 text-mute" role="status">Loading…</p>;
  if (error) return <p className="p-4 text-danger" role="alert">{error}</p>;

  return (
    <div className="mx-auto max-w-5xl">
      <h1 className="mb-4 text-2xl font-medium">Spells</h1>
      <label className="mb-6 inline-flex min-h-9 items-center gap-2 text-sm">
        <input type="checkbox" checked={onlyArt} onChange={(e) => setOnlyArt(e.target.checked)} />
        Only spells with art
      </label>
      <InkFilter />
      {groups.length === 0 && <p className="text-sm text-mute">No spells.</p>}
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
