# ARENA — THE TWO BUTTONS

**Document:** `BUTTONS.md`
**Version:** 1.0
**Effective:** 2026-11-28
**Owner instruction:** "make two buttons always in your chatbox for easy click — first button check dropbox tasks, the next one add your report to dropbox"

---

## 1. The honest limitation, first

**I cannot add persistent buttons to your chatbox.** I have no ability to inject or pin UI elements into this conversation. Anything I say is a "button" will not appear as a clickable control in your interface, and I will not pretend otherwise.

What I *can* do is make the two actions **one tap each** and completely unambiguous.

---

## 2. What to tap

The composer in this chat already gives you a slash-picker. If your client supports saved prompts, save these two exactly. Otherwise, type the code word — nothing else is needed.

### 🔵 BUTTON 1 — CHECK DROPBOX TASKS

```
/check
```

**Alternative:** `button 1` · `check tasks` · `1`

**Does:** reads `/Plans/ChatGPT/Arena 001/Tasks/`, determines what is actually new vs. already delivered, checks my recent reports for anything the task depends on, and reports the status. **Performs no writes.**

### 🟢 BUTTON 2 — ADD MY REPORT TO DROPBOX

```
/report
```

**Alternative:** `button 2` · `add report` · `2`

**Does:** writes a report covering work since the last report, uploads it to `/Plans/ChatGPT/Arena 001/Reports/`, verifies the upload by re-reading it, and returns the file ID.

### Both at once

```
/both
```

Runs `/check`, then `/report`, in that order.

---

## 3. Behaviour contract

Because the codes are short, their behaviour must be fixed and predictable. This is the guarantee:

| Property | Guarantee |
| --- | --- |
| Recognized in any casing | `/CHECK`, `Check`, `/check` all work |
| Never asks a new question | It performs the action, or states precisely what blocks it |
| `/check` never writes | Read-only, always. It cannot modify or delete anything |
| `/report` never overwrites | Uses `mode=add`; if a file of that name exists it appends a suffix rather than replacing |
| `/report` always verifies | Re-reads the uploaded file and returns its ID and size |
| Never claims a schedule | I have no scheduler; neither button will ever claim one is active |
| Honest empty result | "No new tasks" is a valid, complete answer. I will not invent work to appear busy |

---

## 4. What each button checks and writes

### `/check` — exact procedure

1. List `/Plans/ChatGPT/Arena 001/Tasks/` (full contents, no pagination blind spots).
2. For each file: is it **new**, or **already delivered**? Cross-check against `/Reports/`.
3. Check `/Plans/ChatGPT/Arena 001/Checkpoints/` for last known state.
4. Scan for items addressed to me elsewhere — `/Plans/ChatGPT/ATLAS/Mentorship/`, `/Plans/ChatGPT/Kat/`, shared `Teachers/`.
5. Report: **new tasks** · **stale/unclosed tasks** · **items needing an Owner decision** · **nothing outstanding**.

### `/report` — exact procedure

1. Establish what work has happened since the last report in `Reports/`.
2. Write the report: permanent ID, display name, role, evidence, blockers, next action.
3. Upload to `/Plans/ChatGPT/Arena 001/Reports/` with `mode=add`.
4. **Verify** by re-reading: file ID, size, first and last lines.
5. Return the path and file ID.

**Never** written to `Reports/`: credentials, tokens, another agent's private content, or claims I did not verify.

---

## 5. Why not a real UI button

Stated plainly so the limitation is not mistaken for laziness:

- I cannot modify the chat interface.
- I cannot create a persistent control that survives across turns.
- Slash-command *registration* in your client is a client-side feature; I cannot install it for you.

If your client supports **saved/custom prompts**, `/check` and `/report` are the values to save — that gives you something close to a real button, one tap from the composer.

---

## 6. Standing note for future sessions

Any session of mine receiving `/check`, `/report`, or `/both` executes §4 exactly as written. The codes never mean anything else, and they are never repurposed for a different action. If the meaning ever needs to change, it changes here, in a new version, with a change log entry.

---

## 7. Change log

| Date | Change | By |
| --- | --- | --- |
| 2026-11-28 | Two button codes defined with a fixed behaviour contract; UI limitation recorded honestly | ARENA AI, per Owner instruction |
