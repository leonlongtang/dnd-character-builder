/**
 * API client. Base URL from VITE_API_URL or relative (proxy).
 * X-User-Id is set via setUserId() after POST /users.
 */
import type {
  CharacterChoices,
  CharacterView,
  DndOptions,
  DraftChoices,
  Equipment,
  SpellsData,
  FeatType,
  LevelChoices,
  PreviewResult,
  RefBackground,
  RefClass,
  RefFeat,
  RefSpecies,
  RefSpell,
  RefSpellDetail,
  RefArmor,
  RuleError,
} from "../types/rules";

const API_BASE =
  typeof import.meta.env.VITE_API_URL === "string" && import.meta.env.VITE_API_URL
    ? import.meta.env.VITE_API_URL.replace(/\/$/, "")
    : "";

let userId: string | null = null;

export function setUserId(id: string | null) {
  userId = id;
}

export function getUserId(): string | null {
  return userId;
}

function apiUrl(path: string): string {
  const p = path.startsWith("/") ? path : `/${path}`;
  return `${API_BASE}${p}`;
}

function headers(): HeadersInit {
  const h: HeadersInit = { "Content-Type": "application/json" };
  if (userId) h["X-User-Id"] = userId;
  return h;
}

export interface ApiError extends Error {
  /** Rule errors from a 400 on create, preview-style validation or level-up. */
  errors?: RuleError[];
}

/** FastAPI sends detail as a string, {message, errors}, or (422) a list of {loc, msg}. */
function errorMessage(json: { detail?: unknown }, status: number): string {
  const d = json.detail as { message?: string } | { loc?: unknown[]; msg?: string }[] | string | undefined;
  if (typeof d === "string") return d;
  if (Array.isArray(d)) {
    return d.map((x) => `${(x.loc ?? []).slice(1).join(".")}: ${x.msg}`).join("; ") || `API error: ${status}`;
  }
  return d?.message ?? `API error: ${status}`;
}

async function parseJson<T>(res: Response): Promise<{ success: boolean; data: T }> {
  const json = await res.json().catch(() => ({}));
  if (!res.ok) {
    const err: ApiError = new Error(errorMessage(json, res.status)) as ApiError;
    if (Array.isArray(json.detail?.errors)) err.errors = json.detail.errors;
    throw err;
  }
  return json as { success: boolean; data: T };
}

// --- Users ---
export async function postUsers(username: string): Promise<{ id: string; username: string }> {
  const res = await fetch(apiUrl("/users"), {
    method: "POST",
    headers: headers(),
    body: JSON.stringify({ username }),
  });
  const json = await parseJson<{ id: string; username: string }>(res);
  return json.data;
}

// --- Campaigns ---
export interface Campaign {
  id: string;
  name: string;
  dm_id: string;
  join_code: string | null;
  is_open: boolean;
  status: string;
  created_at: string;
}

export async function getCampaigns(open?: boolean): Promise<Campaign[]> {
  const q = open !== undefined ? `?open=${open}` : "";
  const res = await fetch(apiUrl(`/campaigns${q}`), { headers: headers() });
  const json = await parseJson<Campaign[]>(res);
  return json.data;
}

export async function getCampaign(id: string): Promise<Campaign> {
  const res = await fetch(apiUrl(`/campaigns/${id}`), { headers: headers() });
  const json = await parseJson<Campaign>(res);
  return json.data;
}

export async function postCampaigns(body: {
  name: string;
  join_code?: string;
  is_open?: boolean;
}): Promise<Campaign> {
  const res = await fetch(apiUrl("/campaigns"), {
    method: "POST",
    headers: headers(),
    body: JSON.stringify(body),
  });
  const json = await parseJson<Campaign>(res);
  return json.data;
}

export async function postCampaignsJoin(body: {
  join_code?: string;
  campaign_id?: string;
}): Promise<Campaign> {
  const res = await fetch(apiUrl("/campaigns/join"), {
    method: "POST",
    headers: headers(),
    body: JSON.stringify(body),
  });
  const json = await parseJson<Campaign>(res);
  return json.data;
}

export async function getCampaignCharacters(campaignId: string): Promise<CharacterSummary[]> {
  const res = await fetch(apiUrl(`/campaigns/${campaignId}/characters`), {
    headers: headers(),
  });
  const json = await parseJson<CharacterSummary[]>(res);
  return json.data;
}

// --- Characters ---
export interface CharacterSummary {
  id: string;
  name: string;
  campaign_id: string | null;
  user_id: string | null;
  race_index: string;
  subrace_index: string | null;
  class_index: string;
  subclass_index: string | null;
  level: number;
  created_at: string;
}

export interface CharacterFull extends CharacterSummary {
  ability_scores: Record<string, number>;
  skill_proficiencies: string[];
  starting_equipment_choices: Record<string, unknown>;
  spells: string[];
  current_hp: number | null;
}

/** @deprecated 2014-era payload, replaced by CharacterChoices (see createCharacter). */
export interface CharacterCreatePayload {
  name: string;
  campaign_id?: string;
  user_id?: string;
  race_index: string;
  subrace_index?: string | null;
  class_index: string;
  subclass_index?: string | null;
  level: number;
  ability_scores: Record<string, number>;
  skill_proficiencies: string[];
  starting_equipment_choices: Record<string, unknown>;
  spells?: string[];
}

export async function getCharacters(campaignId?: string): Promise<CharacterSummary[]> {
  const q = campaignId ? `?campaign_id=${campaignId}` : "";
  const res = await fetch(apiUrl(`/characters${q}`), { headers: headers() });
  const json = await parseJson<CharacterSummary[]>(res);
  return json.data;
}

export async function getCharacter(id: string): Promise<CharacterFull> {
  const res = await fetch(apiUrl(`/characters/${id}`), { headers: headers() });
  const json = await parseJson<CharacterFull>(res);
  return json.data;
}

export type CharacterUpdatePayload = Partial<{
  name: string;
  race_index: string;
  subrace_index: string | null;
  class_index: string;
  subclass_index: string | null;
  level: number;
  ability_scores: Record<string, number>;
  skill_proficiencies: string[];
  starting_equipment_choices: Record<string, unknown>;
  spells: string[];
}>;

/** @deprecated legacy edit page; the 2024 PATCH takes name, details and current_hp (see updateCharacter). */
export async function patchCharacter(id: string, body: CharacterUpdatePayload): Promise<CharacterFull> {
  const res = await fetch(apiUrl(`/characters/${id}`), {
    method: "PATCH",
    headers: headers(),
    body: JSON.stringify(body),
  });
  const json = await parseJson<CharacterFull>(res);
  return json.data;
}

export async function deleteCharacter(id: string): Promise<void> {
  const res = await fetch(apiUrl(`/characters/${id}`), {
    method: "DELETE",
    headers: headers(),
  });
  if (res.status === 204) return;
  const json = await res.json().catch(() => ({}));
  if (!res.ok) {
    const err: ApiError = new Error(
      typeof json.detail === "string"
        ? json.detail
        : json.detail?.message ?? `API error: ${res.status}`
    ) as ApiError;
    if (Array.isArray(json.detail?.errors)) err.errors = json.detail.errors;
    throw err;
  }
}

// --- D&D reference ---
export async function fetchDndClasses(): Promise<{ index: string; name: string }[]> {
  const res = await fetch(apiUrl("/dnd/classes"));
  const json = await parseJson<{ index: string; name: string }[]>(res);
  return json.data;
}

export async function fetchDndRaces(): Promise<{ index: string; name: string }[]> {
  const res = await fetch(apiUrl("/dnd/races"));
  const json = await parseJson<{ index: string; name: string }[]>(res);
  return json.data;
}

export async function fetchDndRace(index: string): Promise<Record<string, unknown>> {
  const res = await fetch(apiUrl(`/dnd/races/${index}`));
  const json = await parseJson<Record<string, unknown>>(res);
  return json.data;
}

export async function fetchDndClass(index: string): Promise<Record<string, unknown>> {
  const res = await fetch(apiUrl(`/dnd/classes/${index}`));
  const json = await parseJson<Record<string, unknown>>(res);
  return json.data;
}

export async function fetchDndSubraces(index: string): Promise<Record<string, unknown>> {
  const res = await fetch(apiUrl(`/dnd/subraces/${index}`));
  const json = await parseJson<Record<string, unknown>>(res);
  return json.data;
}

export async function fetchDndSubclass(index: string): Promise<Record<string, unknown>> {
  const res = await fetch(apiUrl(`/dnd/subclasses/${index}`));
  const json = await parseJson<Record<string, unknown>>(res);
  return json.data;
}

export async function fetchDndSkills(): Promise<{ index: string; name: string }[]> {
  const res = await fetch(apiUrl("/dnd/skills"));
  const json = await parseJson<{ index: string; name: string }[]>(res);
  return json.data;
}

export async function fetchDndAbilityScores(): Promise<{ index: string; name: string }[]> {
  const res = await fetch(apiUrl("/dnd/ability-scores"));
  const json = await parseJson<{ index: string; name: string }[]>(res);
  return json.data;
}

export async function fetchDndBackgrounds(): Promise<{ index: string; name: string }[]> {
  const res = await fetch(apiUrl("/dnd/backgrounds"));
  const json = await parseJson<{ index: string; name: string }[]>(res);
  return json.data;
}


// ---------------------------------------------------------------- 2024 rules API
// Typed from src/types/rules.ts. Reference data comes from /dnd/*, characters from /characters/*.

async function getData<T>(path: string, withUser = false): Promise<T> {
  const res = await fetch(apiUrl(path), withUser ? { headers: headers() } : undefined);
  return (await parseJson<T>(res)).data;
}

async function sendData<T>(method: "POST" | "PATCH", path: string, body: unknown): Promise<T> {
  const res = await fetch(apiUrl(path), { method, headers: headers(), body: JSON.stringify(body) });
  return (await parseJson<T>(res)).data;
}

// --- /dnd/* reference (read-only) ---
export const fetchSpecies = () => getData<RefSpecies[]>("/dnd/species");
export const fetchSpeciesDetail = (key: string) => getData<RefSpecies>(`/dnd/species/${encodeURIComponent(key)}`);
/** Base classes, each with its `subclasses`. */
export const fetchClasses = () => getData<RefClass[]>("/dnd/classes");
export const fetchClassDetail = (key: string) => getData<RefClass>(`/dnd/classes/${encodeURIComponent(key)}`);
/** One base class (with subclasses) by short key, e.g. "rogue". Resolves to null when it doesn't exist. */
export async function fetchClass(shortKey: string): Promise<RefClass | null> {
  const res = await fetch(apiUrl(`/dnd/classes/srd-2024_${encodeURIComponent(shortKey)}`));
  if (res.status === 404) return null;
  return (await parseJson<RefClass>(res)).data;
}
export const fetchBackgrounds = () => getData<RefBackground[]>("/dnd/backgrounds");
export const fetchFeats = (type?: FeatType) => getData<RefFeat[]>(`/dnd/feats${type ? `?type=${type}` : ""}`);
export const fetchItems = (category?: "armor" | "shield") =>
  getData<RefArmor[]>(`/dnd/items${category ? `?category=${category}` : ""}`);
export const fetchOptions = () => getData<DndOptions>("/dnd/options");

export function fetchSpells(filter: { classKey?: string; maxLevel?: number } = {}): Promise<RefSpell[]> {
  const q = new URLSearchParams();
  if (filter.classKey) q.set("class_key", filter.classKey);
  if (filter.maxLevel !== undefined) q.set("max_level", String(filter.maxLevel));
  const qs = q.toString();
  return getData<RefSpell[]>(`/dnd/spells${qs ? `?${qs}` : ""}`);
}

export const fetchSpellDetails = () => getData<RefSpellDetail[]>("/dnd/spells/details");

// --- characters ---
/** Validate and derive a draft without saving. */
export const previewCharacter = (draft: DraftChoices) =>
  sendData<PreviewResult>("POST", "/characters/preview", draft);

export const createCharacter = (body: CharacterChoices & { campaign_id?: string }) =>
  sendData<CharacterView>("POST", "/characters", body);

export const fetchCharacter = (id: string) => getData<CharacterView>(`/characters/${id}`, true);
export const fetchCharacterSpells = (id: string) => getData<SpellsData>(`/characters/${id}/spells`, true);
export const fetchEquipment = (id: string) => getData<Equipment>(`/characters/${id}/equipment`, true);
export const fetchCharacterList = (campaignId?: string) =>
  getData<CharacterView[]>(`/characters${campaignId ? `?campaign_id=${campaignId}` : ""}`, true);

/** PATCH changes only name, details and current HP. */
export const updateCharacter = (
  id: string,
  body: { name?: string; details?: DraftChoices["details"]; current_hp?: number },
) => sendData<CharacterView>("PATCH", `/characters/${id}`, body);

/** Level-up: one `LevelChoices` entry. Lands with #13. */
export const levelUpCharacter = (id: string, body: LevelChoices) =>
  sendData<CharacterView>("POST", `/characters/${id}/level-up`, body);

// --- drafts (one per campaign and user) ---
export async function loadDraft(campaignId: string): Promise<DraftChoices | null> {
  const res = await fetch(apiUrl(`/characters/draft?campaign_id=${campaignId}`), { headers: headers() });
  if (res.status === 404) return null;
  return (await parseJson<DraftChoices>(res)).data;
}

export const saveDraft = (campaignId: string, draft: DraftChoices) =>
  sendData<DraftChoices>("POST", `/characters/draft?campaign_id=${campaignId}`, draft);

export async function deleteDraft(campaignId: string): Promise<void> {
  const res = await fetch(apiUrl(`/characters/draft?campaign_id=${campaignId}`), {
    method: "DELETE",
    headers: headers(),
  });
  if (res.status === 404) return;
  await parseJson<null>(res);
}
