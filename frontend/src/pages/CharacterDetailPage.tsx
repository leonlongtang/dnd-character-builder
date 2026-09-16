import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import type { LucideIcon } from "lucide-react";
import {
  Brain,
  Dices,
  Eye,
  Heart,
  Shield,
  Sparkles,
  Sword,
  Users,
  Zap,
} from "lucide-react";
import {
  abilityModifier,
  ABILITY_KEYS,
  formatModifier,
  getSkillModifier,
  maxHpByRules,
  ORDERED_SKILL_INDICES,
  SKILL_TO_ABILITY,
} from "../lib/characterSheet";
import {
  deleteCharacter,
  fetchDndClass,
  fetchDndRace,
  fetchDndSkills,
  fetchDndSubraces,
  getCharacter,
  type CharacterFull,
} from "../lib/api";

const ABILITY_ICONS: Record<string, LucideIcon> = {
  str: Sword,
  dex: Zap,
  con: Heart,
  int: Brain,
  wis: Eye,
  cha: Users,
};

function titleCase(s: string): string {
  return s
    .split(/[- ]/)
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1).toLowerCase())
    .join(" ");
}

function abilityLabel(key: string): string {
  const labels: Record<string, string> = {
    str: "STR",
    dex: "DEX",
    con: "CON",
    int: "INT",
    wis: "WIS",
    cha: "CHA",
  };
  return labels[key] ?? key.toUpperCase();
}

export default function CharacterDetailPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const navigate = useNavigate();
  const [character, setCharacter] = useState<CharacterFull | null>(null);
  const [skills, setSkills] = useState<{ index: string; name: string }[]>([]);
  const [raceData, setRaceData] = useState<Record<string, unknown> | null>(null);
  const [subraceData, setSubraceData] = useState<Record<string, unknown> | null>(null);
  const [classData, setClassData] = useState<Record<string, unknown> | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [deleting, setDeleting] = useState(false);
  const [rollResult, setRollResult] = useState<{ skillIndex: string; total: number; d20: number; mod: number } | null>(null);
  const [spellsExpanded, setSpellsExpanded] = useState(false);
  const [equipmentExpanded, setEquipmentExpanded] = useState(false);

  useEffect(() => {
    if (!characterId) return;
    Promise.all([getCharacter(characterId), fetchDndSkills()])
      .then(([ch, sk]) => {
        setCharacter(ch);
        setSkills(sk ?? []);
        return Promise.all([
          fetchDndRace(ch.race_index).catch(() => null),
          ch.subrace_index ? fetchDndSubraces(ch.subrace_index).catch(() => null) : Promise.resolve(null),
          fetchDndClass(ch.class_index).catch(() => null),
        ]);
      })
      .then(([race, subrace, cls]) => {
        setRaceData(race ?? null);
        setSubraceData(subrace ?? null);
        setClassData(cls ?? null);
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, [characterId]);

  async function handleDelete() {
    if (!characterId || !character) return;
    if (!window.confirm(`Delete "${character.name}"? This cannot be undone.`)) return;
    setDeleting(true);
    try {
      await deleteCharacter(characterId);
      if (character.campaign_id) {
        navigate(`/campaigns/${character.campaign_id}/lobby`, { replace: true });
      } else {
        navigate("/campaigns", { replace: true });
      }
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to delete");
    } finally {
      setDeleting(false);
    }
  }

  function handleRoll(skillIndex: string) {
    if (!character) return;
    const mod = getSkillModifier(
      character.ability_scores ?? {},
      skillIndex,
      character.skill_proficiencies ?? [],
      character.level
    );
    const d20 = Math.floor(Math.random() * 20) + 1;
    setRollResult({ skillIndex, total: d20 + mod, d20, mod });
  }

  if (!characterId) return null;
  if (loading) return <p className="text-stone-500 p-4">Loading…</p>;
  if (error) return <p className="text-red-600 p-4">{error}</p>;
  if (!character) return <p className="text-stone-500 p-4">Character not found.</p>;

  const campaignLink = character.campaign_id ? (
    <Link
      to={`/campaigns/${character.campaign_id}/lobby`}
      className="text-amber-700 hover:underline text-sm"
    >
      ← Back to campaign
    </Link>
  ) : (
    <Link to="/campaigns" className="text-amber-700 hover:underline text-sm">
      ← Campaigns
    </Link>
  );

  const abilityScores = character.ability_scores ?? {};
  const skillProficiencies = character.skill_proficiencies ?? [];
  const skillName = (index: string) => skills.find((s) => s.index === index)?.name ?? titleCase(index);

  const speedRaw = (subraceData?.speed ?? raceData?.speed) as number | undefined;
  const speed = speedRaw != null && typeof speedRaw === "number" ? `${speedRaw} ft` : "—";

  const dexScore = abilityScores.dex ?? 10;
  const ac = 10 + abilityModifier(dexScore);

  const hitDie = classData?.hit_die as number | undefined;
  const conMod = abilityModifier(abilityScores.con ?? 10);
  const maxHp =
    hitDie != null && typeof hitDie === "number"
      ? maxHpByRules(character.level, hitDie, conMod)
      : null;
  const currentHp = maxHp != null ? (character.current_hp ?? maxHp) : 0;
  const hpDisplay = maxHp != null ? `${currentHp} / ${maxHp}` : "— / —";
  const hpBarPercent = maxHp != null && maxHp > 0 ? Math.round((currentHp / maxHp) * 100) : 0;

  return (
    <div className="max-w-3xl mx-auto px-4 py-6">
      <div className="mb-4 flex items-center justify-between">
        <span>{campaignLink}</span>
        <span className="flex gap-2">
          <Link
            to={`/characters/${characterId}/edit`}
            className="px-3 py-1.5 text-sm border border-stone-300 rounded hover:bg-stone-100"
          >
            Edit
          </Link>
          <button
            type="button"
            onClick={handleDelete}
            disabled={deleting}
            className="px-3 py-1.5 text-sm text-red-700 border border-red-200 rounded hover:bg-red-50 disabled:opacity-50"
          >
            {deleting ? "Deleting…" : "Delete"}
          </button>
        </span>
      </div>

      {/* Sheet container: Magic MCP–inspired leather header + parchment body */}
      <div className="rounded-2xl overflow-hidden shadow-2xl">
        {/* Leather header (Magic-style gradient + badges) */}
        <div className="relative">
          <div className="absolute inset-0 bg-gradient-to-br from-amber-900 via-amber-800 to-amber-950 opacity-95" />
          <div
            className="absolute inset-0 opacity-20"
            style={{
              backgroundImage: `url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noise'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='4' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noise)'/%3E%3C/svg%3E")`,
              backgroundSize: "200px 200px",
            }}
          />
          <div className="relative px-4 py-6 sm:px-6 sm:py-8">
            <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
              <div>
                <h1 className="text-3xl sm:text-4xl font-bold text-amber-50 mb-2 tracking-wide drop-shadow-md" style={{ fontFamily: "Georgia, serif" }}>
                  {character.name}
                </h1>
                <div className="flex flex-wrap gap-2">
                  <span className="inline-flex items-center rounded-md border border-amber-600 bg-amber-700/90 px-2.5 py-1 text-xs font-semibold text-amber-50">
                    {titleCase(character.race_index)}
                    {character.subrace_index ? ` (${titleCase(character.subrace_index)})` : ""}
                  </span>
                  <span className="inline-flex items-center rounded-md border border-amber-600 bg-amber-700/90 px-2.5 py-1 text-xs font-semibold text-amber-50">
                    {titleCase(character.class_index)}
                    {character.subclass_index ? ` (${titleCase(character.subclass_index)})` : ""} {character.level}
                  </span>
                </div>
              </div>
              <div className="flex gap-3">
                <div className="text-center rounded-lg border-2 border-amber-600 bg-amber-950/60 px-3 py-2 sm:px-4 sm:py-2.5">
                  <div className="text-[10px] sm:text-xs text-amber-300 font-semibold uppercase">AC</div>
                  <div className="text-xl sm:text-2xl font-bold text-amber-50">{ac}</div>
                </div>
                <div className="text-center rounded-lg border-2 border-amber-600 bg-amber-950/60 px-3 py-2 sm:px-4 sm:py-2.5">
                  <div className="text-[10px] sm:text-xs text-amber-300 font-semibold uppercase">Speed</div>
                  <div className="text-xl sm:text-2xl font-bold text-amber-50">{speed}</div>
                </div>
              </div>
            </div>
            <div className="mt-4 flex items-center gap-2">
              <Heart className="w-4 h-4 text-amber-200 shrink-0" />
              <span className="text-amber-50 font-medium text-sm">HP: {hpDisplay}</span>
              <div className="flex-1 h-2 max-w-xs rounded-full bg-amber-950/50 overflow-hidden">
                <div
                  className="h-full rounded-full bg-amber-500/80 transition-all"
                  style={{ width: `${hpBarPercent}%` }}
                />
              </div>
            </div>
          </div>
        </div>

        {/* Parchment body */}
        <div
          className="p-4 sm:p-6 space-y-6 bg-gradient-to-b from-amber-50/98 to-stone-100/95 border-x-2 border-b-2 border-amber-200"
          style={{
            backgroundImage: `
              radial-gradient(circle at 20% 30%, rgba(139, 105, 85, 0.06) 1px, transparent 1px),
              radial-gradient(circle at 70% 60%, rgba(101, 67, 33, 0.04) 1px, transparent 1px)
            `,
            backgroundSize: "14px 14px, 18px 18px",
          }}
        >
          {/* Ability score boxes (Magic-style with icons) */}
          <div className="rounded-xl border-2 border-amber-200 bg-white/80 shadow-md overflow-hidden">
            <div className="px-4 py-2 border-b border-amber-200 bg-gradient-to-r from-amber-100 to-orange-50">
              <h2 className="flex items-center gap-2 text-sm font-bold text-amber-900" style={{ fontFamily: "Georgia, serif" }}>
                <Shield className="w-4 h-4" />
                Ability Scores
              </h2>
            </div>
            <div className="p-4 grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
              {ABILITY_KEYS.map((key) => {
                const score = abilityScores[key] ?? 10;
                const mod = abilityModifier(score);
                const Icon = ABILITY_ICONS[key];
                return (
                  <button
                    key={key}
                    type="button"
                    onClick={() => {
                      const d20 = Math.floor(Math.random() * 20) + 1;
                      setRollResult({ skillIndex: `${key}-save`, total: d20 + mod, d20, mod });
                    }}
                    className="flex items-center gap-3 rounded-lg border-2 border-amber-300 bg-amber-50/80 p-3 text-left hover:border-amber-500 hover:bg-amber-100/80 hover:shadow-md transition-all"
                  >
                    {Icon && <Icon className="w-5 h-5 text-amber-700 shrink-0" />}
                    <div className="min-w-0 flex-1">
                      <div className="text-[10px] font-bold text-amber-800 uppercase tracking-wider">
                        {abilityLabel(key)}
                      </div>
                      <div className="text-lg font-bold text-amber-950">{score}</div>
                      <div className="text-xs font-semibold text-amber-700">{formatModifier(mod)}</div>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>

          {/* Skill checks & saves (Magic-style card) */}
          <div className="rounded-xl border-2 border-amber-200 bg-white/80 shadow-md overflow-hidden">
            <div className="px-4 py-3 border-b border-amber-200 bg-gradient-to-r from-amber-100 to-orange-50">
              <h2 className="flex items-center gap-2 font-serif text-sm font-bold text-amber-950 uppercase tracking-wider">
                <Dices className="w-4 h-4" />
                Skill checks & saves
              </h2>
            </div>
            {/* Saving throws (ability modifier only for MVP; class save proficiencies not in API yet) */}
            <div className="px-4 py-2 border-b border-amber-300/50 bg-amber-50/60">
              <h3 className="text-xs font-semibold text-amber-900/80 uppercase tracking-wider mb-1.5">Saving throws</h3>
              <div className="flex flex-wrap gap-x-4 gap-y-1.5 text-sm">
                {ABILITY_KEYS.map((key) => {
                  const mod = abilityModifier(abilityScores[key] ?? 10);
                  return (
                    <span key={key} className="flex items-center gap-1.5">
                      <span className="font-medium text-amber-900">{abilityLabel(key)}</span>
                      <span className="text-amber-800">{formatModifier(mod)}</span>
                      <button
                        type="button"
                        onClick={() => {
                          const d20 = Math.floor(Math.random() * 20) + 1;
                          setRollResult({
                            skillIndex: `${key}-save`,
                            total: d20 + mod,
                            d20,
                            mod,
                          });
                        }}
                        className="px-1.5 py-0.5 text-xs font-semibold rounded border border-amber-700/50 bg-amber-100 hover:bg-amber-200/70 text-amber-900"
                      >
                        Roll
                      </button>
                    </span>
                  );
                })}
              </div>
            </div>
            <ul className="divide-y divide-amber-200/60">
              {ORDERED_SKILL_INDICES.map((skillIndex) => {
                const abilityKey = SKILL_TO_ABILITY[skillIndex] ?? null;
                const abMod = abilityKey != null ? abilityModifier(abilityScores[abilityKey] ?? 10) : 0;
                const mod = getSkillModifier(abilityScores, skillIndex, skillProficiencies, character.level);
                const proficient = skillProficiencies.includes(skillIndex);
                return (
                  <li
                    key={skillIndex}
                    className="flex flex-wrap items-center gap-2 px-4 py-2 text-sm"
                  >
                    <span className="w-10 font-medium text-amber-900">
                      {abilityKey ? abilityLabel(abilityKey) : "—"}
                    </span>
                    <span className="w-8 text-amber-800">{formatModifier(abMod)}</span>
                    <span className="flex-1 min-w-[8rem] text-amber-950">
                      {skillName(skillIndex)} {formatModifier(mod)}
                      {proficient && (
                        <span className="ml-1.5 text-amber-600 font-semibold" title="Proficient">●</span>
                      )}
                    </span>
                    <button
                      type="button"
                      onClick={() => handleRoll(skillIndex)}
                      className="px-2 py-1 text-xs font-semibold rounded border border-amber-700/50 bg-amber-100 hover:bg-amber-200/70 text-amber-900"
                    >
                      Roll
                    </button>
                  </li>
                );
              })}
            </ul>
            {rollResult && (
              <div className="px-4 py-2 bg-amber-200/40 border-t border-amber-300 text-sm">
                Roll ({rollResult.skillIndex.endsWith("-save") ? `${abilityLabel(rollResult.skillIndex.replace("-save", ""))} save` : skillName(rollResult.skillIndex)}): d20 {rollResult.d20} + {formatModifier(rollResult.mod)} ={" "}
                <strong>{rollResult.total}</strong>
              </div>
            )}
          </div>

          {/* Spells & Equipment (Magic-style cards) */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div className="rounded-xl border-2 border-amber-200 bg-white/80 shadow-md overflow-hidden">
              <button
                type="button"
                onClick={() => setSpellsExpanded((e) => !e)}
                className="w-full flex items-center gap-3 rounded-t-xl border-b border-amber-200 bg-gradient-to-r from-amber-100 to-orange-50 px-4 py-3 text-left hover:from-amber-200 hover:to-orange-100 transition-colors"
              >
                <Sparkles className="w-6 h-6 text-amber-700" />
                <div>
                  <div className="font-serif font-bold text-amber-950">Spells</div>
                  <div className="text-xs text-amber-800">View Spells</div>
                </div>
              </button>
              {spellsExpanded && (
                <div className="p-4 border-t border-amber-100 bg-amber-50/50">
                  <h3 className="font-serif font-bold text-amber-950 mb-2">Spells</h3>
                  {character.spells?.length ? (
                    <ul className="text-sm text-amber-900 list-disc list-inside space-y-0.5">
                      {character.spells.map((idx) => (
                        <li key={idx}>{titleCase(idx)}</li>
                      ))}
                    </ul>
                  ) : (
                    <p className="text-sm text-amber-700">No spells recorded.</p>
                  )}
                </div>
              )}
            </div>
            <div className="rounded-xl border-2 border-amber-200 bg-white/80 shadow-md overflow-hidden">
              <button
                type="button"
                onClick={() => setEquipmentExpanded((e) => !e)}
                className="w-full flex items-center gap-3 rounded-t-xl border-b border-amber-200 bg-gradient-to-r from-amber-100 to-orange-50 px-4 py-3 text-left hover:from-amber-200 hover:to-orange-100 transition-colors"
              >
                <Shield className="w-6 h-6 text-amber-700" />
                <div>
                  <div className="font-serif font-bold text-amber-950">Equipment</div>
                  <div className="text-xs text-amber-800">View Items</div>
                </div>
              </button>
              {equipmentExpanded && (
                <div className="p-4 border-t border-amber-100 bg-amber-50/50">
                  <h3 className="font-serif font-bold text-amber-950 mb-2">Equipment</h3>
                  {character.starting_equipment_choices &&
                  Object.keys(character.starting_equipment_choices).length > 0 ? (
                    <p className="text-sm text-amber-900">
                      From class and background choices. (Full equipment list not yet resolved.)
                    </p>
                  ) : (
                    <p className="text-sm text-amber-700">No equipment recorded.</p>
                  )}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
