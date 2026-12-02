import { useEffect, useState } from "react";
import DndClassCard from "../components/DndClassCard";
import { SrdNote } from "../components/wizard/ui";
import { fetchClasses } from "../lib/api";
import type { RefClass } from "../types/rules";

/** Primary features: the first levels, where the class identity is set. */
const MAX_FEATURE_LEVEL = 3;

function primaryFeatures(c: RefClass) {
  return c.features.filter((f) => f.level != null && f.level <= MAX_FEATURE_LEVEL);
}

export default function ClassesPage() {
  const [classes, setClasses] = useState<RefClass[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    fetchClasses()
      .then((data) => {
        if (!cancelled) setClasses(data);
      })
      .catch((err) => {
        if (!cancelled) setError(err instanceof Error ? err.message : "Failed to load classes");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, []);

  if (loading) {
    return (
      <div className="max-w-5xl mx-auto px-4">
        <div className="flex items-center justify-center py-16">
          <div className="text-center">
            <div className="inline-flex h-12 w-12 animate-spin rounded-full border-4 border-amber-600/30 border-t-amber-700 mb-4" />
            <p className="text-amber-900/80 font-medium">Consulting the tome…</p>
          </div>
        </div>
      </div>
    );
  }
  if (error) {
    return (
      <div className="max-w-5xl mx-auto px-4">
        <div className="rounded-lg border-2 border-red-800/30 bg-red-950/20 p-4 text-red-800">
          <p className="font-medium">Error: {error}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-5xl mx-auto px-4 py-6">
      {/* Page background: subtle parchment / dungeon feel */}
      <div className="rounded-2xl border-2 border-amber-900/20 bg-gradient-to-b from-amber-50/90 to-stone-100/90 shadow-lg shadow-amber-900/10 p-6 sm:p-8">
        <header className="mb-10 text-center sm:text-left">
          <div className="inline-block border-b-2 border-amber-800/40 pb-2 mb-3">
            <h1 className="font-serif text-3xl sm:text-4xl font-bold text-amber-950 tracking-tight">
              Classes & Subclasses
            </h1>
          </div>
          <p className="text-amber-900/80 max-w-2xl leading-relaxed">
            The 2024 SRD classes and subclasses, with their opening features. Choose your path before
            you build your character.
          </p>
        </header>

        <SrdNote />

        {classes.length === 0 ? (
          <p className="mt-6 text-amber-900/80">No classes found. Has the reference data been seeded?</p>
        ) : (
          <div className="mt-6 grid gap-6 sm:grid-cols-2">
            {classes.map((c) => (
              <DndClassCard
                key={c.key}
                classIndex={c.key}
                name={c.name}
                hitDie={c.hit_die ?? undefined}
                isCaster={!!c.spellcasting_ability}
                savingThrows={c.saves}
                features={primaryFeatures(c)}
                subclasses={(c.subclasses ?? []).map((sub) => ({ name: sub.name, features: sub.features }))}
              />
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
