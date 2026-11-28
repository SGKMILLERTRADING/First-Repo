# AI ACADEMY — REGISTRY

**Document:** 08_REGISTRY
**Version:** 1.1
**Effective:** 2026-11-28
**Status:** ACTIVE
**Supersedes:** v1.0 (structure-only; all member rows were placeholders)

This registry is the single source of truth for Academy membership, assignments, and approvals. It is **amended, never erased**; historical states stay readable.

> **v1.1 correction.** v1.0 listed trainers `T-02 … T-04` and students `S-02 … S-04` as `UNCONFIRMED` placeholders, implying four parallel trainer/student programs of the KAT kind. Live records show something different and more specific. This version replaces inference with sourced fact and marks the genuine open questions. Nothing was invented to fill a row.

---

## 1. Council

| ID | Role | Identity | Status | Notes |
| --- | --- | --- | --- | --- |
| C-00 | Owner | Owner (`SGKMILLERTRADING`) | ACTIVE | Final authority. Only role that authorizes spend, promotion, deployment, base-model change, policy change. |
| C-01 | Senior curriculum & oversight | Main ChatGPT account | ACTIVE | Curriculum, lessons, weakness analysis, evaluation design, coordination, trainer recommendations. |
| C-02 | Technical research | ATLAS | ACTIVE | Model research, methodology, datasets, evaluations, documentation, risks, costs, training reports. Vault: `/Plans/ChatGPT/ATLAS/`. |
| C-03 | Review & quality control | ARENA AI (Arena Agent Mode) | ACTIVE | G1/G2 verdicts, emergency halts, review records. Cannot spend, promote, deploy, or override the Owner. |
| C-04 | Lane mentor | Arena 001 | ACTIVE | Procedural Blender Python — wattle-and-daub longhouse lane. Holds a mentorship lane, **not** a student model. See §2. |

---

## 2. Critical distinction — mentors are not trainers

This is the most important structural finding in this registry, and it corrects the v1.0 assumption.

There are two different things in the Owner's estate, and they must not be conflated:

| | **Mentor lane** | **Trainer / student program** |
| --- | --- | --- |
| Who | CHATGPT 00, CHATGPT 003, CHATGPT 009, Arena 001 (and similar agent workspaces) | KAT (and future trainers) |
| Teaches | Internal workforce agents — *people-like* workers, via `Mentorship/` lessons | A registered **student model** in the Nursery |
| Has student weights | **No** | Yes |
| Has a Nursery record | **No** | Yes |
| Accountability | Its own agent workspace | Registry student row + cycle records |
| Gate applies | Lesson quality (`05` §8), training-use labelling | Full G1/G2 cycle (`03`, `04`) |

Evidence:

- `/Plans/ChatGPT/Kat/Nursery/Nursery-Index.json` — `total_students: 1`, `next_student_id: BABY-002`, `owner: Kat`. **Only one student exists.**
- `/Plans/ChatGPT/CHATGPT 009/Mentorship/MENTORSHIP-001-Metadata-First-Asset-Governance.md` — mentee is a *specialization*, not a model: "Digital asset librarian, creative production pipeline steward".
- `/Plans/ChatGPT/CHATGPT 00/Mentorship/` — mentee is "Antigravity maintenance and runtime readiness", an agent role.
- `/Plans/ChatGPT/Arena 001/Mentorship/MENTORSHIP-LESSON-001-…` — targets procedural/asset models generally, with no Nursery record and no assigned student.

**Consequence:** the "approximately four trainer/student programs" the Owner described is **not** four KAT-style Nursery programs. It is one Nursery training program (KAT → BABY-001) plus a set of mentor lanes working a different, complementary track. If the Owner intends four *Nursery* programs, that requires three more students to be registered — which has not happened. This is recorded as an open item in §8, not resolved by assumption.

Both tracks ultimately serve OpenMausBot and both end at the Owner. A mentor lane is **not** a substitute for a trainer program, and mentor lessons are **not** automatically trainable (`05` §3 portability still applies).

---

## 3. Trainers

| ID | Trainer | Assigned student | Workspace | Status | Source |
| --- | --- | --- | --- | --- | --- |
| T-01 | **KAT** — Chief of Staff, Training Room (bot `bbb7bd37-3c0b-4ade-ad83-2ad53595d6ab`) | S-01 / BABY-001 | `/Plans/ChatGPT/Kat/` | ACTIVE | `KAT-004` task; `Nursery-Index.json` |

No other trainer is registered. Additional trainers require the `06` §4 procedure. KAT's existing program continues; Academy gates apply from 2026-11-28 forward.

---

## 4. Students

| ID | Trainer | Base model | Exact revision | Licence | Level | Specialization | Training status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 / BABY-001 | T-01 (KAT) | `Qwen/Qwen3-1.7B` | **UNRESOLVED** — see §7.1 | Apache 2.0 (verified 2026-11-26) | 0 · Registered | `TBD` | **NOT STARTED** |

Fields confirmed from `student-record.json` + `ATLAS-UNSLOTH-TRAINING-RESUME-CHECKPOINT-2026-11-27.md`:

| Field | Value | Status |
| --- | --- | --- |
| Base model | `Qwen/Qwen3-1.7B` | LOCKED (ATLAS checkpoint: "Do not change its base model silently") |
| Source | `https://huggingface.co/Qwen/Qwen3-1.7B` | verified |
| Licence | Apache 2.0, not gated, not private | verified 2026-11-26; **re-verify against the model card at G1** |
| Trainer | KAT | assigned |
| Specialization | TBD | **Owner selects** (`KAT-004` scope 5) |
| Dataset provenance / licence / size | TBD | **Owner approves** |
| Baseline / holdout / regression / forgetting | all `null` | **not established** — blocks G1 |
| Checkpoints | `[]` | none |
| Training stage | `not_started` | confirmed |
| Inference / deployment | `not_deployed` / `not_deployed` | `deployment_approved: false` |
| Compute preference | Colab + QLoRA/Unsloth; local Unsloth Studio fallback; "free (pending quota verification)" | **unverified** |
| Known strengths / weaknesses / tools | all `[]` | not yet characterised |

**Level 0.** No capability claims are made for BABY-001 and none may be until a G2 review exists.

---

## 5. Local artifact inventory (read-only, from ATLAS checkpoint)

Recorded here so no one mistakes an artifact for something it is not.

| Artifact | Reality | Trainable? |
| --- | --- | --- |
| `Qwen3-1.7B-Q4_K_M.gguf` (1,107,409,376 B, sha256 `ba491cf4…24b6b7`) | Quantized **inference** artifact | **NO** |
| `Qwen3-4B-Instruct-2507` adapter / notebook | 4B pilot, **different model** | **NO** — never apply to 1.7B |
| `Chief_of_Staff_V1.zip` (245,571,006 B, sha256 `b6bc7343…d5d85a8`) | Prior pilot artefact | separate; not BABY-001 |
| Qwen3-1.7B trainable safetensors | **NOT PRESENT** in inspected cache | must be obtained before training |
| Bonsai-27B weights | **NOT PRESENT** | separate program, not started |

The current local Go/No-Go blocker is concrete: **BABY-001 cannot be trained because the trainable base weights are not on disk.** This is consistent with `KAT-004` and is not a new finding.

---

## 6. Mentor lanes (internal workforce track)

| Lane | Mentor | Mentee specialization | First lesson | Training use |
| --- | --- | --- | --- | --- |
| `CHATGPT 00` | CHATGPT 00 | Antigravity maintenance & runtime readiness | `MENTORSHIP-001` (2026-11-27) | internal only |
| `CHATGPT 009` | CHATGPT 009 | Knowledge source / creative asset library | `MENTORSHIP-001-Metadata-First-Asset-Governance` | **NOT APPROVED FOR FINE-TUNING** |
| `Arena 001` | Arena 001 | Procedural Blender / wattle-and-daub | `MENTORSHIP-LESSON-001-Deterministic-Procedural-Geometry` | **NOT CLEARED** |
| `CHATGPT 003` | CHATGPT 003 | Academy onboarding | see lane report 2026-11-27 | unknown |

Rules for this track: lessons are **not** transferable to a Nursery student without the `05` §3 portability test and a G1 review. A lesson marked "NOT CLEARED" by its author remains not cleared regardless of who wants to use it.

---

## 7. Known defects and open risks

### 7.1 Base-model revision is unresolved
`student-record.json` records the model name and a repo URL but **no exact revision/commit hash**. The Owner's requirement (`03` §2) demands an exact revision. G1 **cannot** be approved for BABY-001 until a specific revision (or "latest, pinned on download date, hash recorded") is pinned in this registry.

### 7.2 `teacher: "TBD"` conflicts with the Owner's assignment
`student-record.json` still says `"teacher": "TBD"`, yet `KAT-004` and the ATLAS checkpoint both assign KAT. This is a **stale record**, not a decision to reopen.
**Recommended action:** the Nursery record is KAT's file and must not be edited by any reviewer; KAT updates it to name the teacher when executing `KAT-004`, and cites this registry. ARENA will not edit it.

### 7.3 Documentation drift — two naming systems
The Nursery and Task layers use `BABY-001`; this registry uses `S-01`. Both refer to the same model. Mitigation: `S-01 = BABY-001` is now recorded in §4 and the mapping is authoritative. Future records must use both (`S-01 / BABY-001`). **No file was renamed.**

### 7.4 Two "Arena" identities exist — deliberate, not a duplicate
- **Arena 001** — a Dropbox agent workspace (mentor lane, Blender).
- **ARENA AI** — this Council seat (C-03), the quality gate.

They are different entities with similar names. Do not merge, rename, or reassign either. Reports from Arena 001 are **evidence for** ARENA AI to review, never ARENA AI's own verdict.

### 7.5 `KAT-003` is correctly held
`KAT-003` overlaps `OPENCODE-UNSLOTH-001` and is held until OpenCode reports. Recorded so no one "helpfully" starts it.

### 7.6 Exposed credential (Owner action, not Academy action)
The ATLAS checkpoint records a plaintext bearer credential in a historical report requiring rotation. It is **not** reproduced here. Academy agents must not read, copy, or echo that value. Rotation remains an Owner action.

---

## 8. Open items requiring Council / Owner input

1. **Does the Owner intend four Nursery students?** Only BABY-001 exists. If yes, BABY-002…004 must be registered with base models — the `next_student_id: BABY-002` counter is ready. If "four programs" meant the mentor lanes, this section can be closed.
2. **Exact base revision for BABY-001** (§7.1).
3. **Specialization choice** — KAT proposes, Owner selects (`KAT-004` scope 5).
4. **Dataset and licence approval** for BABY-001.
5. **Compute route approval** — free-tier quota is unverified; the current standing rule is no paid compute without Owner authorization.
6. **Whether mentor lessons should feed training at all**, and under what sanitisation + portability conditions.
7. **Whether the Academy should mirror into Google Drive** — the repo is authoritative until the Owner says otherwise.

No item here is resolved by assumption.

---

## 9. Document register

| Document | Purpose | Version | Status |
| --- | --- | --- | --- |
| `SOURCE_INSTRUCTION_2026-11-28.md` | Immutable record of the Owner's instruction | 1.0 | ACTIVE |
| `00_CHARTER.md` | Purpose, roles, preservation commitments, non-negotiables | 1.0 | ACTIVE |
| `01_AUTHORITY_AND_GATES.md` | Workflow, authority matrix, G1/G2/G3 | 1.0 | ACTIVE |
| `02_TRAINER_ACCESS_MODEL.md` | One-trainer-one-student, access envelope, isolation | 1.0 | ACTIVE |
| `03_TRAINING_CYCLE_REQUIREMENTS.md` | Mandatory/conditional cycle fields, evidence packages | 1.0 | ACTIVE |
| `04_EVALUATION_AND_PROMOTION.md` | Capability set, scoring, verdicts, promotion ladder | 1.0 | ACTIVE |
| `05_TEACHING_RULES_AND_CHANGE_CONTROL.md` | No lateral propagation, portability, checkpoints, spend | 1.0 | ACTIVE |
| `06_CONTINUITY_AND_SCALING.md` | Degradation, gate continuity, adding trainers/students | 1.0 | ACTIVE |
| `07_ARENA_REVIEW_PROCEDURE.md` | Review checklists, red flags, review records, appeals | 1.0 | ACTIVE |
| `08_REGISTRY.md` | Single source of truth for members, assignments, approvals | **1.1** | ACTIVE |
| `BASELINE_SNAPSHOT_2026-11-28.md` | First evidence-backed state capture | 1.0 | ACTIVE |

---

## 10. Change log

| Date | Change | By | Reason |
| --- | --- | --- | --- |
| 2026-11-28 | Academy established; documents 00–08 created; KAT program recorded | ARENA AI | Owner instruction |
| 2026-11-28 | **v1.1:** placeholders replaced with sourced fact; mentor-vs-trainer distinction recorded; BABY-001 profile recorded; artifact inventory added; §7 defects and §8 open items documented | ARENA AI | Live Dropbox verification (Nursery index, student record, KAT-004, ATLAS checkpoint, four mentor reports) |
