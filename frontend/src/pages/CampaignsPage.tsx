import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useUser } from "../contexts/UserContext";
import { getCampaigns, postCampaigns, type Campaign } from "../lib/api";

export default function CampaignsPage() {
  const { userId, username } = useUser();
  const [campaigns, setCampaigns] = useState<Campaign[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [creating, setCreating] = useState(false);
  const [newName, setNewName] = useState("");

  useEffect(() => {
    getCampaigns()
      .then(setCampaigns)
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load"))
      .finally(() => setLoading(false));
  }, []);

  async function handleCreate(e: React.FormEvent) {
    e.preventDefault();
    if (!newName.trim() || !userId) return;
    setCreating(true);
    setError(null);
    try {
      const c = await postCampaigns({ name: newName.trim(), is_open: true });
      setCampaigns((prev) => [c, ...prev]);
      setNewName("");
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to create campaign");
    } finally {
      setCreating(false);
    }
  }

  if (!userId) return null; // redirect handled by router

  return (
    <div className="max-w-2xl mx-auto">
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-semibold">Campaigns</h1>
        <span className="text-stone-500 text-sm">as {username}</span>
      </div>

      <form onSubmit={handleCreate} className="flex gap-2 mb-6">
        <input
          type="text"
          value={newName}
          onChange={(e) => setNewName(e.target.value)}
          placeholder="New campaign name"
          className="flex-1 px-3 py-2 border border-stone-300 rounded focus:outline-none focus:ring-2 focus:ring-amber-500"
        />
        <button
          type="submit"
          disabled={creating || !newName.trim()}
          className="px-4 py-2 bg-amber-600 text-white rounded hover:bg-amber-700 disabled:opacity-50"
        >
          Create
        </button>
      </form>

      {error && <p className="text-red-600 text-sm mb-2">{error}</p>}
      {loading ? (
        <p className="text-stone-500">Loading…</p>
      ) : campaigns.length === 0 ? (
        <p className="text-stone-500">No campaigns yet. Create one above.</p>
      ) : (
        <ul className="space-y-2">
          {campaigns.map((c) => (
            <li key={c.id}>
              <Link
                to={`/campaigns/${c.id}/lobby`}
                className="block p-3 bg-white border border-stone-200 rounded hover:bg-stone-50"
              >
                <span className="font-medium">{c.name}</span>
                {c.is_open && (
                  <span className="ml-2 text-xs text-amber-700">open</span>
                )}
              </Link>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
