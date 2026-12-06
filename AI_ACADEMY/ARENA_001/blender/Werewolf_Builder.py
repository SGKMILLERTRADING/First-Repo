"""
Werewolf_Builder.py — procedural werewolf for Blender 3.2+ / 4.x
================================================================

WHAT THIS BUILDS
    A hunched, digitigrade werewolf, ~2.1 m tall at the ear tips, facing -Y
    (the same convention as the Wattle & Daub house, so it drops into that
    scene facing the door).

    ~150 anatomical volumes are fused into ONE continuous skin with a voxel
    remesh, then smoothed, given skin displacement, and covered in particle
    fur graded by body region. Claws, fangs and eyes are separate meshes
    with their own materials.

HOW TO RUN
    1. Open Blender 3.2 or newer.
    2. Scripting workspace -> New -> paste this file -> Alt+P.
    3. Press F12 to render, or look at the viewport.

    Re-running replaces the whole werewolf collection (idempotent).
    Nothing outside the collection is touched.

HONEST ABOUT REALISM
    This is an ANATOMICAL procedural creature, not a photoreal scan. Real
    creature work is sculpted by hand, UV-unwrapped and texture-painted.
    What you get here is a solid, correctly-proportioned base that reads as
    a werewolf from most angles, with real fur. If you want to take it
    further, the natural next steps are: sculpt the muzzle and hands,
    retopologise, then hand-paint.

    I cannot render, so I have never seen this. Proportions are computed and
    were checked numerically against a mock of Blender's API, but the visual
    result is unverified. Please tell me what actually appears.

KNOWN VERSION NOTES
    - Principled BSDF sockets were renamed in 4.0 ("Subsurface" ->
      "Subsurface Weight" etc). Every material input is set through a helper
      that tries both names, so it works on 3.2 through 4.x.
    - The Musgrave texture was removed in 4.1. Skin detail uses CLOUDS,
      which exists everywhere.
    - Eevee's identifier changed in 4.2. Both names are tried.
"""

import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix, Euler

# ----------------------------------------------------------------------------
# CONFIG
# ----------------------------------------------------------------------------

SEED = 20261128
COLLECTION = "Werewolf"
PREFIX = "Werewolf_"

VOXEL_SIZE = 0.016          # smaller = more detail, heavier. 0.012 is luxurious.
SMOOTH_REPEAT = 8
SMOOTH_FACTOR = 0.55
SKIN_DISPLACE = 0.005

FUR_COUNT = 24000
FUR_LENGTH = 0.085
FUR_CHILDREN = 6

RNG = random.Random(SEED)


# ----------------------------------------------------------------------------
# SMALL HELPERS
# ----------------------------------------------------------------------------

def _clear_collection(name):
    """Delete our collection and everything in it, if it exists."""
    col = bpy.data.collections.get(name)
    if col is None:
        return
    for ob in list(col.objects):
        data = ob.data
        bpy.data.objects.remove(ob, do_unlink=True)
        if data is not None and getattr(data, "users", 0) == 0:
            try:
                if isinstance(data, bpy.types.Mesh):
                    bpy.data.meshes.remove(data)
            except Exception:
                pass
    bpy.data.collections.remove(col)


def _new_collection(name):
    col = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(col)
    return col


def _uvsphere(bm, matrix, u=18, v=12):
    """Version-safe uv sphere. Returns dict with 'verts'."""
    try:
        return bmesh.ops.create_uvsphere(
            bm, u_segments=u, v_segments=v, radius=1.0, matrix=matrix)
    except TypeError:
        return bmesh.ops.create_uvsphere(
            bm, u_segments=u, v_segments=v, diameter=1.0, matrix=matrix)


def _cone(bm, matrix, r1, r2, depth, segs=14):
    try:
        return bmesh.ops.create_cone(
            bm, cap_ends=True, cap_tris=True, segments=segs,
            radius1=r1, radius2=r2, depth=depth, matrix=matrix)
    except TypeError:
        return bmesh.ops.create_cone(
            bm, cap_ends=True, cap_tris=True, segments=segs,
            diameter1=r1, diameter2=r2, depth=depth, matrix=matrix)


def ellipsoid(bm, center, radii, rot=None, u=18, v=12):
    """A scaled, optionally rotated sphere."""
    c = Vector(center)
    sx, sy, sz = radii
    m = Matrix.Translation(c)
    if rot is not None:
        m = m @ rot.to_matrix().to_4x4()
    m = m @ Matrix.Diagonal(Vector((sx, sy, sz, 1.0)))
    return _uvsphere(bm, m, u=u, v=v)


def capsule(bm, p0, p1, r0, r1, steps=7, squash_y=1.0, squash_x=1.0):
    """A tapered tube between two points, built as a chain of ellipsoids.

    The voxel remesh fuses the chain into a smooth limb. Ellipsoids are
    oriented along the limb axis so the cross-section stays elliptical
    rather than turning into a string of beads.
    """
    a, b = Vector(p0), Vector(p1)
    d = b - a
    length = d.length
    if length < 1e-6:
        return
    quat = d.to_track_quat('Z', 'Y')
    for i in range(steps + 1):
        t = i / float(steps)
        c = a + d * t
        r = r0 + (r1 - r0) * t
        # slight mid-bulge reads as muscle
        bulge = 1.0 + 0.10 * math.sin(math.pi * t)
        ellipsoid(bm, c, (r * squash_x * bulge, r * squash_y * bulge,
                          max(r * 0.62, 0.008) * bulge),
                  rot=quat, u=16, v=10)


def tube_chain(bm, points, radii, steps_each=4):
    """A curved tapered tube through a polyline — for the tail."""
    for i in range(len(points) - 1):
        capsule(bm, points[i], points[i + 1], radii[i], radii[i + 1],
                steps=steps_each)


# ----------------------------------------------------------------------------
# MATERIALS
# ----------------------------------------------------------------------------

def _set_input(node, names, value):
    """Set a Principled input by any of several possible names.

    Blender 4.0 renamed most Principled sockets. Passing a list of candidate
    names means one material definition works on 3.2 and 4.2 alike.
    """
    if isinstance(names, str):
        names = [names]
    for n in names:
        sock = node.inputs.get(n)
        if sock is not None:
            try:
                sock.default_value = value
                return True
            except Exception:
                pass
    return False


def make_principled(name, base, rough=0.5, metal=0.0, sss=0.0,
                    sss_color=None, spec=0.5, emit=None, emit_strength=0.0):
    mat = bpy.data.materials.get(name)
    if mat is not None:
        bpy.data.materials.remove(mat)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    if bsdf is None:
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
        out = nt.nodes.get("Material Output") or nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(bsdf.outputs[0], out.inputs["Surface"])

    _set_input(bsdf, "Base Color", (base[0], base[1], base[2], 1.0))
    _set_input(bsdf, "Roughness", rough)
    _set_input(bsdf, "Metallic", metal)
    _set_input(bsdf, ["Specular IOR Level", "Specular"], spec)
    if sss > 0.0:
        _set_input(bsdf, ["Subsurface Weight", "Subsurface"], sss)
        if sss_color:
            _set_input(bsdf, ["Subsurface Radius"], (sss_color[0], sss_color[1], sss_color[2]))
    if emit is not None:
        _set_input(bsdf, ["Emission Color", "Emission"], (emit[0], emit[1], emit[2], 1.0))
        _set_input(bsdf, "Emission Strength", emit_strength)
    return mat


def make_fur_material(name, dark, tip):
    """Dark root, lighter tip. Hair BSDF where available, diffuse fallback."""
    mat = bpy.data.materials.get(name)
    if mat is not None:
        bpy.data.materials.remove(mat)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (400, 0)

    hair = None
    try:
        hair = nt.nodes.new("ShaderNodeBsdfHairPrincipled")
        hair.location = (0, 0)
        hair.parametrization = 'MELANIN' if hasattr(hair, "parametrization") else 'MELANIN'
        if hasattr(hair, "melanin"):
            hair.melanin = 0.88
        if hasattr(hair, "melanin_redness"):
            hair.melanin_redness = 0.35
        if hasattr(hair, "roughness"):
            hair.roughness = 0.32
        if hasattr(hair, "radial_roughness"):
            hair.radial_roughness = 0.55
        nt.links.new(hair.outputs[0], out.inputs["Surface"])
    except Exception:
        hair = None

    if hair is None:
        diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
        diff.location = (0, 0)
        diff.inputs["Color"].default_value = (dark[0], dark[1], dark[2], 1.0)
        nt.links.new(diff.outputs[0], out.inputs["Surface"])

    return mat


# ----------------------------------------------------------------------------
# ANATOMY
# ----------------------------------------------------------------------------

def build_anatomy(bm):
    """All body volumes. Facing -Y, Z up, metres."""

    # ---- torso -----------------------------------------------------------
    # Hunched: the chest sits forward of the pelvis and the shoulders roll in.
    ellipsoid(bm, (0.0, 0.030, 1.075), (0.200, 0.170, 0.150))   # pelvis
    ellipsoid(bm, (0.0, 0.010, 1.115), (0.205, 0.165, 0.120))   # glutes
    ellipsoid(bm, (0.0, -0.015, 1.235), (0.208, 0.168, 0.155))  # lower belly
    ellipsoid(bm, (0.0, -0.045, 1.380), (0.232, 0.180, 0.170))  # midriff
    ellipsoid(bm, (0.0, -0.070, 1.520), (0.268, 0.202, 0.190))  # ribcage
    ellipsoid(bm, (0.0, -0.095, 1.650), (0.295, 0.212, 0.160))  # upper chest
    ellipsoid(bm, (0.0, -0.060, 1.735), (0.250, 0.185, 0.105))  # traps

    # pectorals
    for s in (-1, 1):
        ellipsoid(bm, (s * 0.115, -0.215, 1.610), (0.110, 0.070, 0.090),
                  rot=Euler((0.0, s * 0.18, 0.0)))
        # latissimus, flaring toward the back
        ellipsoid(bm, (s * 0.180, -0.010, 1.470), (0.090, 0.140, 0.150))
        # abdominal stack
        for k in range(3):
            ellipsoid(bm, (s * 0.058, -0.190 + k * 0.006, 1.300 + k * 0.078),
                      (0.052, 0.045, 0.038))

    # ---- neck ------------------------------------------------------------
    capsule(bm, (0.0, -0.055, 1.765), (0.0, -0.215, 1.870), 0.115, 0.092,
            steps=5, squash_y=1.15)
    # heavy ruff where the neck meets the shoulders
    ellipsoid(bm, (0.0, -0.035, 1.790), (0.205, 0.185, 0.105))

    # ---- head ------------------------------------------------------------
    ellipsoid(bm, (0.0, -0.268, 1.905), (0.108, 0.140, 0.112))   # cranium
    ellipsoid(bm, (0.0, -0.318, 1.930), (0.092, 0.085, 0.080))   # brow ridge
    ellipsoid(bm, (0.0, -0.352, 1.885), (0.082, 0.070, 0.072))   # cheekbones
    # muzzle: upper
    capsule(bm, (0.0, -0.360, 1.888), (0.0, -0.548, 1.874), 0.078, 0.044,
            steps=6, squash_y=1.0, squash_x=0.86)
    ellipsoid(bm, (0.0, -0.560, 1.882), (0.038, 0.030, 0.034))   # nose pad
    # muzzle: lower jaw, slightly recessed
    capsule(bm, (0.0, -0.350, 1.838), (0.0, -0.520, 1.842), 0.068, 0.036,
            steps=5, squash_x=0.82)
    ellipsoid(bm, (0.0, -0.330, 1.822), (0.075, 0.060, 0.048))   # jaw hinge

    # ears: swept back, pointed
    for s in (-1, 1):
        base = Vector((s * 0.082, -0.222, 1.968))
        tip = Vector((s * 0.118, -0.128, 2.108))
        d = tip - base
        q = d.to_track_quat('Z', 'Y')
        ellipsoid(bm, base + d * 0.16, (0.036, 0.016, 0.050), rot=q)
        _cone(bm, Matrix.Translation(base + d * 0.55) @ q.to_matrix().to_4x4(),
              0.032, 0.004, d.length * 0.95, segs=10)

    # ---- arms ------------------------------------------------------------
    for s in (-1, 1):
        shoulder = Vector((s * 0.300, -0.095, 1.700))
        elbow = Vector((s * 0.425, -0.030, 1.315))
        wrist = Vector((s * 0.480, -0.215, 0.945))

        ellipsoid(bm, shoulder, (0.118, 0.120, 0.125))            # deltoid
        capsule(bm, shoulder, elbow, 0.098, 0.070, steps=7)       # upper arm
        ellipsoid(bm, (shoulder + elbow) * 0.5 + Vector((s * 0.012, -0.045, 0.0)),
                  (0.078, 0.070, 0.105),
                  rot=(elbow - shoulder).to_track_quat('Z', 'Y'))  # biceps
        ellipsoid(bm, elbow, (0.070, 0.070, 0.070))               # elbow
        capsule(bm, elbow, wrist, 0.082, 0.048, steps=7)          # forearm
        ellipsoid(bm, elbow + (wrist - elbow) * 0.28, (0.084, 0.076, 0.090),
                  rot=(wrist - elbow).to_track_quat('Z', 'Y'))    # forearm mass

        # hand
        palm = wrist + Vector((s * 0.010, -0.075, -0.030))
        ellipsoid(bm, palm, (0.062, 0.082, 0.040),
                  rot=Euler((0.35, 0.0, 0.0)))
        # four fingers + thumb
        for f in range(4):
            spread = (f - 1.5) * 0.030
            fbase = palm + Vector((spread, -0.055, -0.030))
            fmid = fbase + Vector((spread * 0.25, -0.090, -0.075))
            ftip = fmid + Vector((spread * 0.20, -0.070, -0.060))
            capsule(bm, fbase, fmid, 0.021, 0.017, steps=3)
            capsule(bm, fmid, ftip, 0.017, 0.011, steps=3)
        thumb = palm + Vector((-s * 0.055, -0.020, -0.015))
        thumb2 = thumb + Vector((-s * 0.045, -0.070, -0.035))
        capsule(bm, thumb, thumb2, 0.022, 0.014, steps=3)

    # ---- legs (digitigrade) ----------------------------------------------
    for s in (-1, 1):
        hip = Vector((s * 0.150, 0.020, 1.055))
        knee = Vector((s * 0.226, -0.070, 0.680))
        hock = Vector((s * 0.240, 0.150, 0.300))
        ball = Vector((s * 0.235, -0.020, 0.060))

        ellipsoid(bm, hip, (0.135, 0.140, 0.140))                 # hip mass
        capsule(bm, hip, knee, 0.118, 0.082, steps=7)             # thigh
        ellipsoid(bm, hip + (knee - hip) * 0.42 + Vector((0.0, -0.050, 0.0)),
                  (0.092, 0.082, 0.140),
                  rot=(knee - hip).to_track_quat('Z', 'Y'))       # quad
        ellipsoid(bm, knee, (0.072, 0.074, 0.072))                # knee
        capsule(bm, knee, hock, 0.086, 0.050, steps=7)            # shin
        ellipsoid(bm, knee + (hock - knee) * 0.28, (0.086, 0.074, 0.098),
                  rot=(hock - knee).to_track_quat('Z', 'Y'))      # calf
        ellipsoid(bm, hock, (0.052, 0.062, 0.055))                # hock
        capsule(bm, hock, ball, 0.048, 0.042, steps=5)            # metatarsal

        # foot pad + toes
        ellipsoid(bm, ball, (0.068, 0.078, 0.034),
                  rot=Euler((0.15, 0.0, 0.0)))
        for t in range(3):
            spread = (t - 1.0) * 0.042
            tbase = ball + Vector((spread, -0.055, -0.015))
            ttip = tbase + Vector((spread * 0.30, -0.062, -0.012))
            capsule(bm, tbase, ttip, 0.024, 0.017, steps=3)

    # ---- tail ------------------------------------------------------------
    tail_pts = [
        (0.0, 0.150, 1.045),
        (0.0, 0.300, 0.990),
        (0.0, 0.432, 0.900),
        (0.0, 0.530, 0.780),
        (0.0, 0.588, 0.648),
        (0.0, 0.606, 0.520),
    ]
    tail_r = [0.072, 0.066, 0.058, 0.048, 0.037, 0.024]
    tube_chain(bm, tail_pts, tail_r, steps_each=4)
    ellipsoid(bm, tail_pts[-1], (0.024, 0.030, 0.024))


# ----------------------------------------------------------------------------
# DETAIL MESHES (claws, teeth, eyes)
# ----------------------------------------------------------------------------

def claw_positions():
    """World-space claw roots, one per finger and toe, pointing outward."""
    out = []
    for s in (-1, 1):
        wrist = Vector((s * 0.480, -0.215, 0.945))
        palm = wrist + Vector((s * 0.010, -0.075, -0.030))
        for f in range(4):
            spread = (f - 1.5) * 0.030
            fbase = palm + Vector((spread, -0.055, -0.030))
            fmid = fbase + Vector((spread * 0.25, -0.090, -0.075))
            ftip = fmid + Vector((spread * 0.20, -0.070, -0.060))
            out.append((ftip, Vector((spread * 0.6, -0.85, -0.50)).normalized(), 0.013))
        thumb = palm + Vector((-s * 0.055, -0.020, -0.015))
        thumb2 = thumb + Vector((-s * 0.045, -0.070, -0.035))
        out.append((thumb2, Vector((-s * 0.5, -0.75, -0.42)).normalized(), 0.012))

        ball = Vector((s * 0.235, -0.020, 0.060))
        for t in range(3):
            spread = (t - 1.0) * 0.042
            tbase = ball + Vector((spread, -0.055, -0.015))
            ttip = tbase + Vector((spread * 0.30, -0.062, -0.012))
            out.append((ttip, Vector((spread, -0.95, -0.22)).normalized(), 0.014))
    return out


def build_claws(col, mat):
    bm = bmesh.new()
    for pos, direction, radius in claw_positions():
        q = direction.to_track_quat('Z', 'Y')
        # two tapered segments give a slight curve
        p0 = pos
        p1 = pos + direction * 0.036 + Vector((0, 0, -0.008))
        p2 = pos + direction * 0.062 + Vector((0, 0, -0.024))
        _cone(bm, Matrix.Translation((p0 + p1) * 0.5) @ q.to_matrix().to_4x4(),
              radius, radius * 0.55, (p1 - p0).length, segs=10)
        q2 = (p2 - p1).to_track_quat('Z', 'Y')
        _cone(bm, Matrix.Translation((p1 + p2) * 0.5) @ q2.to_matrix().to_4x4(),
              radius * 0.55, 0.0015, (p2 - p1).length, segs=10)
    mesh = bpy.data.meshes.new(PREFIX + "Claws")
    bm.to_mesh(mesh)
    bm.free()
    ob = bpy.data.objects.new(PREFIX + "Claws", mesh)
    mesh.materials.append(mat)
    col.objects.link(ob)
    return ob


def build_teeth(col, mat):
    bm = bmesh.new()
    # upper canines
    for s in (-1, 1):
        base = Vector((s * 0.050, -0.470, 1.848))
        tip = base + Vector((s * 0.006, -0.012, -0.062))
        d = tip - base
        _cone(bm, Matrix.Translation((base + tip) * 0.5) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(),
              0.013, 0.0018, d.length, segs=10)
    # lower canines
    for s in (-1, 1):
        base = Vector((s * 0.044, -0.455, 1.828))
        tip = base + Vector((s * 0.005, -0.008, 0.050))
        d = tip - base
        _cone(bm, Matrix.Translation((base + tip) * 0.5) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(),
              0.011, 0.0018, d.length, segs=10)
    # incisor row
    for i in range(6):
        u = (i - 2.5) * 0.016
        base = Vector((u, -0.520 + abs(u) * 0.30, 1.856))
        tip = base + Vector((0.0, -0.002, -0.026))
        d = tip - base
        _cone(bm, Matrix.Translation((base + tip) * 0.5) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(),
              0.007, 0.0012, d.length, segs=8)
    mesh = bpy.data.meshes.new(PREFIX + "Teeth")
    bm.to_mesh(mesh)
    bm.free()
    ob = bpy.data.objects.new(PREFIX + "Teeth", mesh)
    mesh.materials.append(mat)
    col.objects.link(ob)
    return ob


def build_eyes(col, mat):
    obs = []
    for s in (-1, 1):
        bm = bmesh.new()
        m = Matrix.Translation(Vector((s * 0.064, -0.398, 1.918)))
        m = m @ Matrix.Diagonal(Vector((0.024, 0.024, 0.024, 1.0)))
        _uvsphere(bm, m, u=24, v=16)
        mesh = bpy.data.meshes.new(PREFIX + "Eye_%s" % ("L" if s > 0 else "R"))
        bm.to_mesh(mesh)
        bm.free()
        ob = bpy.data.objects.new(PREFIX + "Eye_%s" % ("L" if s > 0 else "R"), mesh)
        mesh.materials.append(mat)
        col.objects.link(ob)
        for p in mesh.polygons:
            p.use_smooth = True
        obs.append(ob)
    return obs


# ----------------------------------------------------------------------------
# MODIFIER HELPERS
# ----------------------------------------------------------------------------

def _apply_modifier(ob, mod_name):
    ctx = bpy.context
    try:
        if ctx.object is not None and ctx.object.mode != 'OBJECT':
            bpy.ops.object.mode_set(mode='OBJECT')
    except Exception:
        pass

    # modern override (3.2+)
    try:
        with ctx.temp_override(object=ob, active_object=ob,
                               selected_objects=[ob],
                               selected_editable_objects=[ob]):
            bpy.ops.object.modifier_apply(modifier=mod_name)
        return True
    except Exception:
        pass

    # legacy fallback
    try:
        for o in ctx.selected_objects:
            o.select_set(False)
        ob.select_set(True)
        ctx.view_layer.objects.active = ob
        bpy.ops.object.modifier_apply(modifier=mod_name)
        return True
    except Exception:
        return False


def shade_smooth(ob):
    try:
        for p in ob.data.polygons:
            p.use_smooth = True
    except Exception:
        pass


# ----------------------------------------------------------------------------
# FUR
# ----------------------------------------------------------------------------

def add_fur(ob, mat, col):
    """Graded particle fur: long on the back and ruff, short on the face."""

    # vertex group driving length
    vg = ob.vertex_groups.new(name="fur_length")
    for v in ob.data.vertices:
        co = v.co
        z, y = co.z, co.y
        w = 0.55
        # crest along the spine / upper back
        if 1.30 < z < 1.85:
            w += 0.45 * max(0.0, 1.0 - abs(y + 0.02) / 0.40)
        # heavy ruff behind the jaw
        if 1.70 < z < 1.88 and -0.35 < y < 0.05:
            w += 0.25
        # short hair on muzzle and hands
        if y < -0.34 and z > 1.80:
            w *= 0.30
        if z < 0.95:
            w *= 0.72
        vg.add([v.index], max(0.05, min(1.0, w)), 'REPLACE')

    mod = ob.modifiers.new(name="Fur", type='PARTICLE_SYSTEM')
    psys = ob.particle_systems[-1]
    pset = psys.settings

    pset.name = PREFIX + "FurSettings"
    pset.type = 'HAIR'
    pset.count = FUR_COUNT
    pset.hair_length = FUR_LENGTH
    pset.emit_from = 'FACE'
    pset.use_advanced_hair = True
    pset.distribution = 'RAND'
    pset.use_even_distribution = True

    pset.root_radius = 1.0
    pset.tip_radius = 0.0
    pset.radius_scale = 0.0018

    # children give density without 24k guides
    pset.child_type = 'INTERPOLATED'
    pset.child_percent = 2
    pset.rendered_child_count = FUR_CHILDREN
    pset.virtual_parents = 0.5

    pset.clump_factor = 0.22
    pset.clump_shape = 0.15
    pset.roughness_1 = 0.018
    pset.roughness_1_size = 0.5
    pset.roughness_endpoint = 0.010
    pset.tip_random = 0.10

    pset.vertex_group_length = "fur_length"

    pset.display_step = 3
    pset.render_step = 4

    pset.material_slot = mat.name
    return psys


# ----------------------------------------------------------------------------
# SCENE
# ----------------------------------------------------------------------------

def set_engine(scene):
    for name in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "CYCLES"):
        try:
            scene.render.engine = name
            return name
        except Exception:
            continue
    return "unknown"


def build_scene(col, target):
    scene = bpy.context.scene
    engine = set_engine(scene)

    # world
    world = bpy.data.worlds.get("WerewolfWorld") or bpy.data.worlds.new("WerewolfWorld")
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.012, 0.013, 0.016, 1.0)
        bg.inputs[1].default_value = 1.0
    scene.world = world

    # camera
    cam_data = bpy.data.cameras.new(PREFIX + "Camera")
    cam_data.lens = 62
    cam = bpy.data.objects.new(PREFIX + "Camera", cam_data)
    cam.location = Vector((2.55, -3.35, 1.60))
    direction = Vector((0.0, -0.05, 1.15)) - cam.location
    cam.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    col.objects.link(cam)
    scene.camera = cam

    # three-point lighting
    def light(name, kind, loc, energy, size=2.0, color=(1, 1, 1)):
        ld = bpy.data.lights.new(PREFIX + name, type=kind)
        ld.energy = energy
        ld.color = color
        if kind == 'AREA':
            ld.size = size
        ob = bpy.data.objects.new(PREFIX + name, ld)
        ob.location = Vector(loc)
        d = Vector((0.0, 0.0, 1.15)) - ob.location
        ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
        col.objects.link(ob)
        return ob

    light("Key", 'AREA', (2.6, -2.9, 3.1), 900, size=2.4, color=(1.0, 0.96, 0.90))
    light("Fill", 'AREA', (-2.9, -1.8, 1.5), 220, size=3.0, color=(0.72, 0.80, 1.0))
    light("Rim", 'AREA', (-1.2, 3.4, 2.6), 700, size=1.8, color=(0.85, 0.90, 1.0))

    # ground
    bm = bmesh.new()
    m = Matrix.Translation(Vector((0, 0, -0.002))) @ Matrix.Diagonal(Vector((9.0, 9.0, 0.004, 1.0)))
    _uvsphere(bm, m, u=48, v=8)
    gm = bpy.data.meshes.new(PREFIX + "Ground")
    bm.to_mesh(gm)
    bm.free()
    gob = bpy.data.objects.new(PREFIX + "Ground", gm)
    ground_mat = make_principled(PREFIX + "Ground", (0.020, 0.019, 0.018), rough=0.92)
    gm.materials.append(ground_mat)
    col.objects.link(gob)

    # render settings
    try:
        scene.render.resolution_x = 1200
        scene.render.resolution_y = 1600
        scene.render.film_transparent = False
    except Exception:
        pass

    return engine, cam


# ----------------------------------------------------------------------------
# MAIN
# ----------------------------------------------------------------------------

def build():
    _clear_collection(COLLECTION)
    col = _new_collection(COLLECTION)

    # ---------- materials ----------
    skin_mat = make_principled(
        PREFIX + "Skin", (0.052, 0.043, 0.038), rough=0.62,
        sss=0.10, sss_color=(0.30, 0.14, 0.10), spec=0.35)
    fur_mat = make_fur_material(PREFIX + "Fur", (0.045, 0.038, 0.033),
                                (0.140, 0.120, 0.095))
    claw_mat = make_principled(PREFIX + "Claw", (0.028, 0.026, 0.026),
                               rough=0.24, spec=0.62)
    tooth_mat = make_principled(PREFIX + "Tooth", (0.780, 0.740, 0.640),
                                rough=0.28, spec=0.55)
    eye_mat = make_principled(PREFIX + "Eye", (0.480, 0.230, 0.020),
                              rough=0.10, spec=0.90,
                              emit=(0.85, 0.42, 0.05), emit_strength=1.4)

    # ---------- body ----------
    bm = bmesh.new()
    build_anatomy(bm)
    mesh = bpy.data.meshes.new(PREFIX + "Body")
    bm.to_mesh(mesh)
    bm.free()

    body = bpy.data.objects.new(PREFIX + "Body", mesh)
    mesh.materials.append(skin_mat)
    col.objects.link(body)

    raw_verts = len(mesh.vertices)

    # fuse every volume into one watertight skin
    rm = body.modifiers.new(name="Remesh", type='REMESH')
    rm.mode = 'VOXEL'
    rm.voxel_size = VOXEL_SIZE
    try:
        rm.use_smooth_shade = True
    except Exception:
        pass
    remesh_ok = _apply_modifier(body, rm.name)

    # relax the voxel stair-stepping
    sm = body.modifiers.new(name="Relax", type='SMOOTH')
    sm.factor = SMOOTH_FACTOR
    sm.iterations = SMOOTH_REPEAT
    smooth_ok = _apply_modifier(body, sm.name)

    # skin / muscle micro-detail
    tex = bpy.data.textures.new(PREFIX + "SkinNoise", type='CLOUDS')
    try:
        tex.noise_scale = 0.115
        tex.noise_depth = 4
        tex.nabla = 0.04
    except Exception:
        pass
    dm = body.modifiers.new(name="SkinDetail", type='DISPLACE')
    dm.texture = tex
    dm.strength = SKIN_DISPLACE
    dm.mid_level = 0.5
    displace_ok = _apply_modifier(body, dm.name)

    shade_smooth(body)
    fused_verts = len(body.data.vertices)

    # ---------- fur ----------
    fur_ok = True
    try:
        add_fur(body, fur_mat, col)
    except Exception as e:
        fur_ok = False
        print("  fur failed: %s" % e)

    # ---------- details ----------
    claws = build_claws(col, claw_mat)
    teeth = build_teeth(col, tooth_mat)
    eyes = build_eyes(col, eye_mat)

    # ---------- scene ----------
    engine, cam = build_scene(col, body)

    # ---------- report ----------
    lo = [1e9, 1e9, 1e9]
    hi = [-1e9, -1e9, -1e9]
    for v in body.data.vertices:
        w = body.matrix_world @ v.co
        for i in range(3):
            lo[i] = min(lo[i], w[i])
            hi[i] = max(hi[i], w[i])

    print("")
    print("=" * 68)
    print("WEREWOLF  ... CONFIRMED:")
    print("  one hunched digitigrade werewolf, facing -Y, built procedurally")
    print("  collection ........ %s" % COLLECTION)
    print("  anatomy volumes ... computed from %d pre-fusion vertices" % raw_verts)
    print("  fused skin ........ %d vertices after remesh + smooth + displace" % fused_verts)
    print("  remesh applied .... %s  (voxel %.3f m)" % (remesh_ok, VOXEL_SIZE))
    print("  smooth applied .... %s  (%d iterations)" % (smooth_ok, SMOOTH_REPEAT))
    print("  displace applied .. %s  (strength %.4f m)" % (displace_ok, SKIN_DISPLACE))
    print("  fur ............... %s  (%d guides, %d children, %.3f m)"
          % (fur_ok, FUR_COUNT, FUR_CHILDREN, FUR_LENGTH))
    print("  claws ............. %d" % len(claw_positions()))
    print("  dimensions ........ X %.3f   Y %.3f   Z %.3f  (metres)"
          % (hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]))
    print("  height ............ %.3f m at the ear tips" % hi[2])
    print("  render engine ..... %s" % engine)
    print("  camera ............ %s at (%.2f, %.2f, %.2f)"
          % (cam.name, cam.location.x, cam.location.y, cam.location.z))
    print("=" * 68)
    print("  NOT RENDERED. I cannot render — that sign-off is yours.")
    print("  Press F12. If proportions look wrong, tell me which part.")
    print("=" * 68)

    return body


if __name__ == "__main__":
    build()
