import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { useUser } from "../contexts/UserContext";
import { deleteCharacter, fetchCharacter, fetchClasses, fetchSpecies } from "../lib/api";
import { ABILITIES, ABILITY_LABELS, formatModifier, nameLookup } from "../lib/characterSheet";
import type { CharacterView } from "../types/rules";
import RulesText from "../components/RulesText";

function Stat({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="flex items-baseline justify-between gap-3 border-t border-line py-3">
      <dt className="text-sm text-sub">{label}</dt>
      <dd className="text-xl font-medium tabular-nums">{value}</dd>
    </div>
  );
}

/** Proficiency mark: ring (none), dot (proficient), diamond (expertise). */
function Mark({ level }: { level: "none" | "proficient" | "expertise" }) {
  const shape = {
    none: "rounded-full border border-edge",
    proficient: "rounded-full bg-accent",
    expertise: "rotate-45 bg-accent",
  }[level];
  return (
    <span className="mr-3 inline-block w-2">
      <span aria-hidden="true" className={`inline-block h-2 w-2 ${shape}`} />
      {level !== "none" && <span className="sr-only">{level}: </span>}
    </span>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="mb-6" aria-label={title}>
      <h2 className="mb-2 text-lg font-medium">{title}</h2>
      {children}
    </section>
  );
}

function TextList({ items, empty = "None" }: { items: string[]; empty?: string }) {
  if (items.length === 0) return <p className="text-sm text-mute">{empty}</p>;
  return (
    <ul className="flex flex-wrap gap-2">
      {items.map((x) => (
        <li key={x} className="rounded-md bg-raised px-2 py-1 text-sm text-ink">
          {x}
        </li>
      ))}
    </ul>
  );
}

export default function CharacterDetailPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const navigate = useNavigate();
  const { userId } = useUser();
  const [character, setCharacter] = useState<CharacterView | null>(null);
  const [names, setNames] = useState<{ cls: (k: string | null | undefined) => string; species: (k: string | null | undefined) => string } | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [deleting, setDeleting] = useState(false);

  useEffect(() => {
    if (!characterId) return;
    setLoading(true);
    Promise.all([fetchCharacter(characterId), fetchClasses(), fetchSpecies()])
      .then(([ch, classes, species]) => {
        setCharacter(ch);
        const all = classes.flatMap((c) => [c, ...(c.subclasses ?? [])]);
        setNames({ cls: nameLookup(all), species: nameLookup(species) });
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, [characterId]);

  async function handleDelete() {
    if (!characterId || !character) return;
    const name = character.sheet?.name ?? character.choices.name;
    if (!window.confirm(`Delete "${name}"? This cannot be undone.`)) return;
    setDeleting(true);
    try {
      await deleteCharacter(characterId);
      navigate(character.campaign_id ? `/campaigns/${character.campaign_id}/lobby` : "/campaigns", { replace: true });
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to delete");
    } finally {
      setDeleting(false);
    }
  }

  if (!characterId) return null;
  if (loading) return <p className="p-4 text-mute" role="status">Loading…</p>;
  if (error) return <p className="p-4 text-danger" role="alert">{error}</p>;
  if (!character || !names) return <p className="p-4 text-mute">Character not found.</p>;

  const { choices, sheet } = character;
  const back = character.campaign_id ? `/campaigns/${character.campaign_id}/lobby` : "/campaigns";
  const isOwner = !!userId && character.user_id === userId;
  const cls = names.cls(choices.class_key);
  const sub = choices.subclass_key ? ` (${names.cls(choices.subclass_key)})` : "";

  return (
    <div className="mx-auto max-w-5xl">
      <div className="mb-4 flex items-center justify-between">
        <Link to={back} className="text-sm text-accent hover:underline">
          ← Back
        </Link>
        <span className="flex gap-2">
          {isOwner && character.pending.next_level !== null && (
            <Link
              to={`/characters/${characterId}/level-up`}
              className="rounded-lg bg-accent px-3 py-2 text-sm text-on-accent hover:bg-accent-hi"
            >
              Level up
            </Link>
          )}
          <Link
            to={`/characters/${characterId}/edit`}
            className="rounded-lg border border-line px-3 py-2 text-sm hover:bg-raised"
          >
            Edit
          </Link>
          <button
            type="button"
            onClick={handleDelete}
            disabled={deleting}
            className="rounded-lg border border-danger/40 px-3 py-2 text-sm text-danger hover:bg-danger/10 disabled:opacity-50"
          >
            {deleting ? "Deleting…" : "Delete"}
          </button>
        </span>
      </div>

      <h1 className="font-serif text-4xl sm:text-5xl">
        {sheet?.name ?? choices.name}
      </h1>
      <p className="mb-8 mt-1 text-sub">
        {names.species(choices.species_key)} {cls}
        {sub} {sheet?.level ?? choices.levels.length + 1}
      </p>

      {!sheet ? (
        <p className="text-danger" role="alert">The sheet could not be derived for this character.</p>
      ) : (
        <div className="grid gap-x-10 lg:grid-cols-[260px_minmax(0,1fr)] lg:items-start">
          <div className="lg:col-start-2">
            <Section title="Ability scores">
              <div className="grid grid-cols-3 gap-px overflow-hidden rounded-xl border border-line bg-line sm:grid-cols-6">
                {ABILITIES.map((a) => (
                  <div key={a} className="bg-card py-4 text-center tabular-nums">
                    <div className="text-xs text-mute">{ABILITY_LABELS[a]}</div>
                    <div className="py-1 text-3xl font-medium">{formatModifier(sheet.modifiers[a])}</div>
                    <div className="text-sm text-sub">{sheet.scores[a]}</div>
                  </div>
                ))}
              </div>
            </Section>
          </div>

          <aside className="mb-6 lg:sticky lg:top-6 lg:col-start-1 lg:row-span-2 lg:row-start-1">
            <section aria-label="Combat" className="rounded-xl border border-line bg-card px-5 pt-5 pb-2">
              <h2 className="text-sm text-sub">Hit points</h2>
              <p className="mt-1 mb-4 text-4xl font-medium tabular-nums">
                <span className="text-accent">{sheet.current_hp}</span>
                <span className="text-2xl text-mute"> / {sheet.max_hp}</span>
              </p>
              <dl>
                <Stat label="Armor class" value={sheet.ac} />
                <Stat label="Initiative" value={formatModifier(sheet.initiative)} />
                <Stat label="Speed" value={`${sheet.speed} ft`} />
                <Stat label="Proficiency" value={formatModifier(sheet.proficiency_bonus)} />
                <Stat label="Passive perception" value={sheet.passive_perception} />
              </dl>
            </section>
          </aside>

          <div className="lg:col-start-2">
          <Section title="Saving throws">
            <ul className="grid grid-cols-2 gap-x-6 gap-y-1 sm:grid-cols-3">
              {sheet.saves.map((s) => (
                <li key={s.ability} className="flex justify-between border-b border-line py-1 text-sm">
                  <span>
                    <Mark level={s.proficient ? "proficient" : "none"} />
                    {ABILITY_LABELS[s.ability]}
                  </span>
                  <span className="font-medium">{formatModifier(s.bonus)}</span>
                </li>
              ))}
            </ul>
          </Section>

          <Section title="Skills">
            <p className="mb-2 flex flex-wrap items-center gap-y-1 text-xs text-mute">
              <Mark level="proficient" /> <span className="-ml-1 mr-4">Dot: proficient</span>
              <Mark level="expertise" /> <span className="-ml-1">Diamond: expertise</span>
            </p>
            <ul className="grid grid-cols-1 gap-x-6 gap-y-1 sm:grid-cols-2">
              {sheet.skills.map((s) => (
                <li key={s.name} className="flex justify-between border-b border-line py-1 text-sm">
                  <span>
                    <Mark level={s.expertise ? "expertise" : s.proficient ? "proficient" : "none"} />
                    {s.name} <span className="text-mute">({ABILITY_LABELS[s.ability]})</span>
                  </span>
                  <span className="font-medium">{formatModifier(s.bonus)}</span>
                </li>
              ))}
            </ul>
          </Section>

          <Section title="Tool proficiencies">
            <TextList items={sheet.tools} />
          </Section>

          <Section title="Feats">
            <TextList items={sheet.feats} />
          </Section>

          <Section title="Features">
            {sheet.features.length === 0 ? (
              <p className="text-sm text-mute">None</p>
            ) : (
              <ul className="space-y-2">
                {sheet.features.map((f, i) => (
                  <li key={`${f.name}-${i}`} className="rounded-lg border border-line bg-card">
                    <details>
                      <summary className="cursor-pointer p-3 font-medium">
                        {f.name}
                        {f.level != null && <span className="ml-2 text-xs text-mute">Level {f.level}</span>}
                      </summary>
                      <RulesText text={f.text} className="px-3 pb-3 text-sm text-sub" />
                    </details>
                  </li>
                ))}
              </ul>
            )}
          </Section>

          {sheet.spellcasting && (
            <Section title="Spellcasting">
              <dl className="mb-4 max-w-xs">
                <Stat label="Ability" value={ABILITY_LABELS[sheet.spellcasting.ability]} />
                <Stat label="Spell save DC" value={sheet.spellcasting.save_dc} />
                <Stat label="Spell attack" value={formatModifier(sheet.spellcasting.attack_bonus)} />
              </dl>
              <h3 className="mb-1 text-sm font-medium">Spell slots</h3>
              <ul className="mb-3 flex flex-wrap gap-2">
                {sheet.spell_slots.map((n, i) =>
                  n > 0 ? (
                    <li key={i} className="rounded-lg border border-line px-2 py-1 text-sm">
                      Level {i + 1}: {n}
                    </li>
                  ) : null,
                )}
              </ul>
              <h3 className="mb-1 text-sm font-medium">Cantrips</h3>
              <div className="mb-3"><TextList items={sheet.cantrips} /></div>
              <h3 className="mb-1 text-sm font-medium">Prepared spells</h3>
              <div className="mb-3"><TextList items={sheet.prepared} /></div>
              {sheet.spellbook.length > 0 && (
                <>
                  <h3 className="mb-1 text-sm font-medium">Spellbook</h3>
                  <TextList items={sheet.spellbook} />
                </>
              )}
              {sheet.has_spells && (
                <Link to={`/characters/${characterId}/spells`} className="mt-3 inline-block text-sm text-accent hover:underline">
                  View spells →
                </Link>
              )}
            </Section>
          )}

          {sheet.has_spells && !sheet.spellcasting && (
            <Section title="Spells">
              <Link to={`/characters/${characterId}/spells`} className="mt-3 inline-block text-sm text-accent hover:underline">
                View spells →
              </Link>
            </Section>
          )}

          <Section title="Equipment">
            <TextList items={sheet.equipment} />
            <Link to={`/characters/${characterId}/equipment`} className="mt-3 inline-block text-sm text-accent hover:underline">
              View equipment →
            </Link>
          </Section>
          </div>
        </div>
      )}
    </div>
  );
}
