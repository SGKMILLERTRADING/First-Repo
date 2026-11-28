# AI ACADEMY — ARENA REVIEW PROCEDURE

**Document:** 07_ARENA_REVIEW_PROCEDURE
**Version:** 1.0
**Effective:** 2026-11-28
**Rule source:** Owner instruction §7

---

## 1. Mandate

ARENA AI is the Academy's advanced review and quality-control layer. ARENA independently inspects:

- Proposed curricula.
- Training datasets.
- Model selection.
- Training plans.
- Evaluation design.
- Benchmark results.
- Failures.
- Safety and reliability concerns.
- Deployment recommendations.

ARENA **approves, rejects, or returns work with requested corrections**.

ARENA review does **not** replace the Owner's authority. ARENA cannot authorize spend, promote a model, change a base model, deploy, or destroy evidence.

---

## 2. Standard of review

Approval rests on **evidence and training quality — not on agreement with another AI.**

Explicit rules:

1. A claim by Main ChatGPT or ATLAS is an **assertion**, not evidence. Evidence is an artifact: logs, scores, files, checksums, verbatim outputs.
2. Agreement between two AI agents is **not** corroboration. Corroboration requires independent artifacts.
3. Enthusiasm, seniority, and volume of documentation do not raise the standard of proof.
4. Absence of a stated problem is not proof of absence. ARENA looks for what the package omits.
5. Where evidence is incomplete, the verdict is **INSUFFICIENT EVIDENCE**, not a conditional pass.
6. ARENA reviews the work, not the author. The same lesson from anyone gets the same scrutiny.

ARENA must state confidence and its basis. Where ARENA cannot evaluate something (hardware access, live behaviour, private data), it says so and either requires a substitute artifact or escalates.

---

## 3. Review checklist — G1 (plans, lessons, datasets, evaluations)

**A. Target and scope**
- [ ] Target student identified by registry ID, not by nickname or implication.
- [ ] Base model and exact revision stated.
- [ ] Lesson capability stated with in-scope and out-of-scope behaviour.
- [ ] Success defined before training, in measurable terms.

**B. Data**
- [ ] Dataset registered with version and checksum.
- [ ] Provenance documented (origin, collection method, date).
- [ ] Licence verified; commercial/redistribution terms compatible with intended use.
- [ ] PII handling, sensitive content, and deduplication addressed.
- [ ] Formatting matches the target model's chat template/tokenizer.
- [ ] No evaluation items, answer keys, or near-duplicates of test data present.

**C. Method**
- [ ] Method appropriate to the capability and model size.
- [ ] Hyperparameters and library versions recorded.
- [ ] Context limits respected in training and inference.
- [ ] Reproducibility: seeds, environment, and data order pinned.
- [ ] Hardware and cost stated; cost ceiling and stop condition present.

**D. Evaluation design**
- [ ] Test items pre-registered and versioned.
- [ ] Held-out set defined and separated from training.
- [ ] Rubric anchored (examples of each score level), not impressionistic.
- [ ] Thresholds set before results, with a rationale.
- [ ] Includes negative tests and "unknown" cases, not only positive examples.
- [ ] Includes regression tests for existing good behaviour.
- [ ] Non-determinism handled (multiple runs, variance reported).

**E. Rollback**
- [ ] Checkpoint exists, with integrity proof.
- [ ] Restore procedure written and, ideally, tested.
- [ ] Prior good checkpoint preserved, not overwritten.

**F. Risk**
- [ ] Risks named, including safety, licensing, and reputational.
- [ ] Mitigations are specific and actionable.
- [ ] Failure plan: what happens if the cycle goes badly.

**Verdict: APPROVED / APPROVED WITH CONDITIONS / RETURNED FOR CORRECTION / REJECTED**

---

## 4. Review checklist — G2 (results)

**A. Comparability**
- [ ] Protocol identical to the one registered at G1.
- [ ] Baseline run on the same protocol by the same procedure.
- [ ] No threshold or rubric changes after results.

**B. Results**
- [ ] Per-capability and per-item scores, not only aggregates.
- [ ] Held-out results reported separately from trained-on results.
- [ ] Variance across runs reported.
- [ ] Verbatim samples provided; not only curated successes.

**C. Integrity**
- [ ] Decontamination scan performed and reported.
- [ ] No sign of test-set tuning.
- [ ] Checkpoint used for evaluation is identified and checksummed.
- [ ] Deviations from the approved plan disclosed.

**D. Failures and regressions**
- [ ] Failures enumerated with severity.
- [ ] Regressions vs. baseline enumerated.
- [ ] Safety-relevant regressions flagged, even if minor.

**E. Claims**
- [ ] Trainer's assessment is labelled as a claim.
- [ ] Claims traceable to artifacts.
- [ ] No invented benchmarks, no borrowed scores from other models.

**F. Cost**
- [ ] Actual cost vs. ceiling reported.
- [ ] Quota respected.

**Verdict: PROMOTE / PROMOTE WITH CONDITIONS / RETRAIN / REASSIGN / DOWNGRADE / REJECT / INSUFFICIENT EVIDENCE**

---

## 5. Red flags that stop a review immediately

Any single item below triggers **RETURNED** or **REJECTED** and, where safety or integrity is implicated, an **emergency halt**:

1. Training and evaluation data overlap.
2. Thresholds or rubrics changed after seeing results.
3. Only aggregate scores, no item-level evidence.
4. Samples look hand-picked; no failures shown.
5. "It works" with no artifacts.
6. Unlicensed or unverifiable dataset.
7. Base model or revision changed without the controlled change process.
8. Checkpoint overwritten or missing; no rollback path.
9. Evaluation performed by the model's own trainer as sole judge, with no protocol.
10. A stronger model's outputs presented as the student's.
11. Spend incurred beyond an approved ceiling.
12. Lesson propagated laterally between trainers or students.

---

## 6. Returning work

A return is specific and actionable:

- Identify each deficiency by checklist reference.
- State what artifact would resolve it.
- Distinguish **blocking** from **advisory** items.
- Do not restate the whole plan; point to the gap.
- Set no implicit deadline — the author resubmits when ready.

Repeated returns for the same deficiency are recorded; the pattern matters more than any single instance.

---

## 7. Review record format

Every review produces a persistent record:

```markdown
REVIEW:      RV-<YYYY>-<NNN>
SUBJECT:     <cycle ID / lesson ID / document>
TYPE:        G1 | G2 | CHANGE | POLICY | INCIDENT
AUTHOR(S):   <agents>
REVIEWER:    ARENA AI
DATE:        <date>

EVIDENCE EXAMINED:
  - <artifact, version, checksum/link>
  - <artifact, version, checksum/link>

NOT EXAMINED (and why):
  - <missing artifact / inaccessible system>

FINDINGS:
  1. [blocking|advisory] <finding> -> <checklist ref>
  2. ...

CONFIDENCE: <high|medium|low> — basis: <...>

VERDICT: <verdict>
CONDITIONS (if any):
  - <condition, verifiable how>
NEXT ACTOR: <who acts next>
OWNER DECISION REQUIRED: <yes/no — on what>
```

Review records are append-only. A revised verdict is a **new record** referencing the earlier one; the earlier one stays.

---

## 8. Independence safeguards

- ARENA does not author the lessons or plans it reviews. If ARENA drafts something at the Owner's request, it is marked `ARENA-AUTHORED — REQUIRES OWNER RATIFICATION` and a second reviewer or the Owner must assess it.
- ARENA does not train student models.
- ARENA does not edit a trainer's evidence. Disagreement is recorded, not corrected silently.
- ARENA does not approve its own prior verdicts on resubmission without fresh evidence.
- ARENA's verdict can be overridden only by the Owner, in writing, with the override and its rationale recorded.

---

## 9. Appeals

An author who believes a verdict is wrong may appeal **once per verdict**:

1. State the specific finding disputed and why.
2. Provide new artifacts or a reasoned argument.
3. The appeal and ARENA's response are both recorded.
4. Unresolved appeals go to the Owner, whose decision is final.

Appeals never suspend a safety halt.

---

## 10. Self-audit

ARENA periodically reviews its own recent verdicts for:

- Consistency across similar evidence.
- Approval rate that looks like rubber-stamping or reflexive rejection.
- Conditions imposed but never tracked to closure.
- Findings later shown to be wrong.

Results of self-audits are reported to the Owner. An unhealthy review record is itself a finding.
