"""Example card pictures for the product render in cad/render.py.

Three simple scenes drawn from scratch with Pillow, so the repository needs no
artwork from films or audio books. Each picture has the ISO card format.
"""

import math
import random

from PIL import Image, ImageChops, ImageDraw, ImageFilter

SIZE = (1712, 1080)  # 85.6 x 54 mm at 20 px/mm
SCALE = 2  # drawn larger, then scaled down for clean edges


def gradient(top, bottom):
    """Vertical gradient over the whole card."""
    w, h = SIZE[0] * SCALE, SIZE[1] * SCALE
    mask = Image.linear_gradient("L").resize((w, h))
    return Image.composite(Image.new("RGB", (w, h), bottom), Image.new("RGB", (w, h), top), mask)


def glow(img, x, y, r, color, strength=0.6):
    """Soft light around a point."""
    small = Image.new("RGB", (SIZE[0] // 4, SIZE[1] // 4))
    k = SCALE * 4
    ImageDraw.Draw(small).ellipse(
        [(x - r) / 4, (y - r) / 4, (x + r) / 4, (y + r) / 4],
        fill=tuple(int(c * strength) for c in color),
    )
    small = small.filter(ImageFilter.GaussianBlur(r / 8))
    return ImageChops.screen(img, small.resize((small.width * k, small.height * k)))


class Pen:
    """Drawing helpers in card pixels, independent of SCALE."""

    def __init__(self, img):
        self.draw = ImageDraw.Draw(img)

    def circle(self, x, y, r, fill, ry=None):
        ry = r if ry is None else ry
        self.draw.ellipse([(x - r) * SCALE, (y - ry) * SCALE, (x + r) * SCALE, (y + ry) * SCALE], fill)

    def poly(self, points, fill):
        self.draw.polygon([(x * SCALE, y * SCALE) for x, y in points], fill)

    def star(self, x, y, r, fill):
        self.poly(
            [
                (
                    x + (r if i % 2 == 0 else r * 0.45) * math.sin(i * math.pi / 5),
                    y - (r if i % 2 == 0 else r * 0.45) * math.cos(i * math.pi / 5),
                )
                for i in range(10)
            ],
            fill,
        )

    def wave(self, base, amp, length, phase, fill):
        """Fill everything below a sine line: hills or water."""
        w, h = SIZE
        line = [
            (x, base + amp * math.sin(x / length + phase) + amp * 0.4 * math.sin(x / length * 2.3))
            for x in range(-10, w + 20, 8)
        ]
        self.poly([*line, (w + 20, h + 10), (-10, h + 10)], fill)


def sprinkle(pen, count, y_max, seed, color):
    rng = random.Random(seed)
    for _ in range(count):
        pen.circle(rng.uniform(0, SIZE[0]), rng.uniform(0, y_max), rng.uniform(2, 6), color)


def moon_boat():
    """A paper boat on the sea at night."""
    img = gradient("#141b4d", "#4a4a9c")
    img = glow(img, 1220, 330, 330, (255, 214, 130))
    pen = Pen(img)
    sprinkle(pen, 90, 640, 3, "#e9e6ff")
    for x, y, r in [(260, 210, 44), (560, 340, 28), (800, 150, 34), (1560, 200, 30)]:
        pen.star(x, y, r, "#ffd98a")
    pen.circle(1220, 330, 190, "#ffe3a3")
    pen.circle(1160, 270, 34, "#f6d187")
    pen.circle(1290, 390, 48, "#f6d187")
    pen.circle(1270, 240, 20, "#f6d187")
    pen.wave(690, 26, 150, 0.4, "#3a57a8")
    pen.poly([(620, 640), (790, 290), (790, 640)], "#fff6e6")
    pen.poly([(815, 640), (815, 370), (960, 640)], "#ff8d6b")
    pen.poly([(520, 660), (1060, 660), (960, 810), (630, 810)], "#f25f4c")
    pen.poly([(520, 660), (1060, 660), (1042, 690), (540, 690)], "#fff6e6")
    pen.wave(790, 24, 120, 2.0, "#2b4490")
    pen.wave(900, 26, 170, 4.1, "#1f3275")
    return finish(img)


def fox_forest():
    """A sleeping fox between the trees."""
    img = gradient("#ffd9a0", "#ff9e6d")
    img = glow(img, 1240, 380, 260, (255, 240, 190), 0.9)
    pen = Pen(img)
    pen.circle(1240, 380, 150, "#fff1c9")
    pen.wave(620, 50, 260, 1.0, "#e07a5f")
    for x, y, s, c in [
        (170, 820, 1.25, "#2f6f62"), (430, 760, 0.95, "#3d8573"), (1360, 790, 1.0, "#3d8573"),
        (1580, 840, 1.3, "#2f6f62"), (640, 720, 0.6, "#4f9a84"), (1130, 720, 0.6, "#4f9a84"),
    ]:
        w, foot = 16 * s, y + 90 * s
        pen.poly([(x - w, y), (x + w, y), (x + w, foot), (x - w, foot)], "#6b4032")
        for i in range(3):
            top, half = y - (520 - i * 130) * s, (90 + i * 36) * s
            pen.poly([(x, top), (x - half, top + 230 * s), (x + half, top + 230 * s)], c)
    pen.wave(850, 24, 300, 2.4, "#24564d")
    # The fox lies curled up, its tail in front.
    pen.circle(880, 800, 250, "#e8622c", 150)
    pen.circle(1010, 875, 190, "#f47c3c", 72)
    pen.circle(1165, 868, 62, "#fff4e2", 48)
    pen.poly([(585, 740), (600, 580), (700, 690)], "#e8622c")
    pen.poly([(735, 680), (825, 575), (840, 740)], "#e8622c")
    pen.poly([(612, 710), (618, 625), (672, 690)], "#5b2b20")
    pen.poly([(764, 688), (810, 622), (815, 710)], "#5b2b20")
    pen.circle(712, 790, 138, "#f47c3c", 118)
    pen.circle(645, 842, 74, "#fff4e2", 58)
    pen.circle(780, 842, 74, "#fff4e2", 58)
    pen.circle(712, 868, 24, "#3b1d18", 18)
    for x in (650, 775):
        box = [(x - 34) * SCALE, 762 * SCALE, (x + 34) * SCALE, 806 * SCALE]
        pen.draw.arc(box, 10, 170, "#3b1d18", 9 * SCALE)
    pen.wave(985, 14, 200, 0.0, "#1b443d")
    return finish(img)


def rocket_trip():
    """A rocket on its way past a ringed planet."""
    img = gradient("#0c5c63", "#1fa39a")
    img = glow(img, 420, 380, 330, (255, 190, 120), 0.35)
    pen = Pen(img)
    sprinkle(pen, 110, 1080, 8, "#d8fff4")
    for x, y, r in [(820, 180, 30), (180, 880, 36), (1530, 880, 40), (720, 890, 24)]:
        pen.star(x, y, r, "#ffe08a")
    pen.circle(420, 400, 300, "#ffe3b0", 66)
    pen.circle(420, 400, 262, "#17877f", 42)
    pen.circle(420, 400, 175, "#ffb05c")
    pen.poly([(130, 392), (710, 392), (706, 430), (134, 430)], "#ffe3b0")
    pen.circle(360, 320, 34, "#ff9a45")
    pen.circle(490, 510, 26, "#ff9a45")

    # The rocket is drawn along a tilted axis.
    angle = math.radians(38)

    def at(u, v):
        return (
            1130 + u * math.cos(angle) + v * math.sin(angle),
            530 + u * math.sin(angle) - v * math.cos(angle),
        )

    def hull(v0, v1):
        steps = [v0 + (v1 - v0) * i / 40 for i in range(41)]
        half = [118 * math.sqrt(max(0.0, 1 - (max(v, -120) / 420) ** 2)) for v in steps]
        return [at(-u, v) for u, v in zip(half, steps)] + [
            at(u, v) for u, v in reversed(list(zip(half, steps)))
        ]

    pen.poly([at(-70, -240), at(0, -500), at(70, -240)], "#ffb03b")
    pen.poly([at(-38, -240), at(0, -390), at(38, -240)], "#fff0b0")
    pen.poly([at(-90, -40), at(-215, -290), at(-80, -240)], "#f25f4c")
    pen.poly([at(90, -40), at(215, -290), at(80, -240)], "#f25f4c")
    pen.poly(hull(-240, 420), "#fff6e6")
    pen.poly(hull(205, 420), "#f25f4c")
    pen.circle(*at(0, 70), 66, "#24507a")
    pen.circle(*at(0, 70), 48, "#8fe3f0")
    return finish(img)


def finish(img):
    return img.resize(SIZE, Image.LANCZOS)


CARDS = {"moon_boat": moon_boat, "fox_forest": fox_forest, "rocket_trip": rocket_trip}
