# Section 1 — Agentic architecture and orchestration (27%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Practice by scenario](../practice/README.md)

**Lessons**

- [1.1 Let the response drive the loop](#11-let-the-response-drive-the-loop)
- [1.2 Give the coordinator responsibility for coverage](#12-give-the-coordinator-responsibility-for-coverage)
- [1.3 Give each worker a complete assignment](#13-give-each-worker-a-complete-assignment)
- [1.4 Enforce prerequisites in application code](#14-enforce-prerequisites-in-application-code)
- [1.5 Intercept at the right time](#15-intercept-at-the-right-time)
- [1.6 Choose a fixed or adaptive sequence](#16-choose-a-fixed-or-adaptive-sequence)
- [1.7 Manage session continuity](#17-manage-session-continuity)

## 1.1 Let the response drive the loop

A library assistant needs two searches to find an edition and its nearest available copy. On `stop_reason: tool_use`, retain the assistant message, execute each requested client tool and send matching `tool_result` blocks in the next user message. Keep the IDs paired even if calls finish out of order. On `end_turn`, return the answer. A token limit or a failed call needs separate handling.

**Exam trap.** A progress update can be useful to the user while the tool loop is still running. Check the stop reason before deciding what the application should do next.

### 1.1 Progress text hides a pending action

[Customer support](../practice/README.md#customer-support) · **Select one answer**

The agent tells a passenger that the next train has seats. The passenger asks to move the booking. The booking service accepts an idempotency key and reports whether the seat was actually reserved. The chat service returns HTTP 200 with the following trace. No booking change appears in the rail system.

```text
stop_reason = "tool_use"
content[0] = text("I found a seat on the 18:40 train.")
content[1] = tool_use(id="u71", name="move_booking")
if response.content[0].type == "text":
    return response.content[0].text
```

**Which change fixes the failure while preserving the ability to send progress updates?**

- **A** Use the final text block as the completion signal and send the earlier blocks to the client as progress.
- **B** Forward progress separately, keep the assistant response, execute the requested action with a stable request key and send its result with ID u71 before requesting the next turn.
- **C** Force a booking tool on every turn until the client displays a confirmation message.
- **D** Queue the booking asynchronously and return the existing text as the final status.

<details>
<summary>Check your answer and review each option</summary>

**Answer B**

- **A — Incorrect**. A response can end in a tool call or contain text alongside calls. Block position cannot establish completion.
- **B — Correct**. The trace shows a pending tool call. The model needs the actual booking outcome before it can confirm the change.
- **C — Incorrect**. A forced call can repeat an action and prevents a normal text-only final answer.
- **D — Incorrect**. A queue acknowledges receipt, leaving the passenger without a reliable outcome.

</details>

#### Build exercise

Build a fake response with a text block followed by two read calls. Have the second return first. Log the next user message.

<details>
<summary>Expected result</summary>

Both results carry their original IDs. The loop waits for the next model response before declaring completion.

</details>

## 1.2 Give the coordinator responsibility for coverage

A city planner requests a map of nighttime transit gaps. The coordinator assigns routes to workers, tracks which districts were covered and reconciles conflicting stop names. An initial route list from a single neighborhood could bias the entire investigation. Compare the returned coverage with the original district list before writing conclusions.

**Exam trap.** A complete set of worker responses only proves that every assignment returned. Check whether the assignments covered the original question.

### 1.2 A missing service area

[Multi-agent research](../practice/README.md#multi-agent-research) · **Select two answers**

The report is due in an hour. The initial request covered all three service areas. The northern district has the most outages, and the coordinator chose its assignments from the first search result. All workers finished successfully.

```text
Requested: North, Central, South
Assignments: North substations, North weather, Central substations
Draft: "Across the utility, weather was the leading cause."
```

**Which two changes address the coverage problem without discarding valid work?**

- **A** Give the synthesis worker the full set of search tools so it can fill any gaps while writing.
- **B** Track requested areas against assignments and completed evidence, including areas with no findings.
- **C** Ask the weather researcher to repeat the original search with a wider date range.
- **D** Assign the uncovered area to an authorized worker and limit the conclusion if the result cannot be obtained in time.
- **E** Weight the existing findings by the number of customers in each district.

<details>
<summary>Check your answer and review each option</summary>

**Answer B and D**

- **A — Incorrect**. That changes the worker’s permissions and still leaves no way to verify whether all required areas were investigated.
- **B — Correct**. A coverage register exposes missing work before the report makes a utility-wide claim.
- **C — Incorrect**. The missing dimension is geography. A wider time range leaves the same districts uncovered.
- **D — Correct**. The other findings remain usable. Any remaining limitation should constrain the scope of the conclusion.
- **E — Incorrect**. Reweighting cannot recover observations from a district that was never studied.

</details>

#### Build exercise

Make a three-row coverage table and simulate an empty but successful search for South and a denied search for Central.

<details>
<summary>Expected result</summary>

South is covered with zero matches. Central remains unresolved and the report identifies the gap.

</details>

## 1.3 Give each worker a complete assignment

A worker reviewing a lease needs the exact question, lease revision, relevant clause, permitted tools and expected evidence format. Pass these explicitly. In the Agent SDK, configure the worker and permit the delegation tool (`Agent`, called `Task` in older versions). Independent clause checks can run concurrently. A worker that needs a previous finding must wait for it.

**Exam trap.** A worker can follow its instructions perfectly and still use an obsolete definition. Identify the facts that must travel with the assignment.

### 1.3 The wrong outage definition

[Multi-agent research](../practice/README.md#multi-agent-research) · **Select one answer**

Two specialists are studying different outage types. One counts every interruption while the other excludes planned maintenance. The coordinator agreed with the client to exclude maintenance and use the utility’s local day. The agreed definition is absent from both worker prompts.

```text
Worker input: "Summarize the March logs for your region."
Worker output: {"outages": 17}
Coordinator notes: exclude planned work, use local dates
```

**How should the coordinator change the next run to preserve parallelism and make the results comparable?**

- **A** Send the entire prior conversation and let each worker decide which user statements still apply.
- **B** Run the second worker after the first and ask it to adopt the first worker’s method.
- **C** Pass the approved definition, time zone, date range, source scope and required evidence fields with each assignment.
- **D** Ask synthesis to subtract the average maintenance count from all regional totals.

<details>
<summary>Check your answer and review each option</summary>

**Answer C**

- **A — Incorrect**. The transcript may include superseded definitions. It also leaves the required output unspecified.
- **B — Incorrect**. The first worker may have used the wrong method. Serial execution adds latency without establishing the agreed definition.
- **C — Correct**. Each worker receives the same rules and can independently produce a result that the coordinator can check.
- **D — Incorrect**. The aggregate output contains no evidence about which events were planned, so subtraction would invent a correction.

</details>

#### Build exercise

Write the worker input and output contract for a region with a maintenance event at 23:55 and an unexpected outage at 00:05.

<details>
<summary>Expected result</summary>

Only the unexpected outage counts, on the correct local date, with a source reference.

</details>

## 1.4 Enforce prerequisites in application code

A ferry passenger wants to move a reservation and dispute a baggage fee. Track each issue separately. Require a verified booking and available seat before changing the reservation. If a fee dispute needs a specialist, pass the booking reference, completed actions, evidence and open question. Keep the seat change subject to its own checks.

**Exam trap.** A successful identity check establishes who is acting. An approval establishes what that person may do. Look for a binding between the two.

### 1.4 An approval that no longer covers the credit

[Customer support](../practice/README.md#customer-support) · **Select one answer**

A traveler accepts a $65 credit. Before posting, a second train cancellation raises the requested amount to $115. After several turns the assistant calls the credit tool with the old approval ID. The application checks only whether that ID exists.

```text
approval: passenger=P8, amount=65, case=C4
request:  passenger=P8, amount=115, case=C4
```

**Which change best prevents the same failure across interactive sessions and background retries?**

- **A** Make the service validate the passenger, case, amount and approval status at posting time. Reject a mismatch and request fresh approval.
- **B** Require the model to call the approval lookup first on every turn.
- **C** Add the approved amount to the chat summary and ask the model to compare it with the refund.
- **D** Allow the credit and automatically open a review for the additional $50.

<details>
<summary>Check your answer and review each option</summary>

**Answer A**

- **A — Correct**. The authorization has to cover the actual write. A service check protects all callers and handles stale approvals.
- **B — Incorrect**. A successful lookup may still return approval for a different amount. The amount can also change after the lookup.
- **C — Incorrect**. This helps the model reason about the policy but the service would still accept an invalid write.
- **D — Incorrect**. The policy requires approval before the money is issued. A later review cannot satisfy it.

</details>

#### Build exercise

Replay the request with a valid approval for another passenger, then another amount, then the exact transaction.

<details>
<summary>Expected result</summary>

The first two requests produce no ledger mutation. Only the exact approved request can post.

</details>

## 1.5 Intercept at the right time

A ticketing service must prevent transfers after the event starts. A `PreToolUse` hook can block the outgoing call, while the service itself enforces the deadline for every caller. A `PostToolUse` hook can normalize returned timestamps to UTC for comparison. Converting a timestamp after a transfer cannot undo the transfer.

**Exam trap.** Ask when the relevant information becomes available. A returned timestamp can be transformed after a read, but a restriction on a write must apply before the side effect.

### 1.5 A time-zone conversion and a departure cutoff

[Customer support](../practice/README.md#customer-support) · **Select two answers**

A rail agent sees schedule times from two providers. One uses UTC, the other uses local times with offsets. The assistant sometimes offers a train that has already left. The reservation API must also reject late bookings if a train departs while the passenger is deciding.

```text
departure feed: 2026-10-04T18:10:00+02:00
booking feed: 2026-10-04T16:10:00Z
```

**Which two controls address the separate failure modes?**

- **A** Convert both times to local clock strings without retaining offsets.
- **B** Normalize tool results to a common instant in a PostToolUse hook, preserving the displayed local time.
- **C** Use a PostToolUse hook on the booking action to reject a booking that was submitted after departure.
- **D** Check the authoritative departure time at the booking service when committing the reservation.
- **E** Require a second model to approve the assistant’s proposed departure time.

<details>
<summary>Check your answer and review each option</summary>

**Answer B and D**

- **A — Incorrect**. Those strings become ambiguous across time zones and daylight-saving transitions.
- **B — Correct**. The model receives comparable data while the passenger can still see the local schedule.
- **C — Incorrect**. The booking may already have committed by the time the hook runs.
- **D — Correct**. A fresh check at the write boundary covers the delay between presenting the offer and accepting it.
- **E — Incorrect**. A reviewer can miss arithmetic errors and its approval can become stale before the write.

</details>

#### Build exercise

Feed the two timestamps into a converter, then simulate a booking a second after the cutoff.

<details>
<summary>Expected result</summary>

The timestamps compare equal. The attempted booking is rejected before writing a reservation.

</details>

## 1.6 Choose a fixed or adaptive sequence

A standard inventory report always needs collection, reconciliation and publication in that order. A missing-stock investigation changes direction when a transfer record appears. Use a fixed chain for the first and allow evidence-driven follow-ups for the second. For a code review, combine local checks with a separate pass across interfaces.

**Exam trap.** When an investigation has a budget, use facts that already rule out a stage to narrow the next query.

### 1.6 A delayed scan with two possible causes

[Developer productivity](../practice/README.md#developer-productivity) · **Select one answer**

A parcel appears late in the customer portal. The team knows that a scan may be delayed before ingestion or may arrive on time but fail to update the portal. Log queries are expensive. The engineer can run three additional queries before the incident review.

```text
scanner timestamp: 10:02
ingestion timestamp: 10:03
portal timestamp: 10:48
```

**Which investigation plan uses the remaining queries most effectively?**

- **A** Run a fixed sequence covering handheld battery, wireless signal and scanner retry settings.
- **B** Ask all workers to inspect the entire service graph and compare their conclusions.
- **C** Inspect the consumer offset and portal update path first, then select the next query based on the first divergence.
- **D** Change the portal timeout and wait to see whether the delay disappears.

<details>
<summary>Check your answer and review each option</summary>

**Answer C**

- **A — Incorrect**. The scan reached ingestion in one minute. Those checks target a stage that appears healthy.
- **B — Incorrect**. This consumes the query budget before evidence can narrow the investigation.
- **C — Correct**. The observed delay is downstream of ingestion. An adaptive plan uses each finding to choose the most informative next check.
- **D — Incorrect**. The timestamps do not identify the timeout as a cause. Changing production behavior would obscure the diagnosis.

</details>

#### Build exercise

Draw a decision tree for an on-time consumer offset and a stalled offset. Put a different next query on each branch.

<details>
<summary>Expected result</summary>

A stalled offset leads to consumer lag evidence. An up-to-date offset leads to the write or cache path.

</details>

## 1.7 Manage session continuity

Resume a named session with `--resume` when the previous work remains relevant. Fork from a common baseline when comparing competing migrations. Tell the agent which files changed and ask it to reread them. When a long session contains abandoned assumptions, start a fresh one with the current goal, facts and unresolved decisions.

**Exam trap.** Forking preserves assumptions as well as evidence. Look for changes since the previous session before choosing a baseline.

### 1.7 Two migration designs after a rebase

[Code generation](../practice/README.md#code-generation) · **Select one answer**

A team has a Claude Code session containing a dependency map for a timestamp migration. A rebase replaces the scanner adapter and changes its input contract. Two developers want to compare a compatibility layer and a direct migration without contaminating either analysis.

```text
Saved analysis: scanner sends local time
Current adapter: scanner sends time plus UTC offset
```

**Which approach best preserves useful work while keeping the designs independent?**

- **A** Resume the old session twice and ask each developer to ignore the other proposal.
- **B** Recheck the current adapter and callers, update the baseline and fork separate sessions for the two designs.
- **C** Fork the old session immediately and use the saved dependency map as the source of truth in both branches.
- **D** Compare the alternatives in the original thread and choose the first design that passes existing tests.

<details>
<summary>Check your answer and review each option</summary>

**Answer B**

- **A — Incorrect**. Resuming a shared conversation risks mixing assumptions, and neither instruction refreshes the adapter evidence.
- **B — Correct**. The shared baseline is current before the alternatives diverge. Each branch can explore its own tradeoffs.
- **C — Incorrect**. Both branches inherit a known stale assumption about the scanner contract.
- **D — Incorrect**. Existing tests may still encode the earlier contract. A single discussion also loses independent exploration.

</details>

#### Build exercise

Create a baseline with the new input contract. Write one test that both designs must pass and one risk unique to each branch.

<details>
<summary>Expected result</summary>

Each branch uses the same current evidence and has a distinct decision record.

</details>

## Worked example — A booking with two independent checks

A passenger requests a bicycle space on a ferry. The reservation service can verify the ticket and the inventory service can check the rack in parallel. Only the booking service can reserve the space.

| Verification | Inventory | Next action |
|---|---|---|
| Passenger matches | Space available | Attempt a reservation with a unique request key. |
| Passenger matches | Full | Offer another departure. |
| Identity unresolved | Space available | Ask for the missing identifier. |
| Passenger matches | Timeout | Retry the read within budget, then report that availability is unknown. |

The booking service should recheck availability when it writes. A second passenger may have taken the last space since the read. If the response is lost, look up the original request key before retrying.

### Trace a tool exchange

```text
Assistant  tool_use   id=call_1  verify_ticket
Assistant  tool_use   id=call_2  read_bike_spaces
User       tool_result  tool_use_id=call_1  verified
User       tool_result  tool_use_id=call_2  available=1
Assistant  tool_use   id=call_3  reserve_space
User       tool_result  tool_use_id=call_3  confirmed
Assistant  end_turn   "Your bicycle space is confirmed."
```

The first two requests share an assistant message. Their results share the next user message. A confirmation depends on the third result.

[Back to the study guide](../README.md) · [Reference documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
