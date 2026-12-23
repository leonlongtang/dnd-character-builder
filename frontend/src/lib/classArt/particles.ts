import type { DrawKit } from "./drawKit";

export type ParticleKind =
  | "ember"
  | "snow"
  | "mote"
  | "fly"
  | "leaf"
  | "petal"
  | "ash"
  | "rain"
  | "note"
  | "feather"
  | "spore"
  | "wisp"
  | "rune";

const FIRE = "255,140,50",
  GOLD = "255,205,110",
  ICE = "120,205,255",
  VIO = "185,95,255",
  GRN = "150,255,140";

/** Ranges per kind: vx min/max, vy min/max, size min/max, life min/max (s), sway, colours. Units per second. */
type Spec = [number, number, number, number, number, number, number, number, number, string[]];
const KINDS: Record<ParticleKind, Spec> = {
  ember: [-6, 16, -46, -16, 1.6, 4.2, 1.6, 3.6, 9, [FIRE, "255,190,90", "255,95,35"]],
  snow: [70, 190, 8, 46, 1, 3.4, 3, 6, 7, ["235,242,255"]],
  mote: [-4, 4, -7, 4, 1.2, 3.4, 3, 7, 6, [GOLD, "255,235,190"]],
  fly: [-7, 7, -9, 5, 2.5, 5.5, 3, 6, 16, ["215,255,120", GRN]],
  leaf: [6, 26, 14, 30, 3, 6, 9, 13, 16, ["120,170,70", "160,190,80", "190,160,70"]],
  petal: [22, 62, 8, 24, 2.4, 4.6, 6, 11, 12, ["255,200,215", "255,225,232"]],
  ash: [8, 24, 8, 22, 0.8, 1.8, 6, 11, 8, ["70,58,54"]],
  rain: [-52, -38, 400, 520, 9, 20, 0.8, 1.1, 0, ["185,210,240"]],
  note: [-9, 9, -24, -9, 7, 12, 2.4, 4.4, 9, [GOLD]],
  feather: [-8, 8, 9, 17, 5, 9, 9, 13, 20, ["255,248,230"]],
  spore: [-5, 5, -9, -2, 1.6, 4, 4, 8, 9, ["110,240,235", "190,130,255"]],
  wisp: [-14, 14, -22, -5, 2, 5.5, 1.4, 3, 15, [VIO, "225,170,255"]],
  rune: [-10, 10, -26, -10, 6, 10, 2.2, 4, 5, [ICE]],
};

const MAX_PARTICLES = 420;

interface Particle {
  kind: ParticleKind;
  x: number;
  y: number;
  vx: number;
  vy: number;
  /** Extra speed from a burst; fades out. */
  bx: number;
  by: number;
  size: number;
  life: number;
  age: number;
  sway: number;
  phase: number;
  seed: number;
  colour: string;
}

const rand = (min: number, max: number) => min + Math.random() * (max - min);

/** Where a particle has just been, so sparks and wisps get a curved, tapered tail. */
function tail(p: Particle, time: number, gap: number, steps: number) {
  const points: number[][] = [];
  let { x, y } = p;
  for (let i = 0; i < steps; i++) {
    points.push([x, y]);
    const then = time - i * gap;
    const burst = Math.exp(i * gap * 2.6);
    const dx =
      (p.vx + p.bx * burst + Math.cos(then * 1.3 + p.phase) * p.sway + Math.cos(then * 5 + p.seed) * p.sway * 1.1) *
      gap;
    const dy = (p.vy + p.by * burst + Math.sin(then * 4 + p.seed) * p.sway * 0.6) * gap;
    const shorten = Math.min(1, 16 / steps / (Math.hypot(dx, dy) || 1));
    x -= dx * shorten;
    y -= dy * shorten;
  }
  return points;
}

function drawParticle(draw: DrawKit, p: Particle, time: number) {
  const fade = Math.max(0, Math.min(1, p.age * 2.5, (p.life - p.age) * 1.4));
  const spin = p.phase + p.age * 1.2;
  switch (p.kind) {
    case "leaf":
    case "petal":
      return draw.leaf(p.x, p.y, p.size, spin, p.colour, fade * 0.95);
    case "ash":
      return draw.leaf(p.x, p.y, p.size, spin, p.colour, fade * 0.8);
    case "feather":
      return draw.feather(p.x, p.y, p.size, Math.sin(spin) * 0.8, fade * 0.8);
    case "rain":
      return draw.rain(p.x, p.y, p.size, p.colour);
    case "note":
      return draw.note(p.x, p.y, p.size, fade * 0.9, p.seed);
    case "rune":
      return draw.rune(p.x, p.y, p.size, fade * 0.9, p.seed);
    case "snow":
      return draw.trail(tail(p, time, 0.022, 4), p.size * 0.42, p.colour, fade * 0.85);
    case "ember": {
      const colour = p.age > p.life * 0.6 ? "255,85,30" : p.colour;
      return draw.trail(
        tail(p, time, 0.06, 6),
        p.size * 0.23,
        colour,
        fade * (0.75 + 0.25 * Math.sin(time * 17 + p.seed)),
        true,
      );
    }
    case "wisp":
      return draw.trail(tail(p, time, 0.13, 9), p.size * 0.17, p.colour, fade * 0.75);
    case "fly": {
      const blink = fade * (0.15 + 0.85 * Math.sin(time * 2.4 + p.phase) ** 2);
      draw.trail(tail(p, time, 0.16, 7), p.size * 0.2, p.colour, blink * 0.6);
      return draw.speck(p.x, p.y, p.size * 0.24, "248,255,205", blink);
    }
    default:
      return draw.speck(p.x, p.y, p.size * 0.26, p.colour, fade * (0.35 + 0.35 * Math.sin(time * 1.7 + p.seed)));
  }
}

export function createParticles() {
  let all: Particle[] = [];
  return {
    spawn(kind: ParticleKind, x: number, y: number, boost = 0) {
      if (all.length >= MAX_PARTICLES) return;
      const k = KINDS[kind];
      const angle = rand(0, Math.PI * 2);
      const speed = boost * rand(0.2, 1);
      all.push({
        kind,
        x,
        y,
        vx: rand(k[0], k[1]),
        vy: rand(k[2], k[3]),
        bx: Math.cos(angle) * speed,
        by: Math.sin(angle) * speed,
        size: rand(k[4], k[5]),
        life: rand(k[6], k[7]) * (boost ? 0.7 : 1),
        age: 0,
        sway: k[8],
        phase: rand(0, 6),
        seed: Math.floor(Math.random() * 99),
        colour: k[9][Math.floor(Math.random() * k[9].length)],
      });
    },
    step(dt: number, time: number) {
      const drag = Math.exp(-dt * 2.6);
      all = all.filter((p) => (p.age += dt) < p.life);
      for (const p of all) {
        p.bx *= drag;
        p.by *= drag;
        p.x += (p.vx + p.bx + Math.cos(time * 1.3 + p.phase) * p.sway) * dt;
        p.y += (p.vy + p.by) * dt;
      }
    },
    draw(draw: DrawKit, time: number) {
      for (const p of all) drawParticle(draw, p, time);
    },
  };
}
