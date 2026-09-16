import { Link, useParams } from "react-router-dom";

export default function MethodSelectPage() {
  const { campaignId } = useParams<{ campaignId: string }>();

  if (!campaignId) return null;

  return (
    <div className="max-w-lg mx-auto">
      <div className="mb-6">
        <Link
          to={`/campaigns/${campaignId}/lobby`}
          className="text-amber-700 hover:underline text-sm"
        >
          ← Back to Lobby
        </Link>
      </div>
      <h1 className="text-2xl font-semibold mb-2">How do you want to create?</h1>
      <p className="text-stone-500 text-sm mb-6">
        Choose your creation method (Quick and Random coming later).
      </p>
      <div className="space-y-3">
        <Link
          to={`/campaigns/${campaignId}/characters/new/step/1`}
          className="block p-4 bg-white border-2 border-amber-500 rounded hover:bg-amber-50"
        >
          <span className="font-medium">Standard</span>
          <p className="text-stone-600 text-sm mt-1">
            Full 7-step wizard: concept, race, class, abilities, background, spells, equipment.
          </p>
        </Link>
        <div className="block p-4 bg-stone-100 border border-stone-200 rounded opacity-75">
          <span className="font-medium">Quick</span>
          <p className="text-stone-500 text-sm mt-1">Pre-built archetypes (post-MVP)</p>
        </div>
        <div className="block p-4 bg-stone-100 border border-stone-200 rounded opacity-75">
          <span className="font-medium">Random</span>
          <p className="text-stone-500 text-sm mt-1">Let fate decide (post-MVP)</p>
        </div>
      </div>
    </div>
  );
}
