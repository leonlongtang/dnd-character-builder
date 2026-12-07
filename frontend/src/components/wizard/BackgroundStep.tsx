import { useEffect, useState } from "react";
import { fetchSpells } from "../../lib/api";
import type { RefSpell } from "../../types/rules";
import { SKILL_NAMES, type WizardStepProps } from "../../types/wizard";
import { ChoiceCard, MultiPick, SelectField, SrdNote, StepErrors, StepHeading } from "./ui";
import RulesText from "../RulesText";

export default function BackgroundStep({ state, update, reference, errors }: WizardStepProps) {
  const { backgrounds, feats, options, classes } = reference;
  const bg = backgrounds.find((b) => b.key === state.background_key);
  const feat = feats.find((f) => f.key === bg?.origin_feat);
  const co = options.class_options ?? {};
  const choices = state.level_1_choices?.origin_feat_choices ?? {};
  const isMagicInitiate = !!feat && feat.name === co.MAGIC_INITIATE_FEAT;
  const isSkilled = !!feat && feat.name === co.SKILLED_FEAT;

  const setL1 = (origin: typeof choices) =>
    update({ level_1_choices: { ...(state.level_1_choices ?? {}), origin_feat_choices: origin } });

  const pick = (key: string) => {
    if (key === state.background_key) return;
    // Bonus abilities, equipment and feat sub-choices all depend on the background.
    update({
      background_key: key,
      background_bonus: {},
      level_1_choices: { ...(state.level_1_choices ?? {}), origin_feat_choices: {}, background_equipment: null },
    });
  };

  // Spell lists for Magic Initiate
  const [spells, setSpells] = useState<RefSpell[]>([]);
  const [spellsError, setSpellsError] = useState<string | null>(null);
  const [spellsLoading, setSpellsLoading] = useState(false);
  const spellList = choices.spell_list;
  useEffect(() => {
    if (!isMagicInitiate || !spellList) return;
    let live = true;
    setSpellsLoading(true);
    setSpellsError(null);
    fetchSpells({ classKey: spellList, maxLevel: 1 })
      .then((s) => live && setSpells(s))
      .catch((e) => live && setSpellsError(e instanceof Error ? e.message : "Failed to load spells"))
      .finally(() => live && setSpellsLoading(false));
    return () => {
      live = false;
    };
  }, [isMagicInitiate, spellList]);

  const listName = (key: string) => classes.find((c) => c.key === key)?.name ?? key.replace(/^srd-2024_/, "");
  const cantrips = spells.filter((s) => s.level === 0);
  const level1 = spells.filter((s) => s.level === 1);
  const abilities = co.SPELLCASTING_ABILITIES ?? ["int", "wis", "cha"];
  const abilityNames = { int: "Intelligence", wis: "Wisdom", cha: "Charisma" } as Record<string, string>;

  return (
    <div>
      <StepHeading title="Background" />
      <StepErrors errors={errors} />

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 mb-6" role="group" aria-label="Background">
        {backgrounds.map((b) => (
          <ChoiceCard key={b.key} selected={b.key === state.background_key} onClick={() => pick(b.key)} title={b.name}>
            {b.skills.join(", ")}
            {b.tool ? ` · ${b.tool}` : ""}
            <br />
            Origin feat: {feats.find((f) => f.key === b.origin_feat)?.name ?? "none"}
          </ChoiceCard>
        ))}
      </div>

      {bg && feat && (
        <section className="rounded-lg border border-line bg-card p-3">
          <h3 className="font-medium">Origin feat: {feat.name}</h3>
          {feat.text && <RulesText text={feat.text} className="text-sm text-sub mt-1 mb-3" />}
          <SrdNote />

          {isMagicInitiate && (
            <div className="mt-3">
              <SelectField
                label="Spell list"
                value={choices.spell_list}
                onChange={(v) => setL1({ ...choices, spell_list: v, cantrips: [], spell: null })}
                options={(co.MAGIC_INITIATE_LISTS ?? []).map((k) => ({ value: k, label: listName(k) }))}
              />
              {spellsError && <p role="alert" className="text-sm text-danger mb-2">{spellsError}</p>}
              {spellsLoading && <p className="text-sm text-mute mb-2">Loading spells…</p>}
              {spellList && !spellsLoading && !spellsError && (
                <>
                  <MultiPick
                    label="Cantrips"
                    options={cantrips.map((s) => s.name)}
                    count={co.MAGIC_INITIATE_CANTRIPS ?? 2}
                    selected={(choices.cantrips ?? []).map((k) => cantrips.find((s) => s.key === k)?.name ?? k)}
                    onChange={(names) =>
                      setL1({ ...choices, cantrips: names.map((n) => cantrips.find((s) => s.name === n)?.key ?? n) })
                    }
                  />
                  <SelectField
                    label="Level 1 spell"
                    value={choices.spell}
                    onChange={(v) => setL1({ ...choices, spell: v })}
                    options={level1.map((s) => ({ value: s.key, label: s.name }))}
                  />
                </>
              )}
              <SelectField
                label="Spellcasting ability"
                value={choices.spellcasting_ability}
                onChange={(v) => setL1({ ...choices, spellcasting_ability: v as typeof choices.spellcasting_ability })}
                options={abilities.map((a) => ({ value: a, label: abilityNames[a] ?? a }))}
              />
            </div>
          )}

          {isSkilled && (
            <div className="mt-3">
              <MultiPick
                label="Skills or tools"
                options={[...SKILL_NAMES, ...(co.TOOL_NAMES ?? [])]}
                count={co.SKILLED_COUNT ?? 3}
                selected={choices.skills_or_tools ?? []}
                onChange={(skills_or_tools) => setL1({ ...choices, skills_or_tools })}
              />
            </div>
          )}
        </section>
      )}
    </div>
  );
}
