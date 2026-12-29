# Section 5 — Context management and reliability (15%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Quick Check](#quick-check)

## 5.1 Preserve critical state across long conversations

Keep a compact record of confirmed identifiers, constraints, completed actions and pending questions. Update it when a customer corrects a detail. Retrieve the relevant record for each turn and retain the original evidence for disputed facts.

**Try it.** After a long exchange, change the delivery address. Confirm the next tool call uses the verified replacement.

## 5.2 Clarify and escalate at decision boundaries

Two bookings match a surname. Ask for a distinguishing detail before modifying either. If the customer requests a human, respect that request. Forward the relevant facts, attempted actions and reason for escalation so the next person can continue.

**Try it.** Test a clear booking, an ambiguous match and an explicit request for a person.

## 5.3 Propagate partial failures

A research worker can return verified findings alongside a failed source lookup. Include the source, failure category, attempted recovery and missing coverage. Keep completed work and let the coordinator decide whether another source or a qualified conclusion is appropriate.

**Try it.** Deny access to the newest filing. Check that the report identifies the missing period and avoids claiming completeness.

## 5.4 Explore large codebases selectively

Start with an entry point, trace the relevant call chain and read selected definitions. Maintain a short map of files, symbols and unresolved questions. Delegate a bounded investigation when raw logs would overwhelm the main conversation. Refresh evidence after edits.

**Try it.** Trace a failed authorization check from its route to the policy function. Record the exact branch that rejected the request.

## 5.5 Calibrate review thresholds

Compare model confidence with human-labeled outcomes by document type and field. Route costly errors and uncertain cases to reviewers. Sample apparently high-confidence outputs as well, especially after a template change. Measure actual error rates before adjusting thresholds.

**Try it.** Check whether a score of 0.9 corresponds to similar accuracy on typed and handwritten forms.

## 5.6 Preserve provenance and disagreement

Record a source identifier, date, scope and supporting passage for each claim. Two reports may count different populations or periods. Check definitions first. If a conflict persists, show each estimate with its source and explain the remaining uncertainty.

**Try it.** Compare a monthly count of new riders with a yearly count of active riders. Describe what each number can support.

## Worked example — A short handoff with evidence

A community center assistant is comparing weekend class capacity. A booking export and an instructor roster disagree.

| Evidence | What it supports | Limitation |
|---|---|---|
| Booking export, Friday 09:00 | 18 confirmed registrations | Excludes walk-ins |
| Instructor roster, Saturday 11:00 | 21 people present | Includes three walk-ins |
| Room policy, current revision | Maximum of 20 people | Requires a headcount at the event |

A useful handoff reads as follows.

> The Saturday roster shows 21 attendees against a stated room limit of 20. The Friday export counted 18 advance registrations. Ask the organizer to verify the Saturday headcount and the room assignment before publishing a compliance finding.

The report retains both counts and explains why the later record matters. A reviewer can now check the two facts that could change the conclusion.

## Quick Check

Choose one answer before opening the explanation. Revisit the matching subsection for any answer you missed.

### 5.1 A customer corrects a delivery date halfway through a long chat. An earlier summary still contains the old date. What should happen?

- **A** Keep both dates equally prominent.
- **B** Update the authoritative state and mark the previous date superseded.
- **C** Always use the first date mentioned.
- **D** Rely on the next model turn to infer which date is current.

<details>
<summary>Answer and explanation</summary>

**B. Update the authoritative state and mark the previous date superseded.** A current state record prevents obsolete details from driving subsequent actions.

</details>

### 5.2 A customer explicitly asks to speak to a person after an unsuccessful transfer. What should the assistant do?

- **A** Repeat the transfer until it succeeds.
- **B** Honor the request and provide the specialist with the attempted action and outcome.
- **C** Start a new chat and discard the history.
- **D** Ask the customer to prove the transfer failed.

<details>
<summary>Answer and explanation</summary>

**A. Repeat the transfer until it succeeds.** The request sets the escalation boundary. A concise handoff avoids forcing the customer to repeat completed steps.

</details>

### 5.3 A worker retrieves two annual reports but cannot access the third. What should its result contain?

- **A** Only the two successful summaries.
- **B** Verified findings plus the inaccessible period, failure type and recovery attempts.
- **C** A predicted third report based on earlier years.
- **D** A statement that the third report does not exist.

<details>
<summary>Answer and explanation</summary>

**D. A statement that the third report does not exist.** The coordinator can use partial evidence only if it also knows which coverage is missing.

</details>

### 5.4 A repository investigation keeps losing earlier findings as logs accumulate. What would help?

- **A** Reread the full repository on every turn.
- **B** Paste each log twice.
- **C** Discard all file references.
- **D** Keep a compact evidence map and delegate focused log analysis with a short report.

<details>
<summary>Answer and explanation</summary>

**B. Paste each log twice.** A map preserves traceability while keeping bulky intermediate data out of the main context.

</details>

### 5.5 A new form template gets high confidence scores but complaints are rising. How should the team evaluate it?

- **A** Raise the confidence threshold without measuring errors.
- **B** Compare confidence with human-checked accuracy on a sample of the new template, including high scores.
- **C** Average scores across all templates.
- **D** Only review records the model marks uncertain.

<details>
<summary>Answer and explanation</summary>

**B. Compare confidence with human-checked accuracy on a sample of the new template, including high scores.** The new layout can produce confident mistakes. Sampling across scores reveals whether confidence still predicts correctness.

</details>

### 5.6 Two reports disagree on attendance. One counts ticket scans and the other counts unique guests. How should the synthesis handle this?

- **A** Keep the definitions and sources attached to each count and explain why they differ.
- **B** Average the figures.
- **C** Use the larger figure.
- **D** Select the newer report regardless of method.

<details>
<summary>Answer and explanation</summary>

**B. Average the figures.** The measures answer different questions. A person with multiple scans can contribute more than once to the first count.

</details>

[Back to the study guide](../README.md) · [Reference documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
