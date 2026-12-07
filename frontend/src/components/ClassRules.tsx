import type { RefClass } from "../types/rules";
import { ABILITY_NAMES } from "../types/wizard";
import RulesText from "./RulesText";

const LEVELS = Array.from({ length: 20 }, (_, i) => i + 1);

export const proficiencyBonus = (level: number) => Math.ceil(level / 4) + 1;

/** Value of a per-level row set at `level`, carrying the last known value forward. */
function countAt(rows: { level: number; count: number }[], level: number): number | null {
  const best = rows.filter((r) => r.level <= level).sort((a, b) => b.level - a.level)[0];
  return best ? best.count : null;
}

/** "1st 4 · 2nd 3" from slots indexed by spell level (index 0 = 1st). */
export function slotsAt(rows: { level: number; slots: number[] }[], level: number): string {
  const best = rows.filter((r) => r.level <= level).sort((a, b) => b.level - a.level)[0];
  if (!best) return "—";
  const ord = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th"];
  const parts = best.slots.map((n, i) => (n > 0 ? `${ord[i]} ${n}` : null)).filter(Boolean);
  return parts.length ? parts.join(" · ") : "—";
}

function Term({ term, children }: { term: string; children: string }) {
  return (
    <p className="text-sm text-sub">
      <span className="font-medium text-ink">{term}:</span> {children}
    </p>
  );
}

export default function ClassRules({ cls }: { cls: RefClass }) {
  const caster = cls.cantrips.length > 0 || cls.prepared_spells.length > 0 || cls.spell_slots.length > 0;
  const featuresByLevel = (lv: number) => cls.features.filter((f) => f.level === lv);
  const unlevelled = cls.features.filter((f) => f.level == null);

  return (
    <details className="mt-12 rounded-lg border border-line bg-card p-4">
      <summary className="cursor-pointer rounded text-2xl font-medium focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent-hi">
        Full rules
      </summary>

      <div className="mt-4 space-y-8">
        <section aria-label="Key terms" className="space-y-1">
          {cls.hit_die != null && (
            <Term term={`Hit die (d${cls.hit_die})`}>
              The die you roll to see how many hit points you gain each time you level up.
            </Term>
          )}
          {cls.saves.length > 0 && (
            <Term term={`Saving throws (${cls.saves.map((a) => ABILITY_NAMES[a]).join(", ")})`}>
              Rolls you make to resist a bad effect; you are better at these two.
            </Term>
          )}
          {caster && (
            <>
              <Term term="Cantrips">Simple spells you can cast as often as you like.</Term>
              <Term term="Spell slots">
                Spent to cast stronger spells; they come back after a long rest.
              </Term>
            </>
          )}
        </section>

        <div>
          <h3 className="text-lg font-medium">Level table</h3>
          <div className="mt-2 overflow-x-auto" tabIndex={0} role="region" aria-label="Level table, scrolls sideways">
            <table className="w-full min-w-max border-collapse text-left text-sm">
              <caption className="sr-only">{cls.name} progression, levels 1 to 20</caption>
              <thead>
                <tr className="border-b border-line text-mute">
                  <th scope="col" className="px-2 py-1 font-medium">Level</th>
                  <th scope="col" className="px-2 py-1 font-medium">Proficiency bonus</th>
                  <th scope="col" className="px-2 py-1 font-medium">Features</th>
                  {caster && <th scope="col" className="px-2 py-1 font-medium">Cantrips</th>}
                  {caster && <th scope="col" className="px-2 py-1 font-medium">Prepared spells</th>}
                  {caster && <th scope="col" className="px-2 py-1 font-medium">Spell slots</th>}
                </tr>
              </thead>
              <tbody>
                {LEVELS.map((lv) => (
                  <tr key={lv} className="border-b border-line/50 align-top">
                    <th scope="row" className="px-2 py-1 font-medium">{lv}</th>
                    <td className="px-2 py-1">+{proficiencyBonus(lv)}</td>
                    <td className="px-2 py-1">{featuresByLevel(lv).map((f) => f.name).join(", ") || "—"}</td>
                    {caster && <td className="px-2 py-1">{countAt(cls.cantrips, lv) ?? "—"}</td>}
                    {caster && <td className="px-2 py-1">{countAt(cls.prepared_spells, lv) ?? "—"}</td>}
                    {caster && <td className="whitespace-nowrap px-2 py-1">{slotsAt(cls.spell_slots, lv)}</td>}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div>
          <h3 className="text-lg font-medium">All features</h3>
          <div className="mt-2 space-y-4">
            {[...cls.features.filter((f) => f.level != null), ...unlevelled].map((f) => (
              <article key={`${f.level}-${f.name}`}>
                <h4 className="font-medium">{f.name}</h4>
                {f.level != null && <p className="text-xs text-mute">Level {f.level}</p>}
                <RulesText text={f.text} className="text-sm text-sub" />
              </article>
            ))}
          </div>
        </div>

        {cls.skill_choice && (
          <div>
            <h3 className="text-lg font-medium">Skills</h3>
            <p className="mt-1 text-sm text-sub">
              Choose {cls.skill_choice.count} from: {cls.skill_choice.options.join(", ")}.
            </p>
          </div>
        )}

        {cls.equipment_options.length > 0 && (
          <div>
            <h3 className="text-lg font-medium">Starting equipment</h3>
            <ul className="mt-1 space-y-1 text-sm text-sub">
              {cls.equipment_options.map((o) => (
                <li key={o.letter}>
                  <span className="font-medium text-ink">Option {o.letter}:</span> {o.text}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </details>
  );
}
