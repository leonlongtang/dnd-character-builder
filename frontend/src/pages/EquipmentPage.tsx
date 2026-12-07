import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { fetchEquipment } from "../lib/api";
import type { Equipment, EquipmentItem } from "../types/rules";

function dexRule(a: NonNullable<EquipmentItem["armor"]>): string {
  if (a.is_shield) return `Shield: +${a.ac_base} AC`;
  if (!a.ac_add_dexmod) return `AC ${a.ac_base}, no DEX modifier`;
  if (a.ac_cap_dexmod === null) return `AC ${a.ac_base} + DEX modifier`;
  return `AC ${a.ac_base} + DEX modifier (max ${a.ac_cap_dexmod})`;
}

function range(w: NonNullable<EquipmentItem["weapon"]>): string | null {
  if (w.range_normal === null) return null;
  return w.range_long ? `Range ${w.range_normal}/${w.range_long} ft` : `Range ${w.range_normal} ft`;
}

function ItemCard({ item }: { item: EquipmentItem }) {
  const { weapon, armor } = item;
  const facts: string[] = [];
  if (item.cost_gp !== null) facts.push(`${item.cost_gp} GP`);
  if (item.weight_lb !== null) facts.push(`${item.weight_lb} lb`);
  return (
    <li className="rounded-lg border border-line bg-card p-4">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h3 className="font-medium">
          {item.name}
          {item.quantity > 1 && <span className="ml-2 text-sub">×{item.quantity}</span>}
        </h3>
        <span className="rounded-md bg-raised px-2 py-0.5 text-xs text-sub">
          {item.source === "class" ? "From class" : "From background"}
        </span>
      </div>
      {weapon && (
        <div className="mt-2 text-sm">
          <p>
            {weapon.damage_dice} {weapon.damage_type} · <span className="capitalize">{weapon.kind}</span>
            {range(weapon) && <> · {range(weapon)}</>}
          </p>
          {weapon.properties.length > 0 && (
            <ul className="mt-2 space-y-1">
              {weapon.properties.map((p) => (
                <li key={`${p.type}-${p.name}`} className="text-sub">
                  <span className="font-medium text-ink">{p.name}</span>
                  {p.type === "Mastery" && (
                    <span className="ml-1 rounded bg-accent-soft px-1.5 py-0.5 text-xs text-accent">Mastery</span>
                  )}
                  {p.detail && <span className="text-mute"> ({p.detail})</span>}
                  {p.desc && <>: {p.desc}</>}
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
      {armor && <p className="mt-2 text-sm">{dexRule(armor)}</p>}
      {!weapon && !armor && item.desc && <p className="mt-2 text-sm text-sub">{item.desc}</p>}
      {facts.length > 0 && <p className="mt-2 text-xs text-mute">{facts.join(" · ")}</p>}
    </li>
  );
}

function Group({ title, items }: { title: string; items: EquipmentItem[] }) {
  if (items.length === 0) return null;
  const packs = Array.from(new Set(items.map((i) => i.pack).filter((p): p is string => !!p)));
  const loose = items.filter((i) => !i.pack);
  return (
    <section className="mb-8" aria-label={title}>
      <h2 className="mb-3 text-lg font-medium">{title}</h2>
      {loose.length > 0 && (
        <ul className="grid gap-3 sm:grid-cols-2">
          {loose.map((i, n) => (
            <ItemCard key={`${i.source}-${i.key ?? i.name}-${n}`} item={i} />
          ))}
        </ul>
      )}
      {packs.map((pack) => (
        <div key={pack} className="mt-4">
          <h3 className="mb-2 text-sm text-sub">{pack} contains</h3>
          <ul className="grid gap-3 sm:grid-cols-2">
            {items
              .filter((i) => i.pack === pack)
              .map((i, n) => (
                <ItemCard key={`${i.source}-${i.key ?? i.name}-${n}`} item={i} />
              ))}
          </ul>
        </div>
      ))}
    </section>
  );
}

export default function EquipmentPage() {
  const { characterId } = useParams<{ characterId: string }>();
  const [data, setData] = useState<Equipment | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (!characterId) return;
    let live = true;
    setLoading(true);
    fetchEquipment(characterId)
      .then((d) => live && setData(d))
      .catch((e) => live && setError(e instanceof Error ? e.message : "Failed to load equipment"))
      .finally(() => live && setLoading(false));
    return () => {
      live = false;
    };
  }, [characterId]);

  if (!characterId) return null;
  if (loading) return <p className="p-4 text-mute" role="status">Loading…</p>;
  if (error) return <p className="p-4 text-danger" role="alert">{error}</p>;
  if (!data) return <p className="p-4 text-mute">Equipment not found.</p>;

  const weapons = data.items.filter((i) => i.weapon);
  const armor = data.items.filter((i) => !i.weapon && i.armor);
  const gear = data.items.filter((i) => !i.weapon && !i.armor);

  return (
    <div className="mx-auto max-w-5xl">
      <Link to={`/characters/${characterId}`} className="text-sm text-accent hover:underline">
        ← Back to character
      </Link>
      <header className="mb-6 mt-3 flex flex-wrap items-baseline justify-between gap-2">
        <h1 className="text-2xl font-medium">Equipment</h1>
        <p className="text-sm text-sub">
          Gold: <span className="tabular-nums text-ink">{data.gold} GP</span>
        </p>
      </header>
      {data.items.length === 0 && <p className="text-sm text-mute">No items, only gold.</p>}
      <Group title="Weapons" items={weapons} />
      <Group title="Armor" items={armor} />
      <Group title="Gear" items={gear} />
    </div>
  );
}
