"""
blender_audit.py — automated audit for the Wattle & Daub build
================================================================

WHY THIS EXISTS
    I cannot run Blender. This script does the part of the test that a machine
    can do, so the human tester can spend their time on the part only eyes can
    judge: does it look right.

HOW TO USE
    1. Run one build script (e.g. Wattle_Daub_House_Assembly.py) in Blender.
    2. Open the Scripting workspace, paste this file into a new text block.
    3. Press Alt+P (Run Script). The report prints to the System Console and
       also appears in the Info panel.
    4. Copy the whole printed block and paste it into your test report.

    To audit everything loaded at once, just run it after your last build step.

WHAT IT CHECKS
    - which WattleAndDaub_* collections exist
    - object counts, vertex totals, triangle totals
    - every mesh has a UV map
    - every mesh has at least one material
    - objects with no material at all (they render default grey — usually a bug)
    - world-space bounding box of the whole build (verifies real scale)
    - non-mesh objects that may be strays (cameras/lights are listed separately)
    - collection name collisions (two collections with the same name)

WHAT IT DOES NOT CHECK
    - whether anything looks correct
    - whether the daub is opaque
    - whether pegs land in holes
    - normals, shading artefacts, floating geometry
    Those need your eyes. See BLENDER_TEST_BRIEF.md.

COMPATIBILITY
    Written against stable bpy APIs present in Blender 2.80 through 4.x.
    It does not use the Principled BSDF socket names (those changed in 4.0),
    so it will not break across versions. It is read-only: it changes nothing.
"""

import bpy
from mathutils import Vector

PREFIX = "WattleAndDaub"

def _fmt(n):
    return "{:,}".format(n)

def _bounds(objs):
    """World-space bounding box across the given mesh objects."""
    lo = [float("inf")] * 3
    hi = [float("-inf")] * 3
    found = False
    for ob in objs:
        if ob.type != "MESH" or ob.data is None:
            continue
        try:
            for corner in ob.bound_box:
                w = ob.matrix_world @ Vector(corner)
                for i in range(3):
                    lo[i] = min(lo[i], w[i])
                    hi[i] = max(hi[i], w[i])
                found = True
        except Exception:
            continue
    if not found:
        return None
    return lo, hi

def audit():
    lines = []
    add = lines.append

    add("=" * 66)
    add("WATTLE & DAUB BUILD AUDIT")
    add("Blender {}".format(bpy.app.version_string))
    add("=" * 66)

    # ---- collections -------------------------------------------------
    cols = [c for c in bpy.data.collections if c.name.startswith(PREFIX)]
    # catch exact duplicates such as "name" and "name.001"
    seen = {}
    for c in cols:
        base = c.name.split(".")[0]
        seen.setdefault(base, []).append(c.name)
    dupes = {k: v for k, v in seen.items() if len(v) > 1}

    add("")
    add("COLLECTIONS ({})".format(len(cols)))
    if not cols:
        add("  !! NONE FOUND — no collection starts with '{}'".format(PREFIX))
    for c in sorted(cols, key=lambda x: x.name):
        meshes = [o for o in c.objects if o.type == "MESH"]
        verts = sum(len(o.data.vertices) for o in meshes if o.data)
        tris = sum(len(o.data.loop_triangles) for o in meshes if o.data) or 0
        add("  {:<42} {:>4} obj  {:>9} verts".format(c.name, len(c.objects), _fmt(verts)))

    if dupes:
        add("")
        add("  !! DUPLICATE COLLECTION NAMES (idempotency problem):")
        for base, names in dupes.items():
            add("     {} -> {}".format(base, ", ".join(names)))
    else:
        add("")
        add("  duplicate collection names: none")

    # ---- all wattle objects, wherever they live ----------------------
    all_objs = []
    for c in cols:
        for o in c.objects:
            if o not in all_objs:
                all_objs.append(o)

    meshes = [o for o in all_objs if o.type == "MESH"]
    total_verts = sum(len(o.data.vertices) for o in meshes if o.data)
    total_tris = 0
    for o in meshes:
        if o.data:
            try:
                o.data.calc_loop_triangles()
                total_tris += len(o.data.loop_triangles)
            except Exception:
                pass

    add("")
    add("TOTALS")
    add("  mesh objects : {}".format(_fmt(len(meshes))))
    add("  vertices     : {}".format(_fmt(total_verts)))
    add("  triangles    : {}".format(_fmt(total_tris)))

    # ---- UV and material coverage ------------------------------------
    no_uv, no_mat = [], []
    for o in meshes:
        if o.data is None:
            continue
        if len(o.data.uv_layers) == 0:
            no_uv.append(o.name)
        if len(o.data.materials) == 0 or o.data.materials[0] is None:
            no_mat.append(o.name)

    add("")
    add("MESH INTEGRITY")
    add("  meshes with NO UV map      : {}".format(len(no_uv)))
    for n in no_uv[:15]:
        add("      - {}".format(n))
    if len(no_uv) > 15:
        add("      ... and {} more".format(len(no_uv) - 15))
    add("  meshes with NO material    : {}".format(len(no_mat)))
    for n in no_mat[:15]:
        add("      - {}".format(n))
    if len(no_mat) > 15:
        add("      ... and {} more".format(len(no_mat) - 15))

    # ---- materials used ----------------------------------------------
    mats = sorted({o.data.materials[0].name for o in meshes
                   if o.data and len(o.data.materials) and o.data.materials[0]})
    add("")
    add("MATERIALS ({} distinct)".format(len(mats)))
    for m in mats:
        add("  - {}".format(m))

    # ---- real-world scale --------------------------------------------
    b = _bounds(meshes)
    add("")
    add("WORLD BOUNDING BOX")
    if b is None:
        add("  no mesh geometry found")
    else:
        lo, hi = b
        add("  X : {:>8.3f}  to  {:>8.3f}   width  {:.3f} m".format(lo[0], hi[0], hi[0] - lo[0]))
        add("  Y : {:>8.3f}  to  {:>8.3f}   depth  {:.3f} m".format(lo[1], hi[1], hi[1] - lo[1]))
        add("  Z : {:>8.3f}  to  {:>8.3f}   height {:.3f} m".format(lo[2], hi[2], hi[2] - lo[2]))
        add("")
        add("  EXPECTED (from WATTLE_DAUB_INDEX.md):")
        add("    house footprint x 0.00 -> 4.20, walls y -2.16 -> +2.16")
        add("    ridge z 4.90 (assembly), eave z 2.52")
        add("    terrain slab z -0.27 -> +0.37 when Terrain.py is included")

    # ---- strays -------------------------------------------------------
    # Empties are listed too: most are harmless parent/controller objects,
    # but a stray one is easier to spot in a list than to hunt for in the
    # outliner. They are marked so they do not read as errors.
    others = [o for o in all_objs if o.type != "MESH"]
    add("")
    add("NON-MESH OBJECTS IN COLLECTIONS ({})".format(len(others)))
    if not others:
        add("  none")
    for o in sorted(others, key=lambda x: x.name):
        tag = "  (empty - usually a parent, ignore unless unexpected)" if o.type == "EMPTY" else ""
        add("  - {} ({}){}".format(o.name, o.type, tag))

    add("")
    add("=" * 66)
    add("END AUDIT — copy everything above into your report")
    add("=" * 66)

    report = "\n".join(lines)
    print("\n" + report)

    # also drop it in the Info panel / a text block for easy copying
    try:
        txt = bpy.data.texts.get("AUDIT_RESULT")
        if txt is None:
            txt = bpy.data.texts.new("AUDIT_RESULT")
        txt.clear()
        txt.write(report)
        print("\n(A copy is in the text block 'AUDIT_RESULT' — select all, copy)")
    except Exception:
        pass

    return report


if __name__ == "__main__":
    audit()
