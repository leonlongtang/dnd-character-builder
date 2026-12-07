import { useState } from "react";
import { Link } from "react-router-dom";
import { createCharacter, deleteDraft, type ApiError } from "../../lib/api";
import type { CharacterChoices, RuleError } from "../../types/rules";
import { ABILITY_KEYS, type WizardStepProps } from "../../types/wizard";
import { STEP_TITLES } from "./stepTitles";
import { stepForPath } from "./stepPaths";
import { StepHeading } from "./ui";

/** Drop nulls recursively (the backend returns unset draft fields as null, but create wants them absent). */
function stripNulls<T>(value: T): T {
  if (Array.isArray(value)) return value.map(stripNulls) as T;
  if (value && typeof value === "object") {
    return Object.fromEntries(
      Object.entries(value as Record<string, unknown>)
        .filter(([, v]) => v !== null && v !== undefined)
        .map(([k, v]) => [k, stripNulls(v)]),
    ) as T;
  }
  return value;
}

const sign = (n: number) => (n >= 0 ? `+${n}` : String(n));

function ErrorList({ errors, goToStep }: { errors: RuleError[]; goToStep: (n: number) => void }) {
  return (
    <div role="alert" className="mb-4 rounded-lg border border-accent/40 bg-accent-soft p-3 text-sm text-ink">
      <p className="font-medium mb-1">{errors.length} thing{errors.length === 1 ? "" : "s"} to fix before creating</p>
      <ul className="space-y-1">
        {errors.map((e, i) => {
          const step = stepForPath(e.path);
          return (
            <li key={`${e.path}-${e.code}-${i}`}>
              <button
                type="button"
                onClick={() => goToStep(step)}
                className="underline text-left min-h-11 sm:min-h-0 py-1"
              >
                {STEP_TITLES[step - 1]}
              </button>
              : {e.message}
            </li>
          );
        })}
      </ul>
    </div>
  );
}

export default function ReviewStep({ state, preview, previewing, campaignId, goToStep, created, beginCreate, endCreate }: WizardStepProps) {
  const [creating, setCreating] = useState(false);
  const [createError, setCreateError] = useState<string | null>(null);
  const [createErrors, setCreateErrors] = useState<RuleError[]>([]);

  // Preview only reports "required" for values already filled in, so list the top-level pieces still missing.
  const missing: { step: number; what: string }[] = [
    !state.class_key && { step: 1, what: "Choose a class." },
    !state.background_key && { step: 2, what: "Choose a background." },
    !state.species_key && { step: 3, what: "Choose a species." },
    (!state.ability_method || !state.base_scores) && { step: 4, what: "Set your ability scores." },
    !state.name?.trim() && { step: 8, what: "Give the character a name." },
  ].filter((m): m is { step: number; what: string } => !!m);

  const sheet = preview?.sheet ?? null;
  const allErrors = [...(preview?.errors ?? []), ...createErrors];
  const canCreate = missing.length === 0 && allErrors.length === 0 && !previewing && !creating;

  const create = async () => {
    setCreating(true);
    setCreateError(null);
    setCreateErrors([]);
    beginCreate();
    let made = null;
    try {
      made = await createCharacter({ ...(stripNulls(state) as CharacterChoices), campaign_id: campaignId });
      await deleteDraft(campaignId).catch(() => undefined);
    } catch (e) {
      const err = e as ApiError;
      if (err.errors?.length) setCreateErrors(err.errors);
      else setCreateError(err.message || "Could not create the character.");
    } finally {
      endCreate(made);
      setCreating(false);
    }
  };

  if (created) {
    return (
      <div role="status" className="rounded-lg border border-ok/50 bg-ok/10 p-4">
        <h2 className="text-xl font-semibold text-ink">{created.sheet?.name ?? created.choices.name} is ready</h2>
        <p className="text-sm text-ink mt-1">The character was created and the draft was cleared.</p>
        <div className="flex flex-wrap gap-3 mt-3">
          <Link to={`/characters/${created.id}`} className="min-h-11 inline-flex items-center px-4 rounded-lg bg-accent text-on-accent hover:bg-accent-hi">
            View character
          </Link>
          <Link to={`/campaigns/${campaignId}/lobby`} className="min-h-11 inline-flex items-center px-4 rounded-lg border border-edge bg-card">
            Back to lobby
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div>
      <StepHeading title="Review" />
      {missing.length > 0 && (
        <div className="mb-4 rounded-lg border border-accent/40 bg-accent-soft p-3 text-sm text-ink">
          <p className="font-medium mb-1">Not complete yet</p>
          <ul className="space-y-1">
            {missing.map((m) => (
              <li key={m.what}>
                <button type="button" onClick={() => goToStep(m.step)} className="underline text-left min-h-11 sm:min-h-0 py-1">
                  {STEP_TITLES[m.step - 1]}
                </button>
                : {m.what}
              </li>
            ))}
          </ul>
        </div>
      )}
      {allErrors.length > 0 && <ErrorList errors={allErrors} goToStep={goToStep} />}
      {createError && <p role="alert" className="mb-4 text-sm text-danger">{createError}</p>}

      {!sheet ? (
        <p className="text-sub text-sm mb-4">
          {previewing ? "Working out the sheet…" : "The sheet appears here once the choices are complete. Create checks the rest."}
        </p>
      ) : (
        <div className="rounded-lg border border-line bg-card p-4 mb-4">
          <h3 className="font-serif text-2xl">{sheet.name}</h3>
          <p className="text-sm text-sub mb-3">Level {sheet.level}</p>

          <dl className="grid grid-cols-3 sm:grid-cols-7 gap-2 text-center mb-4">
            {[
              ["AC", sheet.ac],
              ["HP", `${sheet.current_hp}/${sheet.max_hp}`],
              ["Initiative", sign(sheet.initiative)],
              ["Speed", `${sheet.speed} ft`],
              ["Prof.", sign(sheet.proficiency_bonus)],
              ["Passive Perc.", sheet.passive_perception],
              ["Spell DC", sheet.spellcasting ? sheet.spellcasting.save_dc : "-"],
            ].map(([k, v]) => (
              <div key={k} className="rounded-lg bg-raised py-2">
                <dt className="text-xs text-sub">{k}</dt>
                <dd className="font-semibold">{v}</dd>
              </div>
            ))}
          </dl>

          <div className="grid grid-cols-3 sm:grid-cols-6 gap-2 text-center mb-4">
            {ABILITY_KEYS.map((a) => (
              <div key={a} className="rounded-lg border border-line py-2">
                <div className="text-xs capitalize text-sub">{a}</div>
                <div className="font-semibold">{sheet.scores[a]}</div>
                <div className="text-xs">{sign(sheet.modifiers[a])}</div>
              </div>
            ))}
          </div>

          <div className="grid sm:grid-cols-2 gap-4 text-sm">
            <section>
              <h4 className="font-medium mb-1">Saving throws</h4>
              <ul>
                {sheet.saves.map((s) => (
                  <li key={s.ability} className={s.proficient ? "font-medium" : "text-sub"}>
                    {s.proficient ? "● " : "○ "}
                    {s.ability.toUpperCase()} {sign(s.bonus)}
                  </li>
                ))}
              </ul>
              {sheet.tools.length > 0 && (
                <>
                  <h4 className="font-medium mt-3 mb-1">Tools</h4>
                  <p>{sheet.tools.join(", ")}</p>
                </>
              )}
              <h4 className="font-medium mt-3 mb-1">Equipment</h4>
              <p>{sheet.equipment.length ? sheet.equipment.join(", ") : "None chosen"}</p>
            </section>
            <section>
              <h4 className="font-medium mb-1">Skills</h4>
              <ul className="columns-2">
                {sheet.skills.map((s) => (
                  <li key={s.name} className={s.proficient ? "font-medium" : "text-sub"}>
                    {s.expertise ? "◆ " : s.proficient ? "● " : "○ "}
                    {s.name} {sign(s.bonus)}
                  </li>
                ))}
              </ul>
            </section>
          </div>

          {(sheet.feats.length > 0 || sheet.features.length > 0) && (
            <details className="mt-4 text-sm">
              <summary className="cursor-pointer min-h-11 flex items-center font-medium">
                Feats and features ({sheet.feats.length + sheet.features.length})
              </summary>
              {sheet.feats.length > 0 && <p className="mb-2"><span className="font-medium">Feats:</span> {sheet.feats.join(", ")}</p>}
              <ul className="space-y-1">
                {sheet.features.map((f) => (
                  <li key={`${f.name}-${f.level ?? 0}`}>
                    <span className="font-medium">{f.name}.</span> <span className="text-sub">{f.text}</span>
                  </li>
                ))}
              </ul>
            </details>
          )}
        </div>
      )}

      <button
        type="button"
        disabled={!canCreate}
        onClick={create}
        className="min-h-11 px-5 rounded-lg bg-accent text-on-accent font-medium hover:bg-accent-hi disabled:opacity-50 disabled:cursor-not-allowed"
      >
        {creating ? "Creating…" : "Create character"}
      </button>
    </div>
  );
}
