# AI ACADEMY — TRAINING CYCLE REQUIREMENTS

**Document:** 03_TRAINING_CYCLE_REQUIREMENTS
**Version:** 1.0
**Effective:** 2026-11-28
**Rule source:** Owner instruction §4

---

## 1. Purpose

A training cycle is only approvable if it is **specified before it runs**. This document defines what "specified" means, which fields are mandatory, and what evidence each field requires.

A cycle that cannot fill the mandatory fields is not ready for G1. It is not rejected — it is returned to research.

---

## 2. Mandatory fields (all five required)

| # | Field | Question it answers | Evidence required |
| --- | --- | --- | --- |
| 1 | **Target model** | Exactly which student is being trained? | Registry ID, current base model + revision, current checkpoint reference |
| 2 | **Lesson / objective** | Exactly what capability is being taught? | Lesson document with scope, in-scope and out-of-scope behaviours, worked examples, and failure modes to avoid |
| 3 | **Dataset / material** | What approved information will be used? | Dataset registry ID, version, licence, provenance, size, filtering/sanitization record, PII/deduplication treatment |
| 4 | **Evaluation** | What measurable tests show whether the lesson worked? | Pre-registered evaluation protocol: test items, scoring rubric, pass thresholds, baseline procedure, held-out set definition |
| 5 | **Checkpoint / rollback** | What recoverable state exists before training? | Checkpoint ID, storage location, integrity verification, restore procedure, and a tested restore (or a documented test plan if the cycle is pre-first-run) |

Missing any of these five blocks G1. There is no "we'll define evaluation after we see output."

---

## 3. Conditional fields (required where applicable)

Record these when the cycle touches them; mark `N/A — <reason>` when genuinely not applicable.

| Field | Record when | Evidence |
| --- | --- | --- |
| Base model and exact revision | Always | Model card / provider revision string, download date, checksum |
| Training method | Always | Method class (e.g. SFT, LoRA/QLoRA, DPO, distillation, prompt/program-level), key hyperparameters, library versions |
| Context requirements | Context-sensitive tasks | Max context used in training vs. inference, truncation policy, long-input handling |
| Hardware / cloud requirements | Always | GPU type/count, VRAM, runtime, provider, region |
| Cost and quota constraints | Anything non-free | Estimate, ceiling, quota source, approval reference for spend |
| Risks | Always | Technical, quality, safety, licensing, reputational, data-protection; each with mitigation |
| Licensing | Any third-party data/model | Licence name, redistribution rights, commercial-use status, attribution obligations |
| Expected OpenMausBot role | Any model intended for deployment | Role statement, required capabilities, interfaces, SLA expectations |
| Tool-use requirements | Any tool-calling capability | Tool schema, sandbox limits, side-effect policy, error-handling expectations |
| Pre-training baseline score | Always before G1 approval | Baseline run output on the **same** evaluation protocol |
| Post-training score | Always at G2 | Post run output on the same protocol, plus per-capability breakdown |
| Failures and regressions | Always at G2 | Enumerated failures, regressions vs. baseline, severity, suspected cause |

---

## 4. Cycle record identity

Every cycle gets an immutable ID:

```
ACAD-<YYYY>-<NNN>        e.g. ACAD-2026-001
```

Rules:

- IDs are never reused, even for abandoned cycles.
- Corrections are amendments (`ACAD-2026-001-A1`), not edits in place.
- The cycle record links to: lesson doc, dataset registry entries, evaluation protocol, checkpoint refs, G1 record, assignment record, evaluation outputs, G2 record, Owner decision.
- The record survives failure, rejection, and abandonment. Failed cycles are evidence.

---

## 5. Pre-training baseline discipline

The baseline is the control group. Without it, improvement cannot be claimed.

- Run the evaluation **before** training, on the exact checkpoint that will be trained, using the exact protocol that will judge the result.
- Record per-capability scores, not just an aggregate.
- Store baseline outputs verbatim where feasible.
- If the protocol changes after baselining, the baseline is invalid and must be re-run.

A cycle that reports a post-training score without a comparable baseline gets a G2 verdict of **INSUFFICIENT EVIDENCE**.

---

## 6. Rollback discipline

- A good checkpoint is never overwritten. New checkpoints get new IDs.
- Checkpoint IDs encode: pair, base revision, cycle ID, date, and purpose.
- Integrity is verified (checksum or equivalent) at creation and again at restore.
- A rollback plan names the exact command/procedure and the exact target checkpoint.
- Rollback is tested at least once per program; until tested, it is documented as **UNVERIFIED** and this is disclosed at G1.
- Destructive checkpoint deletion requires explicit Owner authorization and is expected to be rare.

---

## 7. Change control during a cycle

Once approved at G1, the cycle is frozen. Mid-cycle changes require:

| Change | Requires |
| --- | --- |
| Dataset version or content | New G1 review |
| Lesson scope | New G1 review |
| Evaluation protocol or thresholds | New G1 review; baseline re-run |
| Base model or revision | New G1 review + Owner approval |
| Training method | New G1 review + Owner approval |
| Hyperparameters within pre-approved ranges | Logged; notify ARENA in the cycle record |
| Hardware/provider | Logged if cost ceiling unaffected; G1 review if cost or reproducibility changes |

Undisclosed mid-cycle changes invalidate the cycle's results.

---

## 8. Minimum evidence package at G1

```
[ ] Cycle record (ACAD-YYYY-NNN) with all five mandatory fields
[ ] Lesson document (versioned)
[ ] Dataset registry entries with licences and provenance
[ ] Evaluation protocol, pre-registered and versioned
[ ] Baseline scores on that protocol
[ ] Checkpoint + rollback plan (+ integrity proof, + restore test status)
[ ] Risk register entries for this cycle
[ ] Cost/quota statement (or "zero-cost" declaration)
[ ] Trainer assignment proposal and access envelope
[ ] Owner-visible summary (one page, plain language)
```

---

## 9. Minimum evidence package at G2

```
[ ] Post-training scores on the same protocol, per capability
[ ] Side-by-side baseline vs. post comparison
[ ] Verbatim sample outputs (representative, not cherry-picked)
[ ] Failure list and regression list with severity
[ ] Held-out/generalization results (not only trained-on items)
[ ] Contamination check (see 04 §6)
[ ] Cost actually incurred vs. approved ceiling
[ ] Deviations from the approved plan, disclosed
[ ] Trainer's own assessment, explicitly marked as a claim to be verified
[ ] Checkpoint(s) produced, with integrity proofs
[ ] Recommended disposition and rationale
```

Incomplete G2 packages are returned, not judged on partial evidence.
