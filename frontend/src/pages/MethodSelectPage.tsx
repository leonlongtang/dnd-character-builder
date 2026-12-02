import { Link, useParams } from "react-router-dom";

export default function MethodSelectPage() {
  const { campaignId } = useParams<{ campaignId: string }>();

  if (!campaignId) return null;

  return (
    <div className="max-w-3xl mx-auto">
      <div className="mb-6">
        <Link
          to={`/campaigns/${campaignId}/lobby`}
          className="text-accent hover:underline text-sm"
        >
          ← Back to Lobby
        </Link>
      </div>
      <h1 className="text-3xl font-medium mb-2">How do you want to create?</h1>
      <p className="text-mute text-sm mb-6">
        Quick and random creation are coming later
      </p>
      <div className="space-y-3">
        <Link
          to={`/campaigns/${campaignId}/characters/new/step/1`}
          className="block p-4 bg-card border-2 border-accent rounded-lg hover:bg-accent-soft"
        >
          <span className="font-medium">Standard</span>
          <p className="text-sub text-sm mt-1">
            Step by step: class, background, species, ability scores, spells, equipment and details
          </p>
        </Link>
        <div className="block p-4 bg-raised border border-line rounded-lg opacity-75">
          <span className="font-medium">Quick</span>
          <p className="text-mute text-sm mt-1">Pre-built archetypes, coming later</p>
        </div>
        <div className="block p-4 bg-raised border border-line rounded-lg opacity-75">
          <span className="font-medium">Random</span>
          <p className="text-mute text-sm mt-1">A random character, coming later</p>
        </div>
      </div>
    </div>
  );
}
