import { artStyle, coverArt, prefersStill } from "./layout";
import type { ArtBox } from "./layout";

/**
 * The class art grows from its tile into the hero and shrinks back. The two live on different routes, so the
 * page being left notes where its picture was, and the page that opens flies a copy from there.
 */
interface Departure {
  id: string;
  rect: DOMRect;
  at: number;
}

/** A departure only counts for the navigation it belongs to. */
const FRESH_MS = 1000;
const DURATION_MS = 680;

const departures: { tile: Departure | null; hero: Departure | null } = { tile: null, hero: null };

export function leaveFrom(kind: "tile" | "hero", id: string, element: Element) {
  departures[kind] = { id, rect: element.getBoundingClientRect(), at: performance.now() };
}

export function arrivalFrom(kind: "tile" | "hero", id: string): DOMRect | null {
  const d = departures[kind];
  if (!d || d.id !== id || performance.now() - d.at > FRESH_MS || prefersStill()) return null;
  return d.rect;
}

export interface End {
  rect: DOMRect;
  art: ArtBox;
  radius: string;
}

export const tileEnd = (rect: DOMRect): End => ({
  rect,
  art: coverArt(rect.width, rect.height),
  radius: "12px 12px 0 0",
});

/** Fly a copy of the painting over the page. `cancel` removes it without calling `onDone`. */
export function fly(src: string, from: End, to: End, onDone: () => void): { cancel: () => void } {
  const frame = document.createElement("div");
  frame.className = "class-art-flight";
  frame.setAttribute("aria-hidden", "true");
  const img = document.createElement("img");
  img.src = src;
  img.alt = "";
  frame.append(img);
  document.body.append(frame);

  const frameStyle = ({ rect, radius }: End) => ({
    left: `${rect.left}px`,
    top: `${rect.top}px`,
    width: `${rect.width}px`,
    height: `${rect.height}px`,
    borderRadius: radius,
  });
  const timing: KeyframeAnimationOptions = {
    duration: DURATION_MS,
    easing: "cubic-bezier(.65,.02,.16,1)",
    fill: "both",
  };
  img.animate([artStyle(from.art), artStyle(to.art)], timing);
  const flight = frame.animate([frameStyle(from), frameStyle(to)], timing);

  let cancelled = false;
  flight.onfinish = () => {
    if (cancelled) return;
    onDone();
    // Leave the copy up until the real picture underneath has been painted.
    requestAnimationFrame(() => requestAnimationFrame(() => frame.remove()));
  };
  return {
    cancel() {
      cancelled = true;
      flight.cancel();
      frame.remove();
    },
  };
}
