# /// script
# requires-python = ">=3.10"
# dependencies = ["requests", "pillow"]
# ///
"""Build printable card covers from TMDB artwork.

Each cover is a textless backdrop with the film's title logo on a dark
gradient at the bottom, sized to stick onto an ISO RFID card.

Usage:
    TMDB_TOKEN=... uv run tools/covers/covers.py [--only "Dumbo,Tarzan"]

Reads tools/covers/titles.json. Optional per-title keys:
    "id": TMDB movie id, skips the search
    "backdrop": index into the textless backdrops (0 = best rated)
    "logo": index into the logos (0 = best match)
    "focus": horizontal crop position 0.0 (left) .. 1.0 (right), default 0.5

Output goes to covers/ in the repository root, which git ignores: the
artwork belongs to its rights holders and is for private printing only.
"""

import argparse
import io
import json
import os
import sys
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
TITLES = Path(__file__).with_name("titles.json")
OUT = ROOT / "covers"
CACHE = OUT / "cache"

DPI = 300
MM = DPI / 25.4
# Sticker in the full ISO card size (85.6 x 54 mm); round the corners with a corner punch.
# Each cover carries 1 mm bleed on every side, so a slightly off cut leaves no white edge.
TRIM_W, TRIM_H = round(85.6 * MM), round(54 * MM)
BLEED = round(1 * MM)
CARD_W, CARD_H = TRIM_W + 2 * BLEED, TRIM_H + 2 * BLEED

API = "https://api.themoviedb.org/3"
IMG = "https://image.tmdb.org/t/p/original"


def session() -> requests.Session:
    token = os.environ.get("TMDB_TOKEN", "").strip()
    if not token:
        sys.exit("TMDB_TOKEN is not set")
    s = requests.Session()
    if len(token) > 40:  # v4 read access token
        s.headers["Authorization"] = f"Bearer {token}"
    else:  # v3 api key
        s.params = {"api_key": token}
    return s


def get(s: requests.Session, path: str, **params) -> dict:
    r = s.get(API + path, params=params, timeout=20)
    r.raise_for_status()
    return r.json()


def image(s: requests.Session, file_path: str) -> Image.Image:
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / file_path.lstrip("/")
    if not f.exists():
        r = s.get(IMG + file_path, timeout=60)
        r.raise_for_status()
        f.write_bytes(r.content)
    return Image.open(io.BytesIO(f.read_bytes()))


def find_movie(s, entry) -> dict:
    if "id" in entry:
        return get(s, f"/movie/{entry['id']}", language="de-DE")
    res = get(s, "/search/movie", query=entry["title"], year=entry["year"], language="de-DE")["results"]
    if not res:
        res = get(s, "/search/movie", query=entry["title"], language="de-DE")["results"]
    if not res:
        raise LookupError(f"not found: {entry['title']}")
    return res[0]


def pick(items, index):
    if not items:
        return None
    return items[min(index, len(items) - 1)]


def cover_crop(img: Image.Image, focus: float) -> Image.Image:
    img = img.convert("RGB")
    scale = max(CARD_W / img.width, CARD_H / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    x = round((img.width - CARD_W) * focus)
    y = round((img.height - CARD_H) * 0.4)
    return img.crop((x, y, x + CARD_W, y + CARD_H))


def bottom_gradient() -> Image.Image:
    g = Image.new("L", (1, CARD_H))
    start = int(CARD_H * 0.42)
    for y in range(CARD_H):
        t = max(0.0, (y - start) / (CARD_H - start))
        g.putpixel((0, y), int(225 * (t ** 1.3)))
    return g.resize((CARD_W, CARD_H))


def logo_luma(logo: Image.Image) -> float:
    rgb = logo.convert("RGB").resize((64, 32))
    a = logo.getchannel("A").resize((64, 32))
    total = n = 0
    flat = lambda im: im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()
    for (r, g, b), alpha in zip(flat(rgb), flat(a)):
        if alpha > 128:
            total += 0.299 * r + 0.587 * g + 0.114 * b
            n += 1
    return total / n if n else 255


def compose(backdrop: Image.Image, logo: Image.Image | None, focus: float) -> Image.Image:
    card = cover_crop(backdrop, focus).convert("RGBA")
    shade = Image.new("RGBA", card.size, (8, 8, 12, 255))
    shade.putalpha(bottom_gradient())
    card = Image.alpha_composite(card, shade)
    if logo is None:
        return card.convert("RGB")

    logo = logo.convert("RGBA")
    bbox = logo.getchannel("A").getbbox()
    if bbox:
        logo = logo.crop(bbox)
    scale = min(CARD_W * 0.78 / logo.width, CARD_H * 0.36 / logo.height)
    logo = logo.resize((round(logo.width * scale), round(logo.height * scale)), Image.LANCZOS)
    x = (CARD_W - logo.width) // 2
    y = CARD_H - BLEED - logo.height - round(TRIM_H * 0.07)

    # Dark logos get a light glow, light ones a dark shadow, so both read on the gradient.
    dark = logo_luma(logo) < 90
    glow_color = (255, 255, 255) if dark else (0, 0, 0)
    alpha = logo.getchannel("A").point(lambda v: min(255, int(v * (0.9 if dark else 0.8))))
    glow = Image.new("RGBA", card.size, glow_color + (0,))
    mask = Image.new("L", card.size, 0)
    mask.paste(alpha, (x, y + (0 if dark else 4)))
    glow.putalpha(mask.filter(ImageFilter.GaussianBlur(10 if dark else 7)))
    card = Image.alpha_composite(card, glow)
    card.alpha_composite(logo, (x, y))
    return card.convert("RGB")


def slug(text: str) -> str:
    keep = "".join(c if c.isalnum() else "-" for c in text.lower())
    return "-".join(p for p in keep.split("-") if p)


def contact_sheet(cards: list[tuple[str, Path]]) -> Path:
    cols, tw = 4, 480
    th = round(tw * TRIM_H / TRIM_W)
    rows = (len(cards) + cols - 1) // cols
    pad = 24
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + pad) + pad), (22, 24, 29))
    for i, (_, f) in enumerate(cards):
        im = Image.open(f).crop((BLEED, BLEED, BLEED + TRIM_W, BLEED + TRIM_H)).resize((tw, th), Image.LANCZOS)
        m = Image.new("L", (tw, th), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, tw - 1, th - 1), radius=round(3.18 / 85.6 * tw), fill=255)
        x, y = pad + (i % cols) * (tw + pad), pad + (i // cols) * (th + pad)
        sheet.paste(im, (x, y), m)
    path = OUT / "preview.jpg"
    sheet.save(path, quality=90)
    return path


def print_sheets(cards: list[tuple[str, Path]]) -> Path:
    """A4 pages, 2 x 5 cards, 3 mm gaps between trim lines, crop marks in the page margin."""
    a4w, a4h = round(210 * MM), round(297 * MM)
    gap = round(3 * MM)
    cols, rows = 2, 5
    gw, gh = cols * TRIM_W + (cols - 1) * gap, rows * TRIM_H + (rows - 1) * gap
    ox, oy = (a4w - gw) // 2, (a4h - gh) // 2
    mark, off = round(3.5 * MM), round(2 * MM)
    pages = []
    for start in range(0, len(cards), cols * rows):
        page = Image.new("RGB", (a4w, a4h), "white")
        d = ImageDraw.Draw(page)
        for i, (_, f) in enumerate(cards[start:start + cols * rows]):
            x = ox + (i % cols) * (TRIM_W + gap)
            y = oy + (i // cols) * (TRIM_H + gap)
            page.paste(Image.open(f), (x - BLEED, y - BLEED))
        xs = sorted({ox + c * (TRIM_W + gap) + e for c in range(cols) for e in (0, TRIM_W)})
        ys = sorted({oy + r * (TRIM_H + gap) + e for r in range(rows) for e in (0, TRIM_H)})
        for x in xs:
            d.line((x, oy - off - mark, x, oy - off), fill="black", width=2)
            d.line((x, oy + gh + off, x, oy + gh + off + mark), fill="black", width=2)
        for y in ys:
            d.line((ox - off - mark, y, ox - off, y), fill="black", width=2)
            d.line((ox + gw + off, y, ox + gw + off + mark, y), fill="black", width=2)
        pages.append(page)
    path = OUT / "cards-a4.pdf"
    pages[0].save(path, save_all=True, append_images=pages[1:], resolution=DPI)
    return path


def labelled_grid(tiles: list[tuple[str, Image.Image]], path: Path, tw: int = 400) -> None:
    cols, pad = 4, 16
    th = max(round(tw * t.height / t.width) for _, t in tiles) + 22
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, rows * (th + pad) + pad), (22, 24, 29))
    d = ImageDraw.Draw(sheet)
    for i, (label, t) in enumerate(tiles):
        t = t.resize((tw, round(tw * t.height / t.width)), Image.LANCZOS)
        x, y = pad + (i % cols) * (tw + pad), pad + (i // cols) * (th + pad)
        sheet.paste(t, (x, y + 22), t if t.mode == "RGBA" else None)
        d.text((x, y + 4), label, fill=(240, 240, 240))
    sheet.save(path, quality=88)


def options(s, e, m, backdrops, logos) -> None:
    """Write sheets with backdrop and logo candidates for one title."""
    out = OUT / "options"
    out.mkdir(parents=True, exist_ok=True)
    l = pick(logos, e.get("logo", 0))
    logo = image(s, l["file_path"]) if l else None
    tiles = [(f"backdrop {i}", compose(image(s, b["file_path"]), logo, e.get("focus", 0.5)))
             for i, b in enumerate(backdrops[:12])]
    labelled_grid(tiles, out / f"{slug(e['title'])}-backdrops.jpg")
    tiles = []
    for i, lg in enumerate(logos[:12]):
        im = image(s, lg["file_path"]).convert("RGBA")
        bg = Image.new("RGBA", (im.width + 40, im.height + 40), (90, 90, 96, 255))
        bg.alpha_composite(im, (20, 20))
        tiles.append((f"logo {i} [{lg['iso_639_1']}]", bg.convert("RGB")))
    if tiles:
        labelled_grid(tiles, out / f"{slug(e['title'])}-logos.jpg", tw=300)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", help="comma-separated titles to build")
    ap.add_argument("--options", action="store_true",
                    help="write candidate sheets to covers/options/ instead of building cards")
    args = ap.parse_args()

    entries = json.loads(TITLES.read_text(encoding="utf-8"))
    if args.only:
        wanted = {t.strip().lower() for t in args.only.split(",")}
        entries = [e for e in entries if e["title"].lower() in wanted]

    s = session()
    (OUT / "cards").mkdir(parents=True, exist_ok=True)
    built = []
    for e in entries:
        m = find_movie(s, e)
        imgs = get(s, f"/movie/{m['id']}/images", include_image_language="de,en,null")
        rank = lambda i: (-i.get("vote_average", 0), -i.get("vote_count", 0), -i.get("width", 0))
        backdrops = sorted([b for b in imgs["backdrops"] if b["iso_639_1"] is None], key=rank)
        if not backdrops:
            backdrops = sorted(imgs["backdrops"], key=rank)
        lang = {"de": 0, "en": 1, None: 2}
        logos = sorted([l for l in imgs["logos"] if l["file_path"].endswith(".png")],
                       key=lambda l: (lang.get(l["iso_639_1"], 3),) + rank(l))
        if args.options:
            options(s, e, m, backdrops, logos)
            print(f"options written for {e['title']}")
            continue
        b = pick(backdrops, e.get("backdrop", 0))
        l = pick(logos, e.get("logo", 0))
        if b is None:
            print(f"!! {e['title']}: no backdrop")
            continue
        card = compose(image(s, b["file_path"]), image(s, l["file_path"]) if l else None, e.get("focus", 0.5))
        f = OUT / "cards" / f"{slug(e['title'])}.png"
        card.save(f, dpi=(DPI, DPI))
        built.append((e["title"], f))
        year = (m.get("release_date") or "????")[:4]
        print(f"{e['title']:<30} tmdb {m['id']:<7} {m.get('title')} ({year})  "
              f"backdrops {len(backdrops)}  logos {len(logos)} [{l['iso_639_1'] if l else '-'}]")

    if built and not args.only:
        print("preview:", contact_sheet(built))
        print("print:  ", print_sheets(built))


if __name__ == "__main__":
    main()
