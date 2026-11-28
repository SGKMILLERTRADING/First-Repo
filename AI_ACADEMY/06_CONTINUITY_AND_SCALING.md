# AI ACADEMY — CONTINUITY AND SCALING

**Document:** 06_CONTINUITY_AND_SCALING
**Version:** 1.0
**Effective:** 2026-11-28
**Rule source:** Owner instruction §9, §10

---

## 1. Continuity is structural, not conditional

The Academy's structure does not depend on:

- Subscription tier.
- Which models are currently available.
- Temporary compute access.
- Which agents happen to be online.

Changes in capability are capacity changes, not dissolution events. The roles, gates, records, and preservation rules survive them.

**Explicitly:** a downgrade in an agent's model access, a lapsed subscription, an unavailable reviewer, or an interrupted compute grant does **not** cancel the Academy, void prior approvals, or reset the registry.

---

## 2. Capability degradation protocol

When a senior agent has less capable model access:

1. **Preserve the role.** The seat, mandate, and decision rights remain.
2. **Re-scope the work.** The agent continues with the strongest work it can still do reliably.
3. **Escalate the remainder.** Work needing stronger reasoning routes to an available senior reviewer — including ARENA where appropriate.
4. **Record the substitution.** The review record states who reviewed in place of whom, and why.
5. **Never lower the bar.** A weaker reviewer is not a reason to accept weaker evidence.

| Situation | Response |
| --- | --- |
| Main ChatGPT on reduced capability | Continues curriculum drafting; complex reasoning escalates to ARENA or Owner for review support |
| ATLAS on reduced capability | Continues documentation/reporting; deep research escalates; findings marked as lower-confidence |
| ARENA on reduced capability | Still holds the gate; must declare confidence limits, request a second reviewer, or escalate to Owner rather than approve blind |
| ARENA unavailable | Gate **pauses** (see §3) |
| Trainer capability reduced | Training pauses rather than producing unverifiable evidence |

---

## 3. Gate continuity (no silent bypass)

If a required reviewer is unavailable:

- The item **waits**. It does not auto-approve.
- The Owner may appoint an interim reviewer, in writing, with the appointment recorded.
- The Owner may waive a gate, in writing, with the waiver, reason, and acceptance of risk recorded in the cycle record.
- Waivers do not become precedent. Each waiver is separate.

A missing decision is never read as approval.

---

## 4. Scaling the Academy

The architecture must absorb growth **without restructuring**. Growth is additive.

### Adding a trainer

1. Propose the trainer and its candidate student.
2. Council reviews competence, scope, and fit.
3. ARENA reviews access envelope and isolation plan.
4. Owner approves.
5. Register: trainer ID, student ID, workspace path, dataset access, lesson access, checkpoint policy.
6. Assign the first cycle; the trainer's first approval always comes through G1.

### Adding a student model

1. Register base model, revision, licence, size, hardware profile, intended role.
2. Establish baseline evaluation on the standard protocol.
3. Create an isolated workspace.
4. Assign exactly one trainer.
5. Enter the ladder at Level 0.

### Adding a specialty

Specialties are registry entries, not code changes. Each specialty defines required capabilities, its evaluation subset, and its acceptable weaknesses (if any).

### Adding a workspace

New workspaces follow isolation requirements (`02` §7) and are registered before first use.

**Hard rule:** no scale-up may weaken an existing control. If growth would require relaxing a gate, it requires an Owner-approved policy amendment.

---

## 5. Multiplicity without interference

As the Academy grows:

- Each trainer–student pair remains isolated.
- Approved lessons are shared through the library, never peer-to-peer.
- Evaluation protocols remain comparable across models, or their differences are explicit.
- Compute and cost are tracked per pair and per cycle.
- A failure in one pair does not halt others, unless the cause is systemic (data, infrastructure, safety).

Systemic failures trigger a **freeze across affected pairs** and a Council review before resumption.

---

## 6. Registry as the single source of truth

The registry (`08_REGISTRY.md`) is authoritative for: who is in the Academy, who trains whom, what each student runs on, what level each holds, and which lessons are approved and portable.

- The registry is versioned.
- Entries are amended, never erased; historical states remain readable.
- An unregistered trainer, student, or lesson is not part of the Academy and cannot be trained, assigned, or deployed.

---

## 7. Handover and recovery

Durable state lives in records, not in any single agent's memory. On any interruption:

1. Read the registry for current state.
2. Read open cycle records for work in flight.
3. Read the latest checkpoints for recoverable state.
4. Resume only what a record authorizes.

An interruption never authorizes repeating or skipping a gate. If the last state is ambiguous, treat the cycle as paused and confirm with the Owner.

---

## 8. Longevity provisions

- Reports, checkpoints, and decisions are retained.
- Superseded documents are marked, not deleted.
- Academy documentation lives in the repository, versioned, so it survives platform changes.
- Nothing in this structure depends on a single vendor, subscription, or agent being permanently available.
