// Lists public/spell-art/*.webp and writes the slugs (sorted) to src/data/spell-art.json.
import { readdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const files = readdirSync(join(root, "public", "spell-art"));
const slugs = files
  .filter((f) => f.endsWith(".webp"))
  .map((f) => f.slice(0, -".webp".length))
  .sort();
writeFileSync(join(root, "src", "data", "spell-art.json"), JSON.stringify(slugs, null, 2) + "\n");
console.log(`spell-art manifest: ${slugs.length} entries`);
const raw = files.filter((f) => /\.(jpe?g|png)$/i.test(f));
if (raw.length > 0) console.warn(`${raw.length} raw drawings are not shown yet: run python scripts/spell_art_cutout.py`);
