import type { ReactNode } from "react";
import type { RuleError } from "../../types/rules";

/** Errors from preview for the current step. */
export function StepErrors({ errors }: { errors: RuleError[] }) {
  if (errors.length === 0) return null;
  return (
    <div role="alert" className="mb-4 rounded border border-amber-400 bg-amber-50 p-3 text-sm text-amber-900">
      <p className="font-medium mb-1">Still needed on this step</p>
      <ul className="list-disc pl-5 space-y-0.5">
        {errors.map((e, i) => (
          <li key={`${e.path}-${e.code}-${i}`}>{e.message}</li>
        ))}
      </ul>
    </div>
  );
}

/** Shown on every subclass and feat picker: the SRD has few of both. */
export function SrdNote() {
  return <p className="text-xs text-stone-500 mt-1">SRD content only: the free rules include a limited set of options.</p>;
}

export function StepHeading({ title, children }: { title: string; children?: ReactNode }) {
  return (
    <div className="mb-4">
      <h2 className="text-xl font-semibold">{title}</h2>
      {children && <p className="text-stone-600 text-sm mt-1">{children}</p>}
    </div>
  );
}

export function ChoiceCard({
  selected,
  onClick,
  title,
  children,
}: {
  selected: boolean;
  onClick: () => void;
  title: string;
  children?: ReactNode;
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      aria-pressed={selected}
      className={`text-left p-3 rounded border-2 min-h-11 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-600 ${
        selected ? "border-amber-600 bg-amber-50" : "border-stone-300 bg-white hover:border-amber-400"
      }`}
    >
      <span className="font-medium">{title}</span>
      {children && <span className="block text-xs text-stone-600 mt-1">{children}</span>}
    </button>
  );
}

export function SelectField({
  label,
  value,
  onChange,
  options,
  placeholder = "Choose…",
  hint,
}: {
  label: string;
  value: string | null | undefined;
  onChange: (value: string | null) => void;
  options: { value: string; label: string }[];
  placeholder?: string;
  hint?: ReactNode;
}) {
  return (
    <label className="block mb-3">
      <span className="block text-sm font-medium mb-1">{label}</span>
      <select
        value={value ?? ""}
        onChange={(e) => onChange(e.target.value || null)}
        className="w-full sm:w-auto min-w-56 min-h-11 border border-stone-400 rounded px-2 py-1 bg-white"
      >
        <option value="">{placeholder}</option>
        {options.map((o) => (
          <option key={o.value} value={o.value}>
            {o.label}
          </option>
        ))}
      </select>
      {hint}
    </label>
  );
}

/** Pick exactly `count` of `options` (checkboxes). */
export function MultiPick({
  label,
  options,
  selected,
  count,
  onChange,
}: {
  label: string;
  options: string[];
  selected: string[];
  count: number;
  onChange: (next: string[]) => void;
}) {
  const full = selected.length >= count;
  return (
    <fieldset className="mb-3">
      <legend className="text-sm font-medium mb-1">
        {label} <span className="text-stone-500 font-normal">({selected.length} of {count})</span>
      </legend>
      <div className="flex flex-wrap gap-2">
        {options.map((o) => {
          const on = selected.includes(o);
          return (
            <label
              key={o}
              className={`inline-flex items-center gap-2 min-h-11 px-3 rounded border cursor-pointer ${
                on ? "border-amber-600 bg-amber-50" : "border-stone-300 bg-white"
              } ${!on && full ? "opacity-50 cursor-not-allowed" : ""}`}
            >
              <input
                type="checkbox"
                checked={on}
                disabled={!on && full}
                onChange={() => onChange(on ? selected.filter((x) => x !== o) : [...selected, o])}
              />
              <span className="text-sm">{o}</span>
            </label>
          );
        })}
      </div>
    </fieldset>
  );
}
