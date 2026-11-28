# AI ACADEMY — TEACHING RULES AND CHANGE CONTROL

**Document:** 05_TEACHING_RULES_AND_CHANGE_CONTROL
**Version:** 1.0
**Effective:** 2026-11-28
**Rule source:** Owner instruction §5

---

## 1. No lateral propagation

**Trainers and student models must not distribute lessons to each other.**

Prohibited, without exception:

- Trainer A sending a lesson, prompt, dataset, or "worked well for my model" note to Trainer B.
- Trainer A teaching Trainer B's student, directly or by proxy.
- A student model teaching, coaching, or critiquing another student as a teacher.
- A student model requesting and receiving material from a peer.
- Shared "lesson folders," chat groups, or informal channels between trainers.

Permitted:

- Reporting a finding to the **Council** for review.
- Publishing a lesson to the **approved lesson library** after it has passed G1 and been annotated for portability.
- Reusing an approved lesson for a different model **only** after a model-specific validation pass (see §3).

Rationale: ungoverned propagation is how a flawed lesson becomes doctrine, and how one model's quirk becomes another model's corruption.

---

## 2. Lesson lifecycle

```
DRAFT → PROPOSED → G1 REVIEW → APPROVED (library) → ASSIGNED → TAUGHT → EVALUATED → G2 → PORTABLE / NON-PORTABLE
```

| State | Owner of state | Rules |
| --- | --- | --- |
| DRAFT | Author (Main ChatGPT / ATLAS) | Private; not trainable |
| PROPOSED | Author | Submitted with evaluation plan; visible to Council |
| G1 REVIEW | ARENA | Under quality review; no training may start |
| APPROVED | ARENA + Owner-visible | Lesson gets a version ID; eligible for assignment |
| ASSIGNED | Council | Bound to one trainer/student for one cycle |
| TAUGHT | Trainer | Executing against approved dataset and checkpoint |
| EVALUATED | Trainer → Council | Evidence package produced |
| PORTABLE | ARENA (after G2) | Validated for reuse, with stated applicability limits |
| NON-PORTABLE | ARENA | Valid only for the originating model/cycle; must not be reused |

Only ARENA may mark a lesson PORTABLE. Authors and trainers cannot.

---

## 3. Cross-model portability test

A lesson proven on model A is **not** assumed valid for model B. To reuse:

1. Identify the model-specific assumptions embedded in the lesson (tokenizer, chat template, context length, base capabilities, tool schema, language).
2. Run a **validation pass** on B: at minimum, baseline → short training → held-out evaluation.
3. Record the differences in outcome, not just pass/fail.
4. ARENA reviews the validation and issues a finding: `PORTABLE TO B`, `PORTABLE WITH MODIFICATIONS`, or `NOT PORTABLE`.
5. Preserve B's own requirements and limitations in its registry entry; never overwrite B's profile with A's.

A lesson marked PORTABLE never becomes "universally portable." Each student's record states what was actually validated for it.

---

## 4. Model-specific requirements are preserved

For each student, the registry records and never silently changes:

- Base model and exact revision.
- Tokenizer and chat template.
- Maximum and effective context length.
- Supported tool-call format.
- Known weaknesses and robustness limits.
- Required safety and refusal behaviour.
- Language(s) and domain scope.
- Hardware profile needed to run it.

When a base model, revision, method, specialization, or workspace changes, the change is a **controlled event**, not an edit.

---

## 5. Controlled change process

Applies to: base model, base revision, training method, specialization, workspace, tool schema, serving configuration that affects behaviour.

| Step | Actor | Requirement |
| --- | --- | --- |
| 1. Propose | Main ChatGPT / ATLAS | Written proposal: what changes, why, expected effect, risks |
| 2. Assess | ATLAS | Technical, cost, licensing, and reproducibility assessment |
| 3. Review | ARENA | Effect on evaluation comparability; whether baselines must be re-run |
| 4. Approve | **Owner** | Explicit, written authorization |
| 5. Implement | Trainer | Within approved scope only; rollback checkpoint first |
| 6. Re-baseline | Trainer | New baseline if comparability is broken |
| 7. Record | Council | Registry updated; prior state retained as history |

No step may be skipped. Silent change is a policy violation regardless of outcome quality.

---

## 6. Checkpoint rules

- **Never overwrite a good checkpoint.** New state gets a new ID.
- Checkpoints are labelled with pair, base revision, cycle ID, date, and purpose.
- A checkpoint without an integrity proof is not a rollback point.
- "Cleanup" is not a reason to delete. Storage pressure is handled by Owner-approved archival, with checksums retained.
- Deleting a checkpoint requires Owner authorization, a written justification, and confirmation that no open cycle depends on it.
- Restores are logged, and restoring an older checkpoint is itself a change event that must be reported.

---

## 7. Spend and production controls

Requires **prior Owner authorization**, in writing, recorded in the cycle or change record:

- Any paid training service or API cost.
- Compute purchase or reserved capacity.
- Renting GPU time.
- Anything that creates a recurring charge.
- Significant production changes in OpenMausBot.
- Enabling a model to take real actions with side effects.

Requirements for spend authorization requests:

- Estimated cost, ceiling, and duration.
- What is learned that cannot be learned cheaper.
- Cheaper alternatives considered and why rejected.
- Stop condition that aborts the run if cost or quality goes off-track.

Emergency stop: any agent may halt a run that is spending unexpectedly or exceeding quota, and must notify the Owner immediately. Halting is always permitted; continuing without authorization is not.

---

## 8. Lesson quality bar

Before a lesson can be approved at G1, it must:

1. State the exact capability, with in-scope and out-of-scope behaviour.
2. Include at least one worked example and one counter-example.
3. State what the model should do when it does not know.
4. Include the failure modes the lesson is designed to avoid.
5. Avoid teaching shortcuts that only work on the evaluation set.
6. Be testable: each objective maps to at least one evaluation item.
7. Declare dataset provenance and licence.
8. Fit within the target model's context and capability limits.

A lesson that cannot be tested cannot be approved.

---

## 9. Instructor conduct

Trainers must:

- Teach only approved material.
- Preserve the student's existing good behaviour unless the lesson explicitly targets it.
- Report model-specific difficulties rather than forcing the lesson through.
- Refuse to continue when evidence suggests data contamination, licence breach, or safety risk.

Trainers must not:

- Redefine the lesson mid-cycle to make results look better.
- Present a partial run as complete.
- Attribute their own reasoning to the student.
- Use unapproved external services to "improve" results.
