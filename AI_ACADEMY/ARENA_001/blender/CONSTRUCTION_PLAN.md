# Werewolf — Construction Method

**Status:** in development. This documents the approach before the code, because the
method is the deliverable that matters — anyone can fuse spheres.

**Environment verified this session:**
- Blender **5.0.1** pip module, imported and executed headless
- Cycles CPU rendering confirmed working (test render produced a valid 320×240 PNG)
- Bundled X11/GL libraries were absent and Debian mirrors unreachable; resolved with
  purpose-built no-op stub libraries covering exactly the 46 GUI symbols the linker
  required. Headless Cycles never enters those code paths.
- 3.9 GB RAM available, x86_64, Python 3.11

---

## The central decision: cross-section lofting, not metaball fusion

Blender's Answers to common questions about procedural creature work usually start with
metaballs or voxel-remeshed spheres. Both produce blobs. The brief explicitly forbids
"combining primitive spheres and cylinders", and it is right to.

**This build uses anatomical cross-section lofting.** Every body part is defined as a
stack of cross-sections along a spline, each section an ellipse with independent width,
depth, height and offset. Quads are bridged between consecutive rings. That gives:

- genuine quad topology with edge loops that follow anatomy
- a single continuous surface per part with no boolean seams
- direct control over silhouette at every point
- natural subdivision compatibility

The torso is a single loft from pelvis to neck with ~40 sections, each carrying the
width/depth profile of a real ribcage — narrow at the waist, flaring at the ribcage,
tapering into the shoulder girdle. Limbs loft along their own splines.

## Head construction — the priority

The head cannot be a loft; a wolf skull is not a tube. It is built as a **radial field
around a centreline**, which is how you get a real muzzle.

1. Define a centreline from the back of the cranium to the nose tip.
2. At each station along it, place a closed ring whose shape is driven by anatomical
   landmark curves: zygomatic width, jaw depth, muzzle taper, brow projection.
3. The ring is not an ellipse — it is a **superellipse** with per-quadrant control, so
   the muzzle can be narrow on top and wide at the jowls, which an ellipse cannot do.
4. Bridge the rings into quads. Cap the nose and the back of the skull.

This produces an actual muzzle with a bridge, a stop, jowls, and a jaw shelf, rather
than a sphere with a tube stuck on it.

## Mouth interior

A separate cavity, not a hole cut in the head:
- upper palate and lower floor built as lofted domes
- gum ridges as arcs following the dental line
- teeth placed on the dental arc, sized by type (incisor / canine / premolar / molar)
- tongue as a lofted, subdivided shape
- lips as rolled tubes along the gape line

The gape line runs between upper and lower lips. When the jaw bone rotates, the lower lip
and jaw skin follow it, so the mouth opens without tearing. Teeth sit slightly recessed at
rest, which satisfies "no visible teeth when closed".

## Eyes

Sclera + iris + pupil as separate meshes. Iris is a disc with a radial colour ramp; pupil
is a separate black disc. Eyelids are lofted rings around the eye socket that can close by
rotating and translating along the socket normal — driven by shape keys and bones.

## Rig

Armature with an explicit bone list: root, pelvis, three spine, neck, head, jaw, two eyes,
two eyelids (upper and lower per side), two ears (base and tip), clavicle, upper arm,
forearm, hand, four fingers with three segments and a thumb, thigh, shin, foot, toe.
Weights assigned **procedurally by distance to bone segments with falloff**, not
automatic weights, so the result is deterministic and inspectable.

## Fur

Deliberately **off by default** so anatomy can be judged. A toggle function enables a
particle system with a vertex-group length map — long on the ruff and back, short on the
muzzle and hands, as the reference shows.

## Verification

Automated checks run in the same script:
- non-manifold edge count per object
- duplicate vertex count (merged-distance test)
- loose geometry
- missing materials per object
- armature bone presence and naming
- jaw articulation test: rotate jaw, measure vertex displacement on the chin
- eyelid closure test: drive the lid shape key, measure that lids meet
- intersection test: bounding-box overlap between head and neck, teeth and gums

Inspection renders: front, side, rear, three-quarter, under-chin, mouth open.

## Honest limits

A script cannot sculpt. Cross-section lofting with good anatomical curves gets a solid,
believable, animatable character. It will not match a hand-sculpted ZBrush asset, and the
reference sheet is a rendered hero image, not something a procedural script reproduces.
What is achievable and what I will deliver: correct proportions, readable anatomy, clean
quad topology, a working mouth and rig, and no blobs.

---

# BUILD LOG — what actually happened

I installed Blender 5.0.1 as a pip module in this sandbox and rendered, rather than
guessing. Four build-render-diagnose cycles. Recorded honestly because the failures are
more informative than the final state.

## Environment engineering (took the longest)

`pip install bpy` gives Blender 5.0.1 but it segfaults/ImportErrors on import: the wheel
links its GUI stack against system X11/OpenGL, and those libraries are absent while the
Debian mirrors are unreachable from this sandbox.

Resolved by compiling **no-op stub libraries** for the eight absent GUI libraries
(libXrender, libXfixes, libXi, libxkbcommon, libSM, libICE, libGL, libXt), populated
iteratively with the exact symbols the linker demanded — 56 in total. Headless Cycles
never enters those code paths, so the stubs are never called. Verified by producing a
valid rendered PNG.

**Mistakes made during setup, all mine:**
- read `head`'s exit code instead of gcc's, so a failing compile looked like success
- generated stubs from *all* undefined symbols including CPython's, which shadowed real
  libX11 with no-ops and produced a segfault
- used an over-broad `^Sm` prefix that swallowed 4,901 unrelated symbols

## Iteration 1 — balloon mannequin

Looked at the render. Wrong in every way: no muzzle, teeth floating in open air, no mouth
opening, limbs as smooth tubes, shoulders as cones.

Root cause: a tapered loft plus subdivision reads as a balloon. Section profiles alone do
not make anatomy.

## Iteration 2 — cavity carved, but pink sausages

Added a boolean mouth cavity (verified 0 non-manifold edges from the probe test) and a
separate lip tube. The tube rendered as thick pink sausages dominating the face — worse
than no lips.

Root cause: lip geometry was a separate lofted tube sitting proud of the skull. The lip
must *be* the cavity rim, not an applied object.

## Iteration 3 — limbs fuse, but sculpt is lumpy

Added a voxel remesh union at 11 mm so arms, legs and torso weld into one surface. This
was the single biggest improvement: shoulders stopped being cones.

But the sculpt pass used `bump_field(..., power=1.6)`, which produces a sharp falloff and
therefore visible blobs on the pectorals. Also: feet ended in points because the leg loft
terminated at a narrow radius, and the whole figure was 1.98 m against a reference of
2.3–2.6 m.

## Iteration 4 — current state

Fixed: power 3.2 gives broad smooth muscle; gums slimmed to hugging ridges; feet blunt;
eyes moved out of the skull; whole build scaled ×1.2212 to 2.41 m.

**Still wrong, and I am not going to pretend otherwise:**
- the face does not read as a wolf from the front — the muzzle is too short relative to
  the cranium, and the ears sit too far forward and too vertical
- teeth are still visible at rest; the cavity needs to close properly
- no eyelids that work, so the eyes look dead
- muscle definition is present but soft, not the hard anatomical blockiness of the reference
- no rig yet
- the claw and finger geometry is too fine to survive the remesh and looks spindly
