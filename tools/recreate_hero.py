"""Recreate the animated hero with Don PELY text, dragon untouched.

Source: assets/coven-terminal.webp (287 frames, 1200x540, 40ms) and
assets/coven-terminal.png (1800x810), copied byte-for-byte from BunsDev.
Backup of that state: tag backup/pre-hero-edit-20261214 (commit e705acc).

For every frame we repaint only the text zones (sampling the row's edge
background colour) and draw the new words in the same fonts/positions:
  header left   BunsDev / profile      -> YourBossDonPely / profile
  header right  OpenCoven              -> Direct Software Dev (font fitted)
  kicker        AGENT SYSTEMS / ...    -> FULL-STACK DEV  /  OPEN SOURCE
  wordmark      BUNSDEV. (dot grid)    -> DIRSDEV. (same 5x7 dot grid/slots)
  prompt        bunsdev@coven:~$ ...   -> yourbossdonpely@direct:~$ ./profile
                (typing animation preserved: typed fraction per frame is
                measured from the original cursor position and remapped)
  rows          Val Alexander/OpenCoven/Portable AI familiars
                                     -> YourBossDonPely / Direct Software Dev / Full Stack Dev
                (rows drawn only on frames where the original row is present)
  tagline       AI that can stay.      -> Own your tools.
  footer        bunsdev@coven:~$       -> yourbossdonpely@direct:~$ (final state only;
                INITIALIZING/progress frames are left untouched)

The dragon region is never painted into; zones stop short of the mane
wisps, and the WebP is re-encoded at quality 95 (the lossless encode
measured 43MB vs the original 8MB lossy).

Usage:  python tools/recreate_hero.py
Reads the backup copies in .local/backup-pre-hero/assets if present
(so re-runs are idempotent), else assets/.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageSequence

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / ".local" / "backup-pre-hero" / "assets"
if not (SRC_DIR / "coven-terminal.webp").exists():
    SRC_DIR = ROOT / "assets"
OUT_DIR = ROOT / "assets"
FONTS = Path("C:/Windows/Fonts")
MONO = FONTS / "consola.ttf"
MONO_B = FONTS / "consolab.ttf"
SANS_B = FONTS / "segoeuib.ttf"

# ---- text content (owner brief 2026-12-14) ----
HEADER_LEFT = "YourBossDonPely"
HEADER_LEFT_DIM = " / profile"
HEADER_BRAND = "Direct Software Dev"
KICKER = "FULL-STACK DEV  /  OPEN SOURCE"
PROMPT_USER = "yourbossdonpely@direct:~$"
PROMPT_REST = " ./profile"
PROMPT_FULL = PROMPT_USER + PROMPT_REST
ORIG_PROMPT_FULL = "bunsdev@coven:~$ ./profile"
ROW_VALUES = ["YourBossDonPely", "Direct Software Dev", "Full Stack Dev"]
TAGLINE = "Own your tools."
FOOTER_PROMPT = "yourbossdonpely@direct:~$"

# bands in 1800x810 base coordinates: (y0, y1)
B_HEADER = (24, 66)
B_KICKER = (114, 152)
B_WORD = (160, 296)
B_PROMPT = (334, 390)
B_ROWS = [(418, 460), (482, 524), (544, 588)]
B_TAGLINE = (649, 700)
B_FOOTER = (748, 794)

_cache: dict = {}


def font(path: Path, size: float):
    key = (str(path), round(size))
    if key not in _cache:
        _cache[key] = ImageFont.truetype(str(path), max(8, round(size)))
    return _cache[key]


def fit_font(draw: ImageDraw.ImageDraw, text: str, path: Path, start: float, max_w: float):
    size = start
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return font(path, size)


def bright_count(img: Image.Image, box) -> int:
    x0, y0, x1, y1 = [int(v) for v in box]
    crop = img.crop((x0, y0, x1, y1)).convert("L")
    return sum(1 for p in crop.getdata() if p > 110)


def sample_color(img: Image.Image, box, bright_only=True):
    x0, y0, x1, y1 = [int(v) for v in box]
    crop = img.crop((x0, y0, x1, y1)).convert("RGB")
    px = [p for p in crop.getdata() if (not bright_only or max(p) > 110)]
    if not px:
        return (240, 240, 240)
    px.sort(key=lambda p: sum(p))
    return px[len(px) // 2]


def fill_zone(draw: ImageDraw.ImageDraw, img: Image.Image, box, sample_side="left40"):
    """Paint a text zone with background colour sampled just outside it.

    sample_side: "top" = per-column colour from 6px above the zone;
    "left40" = per-row colour from x=40 (scaled); "right725" = per-row
    colour from x=725 (scaled, used right of the row-value zones).
    """
    x0, y0, x1, y1 = [int(v) for v in box]
    w, h = img.size
    s = w / 1800.0
    if sample_side == "top":
        sy = max(0, y0 - 6)
        for x in range(max(0, x0), min(w, x1)):
            draw.line([(x, y0), (x, y1)], fill=img.getpixel((x, sy)))
        return
    sx = {"left40": 40 * s, "right725": 725 * s}.get(sample_side, x0 - 6)
    sx = int(max(0, min(w - 1, sx)))
    for y in range(max(0, y0), min(h, y1)):
        c = img.getpixel((sx, y))
        draw.line([(x0, y), (x1, y)], fill=c)


def draw_text(draw, xy, text, fnt, color):
    draw.text(xy, text, font=fnt, fill=color)


# 5x7 dot font, rows top->bottom. Slot colours: slots 0-3 white, 4-6 lavender, period lavender.
DOT_FONT = {
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    ".": ["00000", "00000", "00000", "00000", "00000", "00000", "10000"],
}
WORDMARK = "DIRSDEV."
WORDMARK_X, WORDMARK_Y, PITCH, DOT, ADVANCE = 58, 172, 16, 13, 84


def process(img: Image.Image, colors: dict) -> Image.Image:
    img = img.convert("RGB")
    s = img.size[0] / 1800.0

    def B(band):
        return (band[0] * s, band[1] * s)

    def zone(x0, band, x1):
        return (x0 * s, band[0] * s, x1 * s, band[1] * s)

    d = ImageDraw.Draw(img)

    # header left (dots at x<100 untouched)
    fill_zone(d, img, zone(100, B_HEADER, 760), "top")
    f = fit_font(d, HEADER_LEFT + HEADER_LEFT_DIM, MONO, 34 * s, 640 * s)
    x = 108 * s
    draw_text(d, (x, 26 * s), HEADER_LEFT, f, colors["white"])
    w1 = d.textlength(HEADER_LEFT, font=f)
    draw_text(d, (x + w1, 26 * s), HEADER_LEFT_DIM, f, colors["dim"])

    # header right brand (crown icon ends x1418, TTY starts x1617: keep both)
    fill_zone(d, img, zone(1390, B_HEADER, 1608), "top")
    f = fit_font(d, HEADER_BRAND, SANS_B, 40 * s, 205 * s)
    tw = d.textlength(HEADER_BRAND, font=f)
    draw_text(d, (1605 * s - tw, 24 * s), HEADER_BRAND, f, colors["white"])

    # kicker
    fill_zone(d, img, zone(50, B_KICKER, 620), "left40")
    f = font(MONO, 30 * s)
    draw_text(d, (59 * s, 116 * s), KICKER, f, colors["kicker"])

    # wordmark dot grid
    fill_zone(d, img, zone(40, B_WORD, 700), "left40")
    for i, ch in enumerate(WORDMARK):
        color = colors["white"] if i < 4 else colors["lavender"]
        gx = (WORDMARK_X + i * ADVANCE) * s
        for r, row in enumerate(DOT_FONT[ch]):
            for c, bit in enumerate(row):
                if bit == "1":
                    x0 = gx + c * PITCH * s
                    y0 = (WORDMARK_Y + r * PITCH) * s
                    d.rectangle([x0, y0, x0 + DOT * s, y0 + DOT * s], fill=color)

    # prompt with typing fraction measured from the original frame
    pb = B(B_PROMPT)
    band_img = img.crop((0, int(pb[0]), int(590 * s), int(pb[1]))).convert("L").point(lambda p: 255 if p > 110 else 0)
    bbox = band_img.getbbox()
    if bbox:
        start_x, end_x = 61 * s, bbox[2]
        orig_full_w = 493 * s
        frac = max(0.0, min(1.0, (end_x - start_x) / orig_full_w)) if end_x > start_x else 0.0
    else:
        frac = 0.0
    fill_zone(d, img, zone(50, B_PROMPT, 715), "left40")
    if frac > 0.01:
        n = max(1, round(frac * len(PROMPT_FULL))) if frac < 0.99 else len(PROMPT_FULL)
        typed = PROMPT_FULL[:n]
        f = font(MONO, 34 * s)
        x = 61 * s
        user_typed = max(0, min(n, len(PROMPT_USER)))
        if user_typed:
            draw_text(d, (x, 338 * s), typed[:user_typed], f, colors["lavender"])
            x += d.textlength(typed[:user_typed], font=f)
        if n > user_typed:
            draw_text(d, (x, 338 * s), typed[user_typed:], f, colors["white"])
        if frac < 0.99:
            x_end = 61 * s + d.textlength(typed, font=f)
            d.rectangle([x_end + 4 * s, 346 * s, x_end + 15 * s, 372 * s], fill=colors["lavender"])

    # rows: only where the original row is already visible
    for band, value in zip(B_ROWS, ROW_VALUES):
        b = B(band)
        if bright_count(img, (0, b[0], 700 * s, b[1])) > 150 * s * s:
            fill_zone(d, img, zone(240, band, 715), "right725")
            f = font(MONO, 32 * s)
            draw_text(d, (253 * s, band[0] * s + 4 * s), value, f, colors["white"])

    # tagline: only where present
    tb = B(B_TAGLINE)
    if bright_count(img, (0, tb[0], 600 * s, tb[1])) > 120 * s * s:
        fill_zone(d, img, zone(50, B_TAGLINE, 620), "left40")
        f = font(MONO, 42 * s)
        draw_text(d, (59 * s, tb[0] + 2 * s), TAGLINE, f, colors["lavender"])

    # footer: final state only (INITIALIZING frames untouched)
    fb = B(B_FOOTER)
    if bright_count(img, (1500 * s, fb[0], 1800 * s, fb[1])) > 80 * s * s:
        fill_zone(d, img, zone(50, B_FOOTER, 460), "left40")
        f = font(MONO, 30 * s)
        draw_text(d, (60 * s, fb[0] + 2 * s), FOOTER_PROMPT, f, colors["dim"])
        tw = d.textlength(FOOTER_PROMPT, font=f)
        d.rectangle([60 * s + tw + 6 * s, fb[0] + 4 * s, 60 * s + tw + 17 * s, fb[0] + 28 * s], fill=colors["lavender"])

    return img


def collect_colors(png: Image.Image) -> dict:
    s = png.size[0] / 1800.0
    return {
        "white": sample_color(png, (108 * s, 33 * s, 240 * s, 56 * s)),
        "dim": sample_color(png, (270 * s, 33 * s, 408 * s, 56 * s)),
        "kicker": sample_color(png, (59 * s, 123 * s, 507 * s, 142 * s)),
        "lavender": sample_color(png, (400 * s, 180 * s, 500 * s, 280 * s)),
    }


def main() -> None:
    png = Image.open(SRC_DIR / "coven-terminal.png").convert("RGB")
    colors = collect_colors(png)
    print("colors", colors)
    edited_png = process(png.copy(), colors)
    edited_png.save(OUT_DIR / "coven-terminal.png", optimize=True)
    print("wrote coven-terminal.png")

    frames, durations = [], []
    with Image.open(SRC_DIR / "coven-terminal.webp") as im:
        loop = im.info.get("loop", 0)
        for frame in ImageSequence.Iterator(im):
            frame.load()
            durations.append(int(frame.info.get("duration", 40)))
            frames.append(process(frame.convert("RGB").copy(), colors))
    frames[0].save(
        OUT_DIR / "coven-terminal.webp",
        save_all=True, append_images=frames[1:],
        duration=durations, loop=loop, quality=90, method=6,
    )
    print(f"wrote coven-terminal.webp ({len(frames)} frames, loop={loop})")


if __name__ == "__main__":
    main()
