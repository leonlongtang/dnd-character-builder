import { useEffect, useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { getCampaigns, postCampaignsJoin, type Campaign } from "../lib/api";

export default function JoinCampaignPage() {
  const navigate = useNavigate();
  const [open, setOpen] = useState<Campaign[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [code, setCode] = useState("");
  const [joining, setJoining] = useState<string | null>(null); // "code" or a campaign id

  useEffect(() => {
    getCampaigns(true)
      .then(setOpen)
      .catch((e) => setError(e instanceof Error ? e.message : "Failed to load open campaigns"))
      .finally(() => setLoading(false));
  }, []);

  async function join(key: string, body: { join_code?: string; campaign_id?: string }) {
    setJoining(key);
    setError(null);
    try {
      const c = await postCampaignsJoin(body);
      navigate(`/campaigns/${c.id}/lobby`);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to join campaign");
      setJoining(null);
    }
  }

  return (
    <div className="max-w-3xl mx-auto">
      <div className="mb-4">
        <Link to="/campaigns" className="text-accent hover:underline text-sm">
          ← Campaigns
        </Link>
      </div>
      <h1 className="text-3xl font-medium mb-6">Join a campaign</h1>

      <section className="mb-8">
        <h2 className="text-lg font-medium mb-2">With a join code</h2>
        <form
          onSubmit={(e) => {
            e.preventDefault();
            if (code.trim()) join("code", { join_code: code.trim() });
          }}
          className="flex gap-2"
        >
          <label htmlFor="join-code" className="sr-only">Join code</label>
          <input
            id="join-code"
            type="text"
            value={code}
            onChange={(e) => setCode(e.target.value)}
            maxLength={32}
            placeholder="Code from your DM"
            className="flex-1 px-3 py-2 border border-line rounded-lg focus:outline-none focus:ring-2 focus:ring-accent"
          />
          <button
            type="submit"
            disabled={joining !== null || !code.trim()}
            className="px-4 py-2 bg-accent text-on-accent rounded-lg hover:bg-accent-hi disabled:opacity-50"
          >
            {joining === "code" ? "Joining…" : "Join"}
          </button>
        </form>
      </section>

      {error && <p className="text-danger text-sm mb-4" role="alert">{error}</p>}

      <section>
        <h2 className="text-lg font-medium mb-2">Open campaigns</h2>
        {loading ? (
          <p className="text-mute">Loading…</p>
        ) : open.length === 0 ? (
          <p className="text-mute">No open campaigns right now.</p>
        ) : (
          <ul className="space-y-2">
            {open.map((c) => (
              <li key={c.id} className="flex items-center justify-between gap-3 p-3 bg-card border border-line rounded-lg">
                <span className="font-serif text-lg">{c.name}</span>
                <button
                  type="button"
                  onClick={() => join(c.id, { campaign_id: c.id })}
                  disabled={joining !== null}
                  className="px-3 py-1.5 text-sm border border-accent text-accent rounded-lg hover:bg-accent-soft disabled:opacity-50"
                >
                  {joining === c.id ? "Joining…" : "Join"}
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
