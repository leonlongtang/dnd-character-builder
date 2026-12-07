import { useState } from "react";
import { classImagePath } from "../data/classFlavour";
import type { RefClass } from "../types/rules";
import RulesText from "./RulesText";

function Banner({ subclassKey }: { subclassKey: string }) {
  const [failed, setFailed] = useState(false);
  if (failed) return null;
  return (
    <img
      src={classImagePath(subclassKey)}
      alt=""
      onError={() => setFailed(true)}
      className="mb-3 h-32 w-full rounded-lg object-cover sm:h-40"
    />
  );
}

function Features({ sub }: { sub: RefClass }) {
  return (
    <>
      {sub.desc && <RulesText text={sub.desc} className="mt-1 text-sub" />}
      {sub.features.length > 0 && (
        <ul className="mt-3 space-y-3">
          {sub.features.map((f) => (
            <li key={`${f.level}-${f.name}`}>
              <p className="font-medium">
                {f.name}
                {f.level != null && <span className="ml-2 text-xs font-normal text-mute">Level {f.level}</span>}
              </p>
              <RulesText text={f.text} className="text-sm text-sub" />
            </li>
          ))}
        </ul>
      )}
    </>
  );
}

/**
 * Subclass cards for a base class: 2024 SRD subclasses open, converted 2014 ones folded with
 * their source book. Renders nothing when there are no subclasses.
 */
export default function SubclassSection({ subclasses }: { subclasses: RefClass[] }) {
  if (subclasses.length === 0) return null;
  const official = subclasses.filter((s) => !s.source);
  const legacy = subclasses.filter((s) => s.source);
  return (
    <section aria-labelledby="subclasses" className="mt-12">
      <h2 id="subclasses" className="text-2xl font-medium">Subclasses</h2>
      <div className="mt-4 space-y-8">
        {official.map((sub) => (
          <article key={sub.key}>
            <Banner subclassKey={sub.key} />
            <h3 className="text-lg font-medium">{sub.name}</h3>
            <Features sub={sub} />
          </article>
        ))}
      </div>
      {legacy.length > 0 && (
        <div className="mt-10">
          <h3 className="text-lg font-medium">More subclasses</h3>
          <p className="mt-1 text-sm text-mute">
            Third-party subclasses written for the 2014 rules. Features listed before level 3 are gained at level 3.
          </p>
          <div className="mt-3 divide-y divide-line border-y border-line">
            {legacy.map((sub) => (
              <details key={sub.key} className="group py-3">
                <summary className="flex cursor-pointer items-baseline justify-between gap-3">
                  <span className="font-medium">{sub.name}</span>
                  <span className="text-xs text-mute">{sub.source}</span>
                </summary>
                <div className="pb-2">
                  <Features sub={sub} />
                </div>
              </details>
            ))}
          </div>
        </div>
      )}
    </section>
  );
}
