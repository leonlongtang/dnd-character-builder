/** Which wizard step a preview error `path` belongs to. */

const PREFIXES: [number, string[]][] = [
  [1, ["class_key", "subclass_key", "level_1_choices.skills", "level_1_choices.class_options", "level_1_choices.fighting_style"]],
  [2, ["background_key", "level_1_choices.origin_feat_choices"]],
  [3, ["species_key", "species_choices"]],
  [4, ["ability_method", "base_scores", "background_bonus"]],
  [5, ["levels"]],
  [6, ["level_1_choices.cantrips", "level_1_choices.prepared_spells", "level_1_choices.spellbook"]],
  [7, ["level_1_choices.class_equipment", "level_1_choices.background_equipment"]],
  [8, ["name", "details"]],
];

function matches(path: string, prefix: string): boolean {
  return path === prefix || path.startsWith(`${prefix}.`) || path.startsWith(`${prefix}[`);
}

/** Step number (1-8) for an error path, or 9 (Review) when no step claims it. */
export function stepForPath(path: string): number {
  // The subclass picker lives in the Class step, even though its error path is a level entry.
  if (/^levels\[\d+\]\.subclass$/.test(path)) return 1;
  for (const [step, prefixes] of PREFIXES) {
    if (prefixes.some((p) => matches(path, p))) return step;
  }
  return 9;
}

export function pathPrefixesFor(step: number): string[] {
  return PREFIXES.find(([n]) => n === step)?.[1] ?? [];
}
