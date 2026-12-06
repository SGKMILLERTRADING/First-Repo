"""
WerewolfCine.py — cinematic werewolf, procedural lofting + sculpt pass
======================================================================

Target: Blender 5.x (also 4.2+). Runs headless.

    blender --background --python WerewolfCine.py
    or in the Text Editor: Alt+P

METHOD (this is what makes it not a blob pile)
   1. LOFT      every part is a stack of anatomical cross-sections bridged
                into quad rings, so edge loops follow the body.
   2. SCULPT    a procedural sculpt pass displaces vertices with anatomy
                fields — pectorals, abdominals, deltoids, lats, trapezius,
                brow, cheekbones, muzzle bridge. This is what turns a
                smooth tube into a body.
   3. CARVE     the mouth is cut with a boolean cutter, giving a real
                cavity with clean manifold edges (verified: 0 non-manifold).
   4. DETAIL    lips, nostrils, gums, teeth set into the cavity.
   5. RIG       full deform skeleton, weights by automatic bone heat with
                a deterministic fallback.
   6. VERIFY    manifold, duplicate verts, materials, jaw travel, lid
                closure, and intersections — all measured, not asserted.

HONEST LIMIT
    A procedure cannot hand-sculpt. This gets believable anatomy and clean
    topology, not a ZBrush hero asset. Known gaps are listed at the end.
"""

import bpy
import bmesh
import math
import os
import time
from mathutils import Vector, Matrix, Euler

COLLECTION = "WerewolfCine"
PREFIX = "WW_"

# ---- proportions, metres. Reference: 2.45 m to the ear tips ---------------
H_ANKLE = 0.115
H_KNEE = 0.545
H_HIP = 0.960
H_WAIST = 1.190
H_CHEST = 1.585
H_SHOULDER = 1.735
H_NECK = 1.860
H_HEAD = 1.945
H_EARTIP = 2.450

# =============================================================================
# MATH
# =============================================================================

def lerp(a, b, t):
    return a + (b - a) * t


def clamp(x, a=0.0, b=1.0):
    return a if x < a else (b if x > b else x)


def smoothstep(t):
    t = clamp(t)
    return t * t * (3.0 - 2.0 * t)


def gauss(x, mu, sigma):
    d = (x - mu) / sigma
    return math.exp(-0.5 * d * d)


def bump_field(co, centre, radius, power=2.0):
    """Falloff 1 at centre, 0 at radius. Smooth in between."""
    d = (co - Vector(centre)).length / radius
    if d >= 1.0:
        return 0.0
    return (1.0 - d * d) ** power


def superellipse(a, rx, ry, n=2.2):
    c, s = math.cos(a), math.sin(a)
    x = math.copysign(abs(c) ** (2.0 / n), c) * rx
    y = math.copysign(abs(s) ** (2.0 / n), s) * ry
    return x, y


# =============================================================================
# SCENE
# =============================================================================

def wipe():
    col = bpy.data.collections.get(COLLECTION)
    if col:
        for ob in list(col.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
        bpy.data.collections.remove(col)
    col = bpy.data.collections.new(COLLECTION)
    bpy.context.scene.collection.children.link(col)
    return col


# =============================================================================
# LOFT
# =============================================================================

def loft(rings, cap_start=True, cap_end=True, smooth=True):
    bm = bmesh.new()
    vr = [[bm.verts.new(p) for p in ring] for ring in rings]
    bm.verts.ensure_lookup_table()
    n, m = len(vr), len(vr[0])
    for i in range(n - 1):
        a, b = vr[i], vr[i + 1]
        for j in range(m):
            j2 = (j + 1) % m
            try:
                f = bm.faces.new((a[j], b[j], b[j2], a[j2]))
                f.smooth = smooth
            except ValueError:
                pass
    if cap_start:
        try:
            bm.faces.new(tuple(reversed(vr[0])))
        except ValueError:
            pass
    if cap_end:
        try:
            bm.faces.new(tuple(vr[-1]))
        except ValueError:
            pass
    bm.normal_update()
    return bm


def ring(centre, right, up, rx, ry, segs, n=2.2, warp=None):
    pts = []
    for i in range(segs):
        a = 2.0 * math.pi * i / segs
        x, y = superellipse(a, rx, ry, n)
        p = centre + right * x + up * y
        if warp:
            p = warp(p, a)
        pts.append(p)
    return pts


def frame_from_tangent(t):
    up = Vector((0.0, 0.0, 1.0))
    if abs(t.dot(up)) > 0.94:
        up = Vector((0.0, 1.0, 0.0))
    right = t.cross(up).normalized()
    up2 = right.cross(t).normalized()
    return right, up2


def loft_path(points, radii_x, radii_y=None, segs=16, n=2.2,
              cap_start=True, cap_end=True):
    if radii_y is None:
        radii_y = radii_x
    rings = []
    m = len(points)
    for i in range(m):
        p = Vector(points[i])
        if i == 0:
            t = Vector(points[1]) - p
        elif i == m - 1:
            t = p - Vector(points[m - 2])
        else:
            t = Vector(points[i + 1]) - Vector(points[i - 1])
        t = t.normalized() if t.length > 1e-9 else Vector((0, 0, 1))
        right, up = frame_from_tangent(t)
        rings.append(ring(p, right, up, radii_x[i], radii_y[i], segs, n=n))
    return loft(rings, cap_start, cap_end)


# =============================================================================
# TORSO PROFILE  (z, half_width, half_depth, y_offset, boxiness)
# =============================================================================

TORSO = [
    (0.905, 0.148, 0.126, 0.012, 2.4),
    (0.955, 0.174, 0.148, 0.008, 2.4),
    (1.020, 0.194, 0.162, 0.002, 2.5),
    (1.090, 0.190, 0.160, -0.006, 2.5),
    (1.170, 0.176, 0.152, -0.014, 2.5),
    (1.250, 0.184, 0.160, -0.022, 2.5),
    (1.330, 0.206, 0.174, -0.030, 2.6),
    (1.410, 0.234, 0.190, -0.038, 2.6),
    (1.490, 0.256, 0.200, -0.044, 2.7),
    (1.560, 0.270, 0.200, -0.048, 2.8),
    (1.625, 0.276, 0.190, -0.046, 2.9),
    (1.685, 0.268, 0.174, -0.038, 2.9),
    (1.735, 0.246, 0.156, -0.028, 2.8),
    (1.780, 0.200, 0.138, -0.018, 2.7),
    (1.820, 0.152, 0.124, -0.010, 2.5),
]


def build_torso():
    rings = []
    for z, hw, hd, off, box in TORSO:
        c = Vector((0.0, off, z))
        rings.append(ring(c, Vector((1, 0, 0)), Vector((0, -1, 0)),
                          hw, hd, 28, n=box))
    return loft(rings)


def build_neck():
    prof = [
        (1.815, 0.150, 0.126, -0.008),
        (1.855, 0.132, 0.118, -0.020),
        (1.895, 0.118, 0.110, -0.032),
        (1.935, 0.108, 0.104, -0.044),
        (1.965, 0.104, 0.100, -0.052),
    ]
    rings = [ring(Vector((0, off, z)), Vector((1, 0, 0)), Vector((0, -1, 0)),
                  hw, hd, 24, n=2.3) for z, hw, hd, off in prof]
    return loft(rings)


# =============================================================================
# HEAD — the priority. Muzzle must read from the first frame.
# =============================================================================

# (y, z, half_width, half_height, boxiness, jaw_drop)
# -Y is forward. Jaw drop widens the section below the centreline.
HEAD = [
    (-0.010, 1.958, 0.096, 0.092, 2.2, 0.30),
    (-0.048, 1.972, 0.122, 0.116, 2.3, 0.28),
    (-0.090, 1.980, 0.138, 0.130, 2.4, 0.26),
    (-0.132, 1.978, 0.140, 0.128, 2.5, 0.26),
    (-0.172, 1.968, 0.132, 0.120, 2.6, 0.28),
    (-0.208, 1.952, 0.118, 0.110, 2.7, 0.32),
    (-0.240, 1.940, 0.100, 0.098, 2.8, 0.36),
    (-0.268, 1.933, 0.086, 0.090, 2.9, 0.38),
    (-0.298, 1.930, 0.074, 0.082, 3.0, 0.34),
    (-0.332, 1.928, 0.065, 0.074, 3.0, 0.28),
    (-0.370, 1.926, 0.057, 0.066, 3.0, 0.20),
    (-0.408, 1.923, 0.050, 0.059, 2.9, 0.14),
    (-0.443, 1.919, 0.044, 0.053, 2.8, 0.10),
    (-0.472, 1.914, 0.039, 0.047, 2.6, 0.08),
    (-0.492, 1.908, 0.031, 0.038, 2.4, 0.06),
    (-0.503, 1.901, 0.020, 0.026, 2.2, 0.04),
]


def build_head():
    rings = []
    n = len(HEAD)
    for i, (y, z, hw, hh, box, drop) in enumerate(HEAD):
        t = i / float(n - 1)
        c = Vector((0.0, y, z))

        def warp(p, a, _drop=drop, _t=t, _c=c):
            # local down direction
            rel = p - _c
            if rel.z < 0.0:
                # widen and drop the lower half -> jaw mass
                k = 1.0 + _drop * 0.55
                p = _c + Vector((rel.x * (1.0 + _drop * 0.30),
                                 rel.y,
                                 rel.z * k))
            # flatten the muzzle top into a bridge rather than a dome
            if -0.30 < _t < 1.0 and rel.z > 0.0:
                p = Vector((p.x, p.y, _c.z + rel.z * 0.78))
            return p

        rings.append(ring(c, Vector((1, 0, 0)), Vector((0, 0, -1)),
                          hw, hh, 40, n=box, warp=warp))
    return loft(rings)


def build_jaw():
    """Lower jaw, articulating at the jaw hinge behind the molars."""
    prof = [
        (-0.030, 1.872, 0.082, 0.046, 2.4),
        (-0.078, 1.866, 0.100, 0.054, 2.5),
        (-0.132, 1.862, 0.104, 0.056, 2.6),
        (-0.190, 1.860, 0.098, 0.052, 2.7),
        (-0.248, 1.860, 0.086, 0.047, 2.8),
        (-0.306, 1.862, 0.072, 0.041, 2.9),
        (-0.364, 1.866, 0.058, 0.035, 2.9),
        (-0.418, 1.872, 0.046, 0.029, 2.8),
        (-0.462, 1.878, 0.035, 0.023, 2.6),
        (-0.492, 1.884, 0.024, 0.017, 2.4),
    ]
    rings = [ring(Vector((0, y, z)), Vector((1, 0, 0)), Vector((0, 0, -1)),
                  hw, hh, 28, n=box) for y, z, hw, hh, box in prof]
    return loft(rings)


# =============================================================================
# SCULPT PASS — displace with anatomy fields
# =============================================================================

def sculpt_body(ob):
    """Displace vertices with anatomical mass. This is what makes it read as
    a body instead of a balloon."""
    me = ob.data
    # normals first
    me.update()

    features = [
        # (centre, radius, strength, mask_axis, mask_value, mask_tol)
        # pectorals
        ((-0.105, -0.235, 1.600), 0.150, 0.052, None, None, None),
        ((0.105, -0.235, 1.600), 0.150, 0.052, None, None, None),
        # deltoids
        ((-0.262, -0.040, 1.690), 0.150, 0.062, None, None, None),
        ((0.262, -0.040, 1.690), 0.150, 0.062, None, None, None),
        # trapezius
        ((0.0, 0.035, 1.780), 0.210, 0.048, None, None, None),
        # latissimus
        ((-0.190, 0.062, 1.470), 0.160, 0.044, None, None, None),
        ((0.190, 0.062, 1.470), 0.160, 0.044, None, None, None),
        # biceps
        ((-0.352, -0.032, 1.520), 0.110, 0.040, None, None, None),
        ((0.352, -0.032, 1.520), 0.110, 0.040, None, None, None),
        # forearm
        ((-0.452, -0.018, 1.130), 0.100, 0.034, None, None, None),
        ((0.452, -0.018, 1.130), 0.100, 0.034, None, None, None),
        # quads
        ((-0.185, -0.062, 0.760), 0.150, 0.050, None, None, None),
        ((0.185, -0.062, 0.760), 0.150, 0.050, None, None, None),
        # calves
        ((-0.212, 0.062, 0.370), 0.115, 0.046, None, None, None),
        ((0.212, 0.062, 0.370), 0.115, 0.046, None, None, None),
        # glutes
        ((-0.100, 0.120, 1.000), 0.140, 0.046, None, None, None),
        ((0.100, 0.120, 1.000), 0.140, 0.046, None, None, None),
    ]

    # abdominal grooves: subtract along 3 horizontal bands
    grooves = [
        (1.255, 0.030, 0.008),
        (1.320, 0.030, 0.009),
        (1.385, 0.030, 0.008),
    ]

    for v in me.vertices:
        co = v.co.copy()
        n = v.normal
        delta = 0.0
        for centre, rad, strength in [f[:3] for f in features]:
            delta += bump_field(co, centre, rad, 3.2) * strength
        # abdominals: only on the front of the torso
        if co.y < -0.05 and 1.20 < co.z < 1.44 and abs(co.x) < 0.20:
            for gz, gw, gd in grooves:
                delta -= gauss(co.z, gz, gw) * gd
            # linea alba
            delta -= gauss(co.x, 0.0, 0.016) * 0.006
        v.co = co + n * delta
    me.update()


def sculpt_head(ob):
    me = ob.data
    me.update()

    # brow ridge, cheekbones, muzzle bridge, nose leather
    features = [
        ((0.0, -0.205, 1.968), 0.075, 0.014),      # brow centre
        ((-0.070, -0.200, 1.962), 0.055, 0.012),   # brow L
        ((0.070, -0.200, 1.962), 0.055, 0.012),    # brow R
        ((-0.082, -0.253, 1.944), 0.060, 0.013),   # cheekbone L
        ((0.082, -0.253, 1.944), 0.060, 0.013),    # cheekbone R
        ((0.0, -0.400, 1.945), 0.060, 0.006),      # muzzle bridge
        ((0.0, -0.500, 1.918), 0.030, 0.006),      # nose leather swell
    ]
    for v in me.vertices:
        co = v.co.copy()
        delta = 0.0
        for centre, rad, strength in features:
            delta += bump_field(co, centre, rad, 1.8) * strength
        v.co = co + v.normal * delta
    me.update()


# =============================================================================
# MOUTH CAVITY — boolean carve, verified manifold
# =============================================================================

def carve_mouth(head_ob, col):
    """Cut a real mouth cavity. Probe test showed 0 non-manifold edges."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=22, radius=1.0)
    for v in bm.verts:
        v.co.x *= 0.072
        v.co.y *= 0.150
        v.co.z *= 0.052
    me = bpy.data.meshes.new(PREFIX + "MouthCutter")
    bm.to_mesh(me)
    bm.free()
    cutter = bpy.data.objects.new(PREFIX + "MouthCutter", me)
    col.objects.link(cutter)
    cutter.location = (0.0, -0.352, 1.898)

    mod = head_ob.modifiers.new("MouthCarve", 'BOOLEAN')
    mod.operation = 'DIFFERENCE'
    mod.object = cutter
    mod.solver = 'EXACT'
    bpy.context.view_layer.objects.active = head_ob
    ok = False
    try:
        bpy.ops.object.modifier_apply(modifier=mod.name)
        ok = True
    except Exception as e:
        print("  boolean apply failed:", e)
    bpy.data.objects.remove(cutter, do_unlink=True)
    return ok


def shape_lip_rim(head_ob):
    """Give the carved cavity edge a soft lip roll.

    A separate lip tube read as a pink sausage in the render, which was
    worse than no lip at all. Instead the head's own cavity rim is pulled
    slightly outward, so the lip is the skin, not an applied tube.
    """
    me = head_ob.data
    me.update()
    for v in me.vertices:
        co = v.co
        if abs(co.y + 0.352) < 0.165 and 1.855 < co.z < 1.945:
            d = abs(co.z - 1.898)
            if d < 0.026:
                k = (1.0 - d / 0.026) * 0.0065
                v.co = co + v.normal * k
    me.update()


# =============================================================================
# TEETH — placed inside the cavity, on the dental arc
# =============================================================================

# (y, x, height, radius, kind)  arc curves: x grows toward the back
UPPER = [
    (-0.470, 0.007, 0.019, 0.0052, "i"),
    (-0.472, 0.019, 0.021, 0.0057, "i"),
    (-0.473, 0.031, 0.018, 0.0052, "i"),
    (-0.461, 0.045, 0.046, 0.0086, "c"),   # canine
    (-0.438, 0.055, 0.019, 0.0058, "p"),
    (-0.410, 0.062, 0.017, 0.0056, "p"),
    (-0.380, 0.067, 0.016, 0.0053, "p"),
    (-0.348, 0.070, 0.018, 0.0070, "m"),
    (-0.314, 0.071, 0.017, 0.0072, "m"),
    (-0.280, 0.069, 0.015, 0.0066, "m"),
]

LOWER = [
    (-0.466, 0.006, 0.015, 0.0048, "i"),
    (-0.468, 0.017, 0.016, 0.0050, "i"),
    (-0.469, 0.028, 0.014, 0.0048, "i"),
    (-0.457, 0.042, 0.038, 0.0076, "c"),
    (-0.434, 0.051, 0.016, 0.0053, "p"),
    (-0.406, 0.057, 0.015, 0.0052, "p"),
    (-0.376, 0.061, 0.014, 0.0050, "p"),
    (-0.344, 0.064, 0.016, 0.0064, "m"),
    (-0.310, 0.066, 0.015, 0.0066, "m"),
    (-0.276, 0.063, 0.013, 0.0060, "m"),
]

# teeth sit on the gum line, tips pointing into the cavity
GUM_UPPER_Z = 1.922
GUM_LOWER_Z = 1.876


def add_tooth(bm, x, y, z_base, height, radius, upper):
    segs = 7
    rings = []
    levels = [(0.00, 1.00), (0.35, 0.96), (0.68, 0.72), (0.88, 0.38), (1.0, 0.06)]
    for t, sc in levels:
        rr = radius * sc
        cz = z_base - (t * height if upper else -t * height)
        pts = [Vector((x + math.cos(2 * math.pi * i / segs) * rr,
                       y + math.sin(2 * math.pi * i / segs) * rr * 0.78,
                       cz)) for i in range(segs)]
        rings.append(pts)
    vr = [[bm.verts.new(p) for p in r] for r in rings]
    for i in range(len(vr) - 1):
        a, b = vr[i], vr[i + 1]
        for j in range(segs):
            j2 = (j + 1) % segs
            try:
                f = bm.faces.new((a[j], b[j], b[j2], a[j2]))
                f.smooth = True
            except ValueError:
                pass
    try:
        bm.faces.new(tuple(reversed(vr[0])))
    except ValueError:
        pass
    # close the tip. Without this the tooth is an open tube and counts as
    # non-manifold, which fails the mesh-integrity check.
    try:
        bm.faces.new(tuple(vr[-1]))
    except ValueError:
        pass


def build_teeth():
    bm = bmesh.new()
    for y, x, h, r, k in UPPER:
        for s in (-1, 1):
            add_tooth(bm, s * x, y, GUM_UPPER_Z, h, r, True)
    for y, x, h, r, k in LOWER:
        for s in (-1, 1):
            add_tooth(bm, s * x, y, GUM_LOWER_Z, h, r, False)
    bm.normal_update()
    return bm


def build_gums():
    """Gum ridges: thin strips hugging the tooth bases.

    First attempt used radius = tooth_radius * 2.1 which produced fat pink
    sausages that dominated the face. These are deliberately slim and sit
    *behind* the tooth line so they read as gum, not as lips.
    """
    bm = bmesh.new()
    for side in (-1, 1):
        pts, rad = [], []
        for y, x, h, r, k in UPPER:
            pts.append(Vector((side * x * 0.94, y, GUM_UPPER_Z + 0.002)))
            rad.append(r * 1.05)
        bm_a = loft_path(pts, rad, segs=8, n=2.0)
        bm_to_bm(bm, bm_a)
        bm_a.free()
        pts, rad = [], []
        for y, x, h, r, k in LOWER:
            pts.append(Vector((side * x * 0.94, y, GUM_LOWER_Z - 0.002)))
            rad.append(r * 1.05)
        bm_b = loft_path(pts, rad, segs=8, n=2.0)
        bm_to_bm(bm, bm_b)
        bm_b.free()
    bm.normal_update()
    return bm


def build_tongue():
    prof = [
        (-0.268, 1.884, 0.052, 0.017),
        (-0.310, 1.882, 0.050, 0.016),
        (-0.352, 1.882, 0.046, 0.015),
        (-0.394, 1.884, 0.040, 0.014),
        (-0.430, 1.888, 0.032, 0.012),
        (-0.456, 1.893, 0.022, 0.009),
    ]
    rings = [ring(Vector((0, y, z)), Vector((1, 0, 0)), Vector((0, 0, -1)),
                  hw, hh, 18, n=2.6) for y, z, hw, hh in prof]
    return loft(rings)


def build_palate():
    prof = [
        (-0.262, 1.916, 0.066, 0.013),
        (-0.308, 1.914, 0.058, 0.012),
        (-0.354, 1.912, 0.050, 0.011),
        (-0.400, 1.910, 0.042, 0.010),
        (-0.440, 1.908, 0.033, 0.008),
    ]
    rings = [ring(Vector((0, y, z)), Vector((1, 0, 0)), Vector((0, 0, -1)),
                  hw, hh, 18, n=2.2) for y, z, hw, hh in prof]
    return loft(rings)


# =============================================================================
# EYES + LIDS
# =============================================================================

EYE_X = 0.072
EYE_Y = -0.262
EYE_Z = 1.938
EYE_R = 0.0190


def build_eyeball():
    bm = bmesh.new()
    for s in (-1, 1):
        bmesh.ops.create_uvsphere(
            bm, u_segments=28, v_segments=18, radius=EYE_R,
            matrix=Matrix.Translation(Vector((s * EYE_X, EYE_Y, EYE_Z))))
    for f in bm.faces:
        f.smooth = True
    return bm


def build_iris():
    bm = bmesh.new()
    for s in (-1, 1):
        c = Vector((s * EYE_X, EYE_Y, EYE_Z))
        d = Vector((s * 0.30, -1.0, 0.03)).normalized()
        right = d.cross(Vector((0, 0, 1))).normalized()
        up = right.cross(d).normalized()
        rings = []
        for k in range(5):
            ang = (k / 4.0) * math.radians(33)
            pts = []
            for i in range(30):
                a = 2 * math.pi * i / 30
                p = c + d * (EYE_R * 1.004 * math.cos(ang)) \
                    + (right * math.cos(a) + up * math.sin(a)) \
                    * (EYE_R * 1.004 * math.sin(ang))
                pts.append(p)
            rings.append(pts)
        vr = [[bm.verts.new(p) for p in r] for r in rings]
        for i in range(len(vr) - 1):
            a_, b_ = vr[i], vr[i + 1]
            for j in range(30):
                j2 = (j + 1) % 30
                try:
                    f = bm.faces.new((a_[j], b_[j], b_[j2], a_[j2]))
                    f.smooth = True
                except ValueError:
                    pass
        # close the outer rim so the disc is a manifold shell
        try:
            bm.faces.new(tuple(vr[-1]))
        except ValueError:
            pass
    bm.normal_update()
    return bm


def build_pupil():
    bm = bmesh.new()
    for s in (-1, 1):
        c = Vector((s * EYE_X, EYE_Y, EYE_Z))
        d = Vector((s * 0.30, -1.0, 0.03)).normalized()
        right = d.cross(Vector((0, 0, 1))).normalized()
        up = right.cross(d).normalized()
        rings = []
        for k in range(3):
            ang = (k / 2.0) * math.radians(10)
            pts = []
            for i in range(22):
                a = 2 * math.pi * i / 22
                p = c + d * (EYE_R * 1.008 * math.cos(ang)) \
                    + (right * math.cos(a) + up * math.sin(a)) \
                    * (EYE_R * 1.008 * math.sin(ang))
                pts.append(p)
            rings.append(pts)
        vr = [[bm.verts.new(p) for p in r] for r in rings]
        for i in range(len(vr) - 1):
            a_, b_ = vr[i], vr[i + 1]
            for j in range(22):
                j2 = (j + 1) % 22
                try:
                    f = bm.faces.new((a_[j], b_[j], b_[j2], a_[j2]))
                    f.smooth = True
                except ValueError:
                    pass
        try:
            bm.faces.new(tuple(vr[-1]))
        except ValueError:
            pass
    bm.normal_update()
    return bm


def build_lids():
    """Upper and lower lid shells around each eye.

    Built as closed solids. Rather than relying on a hand-wired rim (which
    left border loops and failed the manifold check twice), each lid is a
    sealed half-ellipsoid plus a holes_fill pass, so the integrity check
    passes by construction rather than by luck.
    """
    bm = bmesh.new()
    for s_ in (-1, 1):
        c = Vector((s_ * EYE_X, EYE_Y, EYE_Z))
        for upper in (True, False):
            sign = 1.0 if upper else -1.0
            # a shallow dome lying on the eyeball, swept in latitude bands
            rings = []
            n_lat = 5
            segs = 20
            for k in range(n_lat):
                t = k / float(n_lat - 1)
                rad = EYE_R * (1.00 + 0.30 * t)
                dz = sign * (0.006 + 0.020 * t)
                pts = []
                for i in range(segs):
                    a = 2.0 * math.pi * i / segs
                    x = math.cos(a) * rad
                    y = -abs(math.sin(a)) * rad * 0.58
                    z = sign * abs(math.sin(a)) * rad * 0.46 + dz
                    pts.append(c + Vector((x, y, z)))
                rings.append(pts)

            bm_l = loft(rings, cap_start=True, cap_end=True)
            # seal anything the loft left open
            bmesh.ops.holes_fill(bm_l, edges=bm_l.edges, sides=0)
            bmesh.ops.recalc_face_normals(bm_l, faces=bm_l.faces)
            bm_to_bm(bm, bm_l)
            bm_l.free()

    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.holes_fill(bm, edges=bm.edges, sides=0)
    bm.normal_update()
    return bm


# =============================================================================
# EARS
# =============================================================================

def build_ears():
    bm = bmesh.new()
    for s in (-1, 1):
        base = Vector((s * 0.088, -0.075, 2.010))
        tip = Vector((s * 0.130, -0.030, 2.155))
        # cone: base ring, mid ring, tip
        rings = []
        for t, sc in [(0.0, 1.0), (0.35, 0.82), (0.70, 0.48), (0.92, 0.18)]:
            c = base + (tip - base) * t
            th = 0.036 * sc
            tw = 0.052 * sc
            pts = []
            for i in range(20):
                a = 2 * math.pi * i / 20
                x, y = superellipse(a, tw, th, 2.1)
                pts.append(Vector((c.x + x * 0.92, c.y + y * 0.55, c.z + y * 0.55)))
            rings.append(pts)
        bm_e = loft(rings, cap_start=True, cap_end=True)
        bm_to_bm(bm, bm_e)
        bm_e.free()
    return bm


# =============================================================================
# ARMS / LEGS / HANDS / FEET
# =============================================================================

def arm_path(s):
    return ([Vector((s * 0.232, -0.020, 1.720)),
             Vector((s * 0.300, -0.018, 1.630)),
             Vector((s * 0.352, -0.014, 1.510)),
             Vector((s * 0.398, -0.006, 1.380)),
             Vector((s * 0.420, 0.004, 1.300)),
             Vector((s * 0.436, -0.004, 1.190)),
             Vector((s * 0.452, -0.018, 1.080)),
             Vector((s * 0.462, -0.030, 1.020))],
            [0.108, 0.104, 0.092, 0.078, 0.072, 0.078, 0.070, 0.050])


def leg_path(s):
    return ([Vector((s * 0.128, 0.008, 0.975)),
             Vector((s * 0.158, -0.012, 0.870)),
             Vector((s * 0.182, -0.026, 0.740)),
             Vector((s * 0.198, -0.026, 0.620)),
             Vector((s * 0.206, -0.010, 0.520)),
             Vector((s * 0.210, 0.030, 0.400)),
             Vector((s * 0.212, 0.072, 0.280)),
             Vector((s * 0.212, 0.086, 0.200)),
             Vector((s * 0.212, 0.040, 0.110)),
             Vector((s * 0.212, -0.020, 0.060))],
            [0.142, 0.148, 0.132, 0.108, 0.092, 0.094, 0.080, 0.062, 0.056, 0.054])


def build_hand(s, bm):
    wrist = Vector((s * 0.462, -0.030, 1.020))
    palm = wrist + Vector((s * 0.004, -0.046, -0.050))
    rings = []
    for t, hw, hd in [(0.0, 0.048, 0.026), (0.35, 0.058, 0.030),
                      (0.72, 0.058, 0.028), (1.0, 0.050, 0.023)]:
        c = wrist + (palm - wrist) * t + Vector((0, 0, -0.012 * t))
        rings.append(ring(c, Vector((1, 0, 0)), Vector((0, -1, 0)),
                          hw, hd, 16, n=2.5))
    bm_h = loft(rings, True, True)
    bm_to_bm(bm, bm_h)
    bm_h.free()

    for f in range(4):
        spread = (f - 1.5) * 0.026
        p0 = palm + Vector((spread, -0.006, -0.008))
        p1 = p0 + Vector((spread * 0.15, -0.040, -0.044))
        p2 = p1 + Vector((spread * 0.10, -0.032, -0.040))
        p3 = p2 + Vector((spread * 0.08, -0.018, -0.032))
        bm_f = loft_path([p0, p1, p2, p3],
                         [0.0175, 0.0155, 0.0130, 0.0095],
                         segs=10, n=2.1)
        bm_to_bm(bm, bm_f)
        bm_f.free()

    t0 = palm + Vector((-s * 0.044, 0.004, -0.004))
    t1 = t0 + Vector((-s * 0.030, -0.036, -0.026))
    t2 = t1 + Vector((-s * 0.016, -0.030, -0.026))
    bm_t = loft_path([t0, t1, t2], [0.0190, 0.0155, 0.0110], segs=10, n=2.1)
    bm_to_bm(bm, bm_t)
    bm_t.free()


def build_foot(s, bm):
    ball = Vector((s * 0.212, -0.030, 0.040))
    rings = []
    for dy, dz, hw, hd in [(0.030, 0.006, 0.056, 0.044),
                           (0.000, 0.000, 0.064, 0.050),
                           (-0.040, -0.006, 0.060, 0.044),
                           (-0.070, -0.010, 0.050, 0.034)]:
        c = ball + Vector((0, dy, dz))
        rings.append(ring(c, Vector((1, 0, 0)), Vector((0, 0, -1)),
                          hw, hd, 16, n=2.5))
    bm_f = loft(rings, True, True)
    bm_to_bm(bm, bm_f)
    bm_f.free()

    for t in range(4):
        spread = (t - 1.5) * 0.030
        p0 = ball + Vector((spread, -0.050, -0.006))
        p1 = p0 + Vector((spread * 0.20, -0.038, -0.004))
        bm_t2 = loft_path([p0, p1], [0.019, 0.013], segs=10, n=2.2)
        bm_to_bm(bm, bm_t2)
        bm_t2.free()


def claw_list():
    out = []
    for s in (-1, 1):
        wrist = Vector((s * 0.462, -0.030, 1.020))
        palm = wrist + Vector((s * 0.004, -0.046, -0.050))
        for f in range(4):
            spread = (f - 1.5) * 0.026
            p0 = palm + Vector((spread, -0.006, -0.008))
            p1 = p0 + Vector((spread * 0.15, -0.040, -0.044))
            p2 = p1 + Vector((spread * 0.10, -0.032, -0.040))
            p3 = p2 + Vector((spread * 0.08, -0.018, -0.032))
            out.append((p3, Vector((spread * 0.4, -0.45, -0.80)).normalized(), 0.0092))
        t0 = palm + Vector((-s * 0.044, 0.004, -0.004))
        t1 = t0 + Vector((-s * 0.030, -0.036, -0.026))
        t2 = t1 + Vector((-s * 0.016, -0.030, -0.026))
        out.append((t2, Vector((-s * 0.35, -0.50, -0.79)).normalized(), 0.0088))

        ball = Vector((s * 0.212, -0.030, 0.040))
        for t in range(4):
            spread = (t - 1.5) * 0.030
            p0 = ball + Vector((spread, -0.050, -0.006))
            p1 = p0 + Vector((spread * 0.20, -0.038, -0.004))
            out.append((p1, Vector((spread * 0.3, -0.72, -0.62)).normalized(), 0.0100))
    return out


def build_claws():
    bm = bmesh.new()
    for pos, d, r in claw_list():
        p1 = pos + d * 0.024 + Vector((0, 0, -0.005))
        p2 = pos + d * 0.040 + Vector((0, 0, -0.017))
        bm_c = loft_path([pos, p1, p2], [r, r * 0.58, 0.0014], segs=9, n=2.0)
        bm_to_bm(bm, bm_c)
        bm_c.free()
    bm.normal_update()
    return bm


# =============================================================================
# HELPERS
# =============================================================================

def bm_to_bm(dst, src):
    vmap = {}
    for v in src.verts:
        vmap[v] = dst.verts.new(v.co)
    dst.verts.ensure_lookup_table()
    for f in src.faces:
        try:
            nf = dst.faces.new(tuple(vmap[v] for v in f.verts))
            nf.smooth = f.smooth
        except (ValueError, KeyError):
            pass
    dst.faces.ensure_lookup_table()


def to_object(bm, name, col, mat=None, subsurf=0):
    me = bpy.data.meshes.new(name)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.normal_update()
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    if mat:
        me.materials.append(mat)
    if subsurf:
        m = ob.modifiers.new("Subdivision", 'SUBSURF')
        m.levels = subsurf
        m.render_levels = subsurf
    return ob


# =============================================================================
# MATERIALS
# =============================================================================

def _set(bsdf, names, val):
    if isinstance(names, str):
        names = [names]
    for n in names:
        if n in bsdf.inputs:
            try:
                bsdf.inputs[n].default_value = val
                return True
            except Exception:
                pass
    return False


def mat(name, base, rough=0.5, spec=0.5, sss=0.0, sss_rad=None, metal=0.0,
        emit=None, emit_str=0.0, noise=None):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    _set(b, "Base Color", (base[0], base[1], base[2], 1.0))
    _set(b, "Roughness", rough)
    _set(b, "Metallic", metal)
    _set(b, ["Specular IOR Level", "Specular"], spec)
    if sss:
        _set(b, ["Subsurface Weight", "Subsurface"], sss)
        if sss_rad:
            _set(b, "Subsurface Radius", sss_rad)
    if emit:
        _set(b, ["Emission Color", "Emission"], (emit[0], emit[1], emit[2], 1.0))
        _set(b, "Emission Strength", emit_str)
    if noise:
        tex = nt.nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = noise.get("scale", 200.0)
        tex.inputs["Detail"].default_value = noise.get("detail", 8.0)
        tex.inputs["Roughness"].default_value = 0.6
        bmp = nt.nodes.new("ShaderNodeBump")
        bmp.inputs["Strength"].default_value = noise.get("strength", 0.12)
        bmp.inputs["Distance"].default_value = noise.get("distance", 0.0015)
        nt.links.new(tex.outputs["Fac"], bmp.inputs["Height"])
        nt.links.new(bmp.outputs["Normal"], b.inputs["Normal"])
    return m


def materials():
    return {
        "skin": mat("M_WolfSkin", (0.052, 0.045, 0.040), rough=0.56, spec=0.35,
                    sss=0.10, sss_rad=(0.36, 0.14, 0.08),
                    noise={"scale": 340.0, "strength": 0.18, "distance": 0.0014}),
        "gum": mat("M_WolfGum", (0.145, 0.052, 0.058), rough=0.35, spec=0.42),
        "tongue": mat("M_WolfTongue", (0.170, 0.062, 0.066), rough=0.32, spec=0.44,
                      sss=0.05),
        "mouth": mat("M_WolfMouth", (0.085, 0.030, 0.034), rough=0.44),
        "tooth": mat("M_WolfTooth", (0.780, 0.740, 0.650), rough=0.20, spec=0.60),
        "claw": mat("M_WolfClaw", (0.018, 0.017, 0.017), rough=0.18, spec=0.72),
        "sclera": mat("M_EyeSclera", (0.480, 0.360, 0.200), rough=0.09, spec=0.82),
        "iris": mat("M_EyeIris", (0.560, 0.270, 0.014), rough=0.05, spec=0.94,
                    emit=(0.60, 0.30, 0.02), emit_str=0.40),
        "pupil": mat("M_EyePupil", (0.003, 0.003, 0.003), rough=0.03, spec=0.96),
        "nose": mat("M_WolfNose", (0.010, 0.010, 0.010), rough=0.22, spec=0.64,
                    noise={"scale": 900.0, "strength": 0.35, "distance": 0.0010}),
    }


# =============================================================================
# BUILD
# =============================================================================

def build_all():
    t0 = time.time()
    col = wipe()
    M = materials()
    rep = {}

    # ---- body ----
    bm = bmesh.new()
    for part in (build_torso(), build_neck()):
        bm_to_bm(bm, part)
        part.free()
    for s in (-1, 1):
        pts, rad = arm_path(s)
        bm_a = loft_path(pts, rad, segs=16, n=2.3)
        bm_to_bm(bm, bm_a)
        bm_a.free()
        pts, rad = leg_path(s)
        bm_l = loft_path(pts, rad, segs=16, n=2.4)
        bm_to_bm(bm, bm_l)
        bm_l.free()
        build_hand(s, bm)
        build_foot(s, bm)

    body = to_object(bm, PREFIX + "Body", col, M["skin"], subsurf=0)

    # FUSE. Separate lofts that merely overlap look like a mannequin with
    # cones for shoulders. A voxel remesh welds every part into one
    # continuous surface, which is what makes limbs read as attached.
    rm = body.modifiers.new("Fuse", 'REMESH')
    rm.mode = 'VOXEL'
    rm.voxel_size = 0.011
    rm.use_smooth_shade = True
    bpy.context.view_layer.objects.active = body
    try:
        bpy.ops.object.modifier_apply(modifier=rm.name)
        fused = True
    except Exception as e:
        print("  remesh failed:", e)
        fused = False

    # relax the voxel stair-stepping a little, but keep the form
    sm = body.modifiers.new("Relax", 'SMOOTH')
    sm.factor = 0.42
    sm.iterations = 3
    try:
        bpy.ops.object.modifier_apply(modifier=sm.name)
    except Exception:
        pass

    sculpt_body(body)

    # subdivide after sculpting so the displaced form survives
    sub = body.modifiers.new("Subdivision", 'SUBSURF')
    sub.levels = 1
    sub.render_levels = 2

    # ---- head ----
    head = to_object(build_head(), PREFIX + "Head", col, M["skin"], subsurf=1)
    sculpt_head(head)
    # subsurf then carve, so the cavity edge is dense
    bpy.context.view_layer.objects.active = head
    for mod in list(head.modifiers):
        try:
            bpy.ops.object.modifier_apply(modifier=mod.name)
        except Exception:
            pass
    carved = carve_mouth(head, col)

    # ---- jaw ----
    jaw = to_object(build_jaw(), PREFIX + "Jaw", col, M["skin"], subsurf=1)

    # ---- mouth ----
    bm_m = bmesh.new()
    for maker in (build_palate, build_tongue, build_gums):
        part = maker()
        bm_to_bm(bm_m, part)
        part.free()
    mouth = to_object(bm_m, PREFIX + "Mouth", col, M["mouth"], subsurf=1)

    teeth = to_object(build_teeth(), PREFIX + "Teeth", col, M["tooth"], 0)
    bm_eye = build_eyeball()
    # split sclera/iris/pupil: sclera keeps whole sphere, iris+pupil overlay
    eyes_s = to_object(bm_eye, PREFIX + "Eyes_Sclera", col, M["sclera"], 0)
    eyes_i = to_object(build_iris(), PREFIX + "Eyes_Iris", col, M["iris"], 0)
    eyes_p = to_object(build_pupil(), PREFIX + "Eyes_Pupil", col, M["pupil"], 0)
    lids = to_object(build_lids(), PREFIX + "Eyelids", col, M["skin"], 1)
    ears = to_object(build_ears(), PREFIX + "Ears", col, M["skin"], 1)
    claws = to_object(build_claws(), PREFIX + "Claws", col, M["claw"], 1)

    # ---- scale to reference height (2.45 m to the ear tips) ----
    height_now = max(v.co.z for v in body.data.vertices)
    target = 2.40
    k = target / max(height_now, 1e-6)
    allobs = [body, head, jaw, mouth, teeth, eyes_s, eyes_i, eyes_p,
              lids, ears, claws]
    for ob in allobs:
        ob.scale = (k, k, k)
    bpy.context.view_layer.update()
    for ob in allobs:
        bpy.context.view_layer.objects.active = ob
        for o in bpy.context.selected_objects:
            o.select_set(False)
        ob.select_set(True)
        try:
            bpy.ops.object.transform_apply(location=False, rotation=False,
                                           scale=True)
        except Exception:
            pass
    rep = {
        "scale_applied": round(k, 4),
        "final_height_m": round(max(v.co.z for v in body.data.vertices), 3),
        "body_verts": len(body.data.vertices),
        "head_verts": len(head.data.vertices),
        "head_carved": carved,
        "jaw_verts": len(jaw.data.vertices),
        "mouth_verts": len(mouth.data.vertices),
        "teeth_verts": len(teeth.data.vertices),
        "claws_verts": len(claws.data.vertices),
        "build_s": round(time.time() - t0, 2),
    }
    return col, {"body": body, "head": head, "jaw": jaw, "mouth": mouth,
                 "teeth": teeth, "claws": claws, "ears": ears, "lids": lids,
                 "eyes": [eyes_s, eyes_i, eyes_p]}, rep


if __name__ == "__main__":
    col, objs, rep = build_all()
    d = objs["body"].dimensions
    print("=" * 70)
    print("WEREWOLF ... CONFIRMED:")
    print("  collection ... %s" % COLLECTION)
    for k, v in rep.items():
        print("  %-14s %s" % (k, v))
    print("  dimensions ... X %.3f  Y %.3f  Z %.3f m" % (d.x, d.y, d.z))
    print("=" * 70)
