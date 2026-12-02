import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { fetchCharacterList, fetchClasses, fetchSpecies, getCampaign, type Campaign } from "../lib/api";
import { nameLookup } from "../lib/characterSheet";
import type { CharacterView } from "../types/rules";

export default function LobbyPage() {
  const { campaignId } = useParams<{ campaignId: string }>();
  const [campaign, setCampaign] = useState<Campaign | null>(null);
  const [characters, setCharacters] = useState<CharacterView[]>([]);
  const [clsName, setClsName] = useState<(k: string | null | undefined) => string>(() => () => "");
  const [speciesName, setSpeciesName] = useState<(k: string | null | undefined) => string>(() => () => "");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!campaignId) return;
    setLoading(true);
    Promise.all([
      getCampaign(campaignId),
      fetchCharacterList(campaignId),
      fetchClasses(),
      fetchSpecies(),
    ])
      .then(([c, ch, classes, species]) => {
        setCampaign(c);
        setCharacters(ch);
        setClsName(() => nameLookup(classes.flatMap((x) => [x, ...(x.subclasses ?? [])])));
        setSpeciesName(() => nameLookup(species));
      })
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, [campaignId]);

  if (!campaignId) return null;

  if (loading) return <p className="text-stone-500">Loading…</p>;
  if (error) return <p className="text-red-600">{error}</p>;
  if (!campaign) return <p className="text-stone-500">Campaign not found.</p>;

  return (
    <div className="max-w-2xl mx-auto">
      <div className="mb-4">
        <Link to="/campaigns" className="text-amber-700 hover:underline text-sm">
          ← Campaigns
        </Link>
      </div>
      <h1 className="text-2xl font-semibold mb-2">{campaign.name}</h1>
      <p className="text-stone-500 text-sm mb-6">Lobby</p>

      <section className="mb-8">
        <h2 className="text-lg font-medium mb-2">Create character</h2>
        <Link
          to={`/campaigns/${campaignId}/characters/new`}
          className="inline-block px-4 py-2 bg-amber-600 text-white rounded hover:bg-amber-700"
        >
          Create New
        </Link>
        <p className="text-stone-500 text-sm mt-1">
          Template and Import (post-MVP)
        </p>
      </section>

      <section>
        <h2 className="text-lg font-medium mb-2">Characters in this campaign</h2>
        {characters.length === 0 ? (
          <p className="text-stone-500">No characters yet.</p>
        ) : (
          <ul className="space-y-2">
            {characters.map((ch) => (
              <li key={ch.id}>
                <Link
                  to={`/characters/${ch.id}`}
                  className="block p-3 bg-white border border-stone-200 rounded hover:bg-stone-50"
                >
                  <span className="font-medium">{ch.sheet?.name ?? ch.choices.name}</span>
                  <span className="ml-2 text-stone-500 text-sm">
                    {speciesName(ch.choices.species_key)} {clsName(ch.choices.class_key)} {ch.sheet?.level ?? ch.choices.levels.length + 1}
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
