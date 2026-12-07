// Lists public/spell-art/*.jpg and writes the slugs (sorted) to src/data/spell-art.json.
import { readdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const slugs = readdirSync(join(root, "public", "spell-art"))
  .filter((f) => f.endsWith(".jpg"))
  .map((f) => f.slice(0, -".jpg".length))
  .sort();
writeFileSync(join(root, "src", "data", "spell-art.json"), JSON.stringify(slugs, null, 2) + "\n");
console.log(`spell-art manifest: ${slugs.length} entries`);
