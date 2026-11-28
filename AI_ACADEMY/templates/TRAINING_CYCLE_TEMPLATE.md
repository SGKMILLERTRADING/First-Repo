# TRAINING CYCLE RECORD — TEMPLATE

Copy this file to `cycles/ACAD-<YYYY>-<NNN>.md` and fill every field. Do **not** edit an approved record in place; issue an amendment (`-A1`, `-A2`). See `03_TRAINING_CYCLE_REQUIREMENTS.md`.

---

## 0. Identity

| Field | Value |
| --- | --- |
| Cycle ID | `ACAD-YYYY-NNN` |
| Title | |
| Author(s) | |
| Opened | |
| Status | DRAFT / PROPOSED / G1 REVIEW / APPROVED / RUNNING / G2 REVIEW / DECIDED / CLOSED |
| Trainer | `T-xx` |
| Student | `S-xx` |
| Owner summary attached | yes / no |

---

## 1. Target model *(mandatory)*

- Registry ID: `S-xx`
- Base model:
- Exact revision:
- Current checkpoint:
- Current level (`04` §5):
- Known limitations relevant to this lesson:

---

## 2. Lesson / objective *(mandatory)*

- Capability targeted (`04` §2, item #):
- Objective in one sentence:
- **In scope** (what the model should do):
- **Out of scope** (what this lesson does not cover):
- Behaviour when the model does not know:
- Failure modes this lesson must avoid:
- Worked example:
- Counter-example:
- Lesson document: `<path or ID, version>`
- Objectives are measurable because:

---

## 3. Dataset / material *(mandatory)*

| Field | Value |
| --- | --- |
| Dataset registry ID | |
| Version | |
| Checksum | |
| Provenance | |
| Licence | |
| Commercial/redistribution rights | |
| Size (examples / tokens) | |
| Formatting / chat template match | |
| PII treatment | |
| Deduplication | |
| Contamination check vs. eval set | |

---

## 4. Evaluation *(mandatory)*

| Field | Value |
| --- | --- |
| Protocol ID / version | |
| Registered before training | yes / no |
| Held-out set ID (separate from training) | |
| Test items count | |
| Rubric | 0–4, anchored (link) |
| Thresholds for PASS | |
| Threshold rationale | |
| Negative / unknown-case tests included | |
| Regression tests included | |
| Non-determinism handling | |
| Who evaluates | |

- Baseline procedure:
- Baseline scores recorded at: `<artifact>`

---

## 5. Checkpoint / rollback *(mandatory)*

| Field | Value |
| --- | --- |
| Checkpoint ID | |
| Location | |
| Created | |
| Integrity (checksum) | |
| Restore procedure | |
| Restore verified | TESTED / UNVERIFIED (disclose) |
| Prior good checkpoint preserved | yes / no |

---

## 6. Conditional fields

| Field | Value / `N/A — reason` |
| --- | --- |
| Training method + key hyperparameters | |
| Library / framework versions | |
| Context requirements (train vs. inference) | |
| Hardware / cloud (type, count, VRAM, runtime) | |
| Cost estimate / ceiling / approval reference | |
| Quota constraints | |
| Expected OpenMausBot role | |
| Tool-use requirements | |
| Seeds / reproducibility settings | |

---

## 7. Risks

| Risk | Type (technical/quality/safety/licensing/reputational/data) | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| | | | | |

---

## 8. Assignment

- Access envelope confirmed (`02` §2): yes / no
- Dataset access approved: yes / no
- Lesson access approved: yes / no
- Workspace isolation verified: yes / no

---

## 9. G1 review

- Review record: `RV-YYYY-NNN`
- Verdict:
- Conditions:
- Date:

---

## 10. Execution log (trainer)

| Date | Action | Artifact | Cost | Deviation from plan? |
| --- | --- | --- | --- | --- |
| | | | | |

---

## 11. G2 results

### 11.1 Scores

| Capability | Baseline | Post | Δ | Held-out only? |
| --- | --- | --- | --- | --- |
| | | | | |

### 11.2 Failures and regressions

| Item | Severity | Description | Suspected cause |
| --- | --- | --- | --- |
| | | | |

### 11.3 Integrity

- Decontamination scan:
- Protocol drift check:
- Checkpoint evaluated (ID + checksum):
- Deviations disclosed:
- Actual cost vs. ceiling:

### 11.4 Recommended disposition

- Trainer recommendation (explicitly a claim):
- Rationale:

---

## 12. G2 review

- Review record: `RV-YYYY-NNN`
- Verdict:
- Conditions:
- Date:

---

## 13. Owner decision

- Decision: PROMOTE / RETRAIN / REASSIGN / DOWNGRADE / REJECT / DEPLOY
- Target level (if promoted):
- Deployment scope (if deployed):
- Halt condition:
- Date / authorization reference:

---

## 14. Closure

- Evidence archived at:
- Checkpoints retained:
- Lessons marked: PORTABLE / NON-PORTABLE / N/A
- Registry updated: yes / no
