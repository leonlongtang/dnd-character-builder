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

  if (loading) return <p className="text-mute" role="status">Loading classes…</p>;
  if (error) return <p className="text-danger" role="alert">{error}</p>;

  return (
    <div className="mx-auto max-w-5xl">
      <header className="mb-8">
        <h1 className="text-3xl font-medium">Classes and subclasses</h1>
        <p className="mt-1 text-sm text-sub">The 2024 SRD classes and subclasses, with their opening features</p>
        <SrdNote />
      </header>

      {classes.length === 0 ? (
        <p className="text-mute">No classes found. Has the reference data been seeded?</p>
      ) : (
        <div className="grid items-start gap-4 md:grid-cols-2">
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
  );
}
