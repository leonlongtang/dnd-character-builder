import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { stepForPath } from "../components/wizard/stepPaths";
import { WIZARD_STEPS } from "../components/wizard/registry";
import {
  fetchBackgrounds,
  fetchClasses,
  fetchFeats,
  fetchOptions,
  fetchSpecies,
  loadDraft,
  previewCharacter,
  saveDraft,
} from "../lib/api";
import type { CharacterView, PreviewResult } from "../types/rules";
import type { WizardReference, WizardState } from "../types/wizard";

const PREVIEW_DELAY_MS = 400;
const DRAFT_DELAY_MS = 800;

type DraftStatus = "idle" | "saving" | "saved" | "error";

function useReference() {
  const [reference, setReference] = useState<WizardReference | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    let live = true;
    setError(null);
    Promise.all([fetchClasses(), fetchBackgrounds(), fetchSpecies(), fetchFeats(), fetchOptions()])
      .then(([classes, backgrounds, species, feats, options]) => {
        if (live) setReference({ classes, backgrounds, species, feats, options });
      })
      .catch((e) => live && setError(e instanceof Error ? e.message : "Failed to load reference data"));
    return () => {
      live = false;
    };
  }, [attempt]);

  return { reference, error, retry: () => setAttempt((n) => n + 1) };
}

export default function CharacterWizardPage() {
  const { campaignId, step: stepParam } = useParams<{ campaignId: string; step: string }>();
  const navigate = useNavigate();
  const total = WIZARD_STEPS.length;
  const stepNumber = Math.max(1, Math.min(total, parseInt(stepParam || "1", 10) || 1));
  const stepDef = WIZARD_STEPS[stepNumber - 1];

  const { reference, error: referenceError, retry: retryReference } = useReference();

  const [state, setState] = useState<WizardState>({});
  const [draftLoaded, setDraftLoaded] = useState(false);
  const [draftError, setDraftError] = useState<string | null>(null);
  const [draftStatus, setDraftStatus] = useState<DraftStatus>("idle");
  const [preview, setPreview] = useState<PreviewResult | null>(null);
  const [previewing, setPreviewing] = useState(false);
  const [previewError, setPreviewError] = useState<string | null>(null);
  const [previewTick, setPreviewTick] = useState(0);
  const [draftAttempt, setDraftAttempt] = useState(0);
  const [created, setCreated] = useState<CharacterView | null>(null);
  const [creating, setCreating] = useState(false);
  const dirty = useRef(false);
  const unsaved = useRef(false);
  const latest = useRef<WizardState>({});

  // Resume the saved draft once.
  useEffect(() => {
    if (!campaignId) return;
    let live = true;
    setDraftError(null);
    // Autosave stays off until a load succeeds, so a failed load can never overwrite the real draft.
    loadDraft(campaignId)
      .then((d) => {
        if (!live) return;
        if (d) setState(d);
        setDraftLoaded(true);
      })
      .catch((e) => live && setDraftError(e instanceof Error ? e.message : "Could not load your draft"));
    return () => {
      live = false;
    };
  }, [campaignId, draftAttempt]);

  const beginCreate = useCallback(() => {
    unsaved.current = false;
    dirty.current = false;
    setCreating(true);
  }, []);
  const endCreate = useCallback((character: CharacterView | null) => {
    if (character) setCreated(character);
    else dirty.current = true;
    setCreating(false);
  }, []);

  const update = useCallback((patch: WizardState) => {
    dirty.current = true;
    unsaved.current = true;
    setState((s) => ({ ...s, ...patch }));
  }, []);

  // Preview on change, debounced. A newer call makes an older answer stale.
  useEffect(() => {
    if (!draftLoaded) return;
    let live = true;
    setPreviewing(true);
    const t = setTimeout(() => {
      previewCharacter(state)
        .then((r) => {
          if (!live) return;
          setPreview(r);
          setPreviewError(null);
        })
        .catch((e) => live && setPreviewError(e instanceof Error ? e.message : "Preview failed"))
        .finally(() => live && setPreviewing(false));
    }, PREVIEW_DELAY_MS);
    return () => {
      live = false;
      clearTimeout(t);
    };
  }, [state, draftLoaded, previewTick]);

  // Save the draft after the player has changed something.
  useEffect(() => {
    if (!campaignId || !draftLoaded || !dirty.current || creating || created) return;
    let live = true;
    latest.current = state;
    setDraftStatus("saving");
    const t = setTimeout(() => {
      unsaved.current = false;
      saveDraft(campaignId, state)
        .then(() => live && setDraftStatus("saved"))
        .catch(() => {
          unsaved.current = true;
          if (live) setDraftStatus("error");
        });
    }, DRAFT_DELAY_MS);
    return () => {
      live = false;
      clearTimeout(t);
    };
  }, [state, campaignId, draftLoaded, creating, created]);

  // Leaving the wizard inside the debounce window must not lose the last edits.
  useEffect(() => {
    return () => {
      if (campaignId && unsaved.current) {
        unsaved.current = false;
        saveDraft(campaignId, latest.current).catch(() => undefined);
      }
    };
  }, [campaignId]);

  const goToStep = useCallback(
    (n: number) => {
      if (campaignId) navigate(`/campaigns/${campaignId}/characters/new/step/${n}`);
    },
    [campaignId, navigate],
  );

  const stepErrors = useMemo(
    () => (preview?.errors ?? []).filter((e) => stepForPath(e.path) === stepNumber),
    [preview, stepNumber],
  );

  if (!campaignId) return null;

  if (referenceError) {
    return (
      <div className="max-w-3xl mx-auto" role="alert">
        <p className="text-danger mb-3">{referenceError}</p>
        <button type="button" onClick={retryReference} className="min-h-11 px-4 rounded-lg border border-edge bg-card">
          Try again
        </button>
      </div>
    );
  }
  if (draftError && !draftLoaded) {
    return (
      <div className="max-w-3xl mx-auto" role="alert">
        <p className="text-danger mb-3">Could not load your draft: {draftError}</p>
        <button type="button" onClick={() => setDraftAttempt((n) => n + 1)} className="min-h-11 px-4 rounded-lg border border-edge bg-card">
          Try again
        </button>
      </div>
    );
  }
  if (!reference || !draftLoaded) return <p className="text-mute">Loading…</p>;

  const Step = stepDef.Component;
  const statusText =
    draftStatus === "saving" ? "Saving draft…" : draftStatus === "saved" ? "Draft saved" : draftStatus === "error" ? "Draft not saved" : "";

  return (
    <div className="max-w-5xl mx-auto">
      <div className="mb-6 flex items-center justify-between gap-2">
        <Link to={`/campaigns/${campaignId}/lobby`} className="text-accent hover:underline text-sm">
          ← Lobby
        </Link>
        <span aria-live="polite" className={`text-xs ${draftStatus === "error" ? "text-danger" : "text-mute"}`}>
          {statusText}
        </span>
      </div>

      <div className="grid gap-6 lg:grid-cols-[200px_minmax(0,1fr)] lg:gap-10">
      <nav aria-label="Wizard steps" className="self-start lg:sticky lg:top-6">
        <ol className="flex flex-wrap gap-1 lg:flex-col">
          {WIZARD_STEPS.map((s) => {
            const hasErrors = (preview?.errors ?? []).some((e) => stepForPath(e.path) === s.number);
            const current = s.number === stepNumber;
            return (
              <li key={s.id}>
                <button
                  type="button"
                  onClick={() => goToStep(s.number)}
                  aria-current={current ? "step" : undefined}
                  className={`min-h-11 px-3 rounded-lg border text-sm whitespace-nowrap lg:min-h-9 lg:w-full lg:text-left ${
                    current ? "border-edge bg-raised text-ink" : "border-transparent text-sub hover:bg-raised hover:text-ink"
                  }`}
                >
                  <span className={`inline-block w-5 tabular-nums ${current ? "text-accent" : "text-mute"}`}>{s.number}</span>
                  {s.title}
                  {hasErrors && !current && <span className="sr-only"> (needs attention)</span>}
                  {hasErrors && !current && <span aria-hidden="true" className="ml-1 text-accent">•</span>}
                </button>
              </li>
            );
          })}
        </ol>
      </nav>

      <div>

      {previewError && (
        <div role="alert" className="mb-3 text-sm text-danger flex flex-wrap items-center gap-2">
          <span>Could not check your choices: {previewError}</span>
          <button type="button" onClick={() => setPreviewTick((n) => n + 1)} className="min-h-11 px-3 rounded-lg border border-edge bg-card text-ink">
            Retry
          </button>
        </div>
      )}

      <Step
        state={state}
        update={update}
        reference={reference}
        errors={stepErrors}
        preview={preview}
        previewing={previewing}
        campaignId={campaignId}
        goToStep={goToStep}
        created={created}
        beginCreate={beginCreate}
        endCreate={endCreate}
      />

      <div className="mt-6 flex justify-between gap-2">
        <button
          type="button"
          disabled={stepNumber === 1}
          onClick={() => goToStep(stepNumber - 1)}
          className="min-h-11 px-4 rounded-lg border border-edge bg-card disabled:opacity-40"
        >
          Back
        </button>
        {stepNumber < total && (
          <button
            type="button"
            onClick={() => goToStep(stepNumber + 1)}
            className="min-h-11 px-4 rounded-lg bg-accent text-on-accent hover:bg-accent-hi"
          >
            Next
          </button>
        )}
      </div>
      </div>
      </div>
    </div>
  );
}
