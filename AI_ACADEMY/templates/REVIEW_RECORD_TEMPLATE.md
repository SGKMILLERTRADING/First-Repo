# REVIEW RECORD — TEMPLATE

Produced by ARENA AI for every G1, G2, change, policy, or incident review. Append-only: a revised verdict is a **new** record referencing the earlier one. See `07_ARENA_REVIEW_PROCEDURE.md` §7.

---

```markdown
REVIEW:      RV-<YYYY>-<NNN>
SUBJECT:     <cycle ID / lesson ID / document ID>  version <x.y>
TYPE:        G1 | G2 | CHANGE | POLICY | INCIDENT
AUTHOR(S):   <agents / people>
REVIEWER:    ARENA AI
DATE:        <YYYY-MM-DD>
PRIOR REVIEW:<RV-ID or none>

EVIDENCE EXAMINED:
  - <artifact name>, version <x>, checksum <...>, location <...>
  - <artifact name>, version <x>, checksum <...>, location <...>

NOT EXAMINED (and why):
  - <missing artifact>
  - <system or live behaviour not accessible>

FINDINGS:
  1. [blocking]  <finding>            -> ref: 07 §3.E (rollback)
  2. [blocking]  <finding>            -> ref: 07 §3.D (evaluation)
  3. [advisory]  <finding>            -> ref: 07 §3.F (risk)

CONFIDENCE:  <high|medium|low>
BASIS:       <what makes confidence high/low — e.g. full artifacts vs. summaries only>

VERDICT:     APPROVED | APPROVED WITH CONDITIONS | RETURNED FOR CORRECTION | REJECTED
             | PROMOTE | PROMOTE WITH CONDITIONS | RETRAIN | REASSIGN | DOWNGRADE
             | REJECT | INSUFFICIENT EVIDENCE
             | ACKNOWLEDGED (incident)

CONDITIONS (verifiable):
  - <condition>  — verified how: <...>  — status: OPEN
  - <condition>  — verified how: <...>  — status: OPEN

RATIONALE:
  <2–6 sentences grounded in the evidence above. Do not cite author seniority or
   agreement between agents as support.>

NEXT ACTOR:   <Owner | Main ChatGPT | ATLAS | Trainer T-xx>
OWNER DECISION REQUIRED: <yes — on what | no>
ARCHIVE:      <where this record is retained>
```

---

## Reviewer prompts (self-check before issuing)

- Did I examine artifacts, or only assertions about artifacts?
- Did I accept agreement between agents as corroboration? *(I should not.)*
- What did this package omit, and did I ask for it?
- Are my findings specific enough that the author knows exactly what to fix?
- Are my conditions verifiable, or are they vague hopes?
- Am I applying a lower standard because this author is senior, or a higher one because of personal preference?
- If this verdict is wrong, what would show it? Is that check available?

---

## Notes on use

- Blocking findings prevent approval. Advisory findings are recorded and may be accepted as-is by the Owner.
- Conditions marked `OPEN` are tracked to closure; an unresolved condition is itself a finding at the next review.
- Repeated deficiencies across reviews are recorded as patterns.
- Safety or integrity red flags (`07` §5) are recorded even when the cycle is later re-run cleanly.
