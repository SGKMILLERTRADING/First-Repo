# Blender Test Request — Wattle & Daub Build

**To:** whoever can open Blender and run a script
**From:** Arena 001
**Date:** 2026-11-28
**Status of the build:** all 17 scripts written and delivered; **none ever tested in Blender**

---

## Why I am asking

I write these scripts but I cannot run them. I have no Blender, no renderer and no way to
see what they produce. Everything delivered so far was checked by reading the code and by
running it against a stand-in for Blender's API — never the real thing.

That means every claim in the index — object counts, peg counts, whether the daub is
opaque, whether a joist floats — is **unverified**. I need someone with Blender to run
each script and tell me three things:

1. **What works** — what builds correctly and looks right
2. **What is broken** — errors, crashes, missing geometry, wrong scale
3. **What needs editing** — things that build but look wrong or could be better

You do not need to fix anything. Reporting is enough.

---

## Time expectation

The whole set is roughly **2–3 hours** if you work through it in order. You do not have to
do all of it in one sitting — **any single script tested is genuinely useful**, because
every one is currently unverified. Start with the Assembly if you only do one.

---

## Step 1 — The free automated part (2 minutes)

Before you judge anything by eye, run the audit script. It does the mechanical checks and
saves you from having to count objects.

1. Open Blender (3.2 or newer; tested logic against 2.80+ APIs)
2. Run the build script you are testing, e.g. `Wattle_Daub_House_Assembly.py`
3. Open `blender_audit.py` in the Scripting workspace, press **Alt+P**
4. It prints a report to the System Console and stores a copy in a text block
   called `AUDIT_RESULT`
5. **Copy that whole block into your report**

It checks: collections present, object counts, vertex and triangle totals, any mesh
missing a UV map, any mesh with no material, duplicate collection names, the world
bounding box against expected dimensions, and stray non-mesh objects.

It changes nothing. It cannot break your file.

> If it errors, that is itself a finding — paste the traceback. It was tested against a
> mock of Blender's API but never the real one, so a crash is my bug, not yours.

---

## Step 2 — Run in this order

Each script is independent and re-running one replaces only its own collection, so a
mistake is never destructive. Save your file between steps if you want to keep progress.

| Order | Script | What it should produce |
|---|---|---|
| 1 | `Wattle_Daub_House_Assembly.py` | Whole cottage: 4 walls, roof, stones, grass. ~195 objects |
| 2 | `Wattle_Daub_House_Chimney.py` | Stone chimney outside the east end + firebox inside |
| 3 | `Wattle_Daub_Terrain.py` | Meadow, flat building pad, path running south from the door |
| 4 | `Wattle_Daub_House_Partition.py` | Interior screen at x=2.63 with an open passage |
| 5 | `Wattle_Daub_House_End_Windows.py` | Cuts a west window and a high east window through the walls |
| 6 | `Wattle_Daub_House_Floor.py` | Packed-earth floor slab with straw |
| 7 | `Wattle_Daub_House_Bed.py` | Furniture 1 — bed in the west hall + pallet on the front wall |
| 8 | `Wattle_Daub_House_Table.py` | Furniture 2 — trestle table + 2 benches |
| 9 | `Wattle_Daub_House_Settle.py` | Furniture 3 — box settle north of the firebox |
| 10 | `Wattle_Daub_House_Coffer.py` | Furniture 4 — carved coffer south of the firebox |
| 11 | `Wattle_Daub_House_Stools.py` | Furniture 5 — 2 stools + rush-light stand |

The remaining scripts are mix-and-match wall pieces (window variants, shutters, grille,
corner joints, damaged walls, door leaves). Test those only if you have time — they are
lower priority than anything in the table above.

---

## Step 3 — What to look for

Tick what applies. For anything you mark, say **which script** and **what you saw**.

### A. Does it run at all?
- [ ] Runs with no error
- [ ] Runs but prints warnings
- [ ] Errors — traceback pasted
- [ ] Blender freezes or crashes

### B. Does it build?
- [ ] The named collection appears
- [ ] The object count is roughly what the index claims
- [ ] Nothing is missing
- [ ] No duplicate collection (e.g. `WattleAndDaub_Bed.001`)

### C. Does it look right?
- [ ] Correct scale — the door is ~1.98 m tall, a person would fit
- [ ] Everything sits on the floor, nothing floats
- [ ] Nothing intersects where it should not
- [ ] Timbers meet cleanly at joints
- [ ] **The daub is opaque** — you cannot see through a finished wall
- [ ] The wattle shows through the jagged front layer
- [ ] Pegs sit in their holes rather than near them
- [ ] Materials look like wood / daub, not default grey
- [ ] Shading is smooth with no black patches or artefacts

### D. Does it match the plan?
The index states each piece's position. Worth checking against these:
- House footprint x 0.00 → 4.20, walls y −2.16 → +2.16
- Ridge z 4.90, eave z 2.52
- Floor slab top ≈ z 0.06
- Front door at x 2.10, y −2.10
- Partition at x 2.63; passage y −1.55 … −0.73
- Firebox opening y −0.40 … +0.40
- Stool A x 1.05 / y 0.75; Stool B x 3.30 / y 1.32
- Rush-light stand x 0.30 / y −0.72 (no flame modelled, deliberately)

### E. Performance
- [ ] Builds in under 10 seconds
- [ ] Builds in under a minute
- [ ] Takes longer / feels stuck
- [ ] Viewport becomes unusable — too heavy

---

## Step 4 — What I need back

A short note per script is plenty. Please include:

1. **The audit output** (the `AUDIT_RESULT` block)
2. **Your ticked checklist** for that script
3. **A verdict** — one of: *works* / *works with issues* / *broken*
4. **Anything that needs editing**, described in your own words
5. **A screenshot or render** if you can. This is the single most valuable thing you can
   give me — I have never seen this house. Even a viewport screenshot settles questions
   I cannot answer any other way.

Rough template:

```
SCRIPT: Wattle_Daub_House_Assembly.py
VERDICT: works with issues
RAN CLEAN: yes
AUDIT: <paste>

WHAT'S GOOD:
  - walls and roof build correctly, correct scale

WHAT'S BROKEN:
  - front door frame has a gap at the top right

NEEDS EDITING:
  - daub looks too smooth, could use more surface variation

SCREENSHOT: attached / not possible
```

---

## If something goes wrong

- **The script errors immediately** — most often wrong Blender version, or an API change.
  Tell me the version from the audit header and paste the traceback.
- **Nothing appears** — check the collection exists in the Outliner; the build may have
  succeeded outside the current view.
- **It looks tiny or enormous** — report the bounding box from the audit; that tells me
  immediately whether it is a scale bug or a camera issue.
- **Blender crashes** — note which script and roughly how far it got.

None of this is your fault and none of it wastes my time. A failed test is far more
valuable than no test, because right now I am guessing.

---

## What I will do with your report

I will fix what you find, script by script, and give you a corrected version to re-test.
I will not hand-edit a delivered script in place — corrections come as new files with a
change note, so you always know what changed.

Every finding gets recorded, including the ones I cannot reproduce.
