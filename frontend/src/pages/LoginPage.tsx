import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { useUser } from "../contexts/UserContext";

export default function LoginPage() {
  const { userId, setUser } = useUser();
  const navigate = useNavigate();
  useEffect(() => {
    if (userId) navigate("/campaigns", { replace: true });
  }, [userId, navigate]);
  const [username, setUsername] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!username.trim()) return;
    setLoading(true);
    setError(null);
    try {
      await setUser(username.trim());
      navigate("/campaigns", { replace: true });
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to set user");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="max-w-sm mx-auto mt-12 p-6 bg-white rounded-lg shadow border border-stone-200">
      <h1 className="text-xl font-semibold mb-4">Enter your username</h1>
      <p className="text-stone-600 text-sm mb-4">
        No password. This identifies you for campaigns and characters.
      </p>
      <form onSubmit={handleSubmit} className="space-y-3">
        <input
          type="text"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          placeholder="Username"
          className="w-full px-3 py-2 border border-stone-300 rounded focus:outline-none focus:ring-2 focus:ring-amber-500"
          autoFocus
        />
        {error && <p className="text-red-600 text-sm">{error}</p>}
        <button
          type="submit"
          disabled={loading}
          className="w-full py-2 bg-amber-600 text-white rounded hover:bg-amber-700 disabled:opacity-50"
        >
          {loading ? "…" : "Continue"}
        </button>
      </form>
    </div>
  );
}
