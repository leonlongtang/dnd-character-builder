import type { ReactNode } from "react";
import { StepErrors, StepHeading } from "./ui";

/** Rendered by steps that no ticket has built yet. A later ticket replaces its step file and drops the placeholder. */
export default function PlaceholderStep({
  title,
  errors,
  children,
  onTempDefaults,
}: {
  title: string;
  errors: Parameters<typeof StepErrors>[0]["errors"];
  children?: ReactNode;
  /** Temporary stand-in so a level 1 character can be made before the real step exists. */
  onTempDefaults?: () => void;
}) {
  return (
    <div>
      <StepHeading title={title} />
      <StepErrors errors={errors} />
      <div className="rounded border border-dashed border-stone-400 bg-white p-4 text-sm text-stone-600">
        <p className="font-medium text-stone-800">Not built yet</p>
        <p className="mt-1">{children ?? "This step arrives in a later ticket."}</p>
        {onTempDefaults && (
          <button
            type="button"
            onClick={onTempDefaults}
            className="mt-3 min-h-11 px-3 rounded border border-stone-400 bg-stone-100 hover:bg-stone-200"
          >
            Fill temporary defaults
          </button>
        )}
      </div>
    </div>
  );
}
