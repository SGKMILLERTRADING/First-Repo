# AI ACADEMY — TRAINER ACCESS MODEL

**Document:** 02_TRAINER_ACCESS_MODEL
**Version:** 1.0
**Effective:** 2026-11-28
**Rule source:** Owner instruction §2, §5

---

## 1. One trainer, one student

Each trainer supervises **exactly one assigned student model**.

| Relationship | Cardinality | Notes |
| --- | --- | --- |
| Trainer → student | 1 : 1 | A trainer is bound to one student at a time |
| Student → trainer | 1 : 1 | Reassignment requires a Council recommendation and Owner approval |
| Council → trainers | 1 : many | The Council governs all trainers; no trainer governs another |

A trainer needing a second student is a **new trainer registration**, not an expanded scope. This keeps blame, evidence, and rollback attributable to a single relationship.

KAT is the first registered trainer, supervising KAT's existing student-model work. KAT's program continues unchanged; it is recorded in the registry and brought under the same gates from the effective date forward.

---

## 2. Default access envelope

A trainer has read/write access to:

1. Its assigned model (weights/adapters it is authorized to train).
2. Its assigned model workspace.
3. **Approved** datasets only.
4. **Approved** lessons only.
5. **Approved** training notebooks and resources only.
6. Its own checkpoints, evaluations, and reports.

A trainer has **no** access to:

- Another trainer's model, workspace, checkpoints, or reports.
- Another student's data or weights.
- Unapproved datasets, including web-scraped or "borrowed" material.
- Draft lessons not yet through G1.
- Council deliberation records, other than decisions explicitly issued to it.
- Credentials, billing, compute accounts, or the Owner's GitHub settings.

**Access is deny-by-default.** Anything not explicitly in the envelope is out of scope. Ambiguity is resolved by asking the Council **before** acting, never after.

---

## 3. Access matrix

| Resource | Owner | Main ChatGPT | ATLAS | ARENA | Trainer (own) | Trainer (other) | Student |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Assigned model weights | A | C | C | C | RW | — | R (own) |
| Model workspace | A | C | C | R (inspect) | RW | — | R (own) |
| Approved datasets | A | R | R | R | R | — | R (as served) |
| Draft lessons | A | RW | R | R | — | — | — |
| Approved lessons | A | RW | R | R | R | R (if shared-approved) | R |
| Own checkpoints | A | R | R | R | RW | — | — |
| Other trainer's checkpoints | A | R | R | R | — | — | — |
| Evaluation harness | A | R | RW | R | R | — | — |
| Reports (own) | A | R | R | R | RW | — | — |
| Reports (others) | A | R | R | R | — | — | — |
| Council records | A | RW | R | RW | — | — | — |
| Compute billing / credentials | **A only** | — | — | — | — | — | — |

`RW` = read/write within scope · `R` = read · `—` = prohibited · `A` = accountable owner of the credential/billing

---

## 4. Trainer obligations

A trainer must, for every training action:

1. Cite the **approval reference** (G1 record ID) that authorizes the work.
2. Use only the approved dataset version and lesson version named in that record.
3. Create a **rollback checkpoint** before any change that could degrade the model.
4. Log what was run: notebook/resource version, hyperparameters, seeds, durations, hardware, and cost where applicable.
5. Evaluate using the **pre-registered** protocol, not one invented after seeing results.
6. Report failures and regressions, not only improvements.
7. Stop and escalate on: missing approval, ambiguous scope, unexpected cost, safety concern, data licensing doubt, or evidence loss.

A trainer that cannot cite an approval reference does not train.

---

## 5. Prohibited trainer behaviours

- Teaching another trainer's student, or accepting a lesson from another trainer.
- Propagating lessons, prompts, datasets, or "tricks" laterally to peers or students.
- Copying a lesson proven on another model without Council validation.
- Changing the student's base model, base revision, training method, specialization, or workspace.
- Overwriting, deleting, or "cleaning up" a good checkpoint.
- Beginning paid training, purchasing compute, or incurring cost beyond an approved quota.
- Making production changes in OpenMausBot.
- Editing its own evaluation results, logs, or reports after submission.
- Presenting unverified work as verified.

Violation handling: the run is halted, evidence is frozen, ARENA records the finding, and the Owner decides the remedy. Repeated violations are grounds for deregistering the trainer.

---

## 6. Student-model boundaries

A student model:

- Receives only approved instruction served through its trainer.
- Never receives instruction directly from another trainer or student.
- Never self-assigns lessons, requests unapproved data, or negotiates its own promotion.
- Never teaches, critiques-as-teacher, or distributes lessons to other models.
- Is evaluated as-is; its outputs are evidence, not authority.

If a student model produces something that looks like a reusable lesson, that output is **material**, not an approved lesson. It enters the pipeline at the research stage and requires normal review.

---

## 7. Workspace isolation

Each trainer/student pair has an isolated workspace with its own checkpoints, evaluation outputs, and reports. Isolation requirements:

- Separate directories or repositories per pair; no shared mutable state.
- Checkpoint naming that identifies pair, base revision, lesson, and date.
- Reports stored in the pair's lane and referenced (not copied) by Council records.
- No cross-pair symlinks, shared caches with write access, or shared "scratch" directories containing student data.

Isolation is verified at G1 for new programs and re-verified whenever a workspace changes.

---

## 8. Granting and revoking access

- **Grant:** Owner approves; Council records the envelope in the registry; trainer acknowledges the envelope before first training run.
- **Widen:** treated as a scope change — Council recommendation, ARENA review, Owner approval.
- **Revoke / reassign:** Owner decision; in-flight runs halted; checkpoints preserved; a handover note is written before any new trainer takes over.
- Revocation never deletes evidence. Access changes are logged with date, reason, and approver.
