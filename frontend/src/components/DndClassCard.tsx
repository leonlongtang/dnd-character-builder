import type { LucideIcon } from "lucide-react";
import {
  Axe,
  Crosshair,
  GraduationCap,
  HandFist,
  HandHeart,
  Heart,
  Leaf,
  Music,
  Shield,
  Skull,
  Sparkles,
  Sword,
  VenetianMask,
  Wand2,
} from "lucide-react";

function cn(...classes: (string | undefined | null | false)[]) {
  return classes.filter(Boolean).join(" ");
}

/** Class index (e.g. "barbarian") -> icon for the card header and footer */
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

interface BadgeProps extends React.HTMLAttributes<HTMLDivElement> {
  variant?: "primary" | "secondary" | "warning";
  children?: React.ReactNode;
  className?: string;
}

const Badge = ({ variant = "primary", children, className, ...props }: BadgeProps) => {
  const variantStyles = {
    primary: "border-amber-200 bg-amber-100 text-amber-900",
    secondary: "border-stone-200 bg-stone-100 text-stone-800",
    warning: "border-amber-300 bg-amber-200/80 text-amber-900",
  };
  return (
    <div
      className={cn(
        "inline-flex items-center gap-1 rounded-md border px-2 py-1 text-xs font-semibold",
        variantStyles[variant],
        className
      )}
      {...props}
    >
      {children}
    </div>
  );
};

function FeatureList({ features, small }: { features: CardFeature[]; small?: boolean }) {
  return (
    <ul className="space-y-1.5">
      {features.map((f, i) => (
        <li
          key={`${f.name}-${i}`}
          className={cn("text-[#3e2723] leading-relaxed", small ? "text-xs" : "text-sm")}
          style={{ fontFamily: "Georgia, serif" }}
        >
          {f.level != null && <span className="font-semibold text-[#8B4513]">Lv {f.level} · </span>}
          <span className="font-bold">{f.name}.</span> {firstSentences(f.text)}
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

  return (
    <div
      className={cn(
        "w-full overflow-hidden rounded-lg shadow-xl",
        "bg-[#f4e8d8]",
        className
      )}
      style={{
        backgroundImage: `
          radial-gradient(circle at 20% 30%, rgba(139, 105, 85, 0.05) 1px, transparent 1px),
          radial-gradient(circle at 70% 60%, rgba(101, 67, 33, 0.03) 1px, transparent 1px),
          radial-gradient(circle at 40% 80%, rgba(160, 120, 90, 0.04) 1px, transparent 1px)
        `,
        backgroundSize: "15px 15px, 20px 20px, 18px 18px",
      }}
    >
      {/* Leather header */}
      <div
        className="relative px-4 py-5 sm:px-5 sm:py-6 border-b-4 border-[#654321]"
        style={{
          background: `
            radial-gradient(circle at 20% 30%, rgba(139, 105, 85, 0.3) 1px, transparent 1px),
            radial-gradient(circle at 70% 60%, rgba(101, 67, 33, 0.2) 1px, transparent 1px),
            radial-gradient(circle at 40% 80%, rgba(160, 120, 90, 0.25) 1px, transparent 1px),
            linear-gradient(135deg, #8B4513 0%, #A0522D 25%, #CD853F 50%, #D2691E 75%, #8B4513 100%)
          `,
          backgroundSize: "15px 15px, 20px 20px, 18px 18px, 100% 100%",
          boxShadow: `
            0 4px 8px rgba(0, 0, 0, 0.3),
            inset 0 1px 0 rgba(255, 255, 255, 0.1),
            inset 0 -1px 0 rgba(0, 0, 0, 0.2)
          `,
        }}
      >
        <div className="absolute top-2 left-4 right-4 h-px bg-[#F5DEB3] opacity-30" />
        <div className="absolute bottom-2 left-4 right-4 h-px bg-[#654321] opacity-30" />

        <div className="flex items-center justify-between gap-3 flex-wrap">
          <div className="flex items-center gap-3">
            <ClassIcon className="w-8 h-8 sm:w-9 sm:h-9 text-[#F5DEB3] shrink-0" strokeWidth={2.5} />
            <h2
              className="text-2xl sm:text-3xl font-bold text-[#F5DEB3] tracking-wide"
              style={{
                textShadow: "2px 2px 4px rgba(0, 0, 0, 0.6)",
                fontFamily: "Georgia, serif",
              }}
            >
              {name}
            </h2>
          </div>
          {hitDie != null && (
            <Badge
              variant="warning"
              className="flex items-center gap-1.5 px-2.5 py-1.5 text-sm font-bold border-2 shadow-lg shrink-0"
            >
              <Heart className="w-3.5 h-3.5" />
              d{hitDie}
              {isCaster && <span className="text-[10px] uppercase ml-0.5">Spell</span>}
            </Badge>
          )}
        </div>

        {savingThrows && savingThrows.length >= 2 && (
          <div className="mt-3 flex items-center gap-2 flex-wrap">
            <span className="text-[#F5DEB3] text-xs font-semibold opacity-80">Saving Throws:</span>
            <div className="flex gap-1.5 flex-wrap">
              {savingThrows.map((s) => (
                <Badge key={s} variant="secondary" className="font-semibold text-[10px] py-0.5 uppercase">
                  {s}
                </Badge>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Parchment body */}
      <div className="p-4 sm:p-5 space-y-4">
        {features.length > 0 ? (
          <div className="space-y-2">
            <div className="flex items-center gap-2 border-b-2 border-[#8B4513] pb-1.5">
              <div className="w-1.5 h-1.5 bg-[#8B4513] rotate-45" />
              <h3
                className="text-sm font-bold text-[#654321] tracking-wide uppercase"
                style={{ fontFamily: "Georgia, serif" }}
              >
                Features
              </h3>
            </div>
            <FeatureList features={features} />
          </div>
        ) : (
          <p className="text-[#3e2723]/70 text-sm italic" style={{ fontFamily: "Georgia, serif" }}>
            No features available.
          </p>
        )}

        {subclasses.length > 0 && (
          <div className="space-y-3 pt-3 border-t-2 border-[#8B4513]/40">
            <div className="flex items-center gap-2 border-b-2 border-[#8B4513]/50 pb-1.5">
              <div className="w-1.5 h-1.5 bg-[#8B4513] rotate-45" />
              <h3
                className="text-xs font-bold text-[#654321] tracking-widest uppercase"
                style={{ fontFamily: "Georgia, serif" }}
              >
                Subclasses
              </h3>
            </div>
            <ul className="space-y-3">
              {subclasses.map((sub, idx) => (
                <li
                  key={idx}
                  className="rounded-md border-2 border-[#CD853F]/60 bg-[#fef9ef] p-3 shadow-sm"
                  style={{
                    boxShadow: "inset 0 1px 2px rgba(139, 69, 19, 0.06)",
                  }}
                >
                  <span
                    className="block font-bold text-[#654321] mb-1"
                    style={{ fontFamily: "Georgia, serif" }}
                  >
                    {sub.name}
                  </span>
                  <FeatureList features={sub.features} small />
                </li>
              ))}
            </ul>
          </div>
        )}

        <div className="flex justify-center pt-2">
          <div className="flex items-center gap-2">
            <div className="w-8 h-px bg-[#8B4513]" />
            <ClassIcon className="w-3.5 h-3.5 text-[#8B4513]" />
            <div className="w-8 h-px bg-[#8B4513]" />
          </div>
        </div>
      </div>
    </div>
  );
}
