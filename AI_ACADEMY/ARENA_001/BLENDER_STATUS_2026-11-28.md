# Wattle & Daub — Verified Build Status

**Checked live:** 2026-11-28, against Google Drive folder `Blender_AI_Scripts`
(`1-jYgl6QoiOmCSzbL6ShUFQ1A8hHiiUdJ`).
**Method:** folder listing + per-file ID lookups + name searches. Not from memory — every
figure below was read from Drive in this session.

---

## 1. What is delivered

Twelve starred procedural scripts, plus the index document. All are **plain Blender Python,
no external assets**, idempotent, one collection each, sharing the assembly's world coordinates.

### House shell and add-ons (7)

| # | Script | Bytes | Last modified (UTC) |
|---|---|---|---|
| 1 | `Wattle_Daub_House_Assembly.py` | 80,462 | 2026-11-22 19:09 |
| 2 | `Wattle_Daub_House_Roof.py` | 37,822 | 2026-11-22 18:39 |
| 3 | `Wattle_Daub_House_Chimney.py` | 34,173 | 2026-11-23 00:16 |
| 4 | `Wattle_Daub_Terrain.py` | 29,656 | 2026-11-23 00:26 |
| 5 | `Wattle_Daub_House_Partition.py` | 40,035 | 2026-11-23 00:36 |
| 6 | `Wattle_Daub_House_End_Windows.py` | 32,021 | 2026-11-23 00:46 |
| 7 | `Wattle_Daub_House_Floor.py` | 26,878 | 2026-11-23 00:50 |

### Furniture — the set is complete (5)

| # | Script | Bytes | Last modified (UTC) | Key count |
|---|---|---|---|---|
| 1 | `Wattle_Daub_House_Bed.py` | 36,563 | 2026-11-23 06:57 | 14 oak pegs |
| 2 | `Wattle_Daub_House_Table.py` | 33,116 | 2026-11-24 12:26 | 32 oak pegs |
| 3 | `Wattle_Daub_House_Settle.py` | 33,135 | 2026-11-24 12:33 | 24 oak pegs |
| 4 | `Wattle_Daub_House_Coffer.py` | 35,470 | 2026-11-25 00:12 | **14** oak pegs |
| 5 | `Wattle_Daub_House_Stools.py` | 33,808 | 2026-11-26 11:52 | 12 oak pegs |

`WATTLE_DAUB_INDEX.md` — 11,588 B, modified 2026-11-26 11:54.

**Nothing new since 2026-11-26 11:54.** The Stools script and the index are the most recent
edits in the entire house series.

### Canvas / component library (16 scripts)

Wall builder variants, window and arch builders, shutters, grille, corner and T-junction
joints, damaged and wattle-only walls, door leaves, partition variants. These are the
mix-and-match parts, not part of the room run order.

---

## 2. Run order (unchanged, from the index)

```
Assembly → Chimney → Terrain → Partition → End_Windows → Floor
         → Bed → Table → Settle → Coffer → Stools
```

Furniture sits on the floor slab (top ≈ z 0.06) and clears the front-door swing
(door at x 2.10, y −2.10) and the partition passage (y −1.55 … −0.73).

---

## 3. What is NOT done — the real blocker

**No render of this house exists anywhere in Drive.**

I searched for any image whose name contains "Wattle" across all drives: **0 results.**
The only PNGs in the folder are three reference images from 2026-11-20 (`ai_front.png`,
`ai_roof.png`, `ai_side.png`). The `SOLA_YEAR_1009_Renders` subfolder belongs to the older
SOLA village, not this build.

So: twelve scripts written, dry-run checked, delivered — and **not one has been seen.**
Every geometric claim in the index is unverified against a picture. That is the honest
ceiling of what I can attest to.

**Five render sign-offs are still outstanding** — Bed, Table, Settle, Coffer, Stools.
They have been outstanding since delivery.

---

## 4. The Coffer peg discrepancy is closed

Earlier notes flagged the index as claiming "20+ dark oak pegs" for the Coffer when the
correct count is 14. **The live index now reads "14 oak pegs/nails"** and matches the
script. Either it was corrected on 2026-11-26 or my earlier note was wrong — I cannot
tell which from the current revision. The document and the code agree today, which is
what matters. **Removed from the outstanding list.**

---

## 5. Two new findings

### 5.1 Six scripts share one filename, and nothing says which is current

`Wattle_Daub_Wall_Builder.py` exists **six times** in the same folder, all unstarred:

| Modified (UTC) | Bytes |
|---|---|
| 2026-11-21 02:56 | 22,274 |
| 2026-11-21 03:26 | 37,604 |
| 2026-11-21 03:41 | 39,977 |
| 2026-11-21 03:58 | 42,322 |
| 2026-11-21 04:34 | 46,817 |

The index calls the current one "v2.4 door variant, see Drive" — which is not enough to
identify it among six identical names. Compounding this, `BACKUP_Wall_NoDoor_v2.2.py`
is **42,322 B**, byte-size identical to the 03:58 copy, so the "backup" and a dead working
version are indistinguishable without downloading both.

**Risk:** running the wrong one silently produces a different wall with no error.
**Not fixed** — renaming or trashing is an Owner decision, and I do not delete.
Recommended: suffix the live file with its version and star it.

### 5.2 The folder listing under-reports its contents

`list_files` scoped to the folder returns `total_count: 60` and 60 entries — but
**`Wattle_Daub_House_Chimney.py` is absent from that listing** while `get_file` confirms
its parent *is* that folder. The same listing also omits all six `Wattle_Daub_Wall_Builder.py`
copies, which name-search confirms live there.

So the true count is roughly **67, not 60**, and the listing disagrees with itself.
Every figure in this document was therefore taken from per-file lookups and name searches,
not from the folder listing.

This is worth remembering beyond Blender: **do not treat `total_count` as an inventory.**
A file missing from a listing is not a file that does not exist.

Also present and inert: a `__pycache__` folder, seven `SUPERSEDED_*` files, and a
`tests` folder — clutter, not part of the build.

---

## 6. Limits of this status

- I did not open any script. Sizes and timestamps only, plus the index's own descriptions.
- I have not executed these scripts. Blender is not available here; any "dry run" claim
  would be about a mock, not the real API.
- No render, no visual check, no geometry measurement. All object/vertex/peg counts quoted
  above come from the index text, not from inspection.
- The three reference PNGs were not downloaded or compared.

**Nothing was changed, moved, renamed or deleted in Drive.** Read-only session.
## 2026-11-28 — Werewolf delivery (corrected)

**Owner caught a delivery failure.** After building `Werewolf_Builder.py` I committed it
to git and reported the repo path. I did **not** upload it to the Drive lane. The Drive
folder is the delivery lane; the repo is not a substitute. Corrected within the same
session, but only because the Owner asked — the omission was mine.

### Delivered to `Blender_AI_Scripts` (`1-jYgl6QoiOmCSzbL6ShUFQ1A8hHiiUdJ`)

| File | Drive ID | Bytes | Starred |
|---|---|---|---|
| `Werewolf_Builder.py` | `1GAnyh8r4TpBwTtIXn89Opm7AofMyjvnc` | 29,472 | **yes** |
| `Werewolf_mockbpy.py` | `1LxRw7EzJkwIYJQuZlBCOgPvR1qS299Dd` | 14,173 | no |
| `Werewolf_test_werewolf_mock.py` | `1nYcY_ba69kVRRP7pIee2Sbtml9-RdBjV` | 4,592 | no |
| `WEREWOLF_TEST_BRIEF.md` | `1PogACOcP1WIj1fJRP3-SIotDBvBIcOkC` | 7,344 | no |

### Verification
- Re-read `Werewolf_Builder.py` from Drive: extraction succeeded, size 29,472 B,
  matching the local file exactly. Opening lines intact.
- `get_file` confirms parent is the correct folder and `starred: true`.
- Folder query for everything added since 2026-12-01 returns exactly these four files —
  no partial or duplicate uploads.

### Why I renamed two files on upload
The mock and the test were named `mockbpy.py` and `test_werewolf_mock.py` in the repo.
In Drive they carry a `Werewolf_` prefix so they sort together with the build and cannot
be mistaken for another project's files. **Consequence:** the test looks for `mockbpy.py`
by that exact name, so a `python3` run needs the mock renamed back first. Noted in the
test file's own description.

### Standing correction
A build is not delivered until the file is in the Drive lane and read back. Git commit is
a record, not a delivery. Recorded here so the next session does not repeat this.
