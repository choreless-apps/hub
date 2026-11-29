"""Make the hub's brand images: favicon.ico, apple-touch-icon.png, the logo and the default social card.

Run once after changing the look; the outputs are committed in static/.
    python3 tools/make_images.py
Needs Pillow and the DejaVu or Noto Sans fonts (any Linux desktop has them).
favicon.svg is written by hand and lives in static/ already.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

STATIC = Path(__file__).resolve().parent.parent / "static"
BG = (28, 32, 40)  # social card background
BLUE = (31, 99, 189)  # the brand blue, same as the app icons (--brand in style.css)
FG = (255, 255, 255)
MUTED = (200, 207, 220)
ACCENT = (122, 162, 255)

FONT_CANDIDATES = {
    "bold": [
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "regular": [
        "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}


def font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES[weight]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise SystemExit(f"No {weight} font found; install fonts-noto-core or fonts-dejavu")


def mark(size: int, radius: bool = True) -> Image.Image:
    """The Choreless mark: one stroke that is a C and a tick, white on the brand blue.

    Same geometry as static/favicon.svg (a 64-unit square). Drawn at 8x and scaled down so the
    edges stay clean; radius=False fills the whole square (apple-touch-icon: iOS rounds it).
    """
    k = size * 8 / 64
    big = round(64 * k)
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, big - 1, big - 1], radius=round(14 * k) if radius else 0, fill=BLUE)
    w = 7.5 * k
    cx = cy = 32 * k
    r = 15 * k
    # The C: from the bottom (72 deg) clockwise round the left side to the top right (308 deg).
    d.arc([cx - r - w / 2, cy - r - w / 2, cx + r + w / 2, cy + r + w / 2], 72, 308,
          fill=FG, width=round(w))  # fmt: skip
    a, b = (36.64 * k, 46.27 * k), (54 * k, 20 * k)  # the tick's long stroke
    d.line([a, b], fill=FG, width=round(w))
    for x, y in ((41.23 * k, 20.18 * k), a, b):  # round caps and the join
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=FG)
    return img.resize((size, size), Image.LANCZOS)


def og_card() -> Image.Image:
    w, h = 1200, 630
    img = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(img)
    tile = mark(160)
    img.paste(tile, (80, 80), tile)
    d.text((80, 300), "Choreless", font=font("bold", 96), fill=FG)
    d.text((80, 420), "Small Windows tools for office chores.", font=font("regular", 44), fill=MUTED)
    d.text((80, 520), "choreless.pages.dev", font=font("regular", 34), fill=ACCENT)
    return img


def logo(size: int = 512) -> Image.Image:
    """Square brand logo (About page, structured data, Dodo brand): the mark on a full square."""
    return mark(size, radius=False).convert("RGB")


def main() -> None:
    mark(256).save(STATIC / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    mark(180, radius=False).convert("RGB").save(STATIC / "apple-touch-icon.png")
    og_card().save(STATIC / "img" / "og-default.png", optimize=True)
    logo().save(STATIC / "img" / "choreless-logo-512.png", optimize=True)
    print("wrote favicon.ico, apple-touch-icon.png, img/og-default.png, img/choreless-logo-512.png")


if __name__ == "__main__":
    main()
