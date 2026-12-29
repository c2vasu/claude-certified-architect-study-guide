# Section 4 — Prompt engineering and structured output (20%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Quick Check](#quick-check)

## 4.1 Turn subjective requests into observable criteria

For a safety report, define a missing emergency exit as a floor plan without a marked accessible route. Require the page and supporting text for each finding. Exclude purely cosmetic differences. Evaluate both missed violations and false alarms on labeled plans.

**Try it.** Give the reviewer a plan with an unusual symbol that the legend explicitly identifies as an exit.

## 4.2 Use examples to teach distinctions

For a shipment extractor, show one confirmed date, one estimate and one canceled date. Annotate which words justify the output. Include a negative example and vary the document layout to prevent reliance on a fixed position.

**Try it.** Hold out a document where the cancellation appears in a footnote. Compare the model's classification with the annotation.

## 4.3 Separate schema compliance from factual accuracy

Use JSON outputs for a structured answer or strict tool definitions for validated tool arguments. Define allowed values and represent unknown data explicitly, such as a required nullable field. Handle incomplete responses and refusals. A correctly typed invoice total can still disagree with the invoice.

**Try it.** Send a missing amount and a real zero through the same extractor. Verify they remain distinct.

## 4.4 Validate and retry with evidence

After parsing a delivery record, compare pickup and arrival times using their offsets. For an inconsistent record, send the specific mismatch and original evidence back for correction. Cap retries and route unresolved cases to review. Never invent a missing timestamp to satisfy the validator.

**Try it.** Test a midnight crossing and a genuinely reversed trip. Inspect which one triggers a retry.

## 4.5 Match processing to latency

Use Message Batches for independent work that can wait, such as a weekly archive classification. Correlate results with unique `custom_id` values and resubmit only failed items when appropriate. A request needing a live tool round trip or an immediate merge decision needs an interactive workflow.

**Try it.** Shuffle a batch result file and inject a single error. Match successes to inputs and identify the one item to retry.

## 4.6 Use independent reviews for different failure modes

A contract generator may carry its own assumptions into a review. Give a fresh reviewer the source, output and acceptance criteria. Use separate passes for arithmetic and obligations when each requires different evidence. Reconcile disagreements against the source.

**Try it.** Insert an incorrect renewal date and a correct but unusual fee. Expect a supported date finding and no invented fee issue.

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

## Quick Check

Choose one answer before opening the explanation. Revisit the matching subsection for any answer you missed.

### 4.1 A reviewer flags every long method as a defect, although the team cares only about missing authorization checks. What should change?

- **A** Ask for more severe wording.
- **B** Specify the authorization criterion, exclusions and evidence needed for a finding.
- **C** Request a longer review.
- **D** Sort comments alphabetically.

<details>
<summary>Answer and explanation</summary>

**C. Request a longer review.** A precise acceptance test targets the actual failure and reduces unrelated findings.

</details>

### 4.2 A classifier confuses proposed actions with approved actions. Which examples help most?

- **A** Ten identical approvals.
- **B** Only documents with short sentences.
- **C** Random documents without labels.
- **D** Paired examples of proposed and approved actions with the wording that distinguishes them.

<details>
<summary>Answer and explanation</summary>

**A. Ten identical approvals.** Contrasting labels teach the decision boundary and expose the evidence needed to apply it.

</details>

### 4.3 A valid JSON record reports a parcel weight of zero when the source omits weight. What should change?

- **A** Represent unknown weight explicitly and check extracted values against the source.
- **B** Require an integer for every weight.
- **C** Treat all zero values as missing.
- **D** Ask for prettier JSON.

<details>
<summary>Answer and explanation</summary>

**A. Represent unknown weight explicitly and check extracted values against the source.** A valid shape can still encode a false fact. A nullable value distinguishes missing data from measured zero.

</details>

### 4.4 A receipt has a valid schema but the line items do not add up to the total. What is the best next step?

- **A** Return the mismatch and source evidence for a bounded correction attempt, then escalate if unresolved.
- **B** Retry indefinitely with the original prompt.
- **C** Silently replace the printed total.
- **D** Accept the record because all fields parsed.

<details>
<summary>Answer and explanation</summary>

**C. Silently replace the printed total.** The discrepancy might reflect a missed discount or a source error. Targeted feedback allows correction without fabrication.

</details>

### 4.5 A weekly archive job processes 4,000 unrelated notes. Results may arrive out of order. How should they be matched?

- **A** Use the first sentence as an identifier.
- **B** Assume output order equals input order.
- **C** Assign a unique custom_id to each batch request and join by that ID.
- **D** Send all notes in one conversation.

<details>
<summary>Answer and explanation</summary>

**B. Assume output order equals input order.** Batch results can arrive in a different order. Stable identifiers allow precise reconciliation and selective retries.

</details>

### 4.6 An agent repeatedly misses the same assumption in code it wrote. How should review change?

- **A** Remove acceptance criteria.
- **B** Ask it to repeat its reasoning in the same conversation.
- **C** Ask the author to approve its own changes automatically.
- **D** Use a fresh reviewer with the diff, relevant context and explicit criteria.

<details>
<summary>Answer and explanation</summary>

**B. Ask it to repeat its reasoning in the same conversation.** An independent session starts without the author's conversational commitments and can test the disputed assumption directly.

</details>

[Back to the study guide](../README.md) · [Reference documentation](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
