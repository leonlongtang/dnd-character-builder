import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft } from "lucide-react";
import { CLASS_FLAVOUR, shortKey } from "../data/classFlavour";
import type { ClassKey } from "../data/classFlavour";
import { fetchClass } from "../lib/api";
import type { RefClass } from "../types/rules";
import ClassHero from "../components/ClassHero";
import SubclassSection from "../components/SubclassSection";
import ClassRules from "../components/ClassRules";
import RulesText from "../components/RulesText";

const LAST_FIRST_LEVEL = 3;

function BackLink() {
  return (
    <Link to="/classes" className="inline-flex items-center gap-1.5 text-sm text-sub hover:text-ink">
      <ArrowLeft size={16} aria-hidden="true" />
      Back to all classes
    </Link>
  );
}

function NotFound() {
  return (
    <div className="mx-auto max-w-3xl">
      <BackLink />
      <h1 className="mt-6 text-3xl font-medium">We couldn't find that class</h1>
      <p className="mt-2 text-sub">
        There is no class by that name. Head back to the list to see all twelve.
      </p>
    </div>
  );
}

function Rules({ cls }: { cls: RefClass }) {
  const firstFeatures = cls.features.filter((f) => f.level != null && f.level <= LAST_FIRST_LEVEL);
  return (
    <>
      <section aria-labelledby="first-levels">
        <h2 id="first-levels" className="text-2xl font-medium">Your first levels</h2>
        <div className="mt-4 space-y-6">
          {firstFeatures.map((f) => (
            <article key={`${f.level}-${f.name}`}>
              <h3 className="text-lg font-medium">{f.name}</h3>
              <p className="text-xs text-mute">Level {f.level}</p>
              <RulesText text={f.text} className="mt-1 text-sub" />
            </article>
          ))}
        </div>
      </section>
      <SubclassSection subclasses={cls.subclasses ?? []} />
      <ClassRules cls={cls} />
    </>
  );
}

export default function ClassPage() {
  const { key = "" } = useParams();
  const short = shortKey(key);
  const known = Object.keys(CLASS_FLAVOUR).includes(short);

  const [cls, setCls] = useState<RefClass | null>(null);
  const [loading, setLoading] = useState(known);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!known) return;
    let cancelled = false;
    setLoading(true);
    setError(null);
    setCls(null);
    fetchClass(short)
      .then((data) => {
        if (!cancelled) setCls(data);
      })
      .catch((err) => {
        if (!cancelled) setError(err instanceof Error ? err.message : "Failed to load class");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });
    return () => {
      cancelled = true;
    };
  }, [short, known]);

  if (!known || (!loading && !error && !cls)) return <NotFound />;

  return (
    <div>
      <ClassHero key={short} id={short as ClassKey} />
      <div id="rules" className="mx-auto max-w-3xl scroll-mt-4 pt-10">
        {loading && <p className="text-mute" role="status">Loading rules…</p>}
        {error && <p className="text-danger" role="alert">{error}</p>}
        {cls && <Rules cls={cls} />}
      </div>
    </div>
  );
}
