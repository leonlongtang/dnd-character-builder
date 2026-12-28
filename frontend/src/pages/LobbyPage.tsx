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

  if (loading) return <p className="text-mute">Loading…</p>;
  if (error) return <p className="text-danger">{error}</p>;
  if (!campaign) return <p className="text-mute">Campaign not found.</p>;

  return (
    <div className="max-w-3xl mx-auto">
      <div className="mb-4">
        <Link to="/campaigns" className="text-accent hover:underline text-sm">
          ← Campaigns
        </Link>
      </div>
      <h1 className="font-serif text-4xl mb-1">{campaign.name}</h1>
      <p className="text-mute text-sm mb-8">
        Lobby
        {campaign.join_code && (
          <> · Join code <code className="px-1.5 py-0.5 bg-raised rounded text-ink">{campaign.join_code}</code></>
        )}
        {!campaign.is_open && " · Closed (code only)"}
      </p>

      <section className="mb-8">
        <h2 className="text-lg font-medium mb-2">Create character</h2>
        <Link
          to={`/campaigns/${campaignId}/characters/new`}
          className="inline-block px-4 py-2 bg-accent text-on-accent rounded-lg hover:bg-accent-hi"
        >
          Create character
        </Link>
        <p className="text-mute text-sm mt-1">
          Templates and import are coming later
        </p>
      </section>

      <section>
        <h2 className="text-lg font-medium mb-2">Characters in this campaign</h2>
        {characters.length === 0 ? (
          <p className="text-mute">No characters yet</p>
        ) : (
          <ul className="space-y-2">
            {characters.map((ch) => (
              <li key={ch.id}>
                <Link
                  to={`/characters/${ch.id}`}
                  className="block p-3 bg-card border border-line rounded-lg hover:bg-raised"
                >
                  <span className="font-serif text-lg">{ch.sheet?.name ?? ch.choices.name}</span>
                  <span className="ml-3 text-mute text-sm">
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
