import type { LucideIcon } from "lucide-react";
import {
  Axe,
  Crosshair,
  GraduationCap,
  HandFist,
  HandHeart,
  Leaf,
  Music,
  Shield,
  Skull,
  Sparkles,
  Sword,
  VenetianMask,
  Wand2,
} from "lucide-react";
import type { Ability } from "../types/rules";
import { ABILITY_NAMES } from "../types/wizard";

/** Class index (e.g. "barbarian") -> icon for the card header */
const CLASS_ICONS: Record<string, LucideIcon> = {
  barbarian: Axe,
  bard: Music,
  cleric: HandHeart,
  druid: Leaf,
  fighter: Sword,
  monk: HandFist,
  paladin: Shield,
  ranger: Crosshair,
  rogue: VenetianMask,
  sorcerer: Sparkles,
  warlock: Skull,
  wizard: GraduationCap,
};

function getClassIcon(classIndex: string | undefined): LucideIcon {
  if (!classIndex) return Wand2;
  const icon = CLASS_ICONS[classIndex.toLowerCase().replace(/^.*[_:]/, "")];
  return icon ?? Wand2;
}

function FeatureList({ features }: { features: CardFeature[] }) {
  return (
    <ul className="space-y-3">
      {features.map((f, i) => (
        <li key={`${f.name}-${i}`} className="text-sm leading-relaxed text-sub">
          <span className="font-medium text-ink">{f.name}</span>
          {f.level != null && <span className="text-mute"> · level {f.level}</span>}
          <span className="block">{firstSentences(f.text)}</span>
        </li>
      ))}
    </ul>
  );
}

/** Keep cards scannable: the first ~240 characters, cut at a sentence end where possible. */
function firstSentences(text: string, max = 240): string {
  const t = text.replace(/\s+/g, " ").trim();
  if (t.length <= max) return t;
  const cut = t.slice(0, max);
  const end = cut.lastIndexOf(". ");
  return end > 60 ? cut.slice(0, end + 1) : `${cut.trimEnd()}…`;
}

export interface CardFeature {
  name: string;
  text: string;
  level?: number | null;
}

export interface SubclassCardData {
  name: string;
  features: CardFeature[];
}

export interface DndClassCardProps {
  /** Class index (e.g. "barbarian") — used to pick the header/footer icon */
  classIndex?: string;
  name: string;
  hitDie?: number;
  isCaster?: boolean;
  savingThrows?: string[];
  features?: CardFeature[];
  subclasses?: SubclassCardData[];
  className?: string;
}

export default function DndClassCard({
  classIndex,
  name,
  hitDie,
  isCaster,
  savingThrows,
  features = [],
  subclasses = [],
  className = "",
}: DndClassCardProps) {
  const ClassIcon = getClassIcon(classIndex);
  const saves = (savingThrows ?? []).map((k) => ABILITY_NAMES[k as Ability] ?? k);
  const meta = [
    hitDie != null && `Hit die d${hitDie}`,
    saves.length > 0 && `Saves ${saves.join(", ")}`,
    isCaster && "Spellcaster",
  ].filter(Boolean);

  return (
    <div className={`w-full rounded-xl border border-line bg-card p-5 ${className}`}>
      <div className="border-b border-line pb-4">
        <div className="flex items-center gap-2">
          <ClassIcon className="h-[18px] w-[18px] shrink-0 text-mute" strokeWidth={1.5} aria-hidden="true" />
          <h2 className="font-serif text-2xl">{name}</h2>
        </div>
        <p className="mt-1 text-xs text-mute">{meta.join(" · ")}</p>
      </div>

      <div className="space-y-4 pt-4">
        <section>
          <h3 className="mb-2 text-sm text-accent">Features</h3>
          {features.length > 0 ? (
            <FeatureList features={features} />
          ) : (
            <p className="text-sm text-mute">No features available</p>
          )}
        </section>

        {subclasses.length > 0 && (
          <section className="border-t border-line pt-4">
            <h3 className="mb-2 text-sm text-accent">Subclasses</h3>
            <ul className="space-y-3">
              {subclasses.map((sub) => (
                <li key={sub.name} className="rounded-lg bg-raised p-3">
                  <h4 className="mb-2 font-serif text-lg">{sub.name}</h4>
                  <FeatureList features={sub.features} />
                </li>
              ))}
            </ul>
          </section>
        )}
      </div>
    </div>
  );
}
