# AI ACADEMY — AUTHORITY MATRIX AND GATES

**Document:** 01_AUTHORITY_AND_GATES
**Version:** 1.0
**Effective:** 2026-11-28

---

## 1. Canonical workflow

```
Owner direction
   ↓
Senior Council research / design            (Main ChatGPT + ATLAS)
   ↓
Training lesson + evaluation plan           (Main ChatGPT leads; ATLAS supplies evidence)
   ↓
G1 — ARENA review / quality gate
   ↓
Approved lesson assigned to the correct trainer      (Council assignment, Owner-visible)
   ↓
Trainer teaches its assigned model                   (trainer scope only)
   ↓
Model evaluated                                      (pre-registered evaluation)
   ↓
Results return to the Senior Council
   ↓
G2 — ARENA review of results
   ↓
Owner decision: promote / retrain / reassign / downgrade / reject
   ↓
Deployment or retraining  →  evidence archived
```

Gates are **mandatory**. A gate may be waived only by the Owner, in writing, and the waiver is recorded in the cycle's Review Record.

---

## 2. Authority matrix

`A` = accountable (owns the outcome) · `R` = responsible (does the work) · `C` = consulted · `I` = informed · `—` = not permitted

| Activity | Owner | Main ChatGPT | ATLAS | ARENA | Trainer | Student |
| --- | --- | --- | --- | --- | --- | --- |
| Set Academy direction, priorities, budget | **A/R** | C | C | C | I | I |
| Propose curriculum | I | **A/R** | C | C | — | — |
| Technical / model research | I | C | **A/R** | C | — | — |
| Draft lesson + evaluation plan | I | **A/R** | R | C | C (practical constraints only) | — |
| **G1: approve lesson / plan** | I | C | C | **A/R** | I | — |
| Assign approved lesson to a trainer | **A** | R | C | C | I | — |
| Execute approved training | I | I | C | I | **A/R** (own model only) | — |
| Evaluate trained model | I | C | R | C | **R** (produces evidence) | — |
| **G2: review results / quality verdict** | I | C | C | **A/R** | I | — |
| **Promote / retrain / reassign / downgrade / reject** | **A/R** | R (recommends) | C | C (verdict input) | I | — |
| Deploy into OpenMausBot role | **A/R** | C | C | C | I | I |
| Change base model / revision | **A/R** | C | R (recommends) | C | — | — |
| Change training method | **A** | C | R | C | — | — |
| Change specialization / workspace assignment | **A/R** | R | C | C | — | — |
| Purchase compute / start paid training | **A/R** | I | R (cost estimate) | I | — | — |
| Delete or overwrite a checkpoint | **A** (rarely granted) | — | — | — | — | — |
| Register a new trainer or student | **A** | R | C | C | — | — |
| Amend Academy policy | **A** | R | C | R | — | — |
| Halt a training run for safety | **A** | C | C | **R** (may halt immediately; must notify Owner) | R (may halt own run) | — |

**Self-approval prohibition.** No role may be the sole approver of an artifact it authored. Where ARENA authors an Academy policy document, it is marked for Owner ratification.

**ARENA emergency halt.** ARENA may stop any training run immediately on evidence of data contamination, licensing breach, safety failure, or evidence loss. Halting is a protective action, not a decision about the model; the Owner decides what happens next.

---

## 3. Gate definitions

### G1 — Pre-training quality gate

Entry requires a completed Training Cycle Record (see `03`) containing at minimum: target model, objective, dataset, evaluation, checkpoint/rollback. ARENA returns one of:

- **APPROVED** — proceed to assignment.
- **APPROVED WITH CONDITIONS** — proceed only after listed conditions are met; conditions are tracked to closure.
- **RETURNED FOR CORRECTION** — specific deficiencies listed; author resubmits.
- **REJECTED** — do not proceed; reason recorded.

### G2 — Post-training results gate

Entry requires evaluation results against the **pre-registered** protocol, baseline score, post-training score, and failure/regression report. ARENA returns a **quality verdict** (see `04` §4). The verdict informs but does not replace the Owner decision.

### G3 — Deployment gate (Owner)

Applies whenever a model is given a live OpenMausBot role. Requires: Owner approval, recorded deployment scope, rollback plan, and a monitoring/retirement condition.

---

## 4. Decision rights summary

- **Owner only:** promotion, rejection, deployment, spend, base-model change, specialization change, checkpoint destruction, policy amendment, gate waiver.
- **ARENA only:** the G1 and G2 quality verdicts, and emergency halts.
- **Main ChatGPT only:** the authoritative curriculum proposal and trainer-assignment recommendation (both advisory to Owner).
- **ATLAS only:** the authoritative technical evidence package (advisory to ARENA and Owner).
- **Trainer only:** execution and evidence production within assigned scope. Trainers hold no approval authority at any gate.

No role may exercise another role's exclusive right. Disagreement escalates to the Owner with both positions recorded.

---

## 5. Escalation and deadlock

1. Reviewer disagrees with author → author resubmits with corrections or escalates to Owner.
2. ARENA and Main ChatGPT disagree → both positions recorded in the Review Record; Owner decides.
3. A required reviewer is unavailable → the item **pauses** at that gate. It does not pass by default. See `06` for continuity provisions.
4. Owner is unavailable and a decision is time-critical → the safest reversible action is taken, nothing irreversible is done, and the Owner is informed at the earliest opportunity.

---

## 6. Audit expectations

Every gate decision produces a persistent record: who reviewed, what evidence was examined, what was decided, why, conditions imposed, and what happens next. A decision with no record did not happen and must be re-taken.
