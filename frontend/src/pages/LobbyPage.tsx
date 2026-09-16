import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import {
  getCampaign,
  getCampaignCharacters,
  type Campaign,
  type CharacterSummary,
} from "../lib/api";

export default function LobbyPage() {
  const { campaignId } = useParams<{ campaignId: string }>();
  const [campaign, setCampaign] = useState<Campaign | null>(null);
  const [characters, setCharacters] = useState<CharacterSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!campaignId) return;
    setLoading(true);
    Promise.all([
      getCampaign(campaignId),
      getCampaignCharacters(campaignId),
    ])
      .then(([c, ch]) => {
        setCampaign(c);
        setCharacters(ch);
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
                  <span className="font-medium">{ch.name}</span>
                  <span className="ml-2 text-stone-500 text-sm">
                    {ch.race_index} {ch.class_index} {ch.level}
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
