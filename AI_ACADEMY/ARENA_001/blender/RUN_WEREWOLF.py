"""
RUN_WEREWOLF.py — one-click build for Blender 5.x
=================================================

Paste this whole file into Blender's Text Editor and press Alt+P.
It will:
  1. load WerewolfCine.py  (must sit beside this file, or be pasted below)
  2. build the character
  3. set up lighting, world and six inspection cameras
  4. save a .blend you can open and inspect
  5. render inspection views next to that .blend

WHERE TO PUT THE FILES
    Put WerewolfCine.py, render_preview.py and this file in the SAME folder.
    Then edit SCRIPT_DIR below to point at that folder.

If you only want the model without renders, set DO_RENDER = False.
"""

import bpy
import os
import sys
import importlib.util

# ---------------------------------------------------------------------------
# EDIT THIS to the folder holding WerewolfCine.py and render_preview.py
SCRIPT_DIR = os.path.join(os.path.expanduser("~"), "WerewolfCine")
# ---------------------------------------------------------------------------

OUT_BLEND = os.path.join(SCRIPT_DIR, "WerewolfCine.blend")
OUT_RENDER = os.path.join(SCRIPT_DIR, "renders")

DO_RENDER = True
DO_SAVE_BLEND = True

RENDER_SAMPLES = 48
RENDER_W = 760
RENDER_H = 1000


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    if not os.path.isdir(SCRIPT_DIR):
        raise RuntimeError(
            "SCRIPT_DIR does not exist: %s\n"
            "Edit SCRIPT_DIR at the top of this file." % SCRIPT_DIR)

    builder_path = os.path.join(SCRIPT_DIR, "WerewolfCine.py")
    render_path = os.path.join(SCRIPT_DIR, "render_preview.py")

    for p in (builder_path, render_path):
        if not os.path.exists(p):
            raise RuntimeError(
                "Missing required file:\n  %s\n"
                "All three files must sit in the same folder." % p)

    print("=" * 70)
    print("WEREWOLF — one-click build")
    print("  Blender:", bpy.app.version_string)
    print("  folder :", SCRIPT_DIR)
    print("=" * 70)

    # start from an empty scene so nothing from a previous run interferes
    bpy.ops.wm.read_factory_settings(use_empty=True)

    builder = _load("werewolf_cine", builder_path)
    col, objs, report = builder.build_all()

    print("\nBUILD OK")
    for k, v in report.items():
        print("   %-18s %s" % (k, v))

    renderer = _load("render_preview", render_path)

    # lighting + world + cameras, whether or not we render
    renderer.clear_scene_keep_ours()
    scene = bpy.context.scene
    renderer.setup_world(scene)
    renderer.setup_lights()
    cam = renderer.make_camera(scene)

    if DO_SAVE_BLEND:
        bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
        ok = os.path.exists(OUT_BLEND)
        print("\nSAVED .blend:", OUT_BLEND, "OK" if ok else "FAILED",
              os.path.getsize(OUT_BLEND) if ok else 0, "bytes")

    if DO_RENDER:
        renderer.OUT = OUT_RENDER
        os.makedirs(OUT_RENDER, exist_ok=True)
        views = [
            ("01_front", (0.0, -4.30, 1.35), (0.0, -0.10, 1.32)),
            ("02_three_quarter", (3.00, -3.20, 1.60), (0.0, -0.05, 1.30)),
            ("03_side", (4.25, 0.00, 1.35), (0.0, 0.00, 1.30)),
            ("04_rear", (0.0, 4.15, 1.35), (0.0, 0.05, 1.30)),
        ]
        for nm, pos, tgt in views:
            renderer.aim(cam, pos, tgt)
            renderer.render(scene, os.path.join(OUT_RENDER, nm + ".png"),
                            samples=RENDER_SAMPLES, w=RENDER_W, h=RENDER_H)

        head_views = [
            ("05_head_front", (0.0, -1.05, 2.35), (0.0, -0.28, 2.34)),
            ("06_head_three_quarter", (0.70, -0.80, 2.40), (0.0, -0.25, 2.33)),
            ("07_head_side", (1.10, -0.22, 2.35), (0.0, -0.25, 2.33)),
            ("08_mouth_open", (0.55, -1.00, 2.28), (0.0, -0.30, 2.30)),
        ]
        for nm, pos, tgt in head_views:
            renderer.aim(cam, pos, tgt)
            renderer.render(scene, os.path.join(OUT_RENDER, nm + ".png"),
                            samples=RENDER_SAMPLES + 16, w=820, h=820)

    print("\n" + "=" * 70)
    print("DONE. Open this in Blender to inspect:")
    print("   ", OUT_BLEND)
    if DO_RENDER:
        print("Renders in:", OUT_RENDER)
    print("=" * 70)


if __name__ == "__main__":
    main()
