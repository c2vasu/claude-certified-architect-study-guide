# Section 5 — Context management and reliability (15%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Practice by scenario](../practice/README.md)

**Lessons**

- [5.1 Preserve critical state across long conversations](#51-preserve-critical-state-across-long-conversations)
- [5.2 Clarify and escalate at decision boundaries](#52-clarify-and-escalate-at-decision-boundaries)
- [5.3 Propagate partial failures](#53-propagate-partial-failures)
- [5.4 Explore large codebases selectively](#54-explore-large-codebases-selectively)
- [5.5 Calibrate review thresholds](#55-calibrate-review-thresholds)
- [5.6 Preserve provenance and disagreement](#56-preserve-provenance-and-disagreement)

## 5.1 Preserve critical state across long conversations

Keep a compact record of confirmed identifiers, constraints, completed actions and pending questions. Update it when a customer corrects a detail. Retrieve the relevant record for each turn and retain the original evidence for disputed facts.

**Exam trap.** A longer context window cannot restore facts the client never sent. Inspect the actual request payload.

### 5.1 The corrected amount vanishes

[Customer support](../practice/README.md#customer-support) · **Select two answers**

A passenger initially requests a $48 travel credit. After verification, the service approves $38.50. Several turns later the assistant proposes $48. The application sends only the latest message and a rolling summary. The latest summary says “credit approved.”

```text
Turn 2: passenger requests $48
Turn 9: approved credit $38.50, reference R8
Turn 21: "Please apply it."
```

**Which two changes make the current amount available on the next turn?**

- **A** Store the approved amount, reference and status in a case record, with superseded values marked clearly.
- **B** Increase the context limit while continuing to send only the latest message and summary.
- **C** Include relevant prior turns and the verified case record with the next request.
- **D** Always use the first amount the passenger supplied.
- **E** Raise the frequency of summaries while preserving the same free-text format.

<details>
<summary>Check your answer and review each option</summary>

**Answer A and C**

- **A — Correct**. An authoritative record preserves the exact approved value across summaries.
- **B — Incorrect**. A larger window cannot recover evidence omitted from the request.
- **C — Correct**. The model can resolve “it” against the current record instead of guessing from the original request.
- **D — Incorrect**. The original request is not the amount subsequently authorized.
- **E — Incorrect**. More summaries can repeat the loss of precision.

</details>

#### Build exercise

Construct the next request after the passenger changes their mind and asks to wait.

<details>
<summary>Expected result</summary>

The record retains $38.50 and R8, but the newest instruction prevents an immediate action.

</details>

## 5.2 Clarify and escalate at decision boundaries

Two bookings match a surname. Ask for a distinguishing detail before modifying either. If the customer requests a human, respect that request. Forward the relevant facts, attempted actions and reason for escalation so the next person can continue.

**Exam trap.** An unresolved identity can block a booking change without blocking a handoff. Identify the action the user is requesting now.

### 5.2 A passenger wants a person

[Customer support](../practice/README.md#customer-support) · **Select one answer**

A traveler writes, “I have two bookings under the same name. Please put me through to an agent.” The support assistant finds two reservations, one recently modified. It can ask for a booking reference or initiate an assisted handoff.

```text
Matches: P17 and P91
Recent activity: P91
Explicit request: human agent
```

**What should the assistant do next?**

- **A** Choose P91 because its recent activity makes it the likely booking, then transfer the case.
- **B** Offer to solve the issue first, then transfer only if the passenger repeats the request.
- **C** Require the passenger to select a reservation before any handoff.
- **D** Start the handoff immediately, state that the booking is unresolved and share only the permitted case details.

<details>
<summary>Check your answer and review each option</summary>

**Answer D**

- **A — Incorrect**. Recency does not establish identity and could expose another passenger’s information.
- **B — Incorrect**. The passenger already made an explicit request for a human.
- **C — Incorrect**. A booking selection may be needed before a write, but the transfer can carry the unresolved ambiguity.
- **D — Correct**. The assistant respects the request and leaves identification to the appropriate verification step.

</details>

#### Build exercise

Draft a brief handoff that distinguishes the passenger’s request from the agent’s unverified search results.

<details>
<summary>Expected result</summary>

The specialist sees the open identity question and no booking has been changed.

</details>

## 5.3 Propagate partial failures

A research worker can return verified findings alongside a failed source lookup. Include the source, failure category, attempted recovery and missing coverage. Keep completed work and let the coordinator decide whether another source or a qualified conclusion is appropriate.

**Exam trap.** A source that returned no records and a source that could not be opened support different conclusions. Preserve the distinction through synthesis.

### 5.3 An incomplete report looks complete

[Multi-agent research](../practice/README.md#multi-agent-research) · **Select one answer**

One research worker cannot open a restricted outage register. It returns a success flag with two findings from public files. The synthesis worker then reports that no restricted incidents occurred. The coordinator can still access the public evidence.

```text
worker result: {"status":"success","findings":2}
private register: permission denied
public records: 2 verified incidents
```

**Which change most directly prevents the false conclusion while retaining usable work?**

- **A** Require a partial result with source-level status, verified findings and the unresolved coverage gap. Have synthesis qualify the conclusion.
- **B** Retry every source from scratch until the worker returns more than two findings.
- **C** Treat an unavailable register as an empty result and add a generic disclaimer.
- **D** Cancel the entire report whenever one source fails.

<details>
<summary>Check your answer and review each option</summary>

**Answer A**

- **A — Correct**. The coordinator receives the failure information at the point where it can still change the report’s scope.
- **B — Incorrect**. Retries cannot resolve a permission boundary and the expected number of incidents is unknown.
- **C — Incorrect**. This converts missing access into a claim of absence and conceals which evidence is missing.
- **D — Incorrect**. This loses verified work even when a limited conclusion is useful.

</details>

#### Build exercise

Design a worker response that distinguishes a valid empty source from a denied source and a timeout.

<details>
<summary>Expected result</summary>

The coordinator can identify the accessible evidence, choose a retry for the timeout and flag the unavailable register.

</details>

## 5.4 Explore large codebases selectively

Start with an entry point, trace the relevant call chain and read selected definitions. Maintain a short map of files, symbols and unresolved questions. Delegate a bounded investigation when raw logs would overwhelm the main conversation. Refresh evidence after edits.

**Exam trap.** A transcript records the conversation. A recovery checkpoint should identify what was verified, against which revision, and what remains to do.

### 5.4 The investigation restarts from scratch

[Developer productivity](../practice/README.md#developer-productivity) · **Select one answer**

A developer has traced a parcel through four services. After a session crash, Claude repeats the repository scan and cites an old implementation. Raw search output is substantial, and the branch has advanced since the previous investigation.

```text
Saved: long conversation transcript
Missing: revision, verified paths, open hypotheses
Current branch: two new commits
```

**What should the team persist for future investigations?**

- **A** Every raw log and search result in the next prompt.
- **B** A compact checkpoint containing revision, evidence paths, confirmed findings and next steps, with a refresh of changed files on resume.
- **C** Only a list of filenames opened, sorted by access time.
- **D** A summary of the final hypothesis without supporting references.

<details>
<summary>Check your answer and review each option</summary>

**Answer B**

- **A — Incorrect**. This consumes context without identifying stale conclusions or the unfinished work.
- **B — Correct**. The checkpoint preserves the investigation state and gives the engineer a way to detect stale evidence.
- **C — Incorrect**. A filename list cannot distinguish verified findings from discarded hypotheses.
- **D — Incorrect**. The hypothesis may be stale and the new session would have no direct way to verify it.

</details>

#### Build exercise

Create a checkpoint for two verified services and one unresolved consumer. Change the consumer’s implementation before resuming.

<details>
<summary>Expected result</summary>

The new investigation rechecks the changed code and continues from the outstanding question.

</details>

## 5.5 Calibrate review thresholds

Compare model confidence with human-labeled outcomes by document type and field. Route costly errors and uncertain cases to reviewers. Sample apparently high-confidence outputs as well, especially after a template change. Measure actual error rates before adjusting thresholds.

**Exam trap.** A high score across all templates can hide a poor result on a rare field. Check the denominator behind each accuracy claim.

### 5.5 High overall accuracy hides a costly error

[Structured extraction](../practice/README.md#structured-extraction) · **Select two answers**

A manufacturer wants to auto-approve certificates scoring above 0.95. The validation set contains 9,800 common forms and 200 forms from a newly acquired supplier. Most errors on the new forms affect the release status, and many have high confidence.

```text
Common forms: 99% correct
New forms: 72% correct
Overall: 98.46% correct
```

**Which two actions should precede automatic approval?**

- **A** Use the overall accuracy as the probability that any given certificate is correct.
- **B** Measure field-level error rates by template and confidence band against independently verified labels.
- **C** Inspect only records below 0.95 to keep the review queue small.
- **D** Raise the cutoff to 0.99 across all forms and assume the remaining records are safe.
- **E** Sample high-confidence records within each template and retain human review for unvalidated high-impact cases.

<details>
<summary>Check your answer and review each option</summary>

**Answer B and E**

- **A — Incorrect**. The high-volume template dominates the aggregate, masking risk on the new forms.
- **B — Correct**. This exposes the high-confidence errors in the release field and supports calibrated decisions.
- **C — Incorrect**. This misses the known high-confidence mistakes.
- **D — Incorrect**. A threshold has no demonstrated relationship to accuracy on the new template.
- **E — Correct**. The review catches blind spots and limits exposure while the team gathers evidence.

</details>

#### Build exercise

Compute the weighted total and propose separate review rules for the common and new templates.

<details>
<summary>Expected result</summary>

The aggregate is 98.46%. The new template remains under review until release accuracy is understood.

</details>

## 5.6 Preserve provenance and disagreement

Record a source identifier, date, scope and supporting passage for each claim. Two reports may count different populations or periods. Check definitions first. If a conflict persists, show each estimate with its source and explain the remaining uncertainty.

**Exam trap.** Before resolving a numerical disagreement, determine whether the sources describe the same population, unit and time period.

### 5.6 An apparent disagreement about outage length

[Multi-agent research](../practice/README.md#multi-agent-research) · **Select one answer**

Two credible sources show different outage durations. The customer report uses a median across individual interruptions. The engineering report measures total downtime per affected site. Both appear in the draft as “typical outage duration.”

```text
Customer report: 12 minutes per interruption, median
Engineering report: 47 minutes per site, monthly total
Scope: same region and month
```

**What should the synthesis worker publish?**

- **A** A single estimate of 29.5 minutes, with both reports cited.
- **B** Only the engineering figure, because it is more useful for planning.
- **C** Both measures with their definitions and citations, explaining that a site may experience several interruptions.
- **D** A finding that the customer report understated downtime by 35 minutes.

<details>
<summary>Check your answer and review each option</summary>

**Answer C**

- **A — Incorrect**. Averaging statistics with different denominators creates a measure neither source supports.
- **B — Incorrect**. This omits the customer measure and still risks mislabeling the monthly total.
- **C — Correct**. The apparent conflict comes from different units of analysis. Both figures can be accurate.
- **D — Incorrect**. Subtracting the median interruption from monthly cumulative downtime cannot establish underreporting.

</details>

#### Build exercise

Write two source-linked claims and identify the raw data needed to calculate the same metric from both sources.

<details>
<summary>Expected result</summary>

Each claim preserves its denominator and time window. A common comparison requires event-level records.

</details>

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

[Back to the study guide](../README.md) · [Reference documentation](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
