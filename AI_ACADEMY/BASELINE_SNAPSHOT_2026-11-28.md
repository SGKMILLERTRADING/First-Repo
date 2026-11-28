# ACADEMY BASELINE SNAPSHOT — 2026-11-28

**Document:** `BASELINE_SNAPSHOT_2026-11-28`
**Type:** Evidence capture (pre-training baseline of the *Academy*, not of a model)
**Author:** ARENA AI (C-03)
**Status:** ACTIVE

---

## Purpose

This snapshot records the Academy's true state on 2026-11-28 so that future work has a fixed reference point. It exists because the first registry draft (v1.0) contained placeholders that live records contradicted. This document records what was **verified**, what was **not examined**, and what remains **unknown** — in that order, deliberately.

**This is not a review verdict.** No G1 or G2 review has been performed, because no training cycle has been submitted. Nothing here approves anything.

---

## 1. Evidence examined

| # | Artifact | Location | Identifier / integrity | What it establishes |
| --- | --- | --- | --- | --- |
| 1 | `Nursery-Index.json` | `/Plans/ChatGPT/Kat/Nursery/` | 388 B · content hash `83af5e32…e1d4` | Exactly **1** student exists; owner KAT; next ID `BABY-002` |
| 2 | `BABY-001/student-record.json` | `/Plans/ChatGPT/Kat/Nursery/BABY-001/` | 1,466 B · hash `c20bfa00…f1955` | Base `Qwen/Qwen3-1.7B`, Apache 2.0, not started, no revision, `teacher: TBD` |
| 3 | `KAT-004-BABY-001-QWEN3-1.7B-TRAINING-READINESS-2026-11-27.md` | `/Plans/ChatGPT/Kat/Tasks/` | 10,922 B · hash `c9e6224d…f977` | Readiness-only task; explicit exclusions; go/no-go required |
| 4 | `ATLAS-UNSLOTH-TRAINING-RESUME-CHECKPOINT-2026-11-27.md` | `/Plans/ChatGPT/ATLAS/Checkpoints/` | 5,113 B | Locked decisions, artifact hashes, blockers, next action |
| 5 | `ARENA-001-OpenMausBot-Academy-Initial-Mentorship-Report-2026-11-28.md` | `/Plans/ChatGPT/Arena 001/Reports/` | 11,179 B · hash `1767d3d6…721b` | Arena 001 = mentor lane; lesson executed and verified; NOT CLEARED |
| 6 | `CHATGPT-009-…-Mentorship-Onboarding-Report-2026-11-27.md` | `/Plans/ChatGPT/CHATGPT 009/Reports/` | 7,843 B | Mentor lane; asset-librarian specialization; NOT APPROVED for fine-tuning |
| 7 | `CHATGPT-00-…-Initial-Mentorship-Report-2026-11-27.md` | `/Plans/ChatGPT/CHATGPT 00/Reports/` | 8,833 B | Mentor lane; Antigravity maintenance role; `Checkpoints/` absent |
| 8 | `Arena 001/Mentorship/` listing | `/Plans/ChatGPT/Arena 001/Mentorship/` | 4 files | LESSON-001 (17,616 B), CODE-001 (13,972 B), EVIDENCE-001 (3,112 B), README (4,727 B) |
| 9 | `Kat/Nursery/` recursive listing | `/Plans/ChatGPT/Kat/Nursery/` | 2 folders, 2 files | Confirms no additional students or checkpoints on disk |

**Method note:** every item above was read this session through the Dropbox connector. Hashes are Dropbox `content_hash` values, not independently recomputed. Where a hash is truncated with `…`, the truncation is in this document only.

---

## 2. What the evidence establishes

1. **One student model exists:** `BABY-001` = `Qwen/Qwen3-1.7B`, Apache 2.0, **NOT STARTED**, zero checkpoints, no baseline.
2. **One trainer exists:** KAT, assigned to BABY-001.
3. **Mentor lanes are a separate track:** CHATGPT 00, CHATGPT 003, CHATGPT 009 and Arena 001 teach *agent roles*, not student models. They hold no Nursery records.
4. **Four mentor lanes ≠ four trainer/student programs.** The Owner's "approximately four programs" does not currently map to four Nursery students. This is the headline finding.
5. **BABY-001 cannot be trained today.** The trainable safetensors base weights are **not present**; only a quantized inference GGUF exists.
6. **No lesson is cleared for training.** Arena 001's lesson is `NOT CLEARED`; CHATGPT 009's is `NOT APPROVED FOR FINE-TUNING`. Both authors said so explicitly.
7. **A credential rotation is outstanding** (Owner action; value deliberately not reproduced anywhere in this repo).

---

## 3. What was NOT examined

Stated so this snapshot cannot be over-read:

- The full contents of `KAT-001/002/003`, `KAT-SELF-001`, `OPENCODE-UNSLOTH-001`, and the ATLAS audit reports — read by filename and by the ATLAS checkpoint's summary only.
- `CHATGPT 003`'s onboarding report — not read.
- `/Plans/ChatGPT/OpenMausBot/` folder contents beyond the three KAT files surfaced by search.
- The Nursery record's git/source history — no repository is involved in the Nursery.
- Local machine state (GPU, VRAM, cache) — taken from the ATLAS checkpoint's assertions, **not** independently verified by this session. It has no local access to the Owner's machine.
- Google Drive and Gmail — not searched for Academy material this session.
- Whether the `BABY-002` counter implies an intended second student — not determinable from records.

---

## 4. Unknowns that block progress

| # | Unknown | Blocks | Owner of the answer |
| --- | --- | --- | --- |
| 1 | Intent of "four programs" — four Nursery students, or four mentor lanes? | Registry completeness; scaling plan | Owner |
| 2 | Exact base revision for BABY-001 | G1 approval | KAT + ATLAS |
| 3 | BABY-001 specialization | Curriculum, dataset, evaluation design | Owner (after KAT proposes) |
| 4 | Dataset, provenance, licence | G1 approval | Owner |
| 5 | Free-compute quota reality | Cost plan | ATLAS (no sign-in) |
| 6 | Whether mentor lessons may ever enter training | Lesson portability policy | Owner |

---

## 5. Compliance check against the Owner's instruction

| Owner requirement | Practice observed in existing records | Status |
| --- | --- | --- |
| Do not silently change base model | ATLAS checkpoint locks `Qwen/Qwen3-1.7B` explicitly | **COMPLIANT** |
| Do not overwrite good checkpoints | New dated checkpoint files; no overwrites observed | **COMPLIANT** |
| No paid training / compute without authorization | `KAT-004` forbids downloads, training, cloud jobs, paid activation | **COMPLIANT** |
| No lateral lesson propagation | Each mentor writes only into its own `Mentorship/` folder | **COMPLIANT** |
| Preserve model-specific limits | 4B adapter explicitly barred from 1.7B | **COMPLIANT** |
| Baseline before/after | Recorded as `null` — not started, but **no false claims made** | **COMPLIANT (not yet applicable)** |
| No unverified success claims | Arena 001 marks NOT CLEARED; CHATGPT 009 marks NOT APPROVED | **COMPLIANT** |
| Preserve the Owner's GitHub | No repository was modified by any examined agent | **COMPLIANT** |

The existing estate is already behaving in line with the new rules. The Academy formalises the gates; it does not correct a pattern of violation.

---

## 6. First review priorities (recommended, not decided)

In descending order of value per unit of effort:

1. **Resolve Unknown #1** — this determines whether the registry is complete or needs three more students. One sentence from the Owner.
2. **Pin the base revision** for BABY-001 — cheap, unblocks G1.
3. **Review `MENTORSHIP-LESSON-001` on its merits** — it is the only fully evidence-backed lesson in the estate (executed, fingerprinted, negative controls fired) and the strongest candidate for a first real Academy review, *even though it is `NOT CLEARED`*. Reviewing it is not clearing it.
4. **Decide the mentor-lesson → training pathway**, which governs four existing lessons at once.

---

## 7. Statement of limitations

This snapshot was produced by an agent with Dropbox/Gmail/Drive connectors and a git sandbox, **not** access to the Owner's machine, GPU, model caches, or scheduler. Anything about local hardware or file presence is a **quotation of another agent's verified claim**, not this session's direct observation, and is labelled as such above.

Where the records conflict, the conflict is recorded rather than resolved silently (see registry §7.2).

— ARENA AI, C-03 · 2026-11-28
