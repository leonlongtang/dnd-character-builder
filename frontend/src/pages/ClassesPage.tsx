import { useEffect, useState } from "react";
import DndClassCard from "../components/DndClassCard";
import { CLASS_DESCRIPTIONS } from "../data/classDescriptions";
import { SRD_SUBCLASS_INDICES, SUBCLASS_FEEL } from "../data/subclassDescriptions";
import { fetchDndClass, fetchDndClasses, fetchDndSubclass } from "../lib/api";

interface DndClassList {
  index: string;
  name: string;
}

interface ClassDetail {
  index: string;
  name: string;
  hit_die?: number;
  saving_throws?: Array<{ index: string; name: string }>;
  spellcasting?: { spellcasting_ability?: { name: string } };
  subclasses?: Array<{ index: string; name: string }>;
}

interface SubclassDetail {
  index: string;
  name: string;
  subclass_flavor?: string;
  desc?: string[];
}

/** Fallback list from our curated descriptions when the API has no classes (e.g. seed not run). */
function fallbackClassList(): DndClassList[] {
  return Object.keys(CLASS_DESCRIPTIONS).map((index) => ({
    index,
    name: index.charAt(0).toUpperCase() + index.slice(1).replace(/-/g, " "),
  }));
}

export default function ClassesPage() {
  const [classes, setClasses] = useState<DndClassList[]>([]);
  const [details, setDetails] = useState<Record<string, ClassDetail>>({});
  const [subclassDetails, setSubclassDetails] = useState<Record<string, SubclassDetail>>({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let cancelled = false;
    setLoading(true);
    setError(null);

    async function load() {
      // 1) Get class list: API or fallback from our CLASS_DESCRIPTIONS
      let classList: DndClassList[];
      try {
        const list = await fetchDndClasses();
        classList = list?.length ? list : fallbackClassList();
      } catch {
        classList = fallbackClassList();
      }
      if (cancelled) return;
      setClasses(classList);

      // 2) Fetch each class detail; don't fail the page if one 404s (e.g. seed not run)
      const detailResults = await Promise.all(
        classList.map((cls) =>
          fetchDndClass(cls.index).then(
            (data) => ({ index: cls.index, data }),
            () => ({ index: cls.index, data: null as Record<string, unknown> | null })
          )
        )
      );
      if (cancelled) return;
      const detailMap: Record<string, ClassDetail> = {};
      detailResults.forEach(({ index, data }) => {
        const cls = classList.find((c) => c.index === index);
        if (!cls) return;
        if (data) {
          detailMap[index] = {
            index: (data.index as string) ?? cls.index,
            name: (data.name as string) ?? cls.name,
            hit_die: data.hit_die as number | undefined,
            saving_throws: data.saving_throws as ClassDetail["saving_throws"],
            spellcasting: data.spellcasting as ClassDetail["spellcasting"],
            subclasses: data.subclasses as ClassDetail["subclasses"],
          };
        }
      });
      setDetails(detailMap);

      // 3) Fetch subclass details (optional; page still works without them)
      const subResults = await Promise.allSettled(
        SRD_SUBCLASS_INDICES.map((idx) => fetchDndSubclass(idx))
      );
      if (cancelled) return;
      const subMap: Record<string, SubclassDetail> = {};
      SRD_SUBCLASS_INDICES.forEach((idx, i) => {
        const res = subResults[i];
        if (res.status !== "fulfilled" || !res.value) return;
        const data = res.value as Record<string, unknown>;
        subMap[idx] = {
          index: (data.index as string) ?? idx,
          name: (data.name as string) ?? idx,
          subclass_flavor: data.subclass_flavor as string | undefined,
          desc: data.desc as string[] | undefined,
        };
      });
      setSubclassDetails(subMap);
    }

    load()
      .catch((err) => {
        if (!cancelled) {
          setError(err instanceof Error ? err.message : "Failed to load classes");
        }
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
            A quick guide to what each class does and how it feels to play. Choose your path before
            you build your character.
          </p>
        </header>

        <div className="grid gap-6 sm:grid-cols-2">
          {classes.map((c) => {
            const detail = details[c.index];
            const desc = CLASS_DESCRIPTIONS[c.index];
            const hitDie = detail?.hit_die;
            const savingThrows = detail?.saving_throws;
            const isCaster = !!detail?.spellcasting;
            const subclassesData =
              detail?.subclasses?.map((sub) => {
                const subDetail = subclassDetails[sub.index];
                const descLines = subDetail?.desc;
                const firstDesc = descLines?.length ? descLines[0] : undefined;
                return {
                  name: sub.name,
                  flavor: subDetail?.subclass_flavor,
                  firstDesc,
                  feel: SUBCLASS_FEEL[sub.index],
                };
              }) ?? [];

            return (
              <DndClassCard
                key={c.index}
                classIndex={c.index}
                name={c.name}
                hitDie={hitDie}
                isCaster={isCaster}
                savingThrows={savingThrows}
                shortDescription={desc?.shortDescription}
                feel={desc?.feel}
                subclasses={subclassesData}
              />
            );
          })}
        </div>
      </div>
    </div>
  );
}
