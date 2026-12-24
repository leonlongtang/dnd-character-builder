import type { ClassKey } from "../../data/classFlavour";
import { createDrawKit } from "./drawKit";
import { heroArt, isStacked } from "./layout";
import type { ArtBox } from "./layout";
import { createParticles } from "./particles";
import { SCENES } from "./scenes";
import type { Rgb, Scene } from "./scenes";
import { FRAGMENT, VERTEX } from "./shader";

export interface ClassArtEngine {
  /** Play the signature move. */
  cast: () => void;
  /** Pointer position over the page, -1 to 1 on both axes, for the parallax. */
  point: (x: number, y: number) => void;
  resize: () => void;
  destroy: () => void;
}

const SIGNATURE_SECONDS = 1.7;
/** Below this many milliseconds per frame the painting stays at full resolution. */
const SLOW_FRAME_MS = 26;
const FRAMES_TO_JUDGE = 45;
const MIN_QUALITY = 0.45;

const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
const smooth = (a: number, b: number, v: number) => {
  const x = clamp01((v - a) / (b - a));
  return x * x * (3 - 2 * x);
};
const rgb = (colour: Rgb) => colour.split(",").map((v) => Number(v) / 255);

/** Flatten rows for a uniform array, filling unused slots. */
function pack(rows: number[][], size: number, empty: number[]) {
  return new Float32Array(Array.from({ length: size }, (_, i) => rows[i] ?? empty).flat());
}

function compile(gl: WebGLRenderingContext) {
  const program = gl.createProgram();
  if (!program) return null;
  for (const [type, source] of [
    [gl.VERTEX_SHADER, VERTEX],
    [gl.FRAGMENT_SHADER, FRAGMENT],
  ] as const) {
    const shader = gl.createShader(type);
    if (!shader) return null;
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    gl.attachShader(program, shader);
  }
  gl.bindAttribLocation(program, 0, "p");
  gl.linkProgram(program);
  return gl.getProgramParameter(program, gl.LINK_STATUS) ? program : null;
}

function createPainting(canvas: HTMLCanvasElement, scene: Scene) {
  const gl = canvas.getContext("webgl", { antialias: false, alpha: false });
  const program = gl && compile(gl);
  if (!gl || !program) return null;
  gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);

  const locations = new Map<string, WebGLUniformLocation | null>();
  const at = (name: string) => {
    if (!locations.has(name)) locations.set(name, gl.getUniformLocation(program, name));
    return locations.get(name) ?? null;
  };
  const live = scene.live ?? [];
  const [fx, fy, frx, fry] = scene.figure;
  const zone = (z: readonly unknown[]) => {
    const [x, y, rx, ry] = z as number[];
    return [x / 640, y / 360, rx / 640, ry / 360];
  };
  const nowhere = [9, 9, 1, 1];
  gl.uniform1i(at("T"), 0);
  gl.uniform1i(at("G2"), 1);
  gl.uniform4f(at("fig"), fx / 640, fy / 360, frx / 640, fry / 360);
  gl.uniform4fv(at("A[0]"), pack(scene.flow.map(zone), 8, nowhere));
  gl.uniform4fv(
    at("B[0]"),
    pack(
      scene.flow.map((z) => [z[4], z[5], z[6], z[7]]),
      8,
      [0, 0, 0, 0],
    ),
  );
  gl.uniform4fv(
    at("G[0]"),
    pack(
      scene.glow.map((g) => [g[0] / 640, g[1] / 360, g[2] / 360, g[3]]),
      8,
      [9, 9, 1, 0],
    ),
  );
  gl.uniform4fv(
    at("C[0]"),
    pack(
      scene.glow.map((g) => [...rgb(g[4]), g[5]]),
      8,
      [0, 0, 0, 0],
    ),
  );
  gl.uniform4fv(at("L[0]"), pack(live.map(zone), 6, nowhere));
  gl.uniform4fv(
    at("M[0]"),
    pack(
      live.map((z) => [z[4], z[5], z[6], z[7]]),
      6,
      [0, 1, 0, 0],
    ),
  );
  gl.uniform4fv(
    at("N[0]"),
    pack(
      live.map((z) => [...rgb(z[8]), z[9]]),
      6,
      [0, 0, 0, 0],
    ),
  );
  gl.uniform1fv(
    at("Q[0]"),
    pack(
      live.map((z) => [z[10] ?? 1]),
      6,
      [0],
    ),
  );
  gl.uniform2f(at("beam"), (scene.beam?.[0] ?? 0) / 640, scene.beam?.[1] ?? 0);
  gl.uniform2f(at("at"), scene.origin[0] / 640, scene.origin[1] / 360);
  const [r, g, b] = rgb(scene.flash);
  gl.uniform3f(at("flashC"), r, g, b);

  return {
    texture(unit: 0 | 1, image: HTMLImageElement) {
      gl.activeTexture(unit === 0 ? gl.TEXTURE0 : gl.TEXTURE1);
      gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, image);
    },
    draw(frame: {
      art: ArtBox;
      scale: number;
      parallax: [number, number];
      time: number;
      surge: number;
      flash: number;
      veil: number;
    }) {
      const { art, scale } = frame;
      gl.viewport(0, 0, canvas.width, canvas.height);
      gl.uniform2f(at("res"), canvas.width, canvas.height);
      gl.uniform4f(at("crop"), art.left * scale, art.top * scale, art.width * scale, art.height * scale);
      gl.uniform2f(at("par"), ...frame.parallax);
      gl.uniform1f(at("t"), frame.time);
      gl.uniform1f(at("surge"), frame.surge);
      gl.uniform1f(at("flash"), frame.flash);
      gl.uniform1f(at("veil"), frame.veil);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    },
    release() {
      gl.getExtension("WEBGL_lose_context")?.loseContext();
    },
  };
}

async function loadImage(src: string) {
  const image = new Image();
  image.src = src;
  await image.decode();
  return image;
}

/**
 * Brings a class painting to life inside `stage`, on top of the still picture that is already there.
 * Resolves to null when the device can't run it; the still picture then simply stays.
 */
export async function startClassArt(stage: HTMLElement, id: ClassKey): Promise<ClassArtEngine | null> {
  const scene = SCENES[id];
  const paint = document.createElement("canvas");
  const overlay = document.createElement("canvas");
  paint.className = "class-paint";
  const ctx = overlay.getContext("2d");
  const painting = ctx && createPainting(paint, scene);
  if (!ctx || !painting) return null;
  try {
    painting.texture(0, await loadImage(`/classes/${id}.webp`));
  } catch {
    painting.release();
    return null;
  }

  let canVanish = false;
  if (scene.vanishTo) {
    loadImage(`/classes/${scene.vanishTo}.webp`)
      .then((image) => {
        if (stopped) return;
        painting.texture(1, image);
        canVanish = true;
      })
      .catch(() => {});
  }

  const draw = createDrawKit(ctx);
  const particles = createParticles();
  const outline = scene.outline ? new Path2D(scene.outline) : null;
  const duration = scene.duration ?? SIGNATURE_SECONDS;
  const owed = scene.emit.map(() => 0);

  let stopped = false;
  let raf = 0;
  let last = 0;
  let time = 0;
  let sinceCast = Infinity;
  let quality = 1;
  let slowSum = 0;
  let slowCount = 0;
  let width = 0;
  let height = 0;
  let ratio = 1;
  let home: ArtBox = { left: 0, top: 0, width: 0, height: 0 };
  const pointer = [0, 0];
  const eased = [0, 0];

  const emit = ([kind, , x, y, w, h]: Scene["emit"][number]) =>
    particles.spawn(kind, x + Math.random() * w, y + Math.random() * h);

  function resize() {
    width = stage.clientWidth;
    height = stage.clientHeight;
    ratio = Math.min(window.devicePixelRatio || 1, isStacked() ? 2 : 1.5);
    home = heroArt(id, width, height);
    paint.width = Math.round(width * ratio * quality);
    paint.height = Math.round(height * ratio * quality);
    overlay.width = Math.round(width * ratio);
    overlay.height = Math.round(height * ratio);
  }

  /** Slower devices get a softer painting instead of a stuttering one. */
  function judgeSpeed(ms: number) {
    if (ms > 250) return; // tab was in the background
    slowSum += ms;
    if (++slowCount < FRAMES_TO_JUDGE) return;
    if (slowSum / slowCount > SLOW_FRAME_MS && quality > MIN_QUALITY) {
      quality = Math.max(MIN_QUALITY, quality * 0.75);
      resize();
    }
    slowSum = slowCount = 0;
  }

  function step(dt: number) {
    time += dt;
    sinceCast += dt;
    const u = sinceCast / duration;
    const casting = u < 1;
    const surge = casting && !scene.quiet ? Math.max(0, Math.sin(Math.min(1, u * 1.15) * Math.PI)) ** 0.7 : 0;
    for (const i of [0, 1]) eased[i] += (pointer[i] - eased[i]) * Math.min(1, dt * 3);

    // Slow push in from the still picture's exact position, so the hand-over can't be seen.
    const zoom = 1 + 0.055 * (1 - Math.exp(-time * 0.7)) + 0.025 * surge;
    const shake = scene.shake && casting ? (1 - u) ** 2 * 9 : 0;
    const cx = width * (isStacked() ? 0.5 : 0.72);
    const cy = height * 0.45;
    const art: ArtBox = {
      left: (home.left - cx) * zoom + cx + Math.sin(time * 61) * shake,
      top: (home.top - cy) * zoom + cy + Math.cos(time * 53) * shake,
      width: home.width * zoom,
      height: home.height * zoom,
    };
    const ramp = 1 - Math.exp(-time * 1.2);
    const parallax: [number, number] = [
      (eased[0] * 0.011 + Math.sin(time * 0.45) * 0.0045) * ramp,
      (eased[1] * 0.008 + (Math.cos(time * 0.37) - 1) * 0.003) * ramp,
    ];
    painting!.draw({
      art,
      scale: ratio * quality,
      parallax,
      time,
      surge,
      flash: casting && !scene.quiet ? Math.min(1, u * 14) * Math.exp(-u * 4.2) * 0.9 : 0,
      veil: casting && canVanish ? smooth(0, 0.3, u) * (1 - smooth(0.6, 0.92, u)) : 0,
    });

    ctx!.setTransform(ratio, 0, 0, ratio, 0, 0);
    ctx!.clearRect(0, 0, width, height);
    draw.place(art);
    scene.emit.forEach((e, i) => {
      owed[i] += e[1] * dt * (1 + surge * 1.5);
      for (; owed[i] > 1; owed[i]--) emit(e);
    });
    particles.step(dt, time);
    particles.draw(draw, time);
    if (outline) {
      scene.ambient?.(draw, time, surge, -1);
      if (casting) scene.signature?.(draw, u, time, -1);
      // The parallax moves the figure, so the outline has to follow it.
      draw.erase(outline, -parallax[0] * 640, -parallax[1] * 360);
    }
    scene.ambient?.(draw, time, surge, 1);
    if (casting) scene.signature?.(draw, u, time, 1);
  }

  function frame(now: number) {
    raf = requestAnimationFrame(frame);
    const ms = now - last;
    last = now;
    // Nothing to see while the reader is down in the rules.
    if (stage.getBoundingClientRect().bottom < 0) return;
    judgeSpeed(ms);
    step(Math.min(0.05, ms / 1000));
  }

  function destroy() {
    if (stopped) return;
    stopped = true;
    cancelAnimationFrame(raf);
    paint.remove();
    overlay.remove();
    painting!.release();
  }
  // If the browser takes the graphics context away, fall back to the still picture.
  paint.addEventListener("webglcontextlost", destroy);

  resize();
  for (const e of scene.emit) for (let n = Math.min(50, e[1] * 2); n > 0; n--) emit(e);
  stage.append(paint, overlay);
  raf = requestAnimationFrame((now) => {
    last = now - 16;
    frame(now);
  });

  return {
    cast() {
      if (stopped) return;
      sinceCast = 0;
      const [kind, count, x, y, speed] = scene.burst;
      for (let i = 0; i < count; i++)
        particles.spawn(kind, x + (Math.random() - 0.5) * 28, y + (Math.random() - 0.5) * 28, speed);
    },
    point(x, y) {
      pointer[0] = x;
      pointer[1] = y;
    },
    resize,
    destroy,
  };
}
