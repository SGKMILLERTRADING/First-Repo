"""
test_werewolf_mock.py — offline test for Werewolf_Builder.py
============================================================

Runs the builder against a strict stand-in for Blender's API so mistakes
surface here instead of in your Blender session. Mock-bpy is not Blender:
this proves the code is internally consistent and the proportions are
plausible. It cannot prove the wolf looks good.

    python3 test_werewolf_mock.py

Requires only the standard library. Exits 0 when every check passes.
"""

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BUILDER = os.path.join(HERE, "Werewolf_Builder.py")


def main():
    if not os.path.exists(BUILDER):
        print("builder not found at %s" % BUILDER)
        return 2

    try:
        import mockbpy  # noqa: F401  installs bpy/bmesh/mathutils
    except ImportError:
        print("mockbpy.py must sit beside this test")
        return 2

    bpy = sys.modules["bpy"]

    spec = importlib.util.spec_from_file_location("wolf_builder", BUILDER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    body = mod.build()

    col = bpy.data.collections.get("Werewolf")
    objs = [o.name for o in col.objects] if col else []

    checks = {
        "collection created": col is not None,
        "body object exists": body is not None,
        "claws built": "Werewolf_Claws" in objs,
        "teeth built": "Werewolf_Teeth" in objs,
        "both eyes built": ("Werewolf_Eye_L" in objs
                            and "Werewolf_Eye_R" in objs),
        "camera built": "Werewolf_Camera" in objs,
        "ground built": "Werewolf_Ground" in objs,
        "three lights built": all(n in objs for n in
                                  ("Werewolf_Key", "Werewolf_Fill",
                                   "Werewolf_Rim")),
        "four modifiers on body": len(body.modifiers.items) == 4,
        "fur modifier is a particle system": any(
            m.type == 'PARTICLE_SYSTEM' for m in body.modifiers),
        "remesh is voxel": any(
            m.type == 'REMESH' and m.mode == 'VOXEL'
            and m.voxel_size == mod.VOXEL_SIZE for m in body.modifiers),
        "smooth configured": any(
            m.type == 'SMOOTH' and m.iterations == mod.SMOOTH_REPEAT
            for m in body.modifiers),
        "displace configured": any(
            m.type == 'DISPLACE' and m.strength == mod.SKIN_DISPLACE
            for m in body.modifiers),
        "particle system present": len(body.particle_systems) == 1,
        "fur is hair": body.particle_systems[0].settings.type == 'HAIR',
        "fur guide count": body.particle_systems[0].settings.count == mod.FUR_COUNT,
        "fur length": body.particle_systems[0].settings.hair_length == mod.FUR_LENGTH,
        "fur children enabled":
            body.particle_systems[0].settings.child_percent == 2,
        "fur length driven by vertex group":
            body.particle_systems[0].settings.vertex_group_length == "fur_length",
        "length vertex group created": "fur_length" in body.vertex_groups.created,
        "scene camera assigned": bpy.context.scene.camera is not None,
        "world assigned": bpy.context.scene.world is not None,
        "render engine set": bpy.context.scene.render.engine.startswith("BLENDER_"),
        "materials created": len(bpy.data.materials.d) >= 5,
        "body has geometry": len(body.data.vertices) > 1000,
        "sixteen claws": len(mod.claw_positions()) == 16,
    }

    verts = body.data.vertices
    if verts:
        zs = [v.co[2] for v in verts]
        xs = [v.co[0] for v in verts]
        ys = [v.co[1] for v in verts]
        height = max(zs) - min(zs)
        width = max(xs) - min(xs)
        depth = max(ys) - min(ys)
        checks["height in 1.8-2.4 m"] = 1.8 <= height <= 2.4
        checks["width in 0.7-1.6 m"] = 0.7 <= width <= 1.6
        checks["depth in 0.7-1.8 m"] = 0.7 <= depth <= 1.8
        print("")
        print("MEASURED  height %.3f   width %.3f   depth %.3f  (metres)"
              % (height, width, depth))
    else:
        checks["height in 1.8-2.4 m"] = False
        checks["width in 0.7-1.6 m"] = False
        checks["depth in 0.7-1.8 m"] = False

    print("")
    ok = 0
    for k, v in checks.items():
        print(("  PASS  " if v else "  FAIL  ") + k)
        ok += bool(v)

    print("")
    print("%d / %d checks passed" % (ok, len(checks)))
    print("ALL PASS" if ok == len(checks) else "*** FAILURES PRESENT ***")
    return 0 if ok == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
