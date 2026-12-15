"""Card rack: holds the RFID cards like roof tiles, so the title strip at the
bottom of every cover stays visible.

Each card rests on its own ledge. The ledge of the next card lies across the
card's face and keeps it from tipping out, so the cards cannot fall out when
the rack is shaken or carried. Cards slide in and out from the right side; the
left side is closed and acts as a stop. One module holds CARDS cards; print
several and stand them side by side.

    uv run --with build123d --with matplotlib python cad/card_rack.py --preview

Writes STEP/STL to cad/out/. Print `card_rack` lying on its left side (the
closed wall on the bed), no supports. `card_rack_test` has two slots only, to
check the card fit before printing a full module.
"""

import math
import sys
from pathlib import Path

from build123d import (
    Compound,
    Plane,
    Polygon,
    Pos,
    Rot,
    export_step,
    export_stl,
    extrude,
)

CARD_W = 85.6  # ISO card
CARD_H = 54.0
CARD_T = 0.95  # card 0.76 plus the vinyl cover; measure your cards
CARDS = 8

TILT = 60.0  # plate angle from the table
STEP = 30.0  # rise between cards along the plate; the visible strip is STEP - LEDGE
LEDGE = 4.0  # ledge height along the plate
LIP = 2.0  # lip in front of the card bottom
CLEAR = 0.5  # play between the card and the parts around it
PLATE_T = 3.0
WALL = 2.4  # closed left wall
RAIL_W = 4.0  # front rail on the right that ties the ledges together
GRIP = 8.0  # the card sticks out this far on the right to grab it
MARGIN = 8.0  # plate below the first ledge and above the top retainer

# Depth of the parts in front of the plate, measured along the plate normal.
BACK = CARD_T + CLEAR  # ledge back face: the card below passes behind it
LIP_BACK = BACK + CARD_T + CLEAR  # lip back face: the card on the ledge sits behind it
FRONT = LIP_BACK + 1.6

# Width: card from x = 0 (against the left wall) to CARD_W.
RAIL_X1 = CARD_W - GRIP
RAIL_X0 = RAIL_X1 - RAIL_W
PLATE_X1 = CARD_W - GRIP / 2

UP = (math.cos(math.radians(TILT)), math.sin(math.radians(TILT)))  # (y, z) along the plate
OUT = (-UP[1], UP[0])  # (y, z) out of the plate towards the viewer


def p(s, n):
    """Point in the side view (y, z) from position s along and n out of the plate."""
    return (s * UP[0] + n * OUT[0], s * UP[1] + n * OUT[1])


def slab(points, x0, x1):
    """Extrude a side-view polygon (y, z) from x0 to x1."""
    face = Polygon(*points, align=None)
    return Pos(x0, 0, 0) * extrude(Plane.YZ * face, x1 - x0)


def ledge_s(i):
    return MARGIN + LEDGE + i * STEP


def make_rack(cards=CARDS):
    top_retainer = ledge_s(cards)  # holds the top card in front
    length = top_retainer + MARGIN
    back_y, back_z = p(length, -PLATE_T)

    parts = [
        # plate
        slab([p(0, -PLATE_T), p(length, -PLATE_T), p(length, 0), p(0, 0)], 0, PLATE_X1),
        # closed left wall: covers the plate and everything in front of it
        slab([p(0, -PLATE_T), p(length, -PLATE_T), p(length, FRONT), p(0, FRONT)], -WALL, 0),
        # front rail on the right, in front of the cards so they slide under it
        slab(
            [p(0, LIP_BACK), p(top_retainer, LIP_BACK), p(top_retainer, FRONT), p(0, FRONT)],
            RAIL_X0,
            RAIL_X1,
        ),
    ]

    # Legs behind the plate on both sides, and a floor strut between them.
    y0, floor = p(0, -PLATE_T)
    # Open frame on both sides: a post under the top of the plate and a foot along the table.
    post = [(back_y - 8, floor), (back_y, floor), (back_y, back_z), (back_y - 8, back_z - 8 * UP[1] / UP[0])]
    foot = [(y0, floor), (back_y, floor), (back_y, floor + 6), (y0 + 6 / math.tan(math.radians(TILT)), floor + 6)]
    for x0, x1 in ((-WALL, 4.0), (PLATE_X1 - 4.0, PLATE_X1)):
        parts.append(slab(post, x0, x1))
        parts.append(slab(foot, x0, x1))
    # Cross bar at the back, keeps the two sides square.
    parts.append(slab([(back_y - 8, floor), (back_y, floor), (back_y, floor + 6), (back_y - 8, floor + 6)], -WALL, PLATE_X1))

    for i in range(cards + 1):
        s = ledge_s(i)
        back = 0.0 if i == 0 else BACK  # nothing passes behind the first ledge
        bar = [p(s - LEDGE, back), p(s, back), p(s, FRONT), p(s - LEDGE, FRONT)]
        parts.append(slab(bar, 0, RAIL_X1))
        if i < cards:
            lip = [p(s, LIP_BACK), p(s + LIP, LIP_BACK), p(s + LIP, FRONT), p(s, FRONT)]
            parts.append(slab(lip, 0, RAIL_X1))

    rack = parts[0]
    for part in parts[1:]:
        rack = rack + part
    return rack


def lift(shape):
    """Stand on the table: the rack's lowest point goes to z = 0."""
    return Pos(0, 0, PLATE_T * UP[0])  * shape


def make_cards(cards=CARDS):
    """Card stand-ins for the preview, each resting on its ledge, top leaning on the plate."""
    out = []
    for i in range(cards):
        s = ledge_s(i)
        n0 = BACK + CLEAR / 2
        pts = [p(s, n0), p(s + CARD_H, 0.1), p(s + CARD_H, 0.1 + CARD_T), p(s, n0 + CARD_T)]
        out.append(slab(pts, 0, CARD_W))
    return out


def render_preview(rack, cards, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    scene_cards = Compound(children=cards)
    views = [
        ("front", (-150, -400, 220), (rack, scene_cards)),
        ("from the right (cards slide in here)", (420, -120, 200), (rack, scene_cards)),
        ("side", (500, 0, 100), (rack,)),
        ("empty rack", (-180, -380, 260), (rack,)),
    ]
    centre = (CARD_W / 2, 60, 100)
    fig, axes = plt.subplots(2, 2, figsize=(14, 14), facecolor="#1e1e1e")
    for ax, (title, camera, shapes) in zip(axes.flat, views):
        visible, _ = Compound(children=list(shapes)).project_to_viewport(camera, (0, 0, 1), centre)
        for edge in visible:
            pts = [edge.position_at(i / 16) for i in range(17)]
            ax.plot([q.X for q in pts], [q.Y for q in pts], color="#d8dee9", linewidth=0.7)
        ax.set_aspect("equal")
        ax.set_axis_off()
        ax.set_title(title, color="white")
    fig.tight_layout()
    fig.savefig(path, dpi=110)


def main():
    out = Path(__file__).parent / "out"
    out.mkdir(exist_ok=True)
    for name, cards in (("card_rack", CARDS), ("card_rack_test", 2)):
        rack = lift(make_rack(cards))
        # Print orientation: closed left wall down on the bed.
        printable = Rot(0, -90, 0) * rack
        printable = Pos(0, 0, -printable.bounding_box().min.Z) * printable
        export_step(printable, str(out / f"{name}.step"))
        export_stl(printable, str(out / f"{name}.stl"))
        size = rack.bounding_box().size
        pr = printable.bounding_box().size
        print(
            f"{name:15s} valid={rack.is_valid}  standing {size.X:.1f} x {size.Y:.1f} x {size.Z:.1f} mm  "
            f"print {pr.X:.1f} x {pr.Y:.1f} x {pr.Z:.1f} mm  {rack.volume / 1000:.0f} cm3"
        )
    print(f"visible strip per card: {STEP - LEDGE:.0f} mm, slot behind each ledge {BACK:.2f} mm")

    if "--preview" in sys.argv:
        rack = lift(make_rack(CARDS))
        cards = [lift(c) for c in make_cards(CARDS)]
        render_preview(rack, cards, out / "card_rack_preview.png")
        print(f"preview: {out / 'card_rack_preview.png'}")


if __name__ == "__main__":
    main()
