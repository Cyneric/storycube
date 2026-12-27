"""Product render of the finished Storycube for the README.

Takes the real geometry from cad/storycube.py and cad/card_box.py, adds the
bought parts that are not in the CAD model (knob, buttons, speaker) and a few
example cards, and renders the scene with Blender Cycles on the CPU.

Run from the project root:
    uv run --python 3.13 --with build123d --with bpy --with pillow python cad/render.py
    ... python cad/render.py --draft      # small and noisy, for a quick look

Output: docs/img/storycube.jpg (draft: cad/out/render-draft.jpg)

The CAD parts are in millimetres, the Blender scene is in metres.
"""

import argparse
import math
import random
import tempfile
from pathlib import Path

import bpy
import card_box
import storycube as sc
from build123d import (
    Axis,
    Box,
    Cone,
    Cylinder,
    Pos,
    RectangleRounded,
    chamfer,
    extrude,
    fillet,
)
from mathutils import Vector
from render_cards import CARDS

ROOT = Path(__file__).resolve().parents[1]
MM = 0.001

# Change these to match your own filament (sRGB).
BODY_COLOR = "#ecdfc4"
BUMPER_COLOR = "#ee6c2c"
CARD_BOX_COLOR = "#2f8f8a"
KNOB_COLOR = "#15161a"

CARD_W, CARD_H, CARD_T = 85.6, 54.0, 0.95
CAMERA = (270, -735, 460)  # mm
TARGET = (64, 0, 60)
TABLE_Z = -sc.BUMPER_FLANGE  # the bottom bumper stands on the table


# --- Materials ---------------------------------------------------------------
def linear(color):
    """sRGB hex string to the linear RGBA tuple Blender expects."""
    values = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    return (*(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in values), 1.0)


def material(name, color, roughness=0.5, metallic=0.0, subsurface=0.0, coat=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = linear(color)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Coat Weight"].default_value = coat
    bsdf.inputs["Coat Roughness"].default_value = 0.15
    bsdf.inputs["Subsurface Weight"].default_value = subsurface
    bsdf.inputs["Subsurface Scale"].default_value = 0.002
    return mat


def object_noise(mat, scale, detail=2.0, mapping=(1, 1, 1)):
    """Noise texture in object space, stretched by mapping. Returns the node."""
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    coords = nodes.new("ShaderNodeTexCoord")
    stretch = nodes.new("ShaderNodeMapping")
    stretch.inputs["Scale"].default_value = mapping
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = detail
    links.new(coords.outputs["Object"], stretch.inputs["Vector"])
    links.new(stretch.outputs["Vector"], noise.inputs["Vector"])
    return noise


def add_bump(mat, noise, distance, strength=1.0):
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    bump.inputs["Distance"].default_value = distance
    links.new(noise.outputs[0], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], nodes["Principled BSDF"].inputs["Normal"])


def printed(name, color, roughness, strength=0.5, **kwargs):
    """Plastic with the fine horizontal layer lines of an FDM print."""
    mat = material(name, color, roughness, **kwargs)
    add_bump(mat, object_noise(mat, 1.0, 1.0, (4, 4, 1800)), 0.00016, strength)
    return mat


def wood():
    mat = material("wood", "#8a5a36", 0.42)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    grain = object_noise(mat, 1.0, 8.0, (4, 130, 4))
    grain.inputs["Distortion"].default_value = 0.6
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.3
    ramp.color_ramp.elements[0].color = linear("#3d2a1e")
    ramp.color_ramp.elements[1].position = 0.72
    ramp.color_ramp.elements[1].color = linear("#8a6547")
    links.new(grain.outputs[0], ramp.inputs["Fac"])
    links.new(ramp.outputs["Color"], nodes["Principled BSDF"].inputs["Base Color"])
    add_bump(mat, grain, 0.0004, 0.35)
    return mat


def picture(name, path):
    """Card print: the image is laid over the card in its own coordinates."""
    mat = material(name, "#ffffff", 0.32, coat=0.4)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    coords = nodes.new("ShaderNodeTexCoord")
    fit = nodes.new("ShaderNodeMapping")
    fit.inputs["Location"].default_value = (0.5, 0.5, 0)
    fit.inputs["Scale"].default_value = (1 / (CARD_W * MM), 1 / (CARD_H * MM), 1)
    image = nodes.new("ShaderNodeTexImage")
    image.image = bpy.data.images.load(str(path))
    image.extension = "EXTEND"
    links.new(coords.outputs["Object"], fit.inputs["Vector"])
    links.new(fit.outputs["Vector"], image.inputs["Vector"])
    links.new(image.outputs["Color"], nodes["Principled BSDF"].inputs["Base Color"])
    return mat


# --- Geometry ----------------------------------------------------------------
def add_part(name, part, mat, location=(0, 0, 0), rotation=(0, 0, 0), parent=None):
    """Turn a build123d part into a Blender object. Location in mm, rotation in degrees."""
    vertices, triangles = part.tessellate(0.02, 0.06)
    # Every CAD face brings its own vertices, merge the shared ones.
    index, points, remap = {}, [], []
    for v in vertices:
        key = (round(v.X, 4), round(v.Y, 4), round(v.Z, 4))
        if key not in index:
            index[key] = len(points)
            points.append(tuple(c * MM for c in key))
        remap.append(index[key])
    faces = [tuple(remap[i] for i in t) for t in triangles]
    faces = [f for f in faces if len(set(f)) == 3]

    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.validate()
    mesh.shade_smooth()
    mesh.set_sharp_from_angle(angle=math.radians(25))
    mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(location) * MM
    obj.rotation_euler = [math.radians(a) for a in rotation]
    obj.parent = parent
    bpy.context.collection.objects.link(obj)
    weighted = obj.modifiers.new("normals", "WEIGHTED_NORMAL")
    weighted.keep_sharp = True
    return obj


def make_card():
    card = extrude(RectangleRounded(CARD_W, CARD_H, 3.18), CARD_T)
    return Pos(0, 0, -CARD_T / 2) * fillet(card.edges().filter_by(Axis.Z, reverse=True), 0.2)


def make_knob():
    """Knurled knob of the KY-040, origin on its underside."""
    knob = Cylinder(7.6, 14, align=sc.BOTTOM)
    knob = chamfer(knob.edges().group_by(Axis.Z)[-1], 1.0)
    count = 30
    for i in range(count):
        a = 2 * math.pi * i / count
        knob -= Pos(7.75 * math.cos(a), 7.75 * math.sin(a), 1.5) * Cylinder(0.45, 10.5, align=sc.BOTTOM)
    return knob


def make_button():
    """12 mm stainless push button: bezel and actuator, origin on the lid."""
    bezel = Cylinder(7.0, 2.0, align=sc.BOTTOM) - Cylinder(4.9, 5, align=sc.BOTTOM)
    bezel = fillet(bezel.edges().group_by(Axis.Z)[-1], 0.5)
    bezel += Cylinder(sc.BUTTON_D / 2 - 0.1, 4)
    bezel -= Cylinder(4.9, 5, align=sc.BOTTOM)
    actuator = Cylinder(4.7, 3.4, align=sc.BOTTOM)
    return bezel, fillet(actuator.edges().group_by(Axis.Z)[-1], 0.7)


def add_box():
    """The Storycube itself with a card on top."""
    petg = printed("petg", BODY_COLOR, 0.36, subsurface=0.08)
    tpu = printed("tpu", BUMPER_COLOR, 0.5, 0.35, subsurface=0.06)
    steel = material("steel", "#d5d7da", 0.22, metallic=1.0)
    black = material("black", KNOB_COLOR, 0.38)
    paper = material("cone", "#1b1c20", 0.7)

    add_part("body", sc.make_body(), petg)
    add_part("lid", sc.make_lid(), petg, (0, 0, sc.BODY_H))
    add_part("bumper_top", sc.make_bumper_top(), tpu)
    add_part("bumper_bottom", sc.make_bumper_bottom(), tpu)

    # Speaker behind the grille: a cone that opens to the front.
    cone = Cylinder(25.5, 14) - Pos(0, 0, 2) * Cone(8, 23.5, 10.1)
    add_part("speaker", cone, paper, (0, sc.PAD_FACE_Y + 7, sc.SPK_Z), (90, 0, 0))

    knob = add_part("knob", make_knob(), black, (0, sc.CONTROL_Y, sc.H + 1.5), (0, 0, -35))
    mark = Pos(0, 4.0, 14) * Box(1.1, 4.6, 0.12)
    add_part("mark", mark, material("mark", "#f4f4f0", 0.5), parent=knob)
    add_part("shaft", Cylinder(3, 10), steel, (0, sc.CONTROL_Y, sc.H))
    bezel, actuator = make_button()
    for side in (-1, 1):
        add_part("bezel", bezel, steel, (side * sc.BUTTON_X, sc.CONTROL_Y, sc.H))
        add_part("actuator", actuator, steel, (side * sc.BUTTON_X, sc.CONTROL_Y, sc.H))


def add_cards(folder):
    """One card in the recess, two on the table and a filled card box."""
    prints = {}
    for name, draw in CARDS.items():
        path = Path(folder) / f"{name}.png"
        draw().save(path)
        prints[name] = picture(name, path)

    card = make_card()
    recess_z = sc.H - sc.CARD_RECESS + CARD_T / 2 + 0.05
    add_part("card_playing", card, prints["moon_boat"], (0, sc.CARD_Y, recess_z))
    floor = TABLE_Z + CARD_T / 2
    add_part("card_table", card, prints["fox_forest"], (136, -46, floor + 0.05), (0, 0, 24))

    # Card box to the right behind the cube, the cards tilted to the front.
    x, y, turn = 172, 62, -4
    pla = printed("pla", CARD_BOX_COLOR, 0.45, subsurface=0.05)
    box = add_part("card_box", card_box.make_box(), pla, (x, y, TABLE_Z), (0, 0, turn))
    steel = bpy.data.materials["steel"]
    magnet = Cylinder(4, 2)
    for mx, my in card_box.MAGNETS:
        add_part("magnet", magnet, steel, (mx, my, card_box.BOX_H - 1.2), parent=box)
    order = ["rocket_trip", "fox_forest", "moon_boat"]
    for i in range(18):
        row = card_box.IN_Y / 2 - 3 - i * 1.25
        add_part(
            f"card_{i}",
            card,
            prints[order[(17 - i) % 3]],
            (0, row, card_box.FLOOR + CARD_H / 2 + 0.3),
            (90, 0, 0),
            parent=box,
        )


# --- Scene -------------------------------------------------------------------
def look_at(obj, target):
    direction = Vector(target) * MM - obj.location
    obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def add_light(name, location, target, size, power, color):
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "DISK"
    data.size = size * MM
    data.energy = power
    data.color = linear(color)[:3]
    light = bpy.data.objects.new(name, data)
    light.location = Vector(location) * MM
    look_at(light, target)
    bpy.context.collection.objects.link(light)


def add_room():
    """Wooden table, dark wall and a string of lights far out of focus."""
    # Turned to face the camera, so the table edge runs level in the picture.
    room = bpy.data.objects.new("room", None)
    room.rotation_euler.z = math.atan2(CAMERA[0] - TARGET[0], TARGET[1] - CAMERA[1])
    bpy.context.collection.objects.link(room)

    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, -0.45, TABLE_Z * MM))
    table = bpy.context.object
    table.parent = room
    table.scale = (4, 1.5, 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    table.data.materials.append(wood())

    bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 2.6, 0), rotation=(math.pi / 2, 0, 0))
    bpy.context.object.parent = room
    bpy.context.object.data.materials.append(material("wall", "#2b3866", 0.9))

    rng = random.Random(11)
    for i in range(46):
        strand, step = divmod(i, 23)
        x = -1.3 + step * 0.11 + rng.uniform(-0.04, 0.04)
        sag = 0.05 * math.cos((x + strand * 0.5) * 3.2)
        z = -0.62 - strand * 0.15 + sag + rng.uniform(-0.03, 0.03)
        bpy.ops.mesh.primitive_uv_sphere_add(
            radius=0.009, location=(x, 2.2, z), segments=12, ring_count=8
        )
        bpy.context.object.parent = room
        mat = material("bulb", "#ffffff", 0.5)
        bsdf = mat.node_tree.nodes["Principled BSDF"]
        bsdf.inputs["Emission Color"].default_value = linear(rng.choice(["#ffb45e", "#ffc77d", "#ff9f4a"]))
        bsdf.inputs["Emission Strength"].default_value = rng.uniform(25, 60)
        bpy.context.object.data.materials.append(mat)

    world = bpy.data.worlds.new("world")
    world.use_nodes = True
    background = world.node_tree.nodes["Background"]
    background.inputs["Color"].default_value = linear("#6f83c4")
    background.inputs["Strength"].default_value = 0.22
    bpy.context.scene.world = world

    add_light("key", (-420, -520, 620), (0, 0, 70), 380, 14, "#ffe6c8")
    add_light("fill", (620, -480, 260), (40, 0, 60), 500, 2.0, "#dfe6ff")
    add_light("rim", (330, 520, 480), (0, 0, 90), 260, 11, "#ffd0a0")
    add_light("top", (-300, 760, 720), (0, 0, 130), 300, 2.6, "#fff1e0")
    add_light("wall", (-300, 1300, 300), (-500, 2600, -700), 400, 17, "#93a0ee")


def add_camera():
    data = bpy.data.cameras.new("camera")
    data.lens = 73
    data.clip_start = 0.01
    data.dof.use_dof = True
    data.dof.aperture_fstop = 8
    camera = bpy.data.objects.new("camera", data)
    camera.location = Vector(CAMERA) * MM
    look_at(camera, TARGET)
    # Sharp on the front edge of the card and the grille.
    data.dof.focus_distance = (camera.location - Vector((10, -50, 100)) * MM).length
    bpy.context.collection.objects.link(camera)
    bpy.context.scene.camera = camera


def render(path, draft):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 24 if draft else 112
    scene.cycles.use_denoising = True
    scene.cycles.sample_clamp_indirect = 6
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 50 if draft else 100
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Punchy"
    scene.view_settings.exposure = 0.45
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 92
    scene.render.use_stamp = False
    path.parent.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--draft", action="store_true", help="half size and few samples")
    draft = parser.parse_args().draft

    bpy.ops.wm.read_factory_settings(use_empty=True)
    add_box()
    add_room()
    add_camera()
    with tempfile.TemporaryDirectory() as folder:
        add_cards(folder)
        out = ROOT / ("cad/out/render-draft.jpg" if draft else "docs/img/storycube.jpg")
        render(out, draft)
    print(f"render: {out}")


if __name__ == "__main__":
    main()
