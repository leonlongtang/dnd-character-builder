import type { ClassOptions, DndOptions, RefClass } from "../../types/rules";
import { MultiPick } from "./ui";

type CO = NonNullable<DndOptions["class_options"]>;

/** The level 1 class options the Spells step owns: Eldritch Invocations and Expertise. */
export interface ClassOptionNeeds {
  invocations: number;
  invocationNames: string[];
  expertise: number;
  expertiseOptions: string[];
}

export function classOptionNeeds(cls: RefClass, co: CO, proficient: string[]): ClassOptionNeeds {
  const table = (name: string) => (co[name] as Record<string, number> | undefined) ?? {};
  const names = co.INVOCATION_NAMES;
  const extra = co.EXPERTISE_EXTRA;
  const expertiseOptions = Array.from(
    new Set([...proficient, ...(Array.isArray(extra) ? (extra as string[]) : [])]),
  );
  return {
    invocations: table("INVOCATIONS_AT_LEVEL_1")[cls.name] ?? 0,
    invocationNames: Array.isArray(names) ? (names as string[]) : [],
    expertise: table("EXPERTISE_AT_LEVEL_1")[cls.name] ?? 0,
    expertiseOptions,
  };
}

export default function ClassOptionsPicker({
  needs,
  value,
  onChange,
}: {
  needs: ClassOptionNeeds;
  value: ClassOptions | null | undefined;
  onChange: (patch: Partial<ClassOptions>) => void;
}) {
  return (
    <>
      {needs.invocations > 0 && (
        <MultiPick
          label="Eldritch Invocations"
          options={needs.invocationNames}
          count={needs.invocations}
          selected={value?.invocations ?? []}
          onChange={(invocations) => onChange({ invocations })}
        />
      )}
      {needs.expertise > 0 && (
        <MultiPick
          label="Expertise"
          options={needs.expertiseOptions}
          count={needs.expertise}
          selected={value?.expertise ?? []}
          onChange={(expertise) => onChange({ expertise })}
        />
      )}
    </>
  );
}
