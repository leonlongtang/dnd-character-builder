import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { ArrowLeft, ChevronDown } from "lucide-react";
import { CLASS_FLAVOUR, classImagePath, getClassIcon, shortKey } from "../data/classFlavour";
import type { ClassFlavour } from "../data/classFlavour";
import { fetchClass } from "../lib/api";
import type { RefClass } from "../types/rules";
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

function Hero({ cls, flavour, id }: { cls: RefClass; flavour: ClassFlavour; id: string }) {
  const [imageFailed, setImageFailed] = useState(false);
  const Icon = getClassIcon(cls.key);
  const tags = [flavour.role, flavour.difficulty, flavour.mainStat];

  return (
    <section
      className="relative -mx-4 -mt-8 flex min-h-[calc(100svh-3.5rem)] flex-col justify-end overflow-hidden sm:-mx-6 md:justify-center"
      style={{ backgroundColor: flavour.colour }}
    >
      {imageFailed ? (
        <div className="absolute inset-0 flex items-center justify-center md:justify-end md:pr-[12%]" aria-hidden="true">
          <Icon className="h-40 w-40 text-white/30 md:h-72 md:w-72" strokeWidth={1} />
        </div>
      ) : (
        <img
          src={classImagePath(id)}
          alt=""
          onError={() => setImageFailed(true)}
          className="absolute inset-0 h-full w-full object-cover object-[80%_center]"
        />
      )}
      {/* Scrim: bottom-up on phones, left-to-right on desktop */}
      <div
        className="absolute inset-0 bg-gradient-to-t from-black/95 via-black/90 to-black/60 md:bg-gradient-to-r md:from-black/90 md:via-black/70 md:to-transparent"
        aria-hidden="true"
      />

      <div className="relative z-10 flex flex-col gap-2 px-4 pb-4 pt-6 text-white md:gap-4 sm:px-6 md:max-w-[62%] md:px-12 md:py-12 lg:max-w-[55%]">
        <div>
          <BackLink />
        </div>
        <h1 className="text-3xl font-medium md:text-6xl">{cls.name}</h1>
        <p className="text-base text-white md:text-2xl">{flavour.tagline}</p>
        <ul className="flex flex-wrap gap-2">
          {tags.map((t) => (
            <li key={t} className="rounded-full border border-white/40 bg-black/50 px-2.5 py-0.5 text-xs md:px-3 md:py-1 md:text-sm">
              {t}
            </li>
          ))}
        </ul>
        <p className="max-w-prose text-sm leading-snug text-white md:text-base md:leading-relaxed">{flavour.flavour}</p>
        <p className="max-w-prose text-sm font-medium text-white md:text-base">
          <span className="text-accent-hi">Pick this if: </span>
          {flavour.pickIf}
        </p>
        <a href="#rules" className="inline-flex items-center gap-1 self-start text-sm text-white/90 hover:text-white">
          Scroll for rules
          <ChevronDown size={16} aria-hidden="true" />
        </a>
      </div>
    </section>
  );
}

export default function ClassPage() {
  const { key = "" } = useParams();
  const short = shortKey(key);
  const flavour = (CLASS_FLAVOUR as Record<string, ClassFlavour>)[short];

  const [cls, setCls] = useState<RefClass | null>(null);
  const [loading, setLoading] = useState(!!flavour);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!flavour) return;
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
  }, [short, flavour]);

  if (!flavour) return <NotFound />;
  if (loading) return <p className="text-mute" role="status">Loading class…</p>;
  if (error)
    return (
      <div className="mx-auto max-w-3xl">
        <BackLink />
        <p className="mt-6 text-danger" role="alert">{error}</p>
      </div>
    );
  if (!cls) return <NotFound />;

  const firstFeatures = cls.features.filter((f) => f.level != null && f.level <= LAST_FIRST_LEVEL);

  return (
    <div>
      <Hero cls={cls} flavour={flavour} id={short} />
      <div id="rules" className="mx-auto max-w-3xl scroll-mt-4 pt-10">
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
      </div>
    </div>
  );
}
