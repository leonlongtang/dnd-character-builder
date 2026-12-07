import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import RulesText from "../components/RulesText";
import { fetchCharacterSpells } from "../lib/api";
import type { SpellEntry, SpellSource, SpellsData } from "../types/rules";
import { ABILITY_LABELS, formatModifier } from "../lib/characterSheet";

const SOURCE_LABELS: Record<SpellSource, string> = {
  class: "Class",
  magic_initiate: "Magic Initiate",
  species: "Species",
};

function components(s: SpellEntry): string | null {
  if (s.verbal === null && s.somatic === null && s.material === null) return null;
  const parts: string[] = [];
  if (s.verbal) parts.push("V");
  if (s.somatic) parts.push("S");
  if (s.material) parts.push(s.material_specified ? `M (${s.material_specified})` : "M");
  return parts.length > 0 ? parts.join(", ") : "None";
}

function displayName(s: SpellEntry): string {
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
function InkFilter() {
  return (
    <svg width="0" height="0" className="absolute" aria-hidden="true">
      <filter id="ink-wobble">
        <feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="7" />
        <feDisplacementMap in="SourceGraphic" scale="4.5" />
      </filter>
    </svg>
  );
}

function SpellCard({ spell }: { spell: SpellEntry }) {
  const comp = components(spell);
  const hasFacts = spell.casting_time || spell.range_text || comp || spell.duration;
  const tags = [
    ...(spell.concentration ? ["Concentration"] : []),
    ...(spell.ritual ? ["Ritual"] : []),
    ...spell.sources.map((src) => SOURCE_LABELS[src]),
  ];
  return (
    <li className="spell-card" data-school={spell.school?.toLowerCase()}>
      <h3>{displayName(spell)}</h3>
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

function Header({ data }: { data: SpellsData }) {
  const sc = data.spellcasting;
  if (!sc) return null;
  return (
    <section className="mb-6 rounded-lg border border-line bg-card p-4" aria-label="Spellcasting">
      <dl className="flex flex-wrap gap-x-8 gap-y-2 text-sm">
        <div>
          <dt className="text-xs text-mute">Ability</dt>
          <dd>{ABILITY_LABELS[sc.ability]}</dd>
        </div>
        <div>
          <dt className="text-xs text-mute">Spell save DC</dt>
          <dd className="tabular-nums">{sc.save_dc}</dd>
        </div>
        <div>
          <dt className="text-xs text-mute">Spell attack</dt>
          <dd className="tabular-nums">{formatModifier(sc.attack_bonus)}</dd>
        </div>
      </dl>
      {data.slots.some((n) => n > 0) && (
        <ul className="mt-3 flex flex-wrap gap-2" aria-label="Spell slots">
          {data.slots.map((n, i) =>
            n > 0 ? (
              <li key={i} className="rounded-lg border border-line px-2 py-1 text-sm">
                Level {i + 1}: {n}
              </li>
            ) : null,
          )}
        </ul>
      )}
    </section>
  );
}

export default function SpellsPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const [data, setData] = useState<SpellsData | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!characterId) return;
    let live = true;
    setLoading(true);
    setError(null);
    fetchCharacterSpells(characterId)
      .then((d) => live && setData(d))
      .catch((e) => live && setError(e instanceof Error ? e.message : "Failed to load spells"))
      .finally(() => live && setLoading(false));
    return () => {
      live = false;
    };
  }, [characterId]);

  if (!characterId) return null;
  if (loading) return <p className="p-4 text-mute" role="status">Loading…</p>;
  if (error) return <p className="p-4 text-danger" role="alert">{error}</p>;
  if (!data) return <p className="p-4 text-mute">Spells not found.</p>;

  const levels = Array.from(
    new Set(data.spells.filter((s) => s.level !== null).map((s) => s.level as number)),
  ).sort((a, b) => a - b);
  const groups: { key: string; title: string; spells: SpellEntry[] }[] = levels.map((lvl) => ({
    key: String(lvl),
    title: lvl === 0 ? "Cantrips" : `Level ${lvl}`,
    spells: data.spells.filter((s) => s.level === lvl),
  }));
  const unleveled = data.spells.filter((s) => s.level === null);
  if (unleveled.length > 0) groups.push({ key: "other", title: "Other spells", spells: unleveled });

  return (
    <div className="mx-auto max-w-5xl">
      <Link to={`/characters/${characterId}`} className="text-sm text-accent hover:underline">
        ← Back to character
      </Link>
      <h1 className="mb-6 mt-3 text-2xl font-medium">Spells</h1>
      <InkFilter />
      <Header data={data} />
      {data.spells.length === 0 && <p className="text-sm text-mute">No spells.</p>}
      {groups.map((g) => (
        <section key={g.key} className="mb-8" aria-label={g.title}>
          <h2 className="mb-3 text-lg font-medium">{g.title}</h2>
          <ul className="grid gap-6 sm:grid-cols-2">
            {g.spells.map((s) => (
              <SpellCard key={s.key} spell={s} />
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
