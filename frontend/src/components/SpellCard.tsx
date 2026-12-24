import RulesText from "./RulesText";
import artSlugs from "../data/spell-art.json";
import type { SpellEntry, SpellSource } from "../types/rules";

/** A spell to render. `sources` and `prepared` are optional: the gallery has neither. */
export type CardSpell = Omit<SpellEntry, "sources" | "prepared"> & {
  sources?: SpellSource[];
  prepared?: boolean;
};

const ART = new Set<string>(artSlugs);

function artSlug(key: string): string {
  return key.replace(/^srd-2024_/, "");
}

/** True when `public/spell-art/<slug>.webp` is in the generated manifest. */
export function hasArt(key: string): boolean {
  return ART.has(artSlug(key));
}

const SOURCE_LABELS: Record<SpellSource, string> = {
  class: "Class",
  magic_initiate: "Magic Initiate",
  species: "Species",
};

function components(s: CardSpell): string | null {
  if (s.verbal === null && s.somatic === null && s.material === null) return null;
  const parts: string[] = [];
  if (s.verbal) parts.push("V");
  if (s.somatic) parts.push("S");
  if (s.material) parts.push(s.material_specified ? `M (${s.material_specified})` : "M");
  return parts.length > 0 ? parts.join(", ") : "None";
}

function displayName(s: CardSpell): string {
  if (s.name) return s.name;
  return s.key
    .replace(/^srd-2024_/, "")
    .replace(/-/g, " ")
    .replace(/\b\w/g, (c) => c.toUpperCase());
}

function Fact({ label, value }: { label: string; value: string | null }) {
  if (!value) return null;
  return (
    <div>
      <dt className="inline font-bold">{label}: </dt>
      <dd className="inline">{value}</dd>
    </div>
  );
}

const KEY_TERMS = /\*\*[^*]+\*\*|(\b\d+d\d+\b|\b(?:Strength|Dexterity|Constitution|Intelligence|Wisdom|Charisma) saving throw\b)/g;

/** Bold dice and saving throws, as printed cards do. Text already in bold is left alone. */
function inkKeyTerms(text: string): string {
  return text.replace(KEY_TERMS, (m, term) => (term ? `**${term}**` : m));
}

/** Ink wobble for the card frames (used by `.spell-card` in index.css). */
export function InkFilter() {
  return (
    <svg width="0" height="0" className="absolute" aria-hidden="true">
      <filter id="ink-wobble">
        <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" />
        <feDisplacementMap in="SourceGraphic" scale="4.5" />
      </filter>
    </svg>
  );
}

export function SpellCard({ spell }: { spell: CardSpell }) {
  const comp = components(spell);
  const hasFacts = spell.casting_time || spell.range_text || comp || spell.duration;
  const tags = [
    ...(spell.concentration ? ["Concentration"] : []),
    ...(spell.ritual ? ["Ritual"] : []),
    ...(spell.sources ?? []).map((src) => SOURCE_LABELS[src]),
  ];
  return (
    <li className="spell-card" data-school={spell.school?.toLowerCase()}>
      <h3>{displayName(spell)}</h3>
      {hasArt(spell.key) && (
        <img
          className="spell-art"
          src={`/spell-art/${artSlug(spell.key)}.webp`}
          alt=""
          width={800}
          height={500}
          loading="lazy"
          onError={(e) => {
            e.currentTarget.hidden = true;
          }}
        />
      )}
      {spell.school && <p className="mt-2 italic opacity-75">{spell.school}</p>}
      {hasFacts && (
        <dl className="mt-2">
          <Fact label="Casting Time" value={spell.casting_time} />
          <Fact label="Range" value={spell.range_text} />
          <Fact label="Components" value={comp} />
          <Fact label="Duration" value={spell.duration} />
        </dl>
      )}
      {spell.desc && <RulesText text={inkKeyTerms(spell.desc)} className="mt-3" />}
      {spell.higher_level && (
        <RulesText text={`**At Higher Levels.** ${inkKeyTerms(spell.higher_level)}`} className="mt-3 px-4 text-center" />
      )}
      {(tags.length > 0 || (spell.prepared && spell.level !== 0)) && (
        <div className="mt-4 flex flex-wrap gap-1.5">
          {spell.prepared && spell.level !== 0 && <span className="spell-stamp spell-stamp-tint">Prepared</span>}
          {tags.map((t) => (
            <span key={t} className="spell-stamp">
              {t}
            </span>
          ))}
        </div>
      )}
    </li>
  );
}
