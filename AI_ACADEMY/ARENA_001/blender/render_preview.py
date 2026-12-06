"""Render inspection views of whatever WerewolfCine built.

    python3 render_preview.py [outdir]
"""
import bpy
import math
import os
import sys
from mathutils import Vector

OUT = sys.argv[-1] if len(sys.argv) > 1 and not sys.argv[-1].startswith("-") \
    else "/tmp/wolfrender"


def clear_scene_keep_ours():
    """Keep only the WerewolfCine objects, delete everything else."""
    keep = set()
    col = bpy.data.collections.get("WerewolfCine")
    if col:
        for ob in col.objects:
            keep.add(ob.name)
    for ob in list(bpy.data.objects):
        if ob.name not in keep:
            bpy.data.objects.remove(ob, do_unlink=True)


def setup_world(scene):
    w = bpy.data.worlds.get("WolfWorld")
    if w is None:
        w = bpy.data.worlds.new("WolfWorld")
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.020, 0.021, 0.024, 1.0)
        bg.inputs[1].default_value = 1.0
    scene.world = w


def add_light(name, kind, loc, energy, size=3.0, color=(1, 1, 1),
              target=Vector((0, 0, 1.3))):
    ld = bpy.data.lights.new(name, type=kind)
    ld.energy = energy
    ld.color = color
    if kind == 'AREA':
        ld.size = size
    ob = bpy.data.objects.new(name, ld)
    bpy.context.scene.collection.objects.link(ob)
    ob.location = Vector(loc)
    d = target - ob.location
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return ob


def setup_lights():
    add_light("Key", 'AREA', (2.8, -3.4, 3.4), 1400, size=2.6,
              color=(1.0, 0.95, 0.88))
    add_light("Fill", 'AREA', (-3.2, -2.2, 1.7), 420, size=3.4,
              color=(0.62, 0.72, 1.0))
    add_light("Rim", 'AREA', (-1.4, 3.2, 2.9), 1100, size=2.0,
              color=(0.80, 0.88, 1.0))
    add_light("Under", 'AREA', (0.0, -0.6, 0.10), 90, size=1.6,
              color=(1.0, 0.72, 0.55), target=Vector((0, 0, 1.6)))


def make_camera(scene):
    cd = bpy.data.cameras.new("InspectCam")
    cd.lens = 62
    cam = bpy.data.objects.new("InspectCam", cd)
    bpy.context.scene.collection.objects.link(cam)
    scene.camera = cam
    return cam


def aim(cam, pos, target):
    cam.location = Vector(pos)
    d = Vector(target) - cam.location
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


def render(scene, path, samples=48, w=720, h=960):
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = w
    scene.render.resolution_y = h
    scene.render.resolution_percentage = 100
    scene.render.filepath = path
    scene.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)
    ok = os.path.exists(path)
    print("  rendered %-42s %s %s bytes"
          % (os.path.basename(path), "OK" if ok else "FAIL",
             os.path.getsize(path) if ok else 0))


def main():
    os.makedirs(OUT, exist_ok=True)
    clear_scene_keep_ours()
    scene = bpy.context.scene
    setup_world(scene)
    setup_lights()
    cam = make_camera(scene)

    views = [
        ("01_front", (0.0, -4.10, 1.30), (0.0, -0.10, 1.28)),
        ("02_three_quarter", (2.85, -3.05, 1.55), (0.0, -0.05, 1.26)),
        ("03_side", (4.05, 0.00, 1.30), (0.0, 0.00, 1.26)),
        ("04_rear", (0.0, 3.95, 1.30), (0.0, 0.05, 1.26)),
    ]

    print("rendering %d views to %s" % (len(views), OUT))
    for name, pos, tgt in views:
        aim(cam, pos, tgt)
        render(scene, os.path.join(OUT, name + ".png"))

    # head close-ups matter more than anything
    head_views = [
        ("05_head_front", (0.0, -0.95, 1.945), (0.0, -0.25, 1.935)),
        ("06_head_three_quarter", (0.62, -0.72, 1.985), (0.0, -0.22, 1.930)),
        ("07_head_side", (0.98, -0.20, 1.945), (0.0, -0.22, 1.930)),
    ]
    for name, pos, tgt in head_views:
        aim(cam, pos, tgt)
        render(scene, os.path.join(OUT, name + ".png"), samples=64,
               w=800, h=800)

    print("done")


if __name__ == "__main__":
    main()
