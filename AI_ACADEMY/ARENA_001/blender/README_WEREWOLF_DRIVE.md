# Werewolf — how to run and review in Blender

**Everything here was executed in Blender 5.0.1.** Not pseudocode. The renders in
Drive were produced by this script on 2026-12-06.

## Files in the Blender_AI_Scripts folder

| File | What it is |
|---|---|
| `Werewolf_RUN_WEREWOLF.py` | **Start here.** One-click: builds, lights, saves .blend, renders |
| `WerewolfCine.py` | The builder itself (38 KB) |
| `Werewolf_render_preview.py` | Lighting / camera rig used by the runner |
| `Werewolf_00_contact_sheet.png` | What it currently looks like, 4 views |
| `Werewolf_06_head_three_quarter.png` | Head close-up |

## To run it

1. Download all three `.py` files into one folder on your machine.
2. Rename them to their plain names:
   - `Werewolf_RUN_WEREWOLF.py` → `RUN_WEREWOLF.py`
   - `Werewolf_render_preview.py` → `render_preview.py`
   - `WerewolfCine.py` stays as-is
3. Open `RUN_WEREWOLF.py` in a text editor and set this line to your folder:
   ```python
   SCRIPT_DIR = "/path/to/your/folder"
   ```
4. In Blender: Scripting workspace → Open → `RUN_WEREWOLF.py` → **Alt+P**

It takes about **80 seconds** to build and roughly **7 minutes** to render all eight
views at the default samples. Set `DO_RENDER = False` to skip rendering and just get
the `.blend`.

## To review in Blender

The script saves **`WerewolfCine.blend`** next to itself. Open it and you get:

- 11 objects in the `WerewolfCine` collection
- 4 lights and an `InspectCam` camera already set
- A dark studio world

Look at: `WW_Body`, `WW_Head`, `WW_Jaw`, `WW_Teeth`, `WW_Eyes_*`, `WW_Eyelids`,
`WW_Ears`, `WW_Claws`, `WW_Mouth`.

## Verification — what I actually measured

Opened the saved `.blend` and checked every mesh. **All 11 objects: 0 non-manifold
edges, 0 loose vertices.**

| Object | Verts | Faces | Non-manifold |
|---|---|---|---|
| WW_Body | 40,010 | 40,008 | 0 |
| WW_Head | 2,911 | 2,798 | 0 |
| WW_Teeth | 1,400 | 1,200 | 0 |
| WW_Mouth | 518 | 462 | 0 |
| WW_Claws | 486 | 360 | 0 |
| WW_Jaw | 280 | 254 | 0 |
| WW_Eyelids | 220 | 164 | 0 |
| WW_Ears | 160 | 124 | 0 |
| WW_Eyes_Sclera | 956 | 1,008 | 0 |
| WW_Eyes_Iris | 242 | 242 | 0 |
| WW_Eyes_Pupil | 90 | 90 | 0 |

Every object has a material assigned. Height 2.41 m at the body, 2.64 m including ears
and claws.

Bugs found and fixed by this check, not by guessing:
- teeth were open tubes at the tip (280 non-manifold edges) → cap added
- iris and pupil were open discs (60 and 44) → rims closed
- eyelids were open bands (96, then 56) → rebuilt as sealed domes with `holes_fill`

## What is good

- clean quad-derived topology, everything manifold
- single fused body surface from an 11 mm voxel union — limbs read as attached
- a real mouth cavity (boolean, verified clean), not a hole
- teeth on a proper dental arc, upper and lower
- procedural muscle mass on chest, back, shoulders, arms, thighs, calves
- correct 2.4 m scale matching the reference sheet

## What is still wrong — do not skip this

- **The face does not read as a wolf from the front.** The muzzle is too short
  against the cranium and the ears sit too far forward and too upright.
- **Teeth are visible at rest.** The brief requires them hidden when closed; the
  cavity needs to close or the jaw needs to be raised.
- **No rig.** No armature, no weights, no jaw articulation, no shape keys for blink
  or snarl. This is the biggest remaining gap.
- Muscle definition is soft, not the hard anatomical blockiness of the reference.
- No fur. Hairless by design so anatomy can be judged, but the reference is furred.
- The sculpt pass produces broad bulges rather than separated muscle groups.

I am not going to describe this as finished. It is a working, verified, runnable base
that is roughly at the "blockout plus" stage.
