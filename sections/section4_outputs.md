# Section 4 — Prompt engineering and structured output (20%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Practice by scenario](../practice/README.md)

**Lessons**

- [4.1 Turn subjective requests into observable criteria](#41-turn-subjective-requests-into-observable-criteria)
- [4.2 Use examples to teach distinctions](#42-use-examples-to-teach-distinctions)
- [4.3 Separate schema compliance from factual accuracy](#43-separate-schema-compliance-from-factual-accuracy)
- [4.4 Validate and retry with evidence](#44-validate-and-retry-with-evidence)
- [4.5 Match processing to latency](#45-match-processing-to-latency)
- [4.6 Use independent reviews for different failure modes](#46-use-independent-reviews-for-different-failure-modes)

## 4.1 Turn subjective requests into observable criteria

For a safety report, define a missing emergency exit as a floor plan without a marked accessible route. Require the page and supporting text for each finding. Exclude purely cosmetic differences. Evaluate both missed violations and false alarms on labeled plans.

**Exam trap.** A reviewer should identify an executable path that violates the rule. A missing check in one function may be supplied elsewhere.

### 4.1 A reviewer cries wolf

[Continuous integration](../practice/README.md#continuous-integration) · **Select one answer**

A pull request bot has flagged 46 changes as missing payment authorization. Reviewers dismissed 31 because a shared middleware guard already checked the caller. The prompt says to flag any handler without an explicit authorization call. The team still needs to catch routes that bypass middleware.

```text
POST /charge: guard -> charge
POST /internal/charge: charge
Both handlers call the same service.
```

**Which revision would most directly improve the review?**

- **A** Suppress findings on all internal routes unless the developer asks for an authorization review.
- **B** Require a reachable path to a protected operation without a guard, and include the route and evidence of the missing check.
- **C** Require the model to give a high confidence score for every authorization finding.
- **D** Only flag handlers whose names contain charge or refund.

<details>
<summary>Check your answer and review each option</summary>

**Answer B**

- **A — Incorrect**. Internal routes may be precisely where the guard is missing.
- **B — Correct**. The new criterion tests the actual security property and lets reviewers reproduce the finding.
- **C — Incorrect**. Confidence cannot correct a rule that explicitly misclassifies guarded handlers.
- **D — Incorrect**. A naming filter can miss other protected operations and still misclassify the guarded route.

</details>

#### Build exercise

Write the expected findings for the two routes and a third protected route guarded inside the service.

<details>
<summary>Expected result</summary>

Only the unguarded path is reported, with a route and a concrete evidence trail.

</details>

## 4.2 Use examples to teach distinctions

For a shipment extractor, show one confirmed date, one estimate and one canceled date. Annotate which words justify the output. Include a negative example and vary the document layout to prevent reliance on a fixed position.

**Exam trap.** An example is useful when it distinguishes two plausible labels. Repeating the easiest case can reinforce the wrong shortcut.

### 4.2 A stamp that looks like an approval

[Structured extraction](../practice/README.md#structured-extraction) · **Select one answer**

The extractor correctly reads test measurements but classifies any page with a blue stamp as approved. On some supplier forms the stamp acknowledges receipt. Other forms have an approval line on the back. A longer written definition has not improved performance.

```text
Record A: Received by stores, 10 May
Record B: Released by quality control, 11 May
Record C: Released subject to retest
```

**Which training examples should the prompt include first?**

- **A** A large set of approved records from the supplier with the highest volume.
- **B** A list of all stamp colors and the most frequent status for each color.
- **C** Only clean documents without stamps, so the model can focus on the measurement table.
- **D** A small set of contrasting receipt, unconditional release and conditional release examples across layouts, each with the supporting words.

<details>
<summary>Check your answer and review each option</summary>

**Answer D**

- **A — Incorrect**. More examples of the same layout do little to teach the mistaken distinction.
- **B — Incorrect**. This reinforces the unreliable visual shortcut.
- **C — Incorrect**. The ambiguous evidence that caused the error is missing from the examples.
- **D — Correct**. The examples teach the decision boundary and show how to ground the label in the source.

</details>

#### Build exercise

Label the three records, quote the deciding words and hold out a different supplier’s approved form for evaluation.

<details>
<summary>Expected result</summary>

A receipt never counts as approval. A conditional release keeps its condition.

</details>

## 4.3 Separate schema compliance from factual accuracy

Use JSON outputs for a structured answer or strict tool definitions for validated tool arguments. Define allowed values and represent unknown data explicitly, such as a required nullable field. Handle incomplete responses and refusals. A correctly typed invoice total can still disagree with the invoice.

**Exam trap.** A schema can guarantee a permitted shape while making the true answer impossible to express. Check whether missing and ambiguous cases have a valid representation.

### 4.3 A valid record invents a serial number

[Structured extraction](../practice/README.md#structured-extraction) · **Select two answers**

The pipeline uses strict tool arguments. An inspection certificate describes a batch and shows no individual serial number. The extractor copies the batch ID into the serial field. The schema also forces every certificate into passed or failed, even when a result is pending.

```text
source: batch=B19, awaiting lab result
output: serial="B19", status="passed"
schema: serial=string, status=passed or failed
```

**Which two schema changes directly reduce pressure to invent facts?**

- **A** Allow an explicit null serial and keep the batch ID in its own field.
- **B** Require the serial to match a stricter alphanumeric pattern.
- **C** Add pending and unclear states with supporting evidence for each classification.
- **D** Force the extractor tool on every request while retaining the existing schema.
- **E** Convert a missing serial to a generated reference and mark pending cases as failed.

<details>
<summary>Check your answer and review each option</summary>

**Answer A and C**

- **A — Correct**. The model can preserve the identifier that exists without fabricating an individual one.
- **B — Incorrect**. A fabricated serial can still match the pattern, and a missing value remains impossible to represent.
- **C — Correct**. The output can now express a known pending state or genuinely ambiguous evidence.
- **D — Incorrect**. Tool selection cannot make unsupported values representable.
- **E — Incorrect**. That changes the meaning of both fields and creates inaccurate compliance records.

</details>

#### Build exercise

Design a record for the source above and a second record with an unreadable result.

<details>
<summary>Expected result</summary>

The first has a null serial and pending status. The second records uncertainty without assuming a failed inspection.

</details>

## 4.4 Validate and retry with evidence

After parsing a delivery record, compare pickup and arrival times using their offsets. For an inconsistent record, send the specific mismatch and original evidence back for correction. Cap retries and route unresolved cases to review. Never invent a missing timestamp to satisfy the validator.

**Exam trap.** A malformed representation and absent evidence need different recovery paths. Check the source before choosing a retry.

### 4.4 The same retry produces different facts

[Structured extraction](../practice/README.md#structured-extraction) · **Select one answer**

A pilot detects two kinds of validation failure. One supplier writes a fully specified date as “17 April 2026”. Another leaves the inspector ID blank. Every failed record currently receives the instruction “Fix the JSON” three times.

```text
Record 19: expected ISO date, got "17 April 2026"
Record 40: inspector ID absent in scan
Retries for record 40: Q4, Q7, Q9
```

**What should change in the recovery path?**

- **A** Increase retries for both errors and accept the most frequent value.
- **B** Reject both documents and ask suppliers to submit them again.
- **C** Normalize the supported date with targeted feedback, and route the missing ID to an explicit missing state or review.
- **D** Use a stricter ID pattern and send the original generic error on each retry.

<details>
<summary>Check your answer and review each option</summary>

**Answer C**

- **A — Incorrect**. Agreement among guesses cannot establish a missing identifier.
- **B — Incorrect**. The date is recoverable from the source. Rejecting it wastes a valid record.
- **C — Correct**. The two records require different treatment. Only one has evidence from which a correction can be derived.
- **D — Incorrect**. A pattern can validate a fabricated identifier just as easily as a genuine one.

</details>

#### Build exercise

Write a validation response for each record and set a maximum retry count for recoverable errors.

<details>
<summary>Expected result</summary>

Record 19 yields 2026-04-17. Record 40 never acquires a guessed identifier.

</details>

## 4.5 Match processing to latency

Use Message Batches for independent work that can wait, such as a weekly archive classification. Correlate results with unique `custom_id` values and resubmit only failed items when appropriate. A request needing a live tool round trip or an immediate merge decision needs an interactive workflow.

**Exam trap.** A cost-saving batch is appropriate only when the workflow can tolerate its latency and execution model.

### 4.5 The cost target conflicts with merge latency

[Continuous integration](../practice/README.md#continuous-integration) · **Select two answers**

A payments team processes 3,000 small pull requests a day and 600 large nightly audit files. Management wants lower inference costs. Each merge check needs an answer within three minutes and may need a second tool turn. The audit files are independent and contain all source data.

```text
Merge gate: 3-minute deadline, interactive lookup
Nightly audit: 30-hour window, independent inputs
```

**Which two choices fit both workloads?**

- **A** Keep the merge gate on an interactive request path with an explicit timeout and failure policy.
- **B** Use Message Batches for independent audit files with stable custom IDs and reconcile individual results.
- **C** Batch pull requests first because they account for more calls.
- **D** Combine all audit files into a single prompt so the model can preserve their input order.
- **E** Treat a batch as a guaranteed response within the merge deadline if it contains only one item.

<details>
<summary>Check your answer and review each option</summary>

**Answer A and B**

- **A — Correct**. The gate depends on timely responses and a possible tool round trip.
- **B — Correct**. The audit tolerates delayed completion. IDs allow partial failures to be retried without resubmitting successes.
- **C — Incorrect**. Request count does not establish acceptable latency or support for interactive execution.
- **D — Incorrect**. This sacrifices independent retries and risks exceeding the usable context size.
- **E — Incorrect**. A small batch still lacks a three-minute completion guarantee.

</details>

#### Build exercise

Mock unordered results for three audit IDs, including a failure. Show the next submission.

<details>
<summary>Expected result</summary>

The next submission contains only the failed input and retains its identity for reconciliation.

</details>

## 4.6 Use independent reviews for different failure modes

A contract generator may carry its own assumptions into a review. Give a fresh reviewer the source, output and acceptance criteria. Use separate passes for arithmetic and obligations when each requires different evidence. Reconcile disagreements against the source.

**Exam trap.** A fresh reviewer still needs the contract and relevant dependencies. Independence alone cannot supply missing evidence.

### 4.6 A green review misses the original assumption

[Continuous integration](../practice/README.md#continuous-integration) · **Select one answer**

A patch changes the unit used by a payments library. The author’s Claude Code session assumes all clients already use cents. Its review approves the patch, although a legacy caller still passes dollars. A second pass in the same conversation repeats the assumption.

```text
Author note: "All callers use cents."
Legacy adapter: sends decimal dollars
Review output: no compatibility concerns
```

**How should the team redesign the review?**

- **A** Supply the same session with a longer transcript of the author’s analysis.
- **B** Ask the authoring session for a higher-confidence judgment about the patch.
- **C** Give a fresh reviewer only the changed lines to prevent it from seeing the author’s reasoning.
- **D** Run an independent review with the diff, contract and relevant callers. Require evidence for each unit conversion.

<details>
<summary>Check your answer and review each option</summary>

**Answer D**

- **A — Incorrect**. A longer transcript preserves the unverified assumption that caused the miss.
- **B — Incorrect**. A confidence score does not independently establish caller behavior.
- **C — Incorrect**. The reviewer would miss the legacy adapter outside the diff.
- **D — Correct**. A fresh reviewer can test the disputed assumption against the code while retaining the necessary context.

</details>

#### Build exercise

Write a review prompt that includes both caller types and asks for a concrete failing example.

<details>
<summary>Expected result</summary>

The review detects the dollars-to-cents mismatch and identifies the affected caller.

</details>

## Worked example — A missing value and a real zero

A freight team extracts the weight of returned packaging. The carrier sometimes records a measured zero and sometimes leaves the field blank. This schema makes the distinction visible.

```json
{
  "type": "object",
  "properties": {
    "weight_kg": {"type": ["number", "null"]},
    "evidence": {"type": "string"}
  },
  "required": ["weight_kg", "evidence"],
  "additionalProperties": false
}
```

| Source | Expected weight | Validation |
|---|---|---|
| Packaging weighed 0 kg | `0` | A measurement is present. |
| Packaging weight pending | `null` | The evidence explains the missing value. |
| Packaging weighed 500 g | `0.5` | Convert grams to kilograms. |

A result of `500` for the last row passes the type check. A separate unit check should return the original measurement and expected unit to the extractor. If the source itself contains contradictory values, send it to review.

[Back to the study guide](../README.md) · [Reference documentation](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
