"""Turn raw spell drawings into ink that sits straight on the card.

For every public/spell-art/<slug>.jpg (or .png): lift the ink off its paper, drop a frame drawn around it, centre
the drawing and save public/spell-art/<slug>.webp with a transparent background. The raw file is then deleted.

    pip install opencv-python-headless numpy
    python scripts/spell_art_cutout.py
"""
from pathlib import Path

import cv2
import numpy as np

ART = Path(__file__).resolve().parent.parent / "public" / "spell-art"
OUT_W, OUT_H = 800, 500
# The drawing itself (without stray splatter) fits in this box, so all cards carry about the same weight.
BOX_W, BOX_H = 640, 430
MAX_UPSCALE = 1.6


def paper(img: np.ndarray) -> np.ndarray:
    """The paper colour at every pixel: bright, almost grey areas, spread smoothly under the drawing."""
    hi, lo = img.max(2), img.min(2)
    blank = ((lo > 0.8) & (hi - lo < 0.12)).astype(np.uint8)
    blank = cv2.erode(blank, np.ones((9, 9), np.uint8)).astype(np.float32)
    size = (img.shape[1] // 4, img.shape[0] // 4)
    small, mask = (cv2.resize(m, size, interpolation=cv2.INTER_AREA) for m in (img * blank[..., None], blank))
    total, weight = np.zeros_like(small), np.zeros_like(mask)
    for sigma, w in ((3, 1.0), (11, 0.05), (40, 0.002)):  # nearby paper counts most
        total += w * cv2.GaussianBlur(small, (0, 0), sigma)
        weight += w * cv2.GaussianBlur(mask, (0, 0), sigma)
    return cv2.resize(total / np.maximum(weight, 1e-6)[..., None], (img.shape[1], img.shape[0]))


def lift(img: np.ndarray) -> np.ndarray:
    """RGBA ink that gives the same picture back when laid on white. Paper grain below the threshold vanishes."""
    clean = np.clip(img / np.maximum(paper(img), 0.3), 0, 1)
    raw = 1 - clean.min(2)
    alpha = raw * np.clip((raw - 0.045) / 0.075, 0, 1)
    colour = np.where(raw[..., None] > 0.02, (clean - (1 - raw[..., None])) / np.maximum(raw[..., None], 0.02), 0)
    return np.dstack([np.clip(colour, 0, 1), alpha])


def drop_frame(art: np.ndarray) -> bool:
    """Erase a thin line drawn around the picture. True when there was one."""
    ink = (art[..., 3] > 0.35).astype(np.uint8)
    sides = []
    for flip in (False, True):
        for turned in (False, True):
            m = ink[::-1, ::-1] if flip else ink
            m = m.T if turned else m
            cover = cv2.dilate(m, np.ones((1, 13), np.uint8)).mean(0)  # hand-drawn lines wander a little
            sides.append((flip, turned, cover[: int(len(cover) * 0.24)]))
    # Three clear sides make a frame. Only then accept a fainter fourth, or drawings with straight edges get cut.
    if sum(cover.max() > 0.5 for *_, cover in sides) < 3:
        return False
    found = []
    for flip, turned, cover in sides:
        hits = np.flatnonzero(cover > 0.42)
        if len(hits):
            found.append((flip, turned, int(hits[hits < hits[0] + 50][-1])))  # inner side of a slanted line
    for flip, turned, x in found:
        a = art[::-1, ::-1, 3] if flip else art[..., 3]
        a = a.T if turned else a
        a[:, : x + 26] = 0
        a[:, x + 26 : x + 86] *= np.linspace(0, 1, 60) ** 1.5  # whatever ran up to the frame fades out
    return True


def drawing_box(alpha: np.ndarray) -> tuple[int, int, int, int]:
    """Bounds of the drawing, leaving out splatter and sparkles around it."""
    body = cv2.GaussianBlur(alpha, (0, 0), 9) > 0.13
    count, labels, stats, _ = cv2.connectedComponentsWithStats(body.astype(np.uint8))
    biggest = stats[1:, cv2.CC_STAT_AREA].max()
    keep = [s for s in stats[1:count] if s[cv2.CC_STAT_AREA] > biggest * 0.05]
    return (
        min(s[0] for s in keep),
        min(s[1] for s in keep),
        max(s[0] + s[2] for s in keep),
        max(s[1] + s[3] for s in keep),
    )


def centre(art: np.ndarray) -> np.ndarray:
    x0, y0, x1, y1 = drawing_box(art[..., 3])
    scale = min(BOX_W / (x1 - x0), BOX_H / (y1 - y0), MAX_UPSCALE)
    move = np.float32([[scale, 0, OUT_W / 2 - scale * (x0 + x1) / 2], [0, scale, OUT_H / 2 - scale * (y0 + y1) / 2]])
    premultiplied = np.dstack([art[..., :3] * art[..., 3:], art[..., 3]]).astype(np.float32)
    if scale < 1:
        premultiplied = cv2.GaussianBlur(premultiplied, (0, 0), 0.35 / scale)
    out = cv2.warpAffine(premultiplied, move, (OUT_W, OUT_H), flags=cv2.INTER_CUBIC)
    out = np.clip(out, 0, 1)
    # Let splatter thin out towards the edge instead of being cut off.
    fade = lambda n, d: np.clip(np.minimum(np.arange(n) + 0.5, n - 0.5 - np.arange(n)) / d, 0, 1)
    out *= (fade(OUT_H, 30)[:, None] * fade(OUT_W, 60)[None, :])[..., None]
    return np.dstack([np.clip(out[..., :3] / np.maximum(out[..., 3:], 1e-4), 0, 1), out[..., 3]])


def main() -> None:
    raw = sorted(p for p in ART.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
    for path in raw:
        art = lift(cv2.imread(str(path)).astype(np.float32) / 255)
        framed = drop_frame(art)
        done = (centre(art) * 255 + 0.5).astype(np.uint8)
        cv2.imwrite(str(path.with_suffix(".webp")), done, [cv2.IMWRITE_WEBP_QUALITY, 84])
        path.unlink()
        print(f"{path.stem}{' (frame removed)' if framed else ''}")
    print(f"{len(raw)} drawings cut out")


if __name__ == "__main__":
    main()
