/**
 * Mirrors the backend contract models in backend/app/services/rules/contracts.py (plan: docs/plans/rules-2024.md).
 * Keys are Open5e keys stored as-is (`srd-2024_wizard`). Keep in step with the backend models.
 */

export type Ability = "str" | "dex" | "con" | "int" | "wis" | "cha";
export type FeatType = "origin" | "general" | "fighting_style" | "epic_boon";
export type AbilityMethod = "standard_array" | "point_buy";

// ---- reference shapes

export interface EquipmentOption {
  letter: string;
  text: string;
}

export interface SkillChoice {
  count: number;
  options: string[];
}

export interface FeatureText {
  name: string;
  text: string;
  level?: number | null;
}

export interface SpellSlotRow {
  level: number;
  slots: number[];
}

export interface CountRow {
  level: number;
  count: number;
}

export interface RefSpecies {
  key: string;
  name: string;
  size: string | null;
  speed: number | null;
  traits: FeatureText[];
}

export interface RefClass {
  key: string;
  name: string;
  subclass_of: string | null;
  hit_die: number | null;
  saves: Ability[];
  skill_choice: SkillChoice | null;
  equipment_options: EquipmentOption[];
  spellcasting_ability: Ability | null;
  cantrips: CountRow[];
  prepared_spells: CountRow[];
  spell_slots: SpellSlotRow[];
  features: FeatureText[];
  feat_levels: number[];
  /** Subclass description from open5e; null for base classes. */
  desc: string | null;
  /** Book a converted 2014 subclass comes from ("Tome of Heroes"); null for the 2024 SRD. */
  source?: string | null;
  /** Only on GET /dnd/classes and /dnd/classes/{key} for base classes. */
  subclasses?: RefClass[];
}

export interface RefBackground {
  key: string;
  name: string;
  abilities: Ability[];
  origin_feat: string | null;
  skills: string[];
  tool: string | null;
  equipment_options: EquipmentOption[];
}

export interface RefFeat {
  key: string;
  name: string;
  type: FeatType;
  text: string;
}

export interface RefSpell {
  key: string;
  name: string;
  level: number;
  school: string | null;
  class_keys: string[];
}

export interface RefArmor {
  key: string;
  name: string;
  ac_base: number;
  ac_add_dexmod: boolean;
  ac_cap_dexmod: number | null;
  is_shield: boolean;
}

/** GET /dnd/options: hand-written tables, keyed by module then UPPER_CASE name. */
export interface SpeciesOptionEntry {
  name: string;
  text: string;
  spells: string[];
}

export interface DndOptions {
  species?: {
    /** species name -> [SpeciesChoices field, { option key -> entry }] */
    SPECIES_OPTIONS?: Record<string, [string, Record<string, SpeciesOptionEntry>]>;
    HUMAN_SIZES?: string[];
    HUMAN_RESOURCEFUL?: string;
    HUMAN_SKILLFUL?: string;
    HUMAN_VERSATILE?: string;
  };
  class_options?: {
    DIVINE_ORDERS?: string[];
    PRIMAL_ORDERS?: string[];
    DIVINE_ORDER_CLASS?: string;
    PRIMAL_ORDER_CLASS?: string;
    FIGHTING_STYLE_CLASSES?: string[];
    MAGIC_INITIATE_FEAT?: string;
    MAGIC_INITIATE_LISTS?: string[];
    MAGIC_INITIATE_CANTRIPS?: number;
    SPELLCASTING_ABILITIES?: Ability[];
    SKILLED_FEAT?: string;
    SKILLED_COUNT?: number;
    TOOL_NAMES?: string[];
    SUBCLASS_LEVEL?: number;
    STANDARD_ARRAY?: number[];
    POINT_BUY_BUDGET?: number;
    [name: string]: unknown;
  };
  misc?: {
    ALIGNMENTS?: string[];
    STANDARD_LANGUAGES?: string[];
    EXTRA_LANGUAGE_COUNT?: number;
  };
}

// ---- choices (drafts: every field optional or nullable; the server returns nulls for unset fields)

export interface SpeciesChoices {
  lineage?: string | null;
  ancestry?: string | null;
  legacy?: string | null;
  size?: string | null;
  skill?: string | null;
  origin_feat?: string | null;
  spellcasting_ability?: Ability | null;
}

export interface OriginFeatChoices {
  spell_list?: string | null;
  cantrips?: string[];
  spell?: string | null;
  spellcasting_ability?: Ability | null;
  skills_or_tools?: string[];
}

export interface ClassOptions {
  divine_order?: string | null;
  primal_order?: string | null;
  expertise?: string[];
  invocations?: string[];
  metamagic?: string[];
  weapon_masteries?: string[];
  other?: Record<string, string>;
}

export interface Level1Choices {
  skills?: string[] | null;
  origin_feat_choices?: OriginFeatChoices | null;
  fighting_style?: string | null;
  class_options?: ClassOptions | null;
  cantrips?: string[] | null;
  prepared_spells?: string[] | null;
  spellbook?: string[] | null;
  class_equipment?: string | null;
  background_equipment?: string | null;
}

export interface LevelChoices {
  level?: number | null;
  subclass?: string | null;
  asi?: Partial<Record<Ability, number>> | null;
  feat?: string | null;
  boon?: string | null;
  new_cantrips?: string[] | null;
  new_spells?: string[] | null;
  class_options?: ClassOptions | null;
}

export interface Details {
  alignment?: string | null;
  languages?: string[];
  concept?: string | null;
}

/** Wizard state and the body of preview and draft calls (`DraftChoices` on the backend). */
export interface DraftChoices {
  name?: string | null;
  class_key?: string | null;
  subclass_key?: string | null;
  background_key?: string | null;
  species_key?: string | null;
  species_choices?: SpeciesChoices | null;
  ability_method?: AbilityMethod | null;
  base_scores?: Partial<Record<Ability, number>> | null;
  background_bonus?: Partial<Record<Ability, number>> | null;
  level_1_choices?: Level1Choices | null;
  levels?: LevelChoices[] | null;
  details?: Details | null;
  hp_lost?: number | null;
}

/** Body of POST /characters (`CharacterChoices` plus the campaign). */
export interface CharacterChoices {
  name: string;
  class_key: string;
  subclass_key: string | null;
  background_key: string;
  species_key: string;
  species_choices: SpeciesChoices;
  ability_method: AbilityMethod;
  base_scores: Record<Ability, number>;
  background_bonus: Partial<Record<Ability, number>>;
  level_1_choices: Level1Choices;
  levels: LevelChoices[];
  details: Details;
  hp_lost: number;
}

// ---- results

export interface SkillEntry {
  name: string;
  ability: Ability;
  bonus: number;
  proficient: boolean;
  expertise: boolean;
}

export interface SaveEntry {
  ability: Ability;
  bonus: number;
  proficient: boolean;
}

export interface SpellSaveInfo {
  ability: Ability;
  save_dc: number;
  attack_bonus: number;
}

export interface Sheet {
  name: string;
  level: number;
  scores: Record<Ability, number>;
  modifiers: Record<Ability, number>;
  proficiency_bonus: number;
  initiative: number;
  passive_perception: number;
  max_hp: number;
  current_hp: number;
  ac: number;
  /** Walking speed in feet. */
  speed: number;
  saves: SaveEntry[];
  skills: SkillEntry[];
  tools: string[];
  feats: string[];
  features: FeatureText[];
  spell_slots: number[];
  cantrips: string[];
  prepared: string[];
  spellbook: string[];
  spellcasting: SpellSaveInfo | null;
  has_spells: boolean;
  equipment: string[];
}

export interface RuleError {
  path: string;
  code: string;
  message: string;
}

export interface PendingChoices {
  next_level: number | null;
  hp_gain: number;
  needs_subclass: boolean;
  asi_or_feat: boolean;
  boon: boolean;
  new_cantrips: number;
  new_spells: number;
  max_spell_level: number;
  class_options: string[];
}

/** POST /characters/preview */
export interface PreviewResult {
  sheet: Sheet | null;
  errors: RuleError[];
  pending: PendingChoices;
}

/** A stored character as returned by the character endpoints. */
export interface CharacterView {
  id: string;
  campaign_id: string | null;
  user_id: string | null;
  choices: CharacterChoices;
  sheet: Sheet | null;
  pending: PendingChoices;
}

/** Weapon property with its rules text; `type` is "Mastery" for mastery properties. */
export interface ItemProperty {
  name: string;
  type: string | null;
  desc: string;
  detail: string | null;
}

export interface WeaponStats {
  damage_dice: string;
  damage_type: string;
  kind: "simple" | "martial";
  range_normal: number | null;
  range_long: number | null;
  properties: ItemProperty[];
}

export interface ArmorStats {
  ac_base: number;
  ac_add_dexmod: boolean;
  ac_cap_dexmod: number | null;
  is_shield: boolean;
}

/** One row of GET /characters/{id}/equipment. Reference fields are null when the SRD has no item. */
export interface EquipmentItem {
  name: string;
  quantity: number;
  source: "class" | "background";
  pack: string | null;
  key: string | null;
  desc: string | null;
  category: string | null;
  cost_gp: number | null;
  weight_lb: number | null;
  weapon: WeaponStats | null;
  armor: ArmorStats | null;
}

export interface Equipment {
  gold: number;
  items: EquipmentItem[];
}

/** Mirrors `RefSpellDetail` in backend/app/services/rules/contracts.py. */
export interface RefSpellDetail extends RefSpell {
  desc: string | null;
  higher_level: string | null;
  casting_time: string | null;
  range_text: string | null;
  verbal: boolean;
  somatic: boolean;
  material: boolean;
  material_specified: string | null;
  duration: string | null;
  concentration: boolean;
  ritual: boolean;
}

export type SpellSource = "class" | "magic_initiate" | "species";

export interface SpellEntry {
  key: string;
  name: string | null;
  level: number | null;
  school: string | null;
  sources: SpellSource[];
  prepared: boolean;
  desc: string | null;
  higher_level: string | null;
  casting_time: string | null;
  range_text: string | null;
  verbal: boolean | null;
  somatic: boolean | null;
  material: boolean | null;
  material_specified: string | null;
  duration: string | null;
  concentration: boolean | null;
  ritual: boolean | null;
}

export interface SpellsData {
  spellcasting: SpellSaveInfo | null;
  /** Slots per spell level, index 0 = level 1. */
  slots: number[];
  spells: SpellEntry[];
}
