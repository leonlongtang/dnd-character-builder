import { useEffect, useState } from "react";
import ClassTile from "../components/ClassTile";
import { SrdNote } from "../components/wizard/ui";
import { fetchClasses } from "../lib/api";
import type { RefClass } from "../types/rules";

/** Reference data never changes at runtime. Kept so the tiles are there at once when coming back from a class. */
let loaded: RefClass[] | null = null;

export default function ClassesPage() {
  const [classes, setClasses] = useState<RefClass[]>(loaded ?? []);
  const [loading, setLoading] = useState(!loaded);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (loaded) return;
    let cancelled = false;
    fetchClasses()
      .then((data) => {
        if (data.length > 0) loaded = data;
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
        <h1 className="text-3xl font-medium">Classes</h1>
        <p className="mt-1 text-sm text-sub">Pick a class to see what it is like to play</p>
        <SrdNote />
      </header>

      {classes.length === 0 ? (
        <p className="text-mute">No classes found. Has the reference data been seeded?</p>
      ) : (
        <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {classes.map((c) => (
            <li key={c.key} className="flex [&>a]:w-full">
              <ClassTile classKey={c.key} name={c.name} />
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
