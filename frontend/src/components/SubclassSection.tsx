import { useState } from "react";
import { classImagePath } from "../data/classFlavour";
import type { RefClass } from "../types/rules";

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

/** Subclass cards for a base class. Renders nothing when there are no subclasses. */
export default function SubclassSection({ subclasses }: { subclasses: RefClass[] }) {
  if (subclasses.length === 0) return null;
  return (
    <section aria-labelledby="subclasses" className="mt-12">
      <h2 id="subclasses" className="text-2xl font-medium">Subclasses</h2>
      <div className="mt-4 space-y-8">
        {subclasses.map((sub) => (
          <article key={sub.key}>
            <Banner subclassKey={sub.key} />
            <h3 className="text-lg font-medium">{sub.name}</h3>
            {sub.desc && <p className="mt-1 whitespace-pre-line text-sub">{sub.desc}</p>}
            {sub.features.length > 0 && (
              <ul className="mt-3 space-y-3">
                {sub.features.map((f) => (
                  <li key={`${f.level}-${f.name}`}>
                    <p className="font-medium">
                      {f.name}
                      {f.level != null && <span className="ml-2 text-xs font-normal text-mute">Level {f.level}</span>}
                    </p>
                    <p className="whitespace-pre-line text-sm text-sub">{f.text}</p>
                  </li>
                ))}
              </ul>
            )}
          </article>
        ))}
      </div>
    </section>
  );
}
