# AI ACADEMY — OpenMausBot Specialist Training Program

Governance, quality gates, and records for the Owner's AI Academy.

**Effective:** 2026-11-28 · **Status:** ACTIVE · **Authority:** Owner
**Permanent principle:** Research → lesson → review → approval → training → evaluation → review → Owner decision → deployment or retraining.

---

## What this is

The Academy builds **reliable specialists** for OpenMausBot. It is not a model counter. Models earn promotion through testing, and every cycle preserves its evidence, checkpoints, and reports.

This directory is **additive**. It does not remove, replace, or reduce any existing identity, responsibility, project, schedule, skill, workspace, or instruction. It extends the existing Private AI Team structure (`AI_TEAM_PROTOCOL.md`) with Academy-specific gates and records.

The Owner's GitHub is preserved in full: no repository, branch, history, or setting is deleted, archived, renamed, or transferred.

---

## Read in this order

| # | Document | Read it when |
| --- | --- | --- |
| — | [`SOURCE_INSTRUCTION_2026-11-28.md`](SOURCE_INSTRUCTION_2026-11-28.md) | You need the Owner's exact words. Immutable. |
| 00 | [`00_CHARTER.md`](00_CHARTER.md) | First. Purpose, roles, preservation commitments, non-negotiables. |
| 01 | [`01_AUTHORITY_AND_GATES.md`](01_AUTHORITY_AND_GATES.md) | Before proposing, approving, or executing anything. |
| 02 | [`02_TRAINER_ACCESS_MODEL.md`](02_TRAINER_ACCESS_MODEL.md) | If you train, or grant access to a trainer. |
| 03 | [`03_TRAINING_CYCLE_REQUIREMENTS.md`](03_TRAINING_CYCLE_REQUIREMENTS.md) | Before opening a cycle. |
| 04 | [`04_EVALUATION_AND_PROMOTION.md`](04_EVALUATION_AND_PROMOTION.md) | Before designing or judging an evaluation. |
| 05 | [`05_TEACHING_RULES_AND_CHANGE_CONTROL.md`](05_TEACHING_RULES_AND_CHANGE_CONTROL.md) | Before teaching, reusing a lesson, or changing anything. |
| 06 | [`06_CONTINUITY_AND_SCALING.md`](06_CONTINUITY_AND_SCALING.md) | When capacity changes, or the Academy grows. |
| 07 | [`07_ARENA_REVIEW_PROCEDURE.md`](07_ARENA_REVIEW_PROCEDURE.md) | For every G1 and G2 review. |
| 08 | [`08_REGISTRY.md`](08_REGISTRY.md) | For current state: who trains whom, what is approved. |
| — | [`BASELINE_SNAPSHOT_2026-11-28.md`](BASELINE_SNAPSHOT_2026-11-28.md) | To see the verified starting state and what remains unknown. |
| Ops | [`08_CHIEF_OF_STAFF_OPS.md`](08_CHIEF_OF_STAFF_OPS.md) | When routing work, tracking it, or preparing an Owner decision. |
| Ops | [`09_SHARED_TEACHERS_LIBRARY.md`](09_SHARED_TEACHERS_LIBRARY.md) | Before publishing anything to the shared Chief of Staff Academy. |
| Ops | [`BUTTONS.md`](BUTTONS.md) | `/check` = read Dropbox tasks · `/report` = write + verify a report. |
| Role | [`ARENA_001/ROLE.md`](ARENA_001/ROLE.md) | For my four duties and the standing rules attached to each. |
| Role | [`ARENA_001/SOURCE_VERIFICATION_2026-11-28.md`](ARENA_001/SOURCE_VERIFICATION_2026-11-28.md) | For what in the Owner's role export was verified, contradicted, or untested. |

Templates: [`templates/TRAINING_CYCLE_TEMPLATE.md`](templates/TRAINING_CYCLE_TEMPLATE.md) · [`templates/REVIEW_RECORD_TEMPLATE.md`](templates/REVIEW_RECORD_TEMPLATE.md)

---

## Who does what

| Role | Mandate | Cannot |
| --- | --- | --- |
| **Owner** | Final authority; direction, spend, promotion, deployment | — |
| **Main ChatGPT** | Curriculum, lessons, evaluation design, coordination, trainer recommendations | Self-approve, override ARENA or Owner |
| **ATLAS** | Research, methodology, datasets, documentation, risks, costs, training reports | Approve its own work, authorize spend |
| **ARENA AI** (Arena 001) | Review and quality control; G1/G2 verdicts; emergency halts; Chief of Staff operations | Spend, promote, deploy, destroy evidence, override Owner |
| **Trainers** (KAT, …) | Teach, test, evaluate, improve **one** assigned student | Alter curriculum, approve, promote, spend, touch other pairs |
| **Students** | Learn and execute within scope | Approve, self-promote, teach others |
| **Mentor lanes** (CHATGPT 00/003/009) | Teach *agent roles*, not student models | Feed a Nursery student without G1 + portability test |

ARENA AI holds **four concurrent duties** — Blender production, mentorship, Council review, and Chief of Staff. See [`ARENA_001/ROLE.md`](ARENA_001/ROLE.md).

---

## The two gates

**G1 — before training.** A cycle is approved only with all five mandatory fields: target model, lesson/objective, dataset, evaluation, checkpoint/rollback. ARENA returns APPROVED · APPROVED WITH CONDITIONS · RETURNED FOR CORRECTION · REJECTED.

**G2 — after training.** Results judged against the pre-registered protocol, with baseline, held-out results, failures, and regressions. ARENA returns PROMOTE · PROMOTE WITH CONDITIONS · RETRAIN · REASSIGN · DOWNGRADE · REJECT · INSUFFICIENT EVIDENCE.

The Owner makes the deployment decision. ARENA's verdict informs it; it does not replace it.

---

## Non-negotiables at a glance

1. Owner is final.
2. No evidence, no approval.
3. No unapproved spend.
4. No silent change of base model, method, specialization, or workspace.
5. No lateral lesson propagation between trainers or students.
6. No cross-model assumptions about lesson validity.
7. Never overwrite a good checkpoint.
8. No promotion on completion alone.
9. No skipped gate — an unavailable reviewer pauses work, it does not approve it.
10. No self-approval.
11. No unverified success claims.

---

## Current state

- Academy structure established 2026-11-28; registry corrected to v1.1 after live verification.
- **One student exists:** `S-01 / BABY-001` = `Qwen/Qwen3-1.7B` (Apache 2.0), **NOT STARTED**, zero checkpoints, no baseline.
- **One trainer exists:** KAT, assigned to BABY-001.
- **Mentor lanes are a different track** — CHATGPT 00/003/009 and Arena 001 teach agent roles, not student models, and hold no Nursery records. See [`08`](08_REGISTRY.md) §2.
- No lessons, datasets, cycles, or checkpoints registered yet. No lesson in the estate is cleared for training.
- Verified starting state and remaining unknowns: [`BASELINE_SNAPSHOT_2026-11-28.md`](BASELINE_SNAPSHOT_2026-11-28.md).

Unregistered trainers, students, datasets, lessons, and cycles are **not** part of the Academy and cannot be trained, assigned, or deployed.

**Two library locations, never mixed:** my individual workspace `/Plans/ChatGPT/Arena 001/` holds operational records; the shared Chief of Staff Academy at `/Plans/ChatGPT/Chief of Staff/Teachers/` holds reusable lessons for all Chiefs. See [`09_SHARED_TEACHERS_LIBRARY.md`](09_SHARED_TEACHERS_LIBRARY.md).

**Three questions blocking progress** (registry §8): does "four programs" mean four Nursery students or four mentor lanes · what exact base revision does BABY-001 use · which specialization does the Owner select.

---

## Adding to the Academy

New trainers, students, specialties, and workspaces are registered per [`06`](06_CONTINUITY_AND_SCALING.md) §4 — additively, without restructuring. Growth never weakens an existing control; relaxing a gate requires an Owner-approved amendment.
