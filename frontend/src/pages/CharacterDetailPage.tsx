import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { useUser } from "../contexts/UserContext";
import { deleteCharacter, fetchCharacter, fetchClasses, fetchSpecies } from "../lib/api";
import { ABILITIES, ABILITY_LABELS, formatModifier, nameLookup } from "../lib/characterSheet";
import type { CharacterView } from "../types/rules";

function Stat({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="rounded-lg border border-stone-200 bg-white p-3 text-center">
      <div className="text-xs uppercase tracking-wide text-stone-500">{label}</div>
      <div className="text-2xl font-semibold">{value}</div>
    </div>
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
  if (items.length === 0) return <p className="text-sm text-stone-500">{empty}</p>;
  return (
    <ul className="flex flex-wrap gap-2">
      {items.map((x) => (
        <li key={x} className="rounded bg-amber-100 px-2 py-1 text-sm text-stone-900">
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
  if (loading) return <p className="p-4 text-stone-500" role="status">Loading…</p>;
  if (error) return <p className="p-4 text-red-600" role="alert">{error}</p>;
  if (!character || !names) return <p className="p-4 text-stone-500">Character not found.</p>;

  const { choices, sheet } = character;
  const back = character.campaign_id ? `/campaigns/${character.campaign_id}/lobby` : "/campaigns";
  const isOwner = !!userId && character.user_id === userId;
  const cls = names.cls(choices.class_key);
  const sub = choices.subclass_key ? ` (${names.cls(choices.subclass_key)})` : "";

  return (
    <div className="mx-auto max-w-3xl px-4 py-6">
      <div className="mb-4 flex items-center justify-between">
        <Link to={back} className="text-sm text-amber-700 hover:underline">
          ← Back
        </Link>
        <span className="flex gap-2">
          {isOwner && character.pending.next_level !== null && (
            <Link
              to={`/characters/${characterId}/level-up`}
              className="rounded bg-amber-600 px-3 py-2 text-sm text-white hover:bg-amber-700"
            >
              Level up
            </Link>
          )}
          <Link
            to={`/characters/${characterId}/edit`}
            className="rounded border border-stone-300 px-3 py-2 text-sm hover:bg-stone-100"
          >
            Edit
          </Link>
          <button
            type="button"
            onClick={handleDelete}
            disabled={deleting}
            className="rounded border border-red-200 px-3 py-2 text-sm text-red-700 hover:bg-red-50 disabled:opacity-50"
          >
            {deleting ? "Deleting…" : "Delete"}
          </button>
        </span>
      </div>

      <h1 className="text-3xl font-bold" style={{ fontFamily: "Georgia, serif" }}>
        {sheet?.name ?? choices.name}
      </h1>
      <p className="mb-6 text-stone-600">
        {names.species(choices.species_key)} {cls}
        {sub} {sheet?.level ?? choices.levels.length + 1}
      </p>

      {!sheet ? (
        <p className="text-red-600" role="alert">The sheet could not be derived for this character.</p>
      ) : (
        <>
          <Section title="Ability scores">
            <div className="grid grid-cols-3 gap-2 sm:grid-cols-6">
              {ABILITIES.map((a) => (
                <div key={a} className="rounded-lg border border-stone-200 bg-white p-2 text-center">
                  <div className="text-xs font-semibold text-stone-500">{ABILITY_LABELS[a]}</div>
                  <div className="text-2xl font-semibold">{formatModifier(sheet.modifiers[a])}</div>
                  <div className="text-sm text-stone-600">{sheet.scores[a]}</div>
                </div>
              ))}
            </div>
          </Section>

          <Section title="Combat">
            <div className="grid grid-cols-2 gap-2 sm:grid-cols-5">
              <Stat label="Armor Class" value={sheet.ac} />
              <Stat label="Initiative" value={formatModifier(sheet.initiative)} />
              <Stat label="HP" value={`${sheet.current_hp} / ${sheet.max_hp}`} />
              <Stat label="Proficiency" value={formatModifier(sheet.proficiency_bonus)} />
              <Stat label="Passive Perception" value={sheet.passive_perception} />
            </div>
          </Section>

          <Section title="Saving throws">
            <ul className="grid grid-cols-2 gap-x-6 gap-y-1 sm:grid-cols-3">
              {sheet.saves.map((s) => (
                <li key={s.ability} className="flex justify-between border-b border-stone-200 py-1 text-sm">
                  <span>
                    {s.proficient ? "● " : "○ "}
                    {ABILITY_LABELS[s.ability]}
                  </span>
                  <span className="font-medium">{formatModifier(s.bonus)}</span>
                </li>
              ))}
            </ul>
          </Section>

          <Section title="Skills">
            <ul className="grid grid-cols-1 gap-x-6 gap-y-1 sm:grid-cols-2">
              {sheet.skills.map((s) => (
                <li key={s.name} className="flex justify-between border-b border-stone-200 py-1 text-sm">
                  <span>
                    {s.expertise ? "◆ " : s.proficient ? "● " : "○ "}
                    {s.name} <span className="text-stone-500">({ABILITY_LABELS[s.ability]})</span>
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
              <p className="text-sm text-stone-500">None</p>
            ) : (
              <ul className="space-y-2">
                {sheet.features.map((f, i) => (
                  <li key={`${f.name}-${i}`} className="rounded border border-stone-200 bg-white">
                    <details>
                      <summary className="cursor-pointer p-3 font-medium">
                        {f.name}
                        {f.level != null && <span className="ml-2 text-xs text-stone-500">Level {f.level}</span>}
                      </summary>
                      <p className="whitespace-pre-line px-3 pb-3 text-sm text-stone-700">{f.text}</p>
                    </details>
                  </li>
                ))}
              </ul>
            )}
          </Section>

          {sheet.spellcasting && (
            <Section title="Spellcasting">
              <div className="mb-3 grid grid-cols-3 gap-2">
                <Stat label="Ability" value={ABILITY_LABELS[sheet.spellcasting.ability]} />
                <Stat label="Spell save DC" value={sheet.spellcasting.save_dc} />
                <Stat label="Spell attack" value={formatModifier(sheet.spellcasting.attack_bonus)} />
              </div>
              <h3 className="mb-1 text-sm font-medium">Spell slots</h3>
              <ul className="mb-3 flex flex-wrap gap-2">
                {sheet.spell_slots.map((n, i) =>
                  n > 0 ? (
                    <li key={i} className="rounded border border-stone-300 px-2 py-1 text-sm">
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
            </Section>
          )}

          <Section title="Equipment">
            <TextList items={sheet.equipment} />
          </Section>
        </>
      )}
    </div>
  );
}
