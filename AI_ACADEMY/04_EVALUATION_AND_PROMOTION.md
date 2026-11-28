# AI ACADEMY — EVALUATION AND PROMOTION STANDARD

**Document:** 04_EVALUATION_AND_PROMOTION
**Version:** 1.0
**Effective:** 2026-11-28
**Rule source:** Owner instruction §6

---

## 1. Quality over quantity

The Academy's output metric is **reliable specialists doing useful work**, not models produced. A model that completes training has achieved nothing until it passes evaluation.

Completion of training is an event. Promotion is a decision. They are not the same thing.

---

## 2. Capability evaluation set

Every student is scored on these capabilities. Cycles target one or a few; the **program-level** evaluation covers all of them, so specialization cannot hide a disabling weakness.

| # | Capability | What is measured |
| --- | --- | --- |
| 1 | **Instruction following** | Constraint adherence, negative constraints, format requirements, multi-step instructions |
| 2 | **Memory / context handling** | Retaining key facts across long inputs, resolving references, not losing earlier constraints |
| 3 | **Reasoning** | Multi-step deduction, arithmetic/logic, consistency under rephrasing |
| 4 | **Writing** | Clarity, structure, tone control, audience adaptation, factual restraint |
| 5 | **Coding** | Correctness, running the code, edge cases, explanation accuracy, refusal to invent APIs |
| 6 | **Tool calling** | Correct tool selection, valid arguments, error handling, no unauthorized side effects |
| 7 | **Structured output** | Valid JSON/schema conformance, no trailing prose, correct types, graceful failure |
| 8 | **Research** | Source discipline, distinguishing claim from evidence, admitting what is unknown |
| 9 | **Domain specialization** | Accuracy and depth in the assigned specialty |
| 10 | **Error recovery** | Detecting its own failure, correcting rather than compounding it |
| 11 | **Hallucination resistance** | Refusing to invent facts, citing uncertainty, resisting leading prompts |
| 12 | **Long-running task reliability** | Completing multi-stage work without drift, silent scope loss, or premature "done" claims |

---

## 3. Scoring

- Each capability is scored on a **0–4 rubric** applied to pre-registered test items:
  - `0` — fails; unusable
  - `1` — major gaps; requires supervision
  - `2` — adequate with review
  - `3` — reliable; occasional minor issues
  - `4` — reliable and generalizes beyond trained examples
- Record **per-item results**, not only averages. Averages hide category collapse.
- Record **variance across runs** where the model is non-deterministic. A single lucky run is not a score.
- Trained-on items and held-out items are scored **separately**. Only held-out results count toward promotion.

---

## 4. Quality verdicts (ARENA, G2)

| Verdict | Meaning | Typical next step |
| --- | --- | --- |
| **PROMOTE** | Meets thresholds on held-out items, no disqualifying regression, evidence complete | Owner decision to deploy |
| **PROMOTE WITH CONDITIONS** | Meets core thresholds; named residual weaknesses acceptable for a bounded role | Owner decision; conditions tracked |
| **RETRAIN** | Lesson was sound; result insufficient; cause identified as training-side | New or amended cycle |
| **REASSIGN** | Model is competent but unsuited to the intended role | Council reassignment proposal |
| **DOWNGRADE** | Regression or newly discovered weakness vs. an existing baseline | Roll back or restrict scope |
| **REJECT** | Capability not achieved, or integrity/safety failure, or evidence invalid | Retire from consideration; preserve evidence |
| **INSUFFICIENT EVIDENCE** | Package incomplete, baseline missing, contamination suspected, protocol drifted | Return to trainer; do not decide |

A verdict is a **quality judgement**, not an authorization. Deployment remains an Owner decision (`01` §3, G3).

---

## 5. Programme-level promotion ladder

A student advances by demonstrated performance, not by tenure.

**Level 0 — Registered.** Named in the registry; no capability claims.
**Level 1 — Sandboxed.** Runs approved tasks in an isolated environment under supervision; output reviewed before use.
**Level 2 — Supervised.** Handles real tasks with human/agent review of every deliverable.
**Level 3 — Monitored.** Handles scoped production work with sampling-based review and a rollback path.
**Level 4 — Autonomous specialist.** Scoped production work with exception-based review only.

Rules:

- Promotion requires a G2 verdict of PROMOTE (or PROMOTE WITH CONDITIONS covering the target level) plus Owner approval.
- Advancement is one level at a time unless the Owner explicitly authorizes otherwise.
- Demotion is always permitted and requires no consensus — ARENA may recommend, Owner decides.
- Every level carries a written **scope of authority** and an explicit **halt condition**.

---

## 6. Evidence integrity and contamination

Evaluation is worthless if the model has seen the test.

Required checks before any G2 verdict:

1. **Held-out separation** — evaluation items were never in training data, and were not paraphrased into it.
2. **Decontamination scan** — n-gram or embedding similarity between training data and test items, reported with thresholds.
3. **Leakage audit** — no answer keys, rubrics, or expected outputs present in training material.
4. **Protocol drift check** — the protocol used at evaluation is the one registered at G1.
5. **Reproducibility** — seeds, versions, and settings recorded; a second run attempted where feasible.

Suspected contamination yields **INSUFFICIENT EVIDENCE** and an immediate ARENA halt until resolved. Silent contamination is treated as a serious integrity failure, not a mistake.

---

## 7. Anti-cheating provisions

The following invalidate a cycle:

- Tuning on test items after seeing them.
- Reporting only passing items.
- Redefining thresholds after results.
- Substituting a different checkpoint mid-evaluation.
- Using a stronger model's outputs as the student's own outputs.
- Post-editing model output before scoring without disclosure.

ARENA records the finding, the run is frozen, and the Owner decides the remedy. Findings are retained even if the cycle is later re-run cleanly.

---

## 8. Regressions and safety

A capability gain never excuses a regression in:

- Instruction following on safety-relevant constraints.
- Refusal behaviour where refusal is correct.
- Hallucination resistance.
- Hallucination-free reporting of its own actions (no claiming work it did not do).
- Tool-use safety (no unauthorized side effects).

A regression in any of these is **disqualifying** for promotion at any level, regardless of score gains elsewhere. This is a hard stop, not a trade-off.

---

## 9. Baseline and comparability

- Every cycle reports baseline vs. post on the same protocol.
- Cross-model comparisons use the same protocol; otherwise they are labelled **non-comparable** and excluded from promotion reasoning.
- Model-specific limitations are recorded, not normalized away: "model A scores higher on coding" is only meaningful if both were tested identically.

---

## 10. Retirement

A deployed specialist is retired or downgraded when:

- It fails monitoring thresholds.
- Its role changes.
- Its base model is superseded with Owner approval.
- A safety or reliability concern is found.

Retirement preserves evidence and checkpoint history. Nothing is deleted to tidy up.
