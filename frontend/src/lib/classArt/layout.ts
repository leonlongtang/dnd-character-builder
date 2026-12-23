import type { ClassKey } from "../../data/classFlavour";

/** Size of every class painting in public/classes. */
export const ART_WIDTH = 1376;
export const ART_HEIGHT = 768;

/** Where the middle of each character is, across the painting (0-640): [phones, desktop]. */
const CHARACTER_X: Record<ClassKey, [number, number]> = {
  barbarian: [482, 490],
  bard: [488, 485],
  cleric: [499, 520],
  druid: [484, 475],
  fighter: [489, 515],
  monk: [492, 505],
  paladin: [490, 490],
  ranger: [506, 505],
  rogue: [465, 510],
  sorcerer: [496, 490],
  warlock: [488, 490],
  wizard: [499, 500],
};

/** Phones and portrait screens stack the art above the text. Same query as `.class-stage` in index.css. */
export const STACKED = "(max-width: 820px), (max-aspect-ratio: 1/1)";
export const isStacked = () => window.matchMedia(STACKED).matches;
export const prefersStill = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/** Where to put the painting inside its box, in CSS pixels. */
export interface ArtBox {
  left: number;
  top: number;
  width: number;
  height: number;
}

const scaled = (scale: number) => ({ width: ART_WIDTH * scale, height: ART_HEIGHT * scale });

/** Plain centred cover, as on the class tiles. */
export function coverArt(boxWidth: number, boxHeight: number): ArtBox {
  const { width, height } = scaled(Math.max(boxWidth / ART_WIDTH, boxHeight / ART_HEIGHT));
  return { width, height, left: (boxWidth - width) / 2, top: (boxHeight - height) / 2 };
}

/** Cover for the hero: the character is centred when stacked, and right of the text otherwise. */
export function heroArt(id: ClassKey, boxWidth: number, boxHeight: number): ArtBox {
  const stacked = isStacked();
  const x = CHARACTER_X[id][stacked ? 0 : 1] / 640;
  const target = stacked ? 0.5 : 0.745;
  // When stacked, zoom in until there is enough painting right of the character to centre them.
  const toCentre = stacked ? (boxWidth * 0.5) / (1 - x) / ART_WIDTH : 0;
  const { width, height } = scaled(Math.max(boxWidth / ART_WIDTH, boxHeight / ART_HEIGHT, toCentre));
  const spare = width - boxWidth;
  const shift = spare < 1 ? 0.5 : Math.max(0, Math.min(1, (x * width - target * boxWidth) / spare));
  return { width, height, left: -spare * shift, top: (boxHeight - height) * (stacked ? 0.08 : 0.3) };
}

export const artStyle = (box: ArtBox) => ({
  left: `${box.left}px`,
  top: `${box.top}px`,
  width: `${box.width}px`,
  height: `${box.height}px`,
});
