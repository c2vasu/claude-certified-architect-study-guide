# Section 1 — Agentic architecture and orchestration (27%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Quick Check](#quick-check)

## 1.1 Let the response drive the loop

A library assistant needs two searches to find an edition and its nearest available copy. On `stop_reason: tool_use`, retain the assistant message, execute each requested client tool and send matching `tool_result` blocks in the next user message. Keep the IDs paired even if calls finish out of order. On `end_turn`, return the answer. A token limit or a failed call needs separate handling.

**Try it.** Replay a response containing a sentence and two tool calls. Check that both results reach the next turn and that the sentence alone never ends the loop.

## 1.2 Give the coordinator responsibility for coverage

A city planner requests a map of nighttime transit gaps. The coordinator assigns routes to workers, tracks which districts were covered and reconciles conflicting stop names. An initial route list from a single neighborhood could bias the entire investigation. Compare the returned coverage with the original district list before writing conclusions.

**Try it.** Remove one district from the results. The coordinator should request the missing work or flag the gap.

## 1.3 Give each worker a complete assignment

A worker reviewing a lease needs the exact question, lease revision, relevant clause, permitted tools and expected evidence format. Pass these explicitly. In the Agent SDK, configure the worker and permit the delegation tool (`Agent`, called `Task` in older versions). Independent clause checks can run concurrently. A worker that needs a previous finding must wait for it.

**Try it.** Start a worker with an empty conversation. Can it identify the document and return a page reference without asking the parent for context?

## 1.4 Enforce prerequisites in application code

A ferry passenger wants to move a reservation and dispute a baggage fee. Track each issue separately. Require a verified booking and available seat before changing the reservation. If a fee dispute needs a specialist, pass the booking reference, completed actions, evidence and open question. Keep the seat change subject to its own checks.

**Try it.** Call the change endpoint with a valid seat and an unverified booking. Confirm the booking stays untouched.

## 1.5 Intercept at the right time

A ticketing service must prevent transfers after the event starts. A `PreToolUse` hook can block the outgoing call, while the service itself enforces the deadline for every caller. A `PostToolUse` hook can normalize returned timestamps to UTC for comparison. Converting a timestamp after a transfer cannot undo the transfer.

**Try it.** Test a transfer one second after the cutoff. Then test a result with an explicit time zone offset.

## 1.6 Choose a fixed or adaptive sequence

A standard inventory report always needs collection, reconciliation and publication in that order. A missing-stock investigation changes direction when a transfer record appears. Use a fixed chain for the first and allow evidence-driven follow-ups for the second. For a code review, combine local checks with a separate pass across interfaces.

**Try it.** Change a shared quantity from units to cartons in one module. Identify which downstream consumer still assumes units.

## 1.7 Manage session continuity

Resume a named session with `--resume` when the previous work remains relevant. Fork from a common baseline when comparing competing migrations. Tell the agent which files changed and ask it to reread them. When a long session contains abandoned assumptions, start a fresh one with the current goal, facts and unresolved decisions.

**Try it.** Compare two migration plans from the same baseline. Check that decisions from one branch do not leak into the other.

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

## Quick Check

Choose one answer before opening the explanation. Revisit the matching subsection for any answer you missed.

### 1.1 A response contains a short progress update and two client tool requests. One tool returns much faster. What should the application do next?

- **A** Execute both requests and return results keyed by their tool-use IDs.
- **B** Return the progress update as the final answer.
- **C** Send the faster result as a new assistant message.
- **D** Ask the model to repeat the slower request.

<details>
<summary>Answer and explanation</summary>

**A. Execute both requests and return results keyed by their tool-use IDs.** The stop reason and tool IDs determine the next turn. Dropping a call or changing the message role breaks the exchange.

</details>

### 1.2 A coastal survey covers 12 islands. Workers return excellent results for nine. How should the coordinator proceed?

- **A** Compare assignments with returned coverage and investigate the three gaps.
- **B** Average the nine reports across all islands.
- **C** Increase the output token budget.
- **D** Ask each worker for a more polished abstract.

<details>
<summary>Answer and explanation</summary>

**C. Increase the output token budget.** The missing evidence is geographic. A coverage check reveals which assignments need follow-up.

</details>

### 1.3 A new worker must interpret a chart that the parent already discussed. What is the most reliable delegation message?

- **A** Continue where we left off.
- **B** Read the entire shared workspace.
- **C** Provide the chart version, question, relevant definitions and expected citation format.
- **D** Use the same model as the parent.

<details>
<summary>Answer and explanation</summary>

**A. Continue where we left off.** Workers need the actual task inputs. Using the same model does not transfer a conversation.

</details>

### 1.4 A rental service requires a verified license before releasing a vehicle. The model occasionally skips verification. Which change enforces the requirement?

- **A** Ask the model to critique its response after release.
- **B** Add three demonstrations of successful releases.
- **C** Check verification for the current renter at the release boundary and reject missing proof.
- **D** Add a bold warning to the prompt.

<details>
<summary>Answer and explanation</summary>

**D. Add a bold warning to the prompt.** A gate at the operation protects the state even when the model skips an earlier step.

</details>

### 1.5 A scheduling service returns times in several formats. The model needs comparable timestamps before proposing a slot. Where should normalization occur?

- **A** Transform tool results in a PostToolUse hook, retaining the original offset.
- **B** Use a PreToolUse hook to transform the outgoing search text.
- **C** Normalize only after confirming a booking.
- **D** Strip all time zone suffixes.

<details>
<summary>Answer and explanation</summary>

**A. Transform tool results in a PostToolUse hook, retaining the original offset.** The necessary values arrive with the result. Removing offsets can change the instant represented.

</details>

### 1.6 A production incident might involve a queue, storage or a provider. The next check depends on each finding. Which workflow fits?

- **A** Choose follow-up checks based on evidence within a bounded investigation.
- **B** Require every worker to investigate every subsystem.
- **C** Run the same three checks and publish a diagnosis every time.
- **D** Stop at the first warning in the logs.

<details>
<summary>Answer and explanation</summary>

**C. Run the same three checks and publish a diagnosis every time.** The investigation needs to branch as evidence arrives. A fixed checklist may miss the decisive dependency.

</details>

### 1.7 Two engineers need to evaluate incompatible designs from the same analysis without mixing decisions. What should they do?

- **A** Delete the original context and start from scratch.
- **B** Fork independent sessions from the shared baseline.
- **C** Append both designs to a single implementation request.
- **D** Alternate turns in one session.

<details>
<summary>Answer and explanation</summary>

**D. Alternate turns in one session.** Forking preserves the starting facts and lets each discussion evolve independently.

</details>

[Back to the study guide](../README.md) · [Reference documentation](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
