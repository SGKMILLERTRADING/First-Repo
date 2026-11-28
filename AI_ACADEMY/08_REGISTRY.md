# AI ACADEMY — REGISTRY

**Document:** 08_REGISTRY
**Version:** 1.0
**Effective:** 2026-11-28
**Status:** ACTIVE — starting structure

This registry is the single source of truth for Academy membership, assignments, and approvals. It is **amended, never erased**; historical states stay readable.

**Honesty note:** the Owner's instruction establishes the structure and names KAT as an existing trainer with existing student-model work. It does **not** supply the other trainers' names, student model identities, base revisions, or workspaces. Those rows are marked `UNCONFIRMED` on purpose. This registry must not be filled with guesses; the Council and Owner supply the facts, and ARENA reviews before entries become authoritative.

---

## 1. Council

| ID | Role | Identity | Status | Notes |
| --- | --- | --- | --- | --- |
| C-00 | Owner | Owner (`SGKMILLERTRADING`) | ACTIVE | Final authority. Only role that authorizes spend, promotion, deployment, base-model change, policy change. |
| C-01 | Senior curriculum & oversight | Main ChatGPT account | ACTIVE | Curriculum design, lesson authoring, weakness analysis, evaluation design, coordination, trainer-assignment recommendations. |
| C-02 | Technical research | ATLAS | ACTIVE | Model research, methodology, datasets, evaluations, documentation, risks, costs, training reports. |
| C-03 | Review & quality control | ARENA AI (Arena Agent Mode) | ACTIVE | G1/G2 verdicts, emergency halts, review records. Cannot spend, promote, deploy, or override the Owner. |

---

## 2. Trainers

| ID | Trainer | Assigned student | Workspace | Status | Notes |
| --- | --- | --- | --- | --- | --- |
| T-01 | **KAT** | S-01 | UNCONFIRMED | ACTIVE (existing program) | Existing student-model work continues; brought under Academy gates from 2026-11-28 forward. |
| T-02 | UNCONFIRMED | S-02 | UNCONFIRMED | PENDING | Second program — awaiting Council/Owner facts. |
| T-03 | UNCONFIRMED | S-03 | UNCONFIRMED | PENDING | Third program — awaiting Council/Owner facts. |
| T-04 | UNCONFIRMED | S-04 | UNCONFIRMED | PENDING | Fourth program — awaiting Council/Owner facts. |

The starting structure is approximately four trainer/student programs. **Four is not a limit.** See `06` §4 for the registration procedure; additional rows append to this table without any structural change.

---

## 3. Students

| ID | Trainer | Base model | Exact revision | Context | Level | Specialty | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S-01 | T-01 (KAT) | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | 0 | UNCONFIRMED | REGISTERED |
| S-02 | T-02 | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | — | UNCONFIRMED | PENDING |
| S-03 | T-03 | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | — | UNCONFIRMED | PENDING |
| S-04 | T-04 | UNCONFIRMED | UNCONFIRMED | UNCONFIRMED | — | UNCONFIRMED | PENDING |

Level definitions: `04` §5 (0 Registered → 4 Autonomous specialist).

**Data to be supplied per student before its first G1:** base model, exact revision, licence, tokenizer/chat template, max and effective context, tool-call format, known weaknesses, hardware profile, intended OpenMausBot role, workspace path.

---

## 4. Lessons (approved library)

| Lesson ID | Title | Version | Capability | Origin | G1 record | Portability | Applies to |
| --- | --- | --- | --- | --- | --- | --- | --- |
| — | *none yet registered* | — | — | — | — | — | — |

Rules: only ARENA may mark a lesson `PORTABLE`. Portability is per-model, never universal (`05` §3). Lessons in DRAFT or PROPOSED are not listed here and are not trainable.

---

## 5. Datasets (approved)

| Dataset ID | Name | Version | Licence | Provenance | PII treatment | Approved for |
| --- | --- | --- | --- | --- | --- | --- |
| — | *none yet registered* | — | — | — | — | — |

Rules: an unregistered dataset is unapproved. Checksums are recorded at registration and re-verified at use.

---

## 6. Training cycles

| Cycle ID | Student | Lesson | Status | G1 | G2 | Owner decision |
| --- | --- | --- | --- | --- | --- | --- |
| — | *none yet opened* | — | — | — | — | — |

Cycle IDs follow `ACAD-<YYYY>-<NNN>` and are never reused (`03` §4).

---

## 7. Checkpoints

| Checkpoint ID | Student | Base revision | Cycle | Created | Integrity | Restore tested |
| --- | --- | --- | --- | --- | --- | --- |
| — | *none yet registered* | — | — | — | — | — |

Existing KAT checkpoints are to be recorded here before the next cycle begins. Nothing is migrated, moved, or overwritten — only referenced.

---

## 8. Open items requiring Council / Owner input

These are recorded so the Academy does not silently invent them:

1. **Identity of trainers T-02 … T-04** and their assigned students.
2. **S-01 (KAT's student) technical profile** — base model, revision, context, workspace path.
3. **Existing KAT checkpoints and reports** — where they live, so they can be referenced without being moved.
4. **OpenMausBot role definitions** for each of the four students.
5. **Which existing datasets** are approved, and where their licences are recorded.
6. **Existing compute/quota arrangements** already in place (no new spend implied).
7. **Whether the Academy workspace should also mirror into the existing Drive layout** (`AI_Team_Workspace/`) — the repository is authoritative until the Owner directs otherwise.

Each item is resolved by recording the fact here, with its source and date. No item is resolved by assumption.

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
| `08_REGISTRY.md` | Single source of truth for members, assignments, approvals | 1.0 | ACTIVE |

---

## 10. Change log

| Date | Change | By | Reason |
| --- | --- | --- | --- |
| 2026-11-28 | Academy established; documents 00–08 created; KAT program recorded | ARENA AI | Owner instruction (AI Academy — Senior Oversight Task Update) |
