import { useState } from "react";
import { Link } from "react-router-dom";
import { CLASS_FLAVOUR, classImagePath, getClassIcon, shortKey } from "../data/classFlavour";
import type { ClassKey } from "../data/classFlavour";

/** One picture tile on the classes index. The whole tile is a single link to the class page. */
export default function ClassTile({ classKey, name }: { classKey: string; name: string }) {
  const [imageFailed, setImageFailed] = useState(false);
  const id = shortKey(classKey);
  const flavour = CLASS_FLAVOUR[id as ClassKey] as (typeof CLASS_FLAVOUR)[ClassKey] | undefined;
  const Icon = getClassIcon(classKey);
  const tags = flavour ? [flavour.role, flavour.difficulty] : [];

  return (
    <Link
      to={`/classes/${id}`}
      className="group flex flex-col overflow-hidden rounded-xl border border-line bg-card focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent hover:border-accent"
    >
      <div
        className="relative aspect-video w-full overflow-hidden"
        style={{ backgroundColor: flavour?.colour ?? "#44505c" }}
        aria-hidden="true"
      >
        {imageFailed ? (
          <div className="absolute inset-0 flex items-center justify-center">
            <Icon className="h-14 w-14 text-white/70" strokeWidth={1.25} />
          </div>
        ) : (
          <img
            src={classImagePath(id)}
            alt=""
            loading="lazy"
            onError={() => setImageFailed(true)}
            className="absolute inset-0 h-full w-full object-cover"
          />
        )}
      </div>
      <div className="flex flex-1 flex-col gap-2 p-4">
        <h2 className="font-serif text-2xl">{name}</h2>
        {flavour && <p className="text-sm text-sub">{flavour.tagline}</p>}
        {tags.length > 0 && (
          <ul className="mt-auto flex flex-wrap gap-2 pt-1">
            {tags.map((t) => (
              <li key={t} className="rounded-full border border-line px-2.5 py-0.5 text-xs text-sub">
                {t}
              </li>
            ))}
          </ul>
        )}
      </div>
    </Link>
  );
}
