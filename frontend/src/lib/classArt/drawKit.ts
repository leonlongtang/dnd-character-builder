/** Where the painting sits on the canvas, in CSS pixels. */
export interface Placement {
  left: number;
  top: number;
  width: number;
  height: number;
}

const RUNES = [
  "M0-6V6M0-5L4-1L0 2",
  "M-3-6V6M-3-6L3 0L-3 6",
  "M-3-6L3 6M3-6L-3 6",
  "M0-6V6M-4-3L0-6L4-3",
  "M-3 6V-6L3-1V6",
  "M-3-6L3-2L-3 2L3 6",
  "M0-6L4 0L0 6L-4 0Z",
].map((p) => new Path2D(p));

/** Small shapes for particles and signature moves. All positions and sizes are in painting units (640 x 360). */
export function createDrawKit(ctx: CanvasRenderingContext2D) {
  let at: Placement = { left: 0, top: 0, width: 640, height: 360 };
  const px = (x: number) => at.left + (x / 640) * at.width;
  const py = (y: number) => at.top + (y / 360) * at.height;
  const unit = () => at.width / 640;

  const glows = new Map<string, HTMLCanvasElement>();
  const glow = (col: string) => {
    let sprite = glows.get(col);
    if (!sprite) {
      sprite = document.createElement("canvas");
      sprite.width = sprite.height = 64;
      const g = sprite.getContext("2d")!;
      const r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
      r.addColorStop(0, "rgba(255,255,255,.95)");
      r.addColorStop(0.16, `rgba(${col},.9)`);
      r.addColorStop(0.45, `rgba(${col},.25)`);
      r.addColorStop(1, `rgba(${col},0)`);
      g.fillStyle = r;
      g.fillRect(0, 0, 64, 64);
      glows.set(col, sprite);
    }
    return sprite;
  };

  /** Run `draw` with the origin at x,y and one painting unit as one canvas unit. */
  const local = (x: number, y: number, rotation: number, draw: () => void) => {
    ctx.save();
    ctx.translate(px(x), py(y));
    ctx.rotate(rotation);
    ctx.scale(unit(), unit());
    draw();
    ctx.restore();
  };

  const kit = {
    place(next: Placement) {
      at = next;
    },
    /** Rub out everything drawn so far inside an outline (SVG path). */
    erase(outline: Path2D, dx: number, dy: number) {
      ctx.save();
      ctx.globalCompositeOperation = "destination-out";
      ctx.translate(px(dx), py(dy));
      ctx.scale(unit(), unit());
      ctx.fill(outline);
      ctx.restore();
    },
    rain(x: number, y: number, s: number, col: string) {
      ctx.strokeStyle = `rgba(${col},${0.12 + s * 0.016})`;
      ctx.lineWidth = s * 0.045 * unit();
      ctx.beginPath();
      ctx.moveTo(px(x), py(y));
      ctx.lineTo(px(x + s * 0.1), py(y - s));
      ctx.stroke();
    },

    dot(x: number, y: number, r: number, col: string, a: number) {
      if (a <= 0 || r <= 0) return;
      ctx.globalAlpha = Math.min(1, a);
      const s = r * unit();
      ctx.drawImage(glow(col), px(x) - s, py(y) - s, s * 2, s * 2);
      ctx.globalAlpha = 1;
    },
    ring(x: number, y: number, rx: number, ry: number, a0: number, len: number, col: string, a: number, w: number) {
      if (rx <= 0 || ry <= 0 || a <= 0) return;
      ctx.beginPath();
      ctx.ellipse(px(x), py(y), rx * unit(), ry * unit(), 0, a0, a0 + Math.min(len, 6.2832));
      ctx.lineCap = len === Math.PI ? "butt" : "round";
      ctx.strokeStyle = `rgba(${col},${a * 0.3})`;
      ctx.lineWidth = w * 3.4 * unit();
      ctx.stroke();
      ctx.strokeStyle = `rgba(${col},${Math.min(1, a)})`;
      ctx.lineWidth = w * 0.55 * unit();
      ctx.stroke();
    },
    streak(x: number, y: number, x2: number, y2: number, col: string, a: number, w: number) {
      const g = ctx.createLinearGradient(px(x), py(y), px(x2), py(y2));
      g.addColorStop(0, `rgba(255,255,255,${a})`);
      g.addColorStop(0.3, `rgba(${col},${a * 0.8})`);
      g.addColorStop(1, `rgba(${col},0)`);
      ctx.strokeStyle = g;
      ctx.lineCap = "round";
      ctx.lineWidth = w * 0.35 * unit();
      ctx.beginPath();
      ctx.moveTo(px(x), py(y));
      ctx.lineTo(px(x2), py(y2));
      ctx.stroke();
      ctx.globalAlpha = 0.3;
      ctx.lineWidth = w * unit();
      ctx.stroke();
      ctx.globalAlpha = 1;
    },
    speck(x: number, y: number, r: number, col: string, a: number) {
      if (a <= 0) return;
      ctx.globalAlpha = Math.min(1, a);
      ctx.fillStyle = `rgb(${col})`;
      ctx.beginPath();
      ctx.arc(px(x), py(y), r * unit(), 0, 7);
      ctx.fill();
      ctx.globalAlpha = 1;
    },
    trail(pts: number[][], w: number, col: string, a: number, core = false) {
      if (a <= 0) return;
      const n = pts.length,
        s = unit();
      const e: number[][] = [],
        b: number[][] = [];
      for (let i = 0; i < n; i++) {
        const p = pts[i],
          q = pts[Math.min(n - 1, i + 1)],
          o = pts[Math.max(0, i - 1)],
          dx = q[0] - o[0],
          dy = q[1] - o[1],
          l = Math.hypot(dx, dy) || 1,
          h = w * (1 - i / (n - 1)) * Math.min(1, (i + 0.6) * 0.9);
        e.push([p[0] - (dy / l) * h, p[1] + (dx / l) * h]);
        b.unshift([p[0] + (dy / l) * h, p[1] - (dx / l) * h]);
      }
      ctx.globalAlpha = Math.min(1, a);
      ctx.fillStyle = `rgb(${col})`;
      ctx.beginPath();
      for (const [x, y] of e.concat(b)) ctx.lineTo(px(x), py(y));
      ctx.fill();
      if (core) {
        ctx.fillStyle = "rgb(255,246,214)";
        ctx.beginPath();
        ctx.arc(px(pts[1][0]), py(pts[1][1]), w * 0.55 * s, 0, 7);
        ctx.fill();
      }
      ctx.globalAlpha = 1;
    },
    rays(x: number, y: number, r: number, n: number, col: string, a: number, rot: number) {
      local(x, y, rot, () => {
        const g = ctx.createRadialGradient(0, 0, 0, 0, 0, Math.max(1, r));
        g.addColorStop(0, `rgba(${col},${a})`);
        g.addColorStop(1, `rgba(${col},0)`);
        ctx.fillStyle = g;
        ctx.beginPath();
        for (let i = 0; i < n; i++) {
          const b = (i / n) * 6.283,
            w = i % 2 ? 0.035 : 0.075;
          ctx.moveTo(0, 0);
          ctx.lineTo(Math.cos(b - w) * r, Math.sin(b - w) * r);
          ctx.lineTo(Math.cos(b + w) * r, Math.sin(b + w) * r);
        }
        ctx.fill();
      });
    },
    glint(x: number, y: number, r: number, col: string) {
      if (r <= 0.5) return;
      kit.dot(x, y, r * 0.8, col, 0.8);
      r *= 0.62;
      local(x, y, 0.2, () => {
        ctx.fillStyle = "rgba(255,255,255,.9)";
        ctx.beginPath();
        for (let i = 0; i < 8; i++) {
          const b = i * 0.7854,
            q = i % 2 ? r * 0.05 : i % 4 ? r * 0.55 : r;
          ctx.lineTo(Math.cos(b) * q, Math.sin(b) * q);
        }
        ctx.fill();
      });
    },
    note(x: number, y: number, s: number, a: number, i: number) {
      local(x, y, Math.sin(i + x * 0.02) * 0.3, () => {
        ctx.globalAlpha = Math.max(0, Math.min(1, a));
        ctx.fillStyle = ctx.strokeStyle = `rgb(255,232,170)`;
        ctx.lineWidth = s * 0.13;
        ctx.lineCap = "round";
        ctx.lineJoin = "round";
        const h = (x0: number) => {
          ctx.beginPath();
          ctx.ellipse(x0, s * 0.45, s * 0.27, s * 0.19, -0.4, 0, 7);
          ctx.fill();
          ctx.beginPath();
          ctx.moveTo(x0 + s * 0.24, s * 0.4);
          ctx.lineTo(x0 + s * 0.24, -s * 0.6);
          ctx.stroke();
        };
        h(-s * 0.2);
        if (i % 2) {
          h(s * 0.45);
          ctx.lineWidth = s * 0.24;
          ctx.beginPath();
          ctx.moveTo(s * 0.04, -s * 0.58);
          ctx.lineTo(s * 0.69, -s * 0.58);
          ctx.stroke();
        } else {
          ctx.beginPath();
          ctx.moveTo(s * 0.04, -s * 0.6);
          ctx.quadraticCurveTo(s * 0.5, -s * 0.3, s * 0.3, s * 0.05);
          ctx.stroke();
        }
        ctx.globalAlpha = 1;
      });
    },
    rune(x: number, y: number, s: number, a: number, i: number) {
      local(x, y, 0, () => {
        ctx.scale(s / 9, s / 9);
        ctx.globalAlpha = Math.max(0, Math.min(1, a));
        ctx.strokeStyle = "rgb(205,240,255)";
        ctx.lineWidth = 1.5;
        ctx.lineCap = ctx.lineJoin = "round";
        ctx.stroke(RUNES[i % RUNES.length]);
        ctx.globalAlpha = 1;
      });
    },
    leaf(x: number, y: number, s: number, r: number, col: string, a: number) {
      local(x, y, r, () => {
        ctx.scale(1, 0.35 + 0.65 * Math.abs(Math.cos(r * 1.3)));
        ctx.globalAlpha = Math.max(0, a);
        ctx.fillStyle = `rgb(${col})`;
        ctx.beginPath();
        ctx.moveTo(-s, 0);
        ctx.quadraticCurveTo(0, -s * 0.8, s, 0);
        ctx.quadraticCurveTo(0, s * 0.8, -s, 0);
        ctx.fill();
        ctx.globalAlpha = 1;
      });
    },
    feather(x: number, y: number, s: number, r: number, a: number) {
      local(x, y, r, () => {
        ctx.globalAlpha = Math.max(0, a);
        ctx.fillStyle = "rgb(255,250,236)";
        ctx.beginPath();
        ctx.moveTo(-s, s * 0.12);
        ctx.bezierCurveTo(-s * 0.5, -s * 0.42, s * 0.4, -s * 0.5, s * 1.05, -s * 0.18);
        ctx.lineTo(s * 0.7, -s * 0.06);
        ctx.lineTo(s * 0.82, s * 0.02);
        ctx.bezierCurveTo(s * 0.2, s * 0.16, -s * 0.4, s * 0.26, -s, s * 0.12);
        ctx.fill();
        ctx.strokeStyle = "rgb(176,150,100)";
        ctx.lineWidth = s * 0.05;
        ctx.beginPath();
        ctx.moveTo(-s * 1.35, s * 0.24);
        ctx.quadraticCurveTo(-s * 0.2, -s * 0.1, s * 0.9, -s * 0.14);
        ctx.stroke();
        ctx.globalAlpha = 1;
      });
    },
    arrow(x: number, y: number, r: number, s: number, a: number) {
      local(x, y, r, () => {
        ctx.globalAlpha = a;
        ctx.strokeStyle = ctx.fillStyle = "#17100c";
        ctx.lineWidth = s * 0.05;
        ctx.beginPath();
        ctx.moveTo(0, 0);
        ctx.lineTo(-s, 0);
        ctx.stroke();
        ctx.beginPath();
        ctx.moveTo(s * 0.12, 0);
        ctx.lineTo(-s * 0.1, -s * 0.09);
        ctx.lineTo(-s * 0.1, s * 0.09);
        ctx.fill();
        ctx.lineWidth = s * 0.09;
        ctx.beginPath();
        ctx.moveTo(-s * 0.8, 0);
        ctx.lineTo(-s, -s * 0.1);
        ctx.moveTo(-s * 0.8, 0);
        ctx.lineTo(-s, s * 0.1);
        ctx.stroke();
        ctx.globalAlpha = 1;
      });
    },
    bird(x: number, y: number, s: number, f: number) {
      local(x, y, 0, () => {
        const w = Math.sin(f) * s * 0.7;
        ctx.strokeStyle = "rgba(35,35,48,.8)";
        ctx.lineWidth = s * 0.22;
        ctx.lineCap = "round";
        ctx.beginPath();
        ctx.moveTo(-s, -w);
        ctx.quadraticCurveTo(-s * 0.4, -s * 0.35, 0, 0);
        ctx.quadraticCurveTo(s * 0.4, -s * 0.35, s, -w);
        ctx.stroke();
      });
    },
  };
  return kit;
}

export type DrawKit = ReturnType<typeof createDrawKit>;
