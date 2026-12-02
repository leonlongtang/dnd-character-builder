/** Formatting helpers only. All rules (modifiers, AC, HP, DCs...) are computed by the server `sheet`. */
import type { Ability } from "../types/rules";

export const ABILITIES: Ability[] = ["str", "dex", "con", "int", "wis", "cha"];

export const ABILITY_LABELS: Record<Ability, string> = {
  str: "STR",
  dex: "DEX",
  con: "CON",
  int: "INT",
  wis: "WIS",
  cha: "CHA",
};

/** +2 / -1 / +0 */
export function formatModifier(n: number): string {
  return n >= 0 ? `+${n}` : `${n}`;
}

/** "srd-2024_dark-elf" -> "Dark Elf" when no reference name is known. */
export function keyToName(key: string | null | undefined): string {
  if (!key) return "";
  return key
    .replace(/^srd-2024_/, "")
    .split(/[-_ ]/)
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(" ");
}

/** Build a key -> name lookup from reference rows (falls back to keyToName). */
export function nameLookup(rows: { key: string; name: string }[]): (key: string | null | undefined) => string {
  const map = new Map(rows.map((r) => [r.key, r.name]));
  return (key) => (key ? (map.get(key) ?? keyToName(key)) : "");
}
