"""Parametric enclosure for the Storycube.

Parts: body, lid, speaker cup, RFID clamp.
All dimensions in millimetres. Part dimensions were measured on the
delivered parts (December 2026).

Run from the project root:
    uv run --with build123d python cad/storycube.py
    uv run --with build123d --with matplotlib python cad/storycube.py --preview

Output goes to cad/out/ (STEP for CAD, STL in print orientation).

Coordinates: X = left/right, Y = front (-) to back (+), Z = up.
"""

import sys
from math import hypot
from pathlib import Path

from build123d import (
    Align,
    Axis,
    Box,
    Compound,
    Cone,
    Cylinder,
    Pos,
    Rectangle,
    RectangleRounded,
    Rot,
    chamfer,
    export_step,
    export_stl,
    extrude,
    fillet,
    loft,
)

# --- Shell -----------------------------------------------------------------
W = 130.0  # outer width
D = 130.0  # outer depth
H = 130.0  # outer height including lid
CORNER_R = 20.0
WALL = 3.0
FLOOR_T = 3.0
LID_T = 5.0
POST = 18.0  # corner post size before clipping to the shell
LID_SCREW_INSET = 12.0  # lid screw centre from the outer faces

# --- TPU bumpers -------------------------------------------------------------
# Two rings, one around the lid edge and one around the bottom edge. Each sits
# in a shallow rebate and snaps into a groove with a bead on its inside.
REBATE = 0.8  # how far the hard shell steps back under a bumper
GROOVE = 1.0  # extra depth of the snap groove
BEAD = 0.8  # bead on the bumper that sits in the groove
BUMPER_T = 3.0  # skirt thickness, so it stands BUMPER_T - REBATE proud
BUMPER_FLANGE = 2.5  # thickness of the part lying on the lid / under the floor
TOP_SKIRT = 7.0  # how far the top bumper reaches down the body
TOP_GROOVE = 3.5  # groove height right under the lid edge
TOP_BAND = 8.0  # width of the top bumper on the lid, straight edges
TOP_CORNER = 98.0  # |x| + |y| limit of the opening, covers the lid screws
BOTTOM_SKIRT = 10.0
BOTTOM_BAND = 12.0  # width of the bottom bumper under the floor, acts as feet

# --- Hardware --------------------------------------------------------------
INSERT_M3_D = 4.0  # checked against the inserts on hand
INSERT_M25_D = 3.3  # checked against the inserts on hand
INSERT_DEPTH = 5.0
M3_CLEAR_D = 3.4
M3_HEAD_D = 6.5  # countersunk head

# --- Speaker (5.1 cm, square frame) ------------------------------------------
SPK_Z = 52.0  # speaker axis height above the outer bottom
SPK_HOLE_PITCH = 43.5  # measured
SPK_RELIEF_D = 48.0  # clearance for the surround
SPK_RELIEF_T = 1.5
GRILLE_D = 46.0
GRILLE_HOLE_D = 3.5
GRILLE_PITCH = 5.5
PAD_W = 100.0  # thickened area of the front wall that carries the inserts
PAD_T = 3.0
PAD_TOP_Z = 104.0

# --- Speaker cup (sealed volume behind the speaker) --------------------------
CUP_IN = 72.0  # inner height
CUP_IN_X = 68.0  # inner width, narrower so the screw heads clear the side walls
CUP_DEPTH = 45.0  # inner depth
CUP_WALL = 2.4
CUP_SCREW_X = 41.0  # matches the inserts already set in the front wall
CUP_SCREW_Z = 25.0
CUP_FLANGE_T = 3.0  # flange on the open face, sits on the foam gasket
CUP_LIP = 3.0  # flange width around the walls
CUP_TAB = 12.0  # square tab around each screw
CUP_GUSSET = 10.0  # tapered support behind each tab, keeps it printable
CUP_HEAD_D = 7.0  # bore through the gusset for the screw head and the key
CUP_CABLE_D = 4.0

# --- Lid controls ------------------------------------------------------------
CARD_W = 88.0  # card 85.6 x 54 plus clearance for laminated cards
CARD_D = 56.5
CARD_R = 3.5
CARD_RECESS = 3.5  # leaves LID_T - CARD_RECESS under the card
CARD_Y = 20.0
THUMB_R = 10.0
CONTROL_Y = -40.0
BUTTON_X = 38.0
BUTTON_D = 12.2
ENC_D = 7.2  # KY-040 bushing
ENC_NUT_D = 14.0  # counterbore so the nut still grips in the 5 mm lid
ENC_NUT_T = 2.0

# --- RFID reader (RC522) -----------------------------------------------------
RFID_L = 60.0  # per listing
RFID_W = 40.0  # per listing
# The antenna sits in the half away from the header (header is at -X).
RFID_X = -10.0  # measured: antenna centre 10 mm off the board centre
RFID_PCB_T = 1.6
RFID_GAP = 1.0  # foam pad between lid and board, clears the solder joints
CLAMP_BASE_T = 2.0
CLAMP_SCREW_Y = 34.0

# --- Electronics on the floor ------------------------------------------------
BAY_Y = 25.0  # centre of the bay behind the speaker cup
BATT_L = 71.0  # 1S2P 18650 pack, measured 70 including the cable exit
BATT_W = 37.5  # measured
BATT_H = 19.0  # measured
BATT_CABLE_W = 14.0  # gap in the cradle end wall (+X) for the cable
CRADLE_T = 2.0
CRADLE_H = 10.0
PERF_HOLE_X = 66.0  # measured: perfboard 70 x 50, mounting hole spacing
PERF_HOLE_Y = 46.0  # measured
STANDOFF_D = 8.0
STANDOFF_H = 26.0  # perfboard sits above the battery

# --- Back wall ---------------------------------------------------------------
USB_X = -28.0
USB_Z = 78.0
# The breakout is set into a pocket from the outside, so the socket mouth is
# flush with the wall and any plug fits. Flange 20 x 6.8 x 1.5 per listing.
USB_FLANGE_W = 20.4
USB_FLANGE_H = 7.2
USB_FLANGE_T = 1.6
USB_PASS_W = 10.0  # opening for socket and PCB (9 mm wide)
USB_PASS_H = 6.0
USB_SCREW_PITCH = 16.0  # measured
USB_SCREW_D = 2.2  # M2, the flange holes are 2.1 mm
SWITCH_X = 28.0
SWITCH_Z = 78.0
SWITCH_D = 20.2  # checked: round rocker switch

BODY_H = H - LID_T
PAD_FACE_Y = -D / 2 + WALL + PAD_T
BOTTOM = (Align.CENTER, Align.CENTER, Align.MIN)


def profile(inset):
    """Outline of the box, moved inwards by inset (outwards if negative)."""
    return RectangleRounded(W - 2 * inset, D - 2 * inset, CORNER_R - inset)


def band(z0, z1, outer, inner, inner_top=None):
    """Ring between two insets from z0 to z1. inner_top makes the inside taper."""
    solid = Pos(0, 0, z0) * extrude(profile(outer), z1 - z0)
    if inner_top is None:
        core = Pos(0, 0, z0 - 0.01) * extrude(profile(inner), z1 - z0 + 0.02)
    else:
        core = loft([Pos(0, 0, z0) * profile(inner), Pos(0, 0, z1) * profile(inner_top)])
    return solid - core


def y_cyl(diameter, length):
    """Cylinder along the Y axis, centred."""
    return Rot(90, 0, 0) * Cylinder(diameter / 2, length)


def grille_points():
    limit = GRILLE_D / 2 - GRILLE_HOLE_D / 2
    row_h = GRILLE_PITCH * 0.866
    rows = int(limit / row_h) + 1
    points = []
    for j in range(-rows, rows + 1):
        offset = GRILLE_PITCH / 2 if j % 2 else 0.0
        for i in range(-rows - 1, rows + 2):
            x, z = i * GRILLE_PITCH + offset, j * row_h
            if hypot(x, z) <= limit:
                points.append((x, z))
    return points


def corner_signs():
    return [(sx, sy) for sx in (-1, 1) for sy in (-1, 1)]


def make_body():
    outer = extrude(profile(0), BODY_H)
    cavity = Pos(0, 0, FLOOR_T) * extrude(
        RectangleRounded(W - 2 * WALL, D - 2 * WALL, CORNER_R - WALL), BODY_H
    )
    body = outer - cavity

    # Corner posts take the lid screws.
    for sx, sy in corner_signs():
        post = Pos(sx * (W - POST) / 2, sy * (D - POST) / 2, FLOOR_T) * Box(
            POST, POST, BODY_H - FLOOR_T, align=BOTTOM
        )
        body += post & outer
    lid_x = W / 2 - LID_SCREW_INSET
    lid_y = D / 2 - LID_SCREW_INSET
    body -= [
        Pos(sx * lid_x, sy * lid_y, BODY_H - INSERT_DEPTH / 2)
        * Cylinder(INSERT_M3_D / 2, INSERT_DEPTH)
        for sx, sy in corner_signs()
    ]

    # Thickened front wall: runs from the floor up, so it prints without support.
    pad_depth = PAD_T + 0.5
    body += Pos(0, -D / 2 + WALL - 0.5 + pad_depth / 2, FLOOR_T) * Box(
        PAD_W, pad_depth, PAD_TOP_Z - FLOOR_T, align=BOTTOM
    )

    front_t = WALL + PAD_T
    body -= [
        Pos(x, -D / 2 + front_t / 2, SPK_Z + z) * y_cyl(GRILLE_HOLE_D, front_t + 2)
        for x, z in grille_points()
    ]
    body -= Pos(0, PAD_FACE_Y - SPK_RELIEF_T / 2 + 0.01, SPK_Z) * y_cyl(
        SPK_RELIEF_D, SPK_RELIEF_T
    )

    # Inserts for the speaker and for the cup, set from the inside.
    insert_y = PAD_FACE_Y - INSERT_DEPTH / 2 + 0.01
    half = SPK_HOLE_PITCH / 2
    front_inserts = [(sx * half, sz * half) for sx, sz in corner_signs()]
    front_inserts += [(sx * CUP_SCREW_X, sz * CUP_SCREW_Z) for sx, sz in corner_signs()]
    body -= [
        Pos(x, insert_y, SPK_Z + z) * y_cyl(INSERT_M3_D, INSERT_DEPTH)
        for x, z in front_inserts
    ]

    # Battery cradle and perfboard standoffs behind the speaker cup.
    cradle = Box(
        BATT_L + 2 * CRADLE_T, BATT_W + 2 * CRADLE_T, CRADLE_H, align=BOTTOM
    ) - Box(BATT_L, BATT_W, CRADLE_H, align=BOTTOM)
    cradle -= Pos(BATT_L / 2 + CRADLE_T / 2, 0, 0) * Box(
        CRADLE_T + 2, BATT_CABLE_W, CRADLE_H * 3
    )
    body += Pos(0, BAY_Y, FLOOR_T) * cradle
    for sx, sy in corner_signs():
        x, y = sx * PERF_HOLE_X / 2, BAY_Y + sy * PERF_HOLE_Y / 2
        body += Pos(x, y, FLOOR_T) * Cylinder(
            STANDOFF_D / 2, STANDOFF_H, align=BOTTOM
        )
        body -= Pos(x, y, FLOOR_T + STANDOFF_H - INSERT_DEPTH / 2) * Cylinder(
            INSERT_M25_D / 2, INSERT_DEPTH
        )

    # Back wall: one USB-C socket for charging and data, power switch.
    back_y = D / 2 - WALL / 2
    body -= Pos(USB_X, back_y, USB_Z) * Box(USB_PASS_W, WALL + 2, USB_PASS_H)
    body -= Pos(USB_X, D / 2 - USB_FLANGE_T / 2 + 0.01, USB_Z) * Box(
        USB_FLANGE_W, USB_FLANGE_T + 0.02, USB_FLANGE_H
    )
    body -= [
        Pos(USB_X + s * USB_SCREW_PITCH / 2, back_y, USB_Z)
        * y_cyl(USB_SCREW_D, WALL + 2)
        for s in (-1, 1)
    ]
    body -= Pos(SWITCH_X, back_y, SWITCH_Z) * y_cyl(SWITCH_D, WALL + 2)

    # Seats for the bumpers. Every step that widens upwards is a 45 degree
    # taper, so the body still prints without support.
    far = -5.0
    deep = REBATE + GROOVE
    body -= band(-0.01, 0.8, far, REBATE)
    body -= band(0.8, 2.8, far, deep)
    body -= band(2.8, 2.8 + GROOVE, far, deep, REBATE)
    body -= band(2.8 + GROOVE, BOTTOM_SKIRT, far, REBATE)
    body -= band(BOTTOM_SKIRT, BOTTOM_SKIRT + REBATE, far, REBATE, 0)
    body -= band(BODY_H - TOP_SKIRT, BODY_H - TOP_GROOVE, far, REBATE)
    body -= band(BODY_H - TOP_GROOVE, BODY_H + 0.01, far, deep)
    return body


def make_bumper_top():
    """TPU ring around the lid edge, in assembly position. Covers the lid screws."""
    out = REBATE - BUMPER_T
    top = H + BUMPER_FLANGE
    opening = Rectangle(W - 2 * TOP_BAND, D - 2 * TOP_BAND) & (
        Rot(0, 0, 45) * Rectangle(TOP_CORNER * 2**0.5, TOP_CORNER * 2**0.5)
    )
    ring = Pos(0, 0, BODY_H - TOP_SKIRT) * extrude(
        profile(out), top - (BODY_H - TOP_SKIRT)
    )
    ring -= Pos(0, 0, BODY_H - TOP_SKIRT - 0.01) * extrude(
        profile(REBATE), H - (BODY_H - TOP_SKIRT) + 0.01
    )
    ring -= Pos(0, 0, H - 1) * extrude(opening, BUMPER_FLANGE + 2)
    ring = chamfer(ring.edges().group_by(Axis.Z)[-1], 1.2)
    ring = fillet(ring.edges().group_by(Axis.Z)[0], 1.2)
    # Bead that hooks under the lid edge, with a lead-in below it.
    lead = BODY_H - TOP_GROOVE + 0.2
    ring += band(lead, lead + BEAD, REBATE - 0.3, REBATE, REBATE + BEAD)
    ring += band(lead + BEAD, BODY_H - 0.1, REBATE - 0.3, REBATE + BEAD)
    return ring


def make_bumper_bottom():
    """TPU ring around the bottom edge, in assembly position. Doubles as feet."""
    out = REBATE - BUMPER_T
    ring = Pos(0, 0, -BUMPER_FLANGE) * extrude(
        profile(out), BUMPER_FLANGE + BOTTOM_SKIRT
    )
    ring -= extrude(profile(REBATE), BOTTOM_SKIRT + 1)
    ring -= Pos(0, 0, -BUMPER_FLANGE - 1) * extrude(
        profile(BOTTOM_BAND), BUMPER_FLANGE + 2
    )
    ring = chamfer(ring.edges().group_by(Axis.Z)[0], 1.2)
    ring = fillet(ring.edges().group_by(Axis.Z)[-1], 1.2)
    # Bead for the groove in the floor edge, tapered below so it prints.
    ring += band(0.9, 0.9 + BEAD, REBATE - 0.3, REBATE, REBATE + BEAD)
    ring += band(0.9 + BEAD, 2.7, REBATE - 0.3, REBATE + BEAD)
    return ring


def make_lid():
    """Flat underside, printed top up without support."""
    # The edge is covered by the top bumper, so it stays square.
    lid = extrude(profile(REBATE), LID_T)

    recess_z = LID_T - CARD_RECESS
    lid -= Pos(0, CARD_Y, recess_z) * extrude(
        RectangleRounded(CARD_W, CARD_D, CARD_R), CARD_RECESS + 1
    )
    # Scoop on the right edge to lift the card out.
    lid -= Pos(CARD_W / 2, CARD_Y, recess_z) * Cylinder(
        THUMB_R, CARD_RECESS + 1, align=BOTTOM
    )

    lid -= Pos(0, CONTROL_Y, 0) * Cylinder(ENC_D / 2, LID_T * 3)
    lid -= Pos(0, CONTROL_Y, LID_T - ENC_NUT_T) * Cylinder(
        ENC_NUT_D / 2, ENC_NUT_T + 1, align=BOTTOM
    )
    lid -= [
        Pos(s * BUTTON_X, CONTROL_Y, 0) * Cylinder(BUTTON_D / 2, LID_T * 3)
        for s in (-1, 1)
    ]

    cs_h = (M3_HEAD_D - M3_CLEAR_D) / 2
    for sx, sy in corner_signs():
        x, y = sx * (W / 2 - LID_SCREW_INSET), sy * (D / 2 - LID_SCREW_INSET)
        lid -= Pos(x, y, 0) * Cylinder(M3_CLEAR_D / 2, LID_T * 3)
        lid -= Pos(x, y, LID_T - cs_h) * Cone(
            M3_CLEAR_D / 2, M3_HEAD_D / 2, cs_h + 0.01, align=BOTTOM
        )

    # Inserts for the RFID clamp, set from below. They sit outside the recess.
    depth = LID_T - 1.0
    lid -= [
        Pos(RFID_X, CARD_Y + s * CLAMP_SCREW_Y, 0)
        * Cylinder(INSERT_M3_D / 2, depth, align=BOTTOM)
        for s in (-1, 1)
    ]
    return lid


def make_rfid_clamp():
    """Holds the RC522 against the lid. Top face (Z max) touches the lid."""
    pocket_t = RFID_PCB_T + RFID_GAP
    total_t = CLAMP_BASE_T + pocket_t
    outline = RectangleRounded(RFID_L + 6, RFID_W + 6, 2) + RectangleRounded(
        14, 2 * CLAMP_SCREW_Y + 12, 3
    )
    clamp = extrude(outline, total_t)
    clamp -= Pos(0, 0, CLAMP_BASE_T) * Box(
        RFID_L + 0.6, RFID_W + 0.6, pocket_t + 1, align=BOTTOM
    )
    # Window for the components, they face down into the box.
    clamp -= extrude(Rectangle(RFID_L - 3, RFID_W - 3), total_t * 3, both=True)
    # Open the header end for the wires.
    clamp -= Pos(-RFID_L / 2, 0, 0) * Box(12, RFID_W - 3, total_t * 3)
    clamp -= [
        Pos(0, s * CLAMP_SCREW_Y, 0) * Cylinder(M3_CLEAR_D / 2, total_t * 3)
        for s in (-1, 1)
    ]
    return clamp


def make_speaker_cup():
    """Open face at Z = 0 (against the front wall), closed end at Z max.

    A flange on the open face carries four tabs. The screws go in from behind
    through short bores, so a normal key reaches them. Printed closed end down;
    the lip and the gussets under the tabs are tapered so no support is needed.
    """
    ow, oh = CUP_IN_X + 2 * CUP_WALL, CUP_IN + 2 * CUP_WALL
    length = CUP_DEPTH + CUP_WALL
    cup = Box(ow, oh, length, align=BOTTOM)

    lip_w, lip_h = ow + 2 * CUP_LIP, oh + 2 * CUP_LIP
    cup += Box(lip_w, lip_h, CUP_FLANGE_T, align=BOTTOM)
    cup += loft(
        [
            Pos(0, 0, CUP_FLANGE_T) * Rectangle(lip_w, lip_h),
            Pos(0, 0, CUP_FLANGE_T + CUP_LIP) * Rectangle(ow, oh),
        ]
    )

    half = CUP_TAB / 2
    for sx, sy in corner_signs():
        x, y = sx * CUP_SCREW_X, sy * CUP_SCREW_Z
        cup += Pos(x, y, 0) * Box(CUP_TAB, CUP_TAB, CUP_FLANGE_T, align=BOTTOM)
        # Gusset: full tab at the flange, shrinking back into the side wall.
        outer = x + sx * half
        wall = sx * (ow / 2 - 1)
        top = Pos((outer + wall) / 2, y, CUP_FLANGE_T) * Rectangle(
            abs(outer - wall), CUP_TAB
        )
        tip = Pos(wall, y, CUP_FLANGE_T + CUP_GUSSET) * Rectangle(1, CUP_TAB)
        cup += loft([top, tip])

    cup -= Box(CUP_IN_X, CUP_IN, CUP_DEPTH, align=BOTTOM)
    for sx, sy in corner_signs():
        x, y = sx * CUP_SCREW_X, sy * CUP_SCREW_Z
        cup -= Pos(x, y, 0) * Cylinder(M3_CLEAR_D / 2, length * 3)
        cup -= Pos(x, y, CUP_FLANGE_T) * Cylinder(
            CUP_HEAD_D / 2, CUP_GUSSET + 5, align=BOTTOM
        )
    cup -= Pos(CUP_IN_X / 2 - 8, CUP_IN / 2 - 8, CUP_DEPTH) * Cylinder(
        CUP_CABLE_D / 2, CUP_WALL * 3
    )
    return cup


def assemble(parts):
    clamp_t = CLAMP_BASE_T + RFID_PCB_T + RFID_GAP
    return {
        "body": parts["body"],
        "lid": Pos(0, 0, BODY_H) * parts["lid"],
        "speaker_cup": Pos(0, PAD_FACE_Y, SPK_Z) * Rot(-90, 0, 0) * parts["speaker_cup"],
        "rfid_clamp": Pos(RFID_X, CARD_Y, BODY_H - clamp_t) * parts["rfid_clamp"],
        "bumper_top": parts["bumper_top"],
        "bumper_bottom": parts["bumper_bottom"],
    }


def make_test_parts(parts):
    """Small cut-outs to check fits before printing the full box.

    Each piece is returned in print orientation, resting on Z = 0.
    """
    placed = assemble(parts)

    def corner(z0, z1):
        size = 45.0
        return Pos(W / 2 - size / 2 + 5, D / 2 - size / 2 + 5, (z0 + z1) / 2) * Box(
            size, size, z1 - z0
        )

    def drop(part):
        return Pos(0, 0, -part.bounding_box().min.Z) * part

    tests = {}
    # Top corner: groove, corner post with M3 insert, lid corner and a piece of
    # the top bumper, to check how the bumper snaps on.
    tests["test_body_corner"] = drop(placed["body"] & corner(BODY_H - 14, BODY_H + 1))
    tests["test_lid_corner"] = drop(parts["lid"] & corner(-1, LID_T + 1))
    bumper = placed["bumper_top"] & corner(BODY_H - 20, H + 10)
    tests["test_bumper_corner"] = drop(Rot(180, 0, 0) * bumper)
    # Back wall: USB-C pocket, M2 holes and the rocker switch hole.
    back = Pos(0, D / 2 - (WALL + 2) / 2 + 1, 78) * Box(90, WALL + 2, 36)
    tests["test_back_wall"] = drop(placed["body"] & back)
    # Lid strip with both button holes and the encoder hole.
    strip = Pos(0, CONTROL_Y, LID_T / 2) * Box(104, 28, LID_T + 2)
    tests["test_lid_controls"] = drop(parts["lid"] & strip)
    # One perfboard standoff with an M2.5 insert hole.
    standoff = Cylinder(STANDOFF_D / 2, 10, align=BOTTOM) - Pos(
        0, 0, 10 - INSERT_DEPTH
    ) * Cylinder(INSERT_M25_D / 2, INSERT_DEPTH + 1, align=BOTTOM)
    tests["test_standoff"] = standoff
    return tests


def render_preview(placed, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    # Hidden-line drawings: (title, camera position, parts shown).
    centre = (0, 0, H / 2)
    views = [
        ("front", (-220, -330, 260), ("body", "lid", "bumper_top", "bumper_bottom")),
        ("back", (220, 330, 260), ("body", "lid", "bumper_top", "bumper_bottom")),
        ("open, from above (back at the bottom)", (40, 110, 520), ("body", "speaker_cup")),
        ("hard shell without bumpers", (-220, -330, 260), ("body", "lid")),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(14, 14), facecolor="#1e1e1e")
    for ax, (title, camera, names) in zip(axes.flat, views):
        scene = Compound(children=[placed[n] for n in names])
        visible, _ = scene.project_to_viewport(camera, (0, 0, 1), centre)
        for edge in visible:
            pts = [edge.position_at(i / 16) for i in range(17)]
            ax.plot(
                [p.X for p in pts], [p.Y for p in pts], color="#d8dee9", linewidth=0.8
            )
        ax.set_aspect("equal")
        ax.set_axis_off()
        ax.set_facecolor("#1e1e1e")
        ax.set_title(title, color="white")
    fig.tight_layout()
    fig.savefig(path, dpi=110)


def main():
    out = Path(__file__).parent / "out"
    out.mkdir(exist_ok=True)

    parts = {
        "body": make_body(),
        "lid": make_lid(),
        "speaker_cup": make_speaker_cup(),
        "rfid_clamp": make_rfid_clamp(),
        "bumper_top": make_bumper_top(),
        "bumper_bottom": make_bumper_bottom(),
    }
    # Print orientation: the cup stands on its closed end, both bumpers lie on
    # their flange.
    printable = dict(parts)
    printable["speaker_cup"] = Pos(0, 0, CUP_DEPTH + CUP_WALL) * Rot(180, 0, 0) * parts[
        "speaker_cup"
    ]
    printable["bumper_top"] = Pos(0, 0, H + BUMPER_FLANGE) * Rot(180, 0, 0) * parts[
        "bumper_top"
    ]
    printable["bumper_bottom"] = Pos(0, 0, BUMPER_FLANGE) * parts["bumper_bottom"]

    for name, part in printable.items():
        export_step(part, str(out / f"{name}.step"))
        export_stl(part, str(out / f"{name}.stl"))
        size = part.bounding_box().size
        print(
            f"{name:14s} valid={part.is_valid}  "
            f"{size.X:.1f} x {size.Y:.1f} x {size.Z:.1f} mm  "
            f"{part.volume / 1000:.0f} cm3"
        )

    for name, part in make_test_parts(parts).items():
        export_stl(part, str(out / f"{name}.stl"))
        size = part.bounding_box().size
        print(
            f"{name:18s} valid={part.is_valid}  "
            f"{size.X:.1f} x {size.Y:.1f} x {size.Z:.1f} mm  "
            f"{part.volume / 1000:.1f} cm3"
        )

    placed = assemble(parts)
    export_step(Compound(children=list(placed.values())), str(out / "assembly.step"))
    print(f"speaker cup inner volume: {CUP_IN_X * CUP_IN * CUP_DEPTH / 1000:.0f} ml")
    print(f"clearance cup to lid: {BODY_H - (SPK_Z + CUP_IN / 2 + CUP_WALL):.1f} mm")

    if "--preview" in sys.argv:
        render_preview(placed, out / "preview.png")
        print(f"preview: {out / 'preview.png'}")


if __name__ == "__main__":
    main()
