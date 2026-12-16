"""Card box: a small box with a magnetic lid that keeps the RFID cards for
carrying and storage.

The cards stand upright on their long edge, one behind the other like in a
card file, and stick out above the rim so they are easy to grab. The lid
covers that part. Two thick end walls carry the magnet pockets: two magnets
at each end in the box rim, the matching four in the lid.

    uv run --with build123d --with matplotlib python cad/card_box.py --preview

Writes STEP/STL to cad/out/. Print `card_box` standing on its floor and
`card_box_lid` on its top, both without supports.

Magnets: 8 x 2 mm neodymium discs. Glue them in with a drop of superglue,
flush with the rim. Check the polarity before gluing: put each lid magnet on
the box magnet it will face, so they attract, and mark the outer side.
"""

import sys
from pathlib import Path

from build123d import (
    Align,
    BuildPart,
    BuildSketch,
    Compound,
    Cylinder,
    Locations,
    Mode,
    Plane,
    Pos,
    Rot,
    RectangleRounded,
    export_step,
    export_stl,
    extrude,
)

CARD_W = 85.6  # ISO card
CARD_H = 54.0
CARD_T = 0.95  # card plus vinyl cover
CARDS = 30

CLEAR_W = 2.4  # play along the card width
SLACK = 5.0  # extra room in the stack so the cards can be flipped through
WALL = 2.4  # long walls
END_WALL = 12.0  # end walls, carry the magnets
FLOOR = 2.0
LID_TOP = 2.0
CORNER_R = 6.0
STICK_OUT = 12.0  # how far the cards stand above the box rim
LID_CLEAR = 1.5  # air between the card tops and the lid

MAG_D = 8.25  # 8 mm magnet, press fit plus glue
MAG_DEPTH = 2.3  # 2 mm magnet, sits a little below the rim
MAG_Y = 9.0  # magnet centre from the middle, along the end wall

GRIP_R = 16.0  # radius of the thumb notch at the parting line
GRIP_DEPTH = 2.5  # notch height in the box and in the lid, 5 mm together

IN_X = CARD_W + CLEAR_W
IN_Y = CARDS * CARD_T + SLACK
OUT_X = IN_X + 2 * END_WALL
OUT_Y = IN_Y + 2 * WALL
BOX_H = FLOOR + CARD_H - STICK_OUT
LID_H = STICK_OUT + LID_CLEAR + LID_TOP
MAG_X = IN_X / 2 + END_WALL / 2

BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)
MAGNETS = [(sx * MAG_X, sy * MAG_Y) for sx in (-1, 1) for sy in (-1, 1)]


def shell(height, cavity_z0, cavity_h, pocket_z0):
    """Rounded block with a card cavity and four magnet pockets."""
    with BuildPart() as part:
        with BuildSketch():
            RectangleRounded(OUT_X, OUT_Y, CORNER_R)
        extrude(amount=height)
        with BuildSketch(Plane.XY.offset(cavity_z0)):
            RectangleRounded(IN_X, IN_Y, 1.0)
        extrude(amount=cavity_h, mode=Mode.SUBTRACT)
        with Locations(*[(x, y, pocket_z0) for x, y in MAGNETS]):
            Cylinder(MAG_D / 2, MAG_DEPTH, align=BOTTOM, mode=Mode.SUBTRACT)
    return part.part


def grip(rim_z, below):
    """Shallow arch through both long walls at the parting line, for a thumb
    to push the lid off against the magnets. Box and lid each get half."""
    z = rim_z - (GRIP_R - GRIP_DEPTH) if below else rim_z + (GRIP_R - GRIP_DEPTH)
    return Pos(0, 0, z) * Rot(90, 0, 0) * Cylinder(GRIP_R, OUT_Y + 2)


def make_box():
    # Cavity open at the top, pockets open at the rim.
    box = shell(BOX_H, FLOOR, BOX_H, BOX_H - MAG_DEPTH)
    return box - grip(BOX_H, below=False)


def make_lid():
    # Assembly orientation: open side down, rim at z = 0.
    lid = shell(LID_H, 0, LID_H - LID_TOP, 0)
    return lid - grip(0, below=True)


def make_cards(cards=CARDS):
    out = []
    y0 = -IN_Y / 2 + 1.0
    for i in range(cards):
        y = y0 + i * CARD_T * 1.05
        out.append(Pos(0, y + CARD_T / 2, FLOOR) * extrude_card())
    return out


def extrude_card():
    with BuildPart() as c:
        with BuildSketch(Plane.XZ):
            RectangleRounded(CARD_W, CARD_H, 3.18)
        extrude(amount=CARD_T)
    return Pos(0, 0, CARD_H / 2) * c.part


def render_preview(box, lid, cards, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    open_lid = Pos(0, 0, BOX_H + 30) * lid
    closed_lid = Pos(0, 0, BOX_H) * lid
    sample = Compound(children=cards[::5])
    views = [
        ("open, with cards", (-220, -300, 260), (box, open_lid, sample)),
        ("closed", (-220, -300, 200), (box, closed_lid)),
        ("box from above", (0, -1, 500), (box, sample)),
        ("lid from below", (-200, -250, -250), (lid,)),
    ]
    centre = (0, 0, BOX_H / 2)
    fig, axes = plt.subplots(2, 2, figsize=(14, 12), facecolor="#1e1e1e")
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
    box, lid = make_box(), make_lid()
    printable = {
        "card_box": box,
        "card_box_lid": Pos(0, 0, LID_H) * Rot(180, 0, 0) * lid,  # top on the bed
    }
    for name, part in printable.items():
        export_step(part, str(out / f"{name}.step"))
        export_stl(part, str(out / f"{name}.stl"))
        s = part.bounding_box().size
        print(f"{name:13s} valid={part.is_valid}  {s.X:.1f} x {s.Y:.1f} x {s.Z:.1f} mm  {part.volume / 1000:.0f} cm3")
    print(f"closed: {OUT_X:.1f} x {OUT_Y:.1f} x {BOX_H + LID_H:.1f} mm, room for {CARDS} cards")

    if "--preview" in sys.argv:
        render_preview(box, lid, make_cards(), out / "card_box_preview.png")
        print(f"preview: {out / 'card_box_preview.png'}")


if __name__ == "__main__":
    main()
