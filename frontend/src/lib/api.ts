/**
 * API client. Base URL from VITE_API_URL or relative (proxy).
 * X-User-Id is set via setUserId() after POST /users.
 */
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
  errors?: string[];
}

async function parseJson<T>(res: Response): Promise<{ success: boolean; data: T }> {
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

export async function postCharacter(body: CharacterCreatePayload): Promise<CharacterFull> {
  const res = await fetch(apiUrl("/characters"), {
    method: "POST",
    headers: headers(),
    body: JSON.stringify(body),
  });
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

// --- Drafts (save/resume wizard) ---
export interface DraftData {
  id: string;
  campaign_id: string;
  user_id: string;
  draft_data: Record<string, unknown>;
  updated_at: string;
}

export async function getDraft(campaignId: string): Promise<DraftData | null> {
  const res = await fetch(apiUrl(`/characters/draft?campaign_id=${campaignId}`), {
    headers: headers(),
  });
  if (res.status === 404) return null;
  const json = await parseJson<DraftData>(res);
  return json.data;
}

export async function saveDraft(campaignId: string, draftData: Record<string, unknown>): Promise<void> {
  const res = await fetch(apiUrl("/characters/draft"), {
    method: "POST",
    headers: headers(),
    body: JSON.stringify({ campaign_id: campaignId, draft_data: draftData }),
  });
  await parseJson<unknown>(res);
}

export async function deleteDraft(campaignId: string): Promise<void> {
  const res = await fetch(apiUrl(`/characters/draft?campaign_id=${campaignId}`), {
    method: "DELETE",
    headers: headers(),
  });
  await parseJson<{ deleted: boolean }>(res);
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

export interface DndSpellOption {
  index: string;
  name: string;
  level: number;
}

export async function fetchDndSpells(): Promise<DndSpellOption[]> {
  const res = await fetch(apiUrl("/dnd/spells"));
  const json = await parseJson<DndSpellOption[]>(res);
  return json.data;
}

/** Spell indices available to a class (from GET /dnd/classes/{classIndex}/spells). */
export async function fetchDndClassSpells(classIndex: string): Promise<string[]> {
  const res = await fetch(apiUrl(`/dnd/classes/${classIndex}/spells`));
  const json = await parseJson<string[] | string>(res);
  const data = json.data;
  if (Array.isArray(data)) return data;
  if (typeof data === "string") {
    try {
      const parsed = JSON.parse(data) as unknown;
      return Array.isArray(parsed) ? parsed.filter((x): x is string => typeof x === "string") : [];
    } catch {
      return [];
    }
  }
  return [];
}
