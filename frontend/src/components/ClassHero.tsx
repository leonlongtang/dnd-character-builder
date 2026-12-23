import { useEffect, useLayoutEffect, useRef, useState } from "react";
import type { CSSProperties } from "react";
import { Link } from "react-router-dom";
import { ArrowLeft, ArrowRight, ChevronDown } from "lucide-react";
import { CLASS_FLAVOUR, classImagePath, getClassIcon } from "../data/classFlavour";
import type { ClassKey } from "../data/classFlavour";
import { CLASS_ACTIONS } from "../lib/classArt/actions";
import type { ClassArtEngine } from "../lib/classArt/engine";
import { arrivalFrom, fly, leaveFrom, tileEnd } from "../lib/classArt/expand";
import { artStyle, heroArt, prefersStill } from "../lib/classArt/layout";

const KEYS = Object.keys(CLASS_FLAVOUR) as ClassKey[];
const title = (id: string) => id[0].toUpperCase() + id.slice(1);
/** Let the text settle before the signature move plays on arrival. */
const FIRST_CAST_MS = 450;

const step = (i: number) => ({ "--i": i }) as CSSProperties;

function Neighbour({ id, label, children }: { id: ClassKey; label: string; children: React.ReactNode }) {
  return (
    <Link to={`/classes/${id}`} aria-label={`${label}: ${title(id)}`} className="class-hero-pill">
      {children}
    </Link>
  );
}

/** Full-screen opening of a class page. Give it `key={id}`: every class starts fresh. */
export default function ClassHero({ id }: { id: ClassKey }) {
  const flavour = CLASS_FLAVOUR[id];
  const name = title(id);
  const Icon = getClassIcon(id);
  const at = KEYS.indexOf(id);

  const stageRef = useRef<HTMLDivElement>(null);
  const artRef = useRef<HTMLImageElement>(null);
  const engineRef = useRef<ClassArtEngine | null>(null);
  const [imageFailed, setImageFailed] = useState(false);
  const [arrived, setArrived] = useState(false);
  const [alive, setAlive] = useState(false);

  // Keep the picture framed on the character.
  useLayoutEffect(() => {
    const stage = stageRef.current;
    if (!stage) return;
    const place = () => {
      if (artRef.current)
        Object.assign(artRef.current.style, artStyle(heroArt(id, stage.clientWidth, stage.clientHeight)));
      engineRef.current?.resize();
    };
    place();
    const observer = new ResizeObserver(place);
    observer.observe(stage);
    return () => observer.disconnect();
  }, [id]);

  // Grow out of the tile that was tapped, and note where we are for the way back.
  useLayoutEffect(() => {
    const stage = stageRef.current;
    if (!stage) return;
    window.scrollTo(0, 0);
    let flight: { cancel: () => void } | null = null;
    let raf = 0;
    const from = arrivalFrom("tile", id);
    if (from) {
      const rect = stage.getBoundingClientRect();
      const to = { rect, art: heroArt(id, rect.width, rect.height), radius: "0px" };
      flight = fly(classImagePath(id), tileEnd(from), to, () => setArrived(true));
    } else {
      raf = requestAnimationFrame(() => setArrived(true));
    }
    return () => {
      cancelAnimationFrame(raf);
      flight?.cancel();
      leaveFrom("hero", id, stage);
    };
  }, [id]);

  // The animation code is its own chunk; start fetching it while the picture is still growing.
  useEffect(() => {
    if (!prefersStill()) import("../lib/classArt/engine").catch(() => {});
  }, []);

  useEffect(() => {
    const stage = stageRef.current;
    if (!arrived || imageFailed || !stage || prefersStill()) return;
    let cancelled = false;
    let timer = 0;
    import("../lib/classArt/engine")
      .then(({ startClassArt }) => (cancelled ? null : startClassArt(stage, id)))
      .then((engine) => {
        if (!engine) return;
        if (cancelled) return engine.destroy();
        engineRef.current = engine;
        setAlive(true);
        timer = window.setTimeout(engine.cast, FIRST_CAST_MS);
      })
      .catch(() => {}); // the still picture stays
    return () => {
      cancelled = true;
      window.clearTimeout(timer);
      engineRef.current?.destroy();
      engineRef.current = null;
    };
  }, [arrived, imageFailed, id]);

  return (
    <section
      className="class-hero"
      data-arrived={arrived || undefined}
      onPointerMove={(e) =>
        engineRef.current?.point((e.clientX / window.innerWidth) * 2 - 1, (e.clientY / window.innerHeight) * 2 - 1)
      }
    >
      <div ref={stageRef} className="class-stage" onClick={() => engineRef.current?.cast()}>
        {imageFailed ? (
          <div
            className="absolute inset-0 flex items-center justify-center md:justify-end md:pr-[12%]"
            style={{ backgroundColor: flavour.colour }}
            aria-hidden="true"
          >
            <Icon className="h-40 w-40 text-white/30 md:h-72 md:w-72" strokeWidth={1} />
          </div>
        ) : (
          <img ref={artRef} src={classImagePath(id)} alt="" onError={() => setImageFailed(true)} />
        )}
      </div>
      <div className="class-scrim" aria-hidden="true" />

      <div className="class-hero-bar">
        <Link to="/classes" className="class-hero-pill">
          <ArrowLeft size={16} aria-hidden="true" />
          All classes
        </Link>
        <span className="flex gap-2">
          <Neighbour id={KEYS[(at + KEYS.length - 1) % KEYS.length]} label="Previous class">
            <ArrowLeft size={16} aria-hidden="true" />
          </Neighbour>
          <Neighbour id={KEYS[(at + 1) % KEYS.length]} label="Next class">
            <ArrowRight size={16} aria-hidden="true" />
          </Neighbour>
        </span>
      </div>

      <div className="class-hero-copy">
        <h1>
          <span className="sr-only">{name}</span>
          <span aria-hidden="true">
            {[...name].map((letter, i) => (
              <i key={i} style={step(i)}>
                {letter}
              </i>
            ))}
          </span>
        </h1>
        <p className="text-lg text-white md:text-2xl" style={step(3)}>
          {flavour.tagline}
        </p>
        <ul className="flex flex-wrap gap-2" style={step(4)}>
          {[flavour.role, flavour.difficulty, flavour.mainStat].map((t) => (
            <li key={t} className="rounded-full border border-white/35 bg-black/45 px-3 py-0.5 text-sm text-white">
              {t}
            </li>
          ))}
        </ul>
        <p className="max-w-prose leading-relaxed text-white/90" style={step(5)}>
          {flavour.flavour}
        </p>
        <p className="max-w-prose font-medium text-white" style={step(6)}>
          <span className="text-accent-hi">Pick this if: </span>
          {flavour.pickIf}
        </p>
        <a
          href="#rules"
          className="inline-flex items-center gap-1 self-start text-sm text-white/90 hover:text-white"
          style={step(7)}
        >
          Scroll for rules
          <ChevronDown size={16} aria-hidden="true" />
        </a>
        {alive && (
          <button type="button" className="class-hero-action" onClick={() => engineRef.current?.cast()}>
            {CLASS_ACTIONS[id]}
          </button>
        )}
      </div>
    </section>
  );
}
