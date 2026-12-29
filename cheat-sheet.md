# Claude Certified Architect – Foundations Cheat Sheet

[Study guide](README.md) · [Exam outline](sources/official-guide.md) · [Scenario drills](README.md#six-open-ended-design-drills)

Start with the first place where the evidence goes wrong. If a worker found a fact, check the handoff before changing its search. If the fact never reached the worker, inspect the assignment. Each row links to the lesson that explains the underlying mechanism.

[1. Agents](#1-agents) · [2. Tools and MCP](#2-tools-and-mcp) · [3. Claude Code](#3-claude-code) · [4. Structured output](#4-structured-output) · [5. Reliability](#5-reliability)

## 1. Agents

| Symptom | What to check | Lesson |
|---|---|---|
| The loop reaches its iteration limit while a lookup is pending. | Treat the limit as a safety stop. Record the pending work and report an incomplete run. A progress message such as “finished searching” may describe just one step. | [1.1](sections/section1_agents.md#11-let-the-response-drive-the-loop) |
| Every researcher answers their assignment, but the report omits one region. | Compare the assignment list, worker results and final report. A missing assignment points to the coordinator’s plan. A finding present in the synthesis input but absent from the report points to the synthesis step. | [1.2](sections/section1_agents.md#12-give-the-coordinator-responsibility-for-coverage) |
| Independent workers take 40 seconds each and the total grows with every worker. | Inspect the trace for a separate coordinator turn between dispatches. Group independent calls in one turn and check that the host actually runs them concurrently. | [1.3](sections/section1_agents.md#13-give-each-worker-a-complete-assignment) |
| The agent can approve a payout after a manager signs off on an earlier amount. | Bind approval to the specific transaction and amount. If the amount changes, require fresh approval. A successful lookup alone cannot authorize the write. | [1.4](sections/section1_agents.md#14-enforce-prerequisites-in-application-code) |
| A resumed debugging session cites a function that was removed. | Compare the saved revision with the current checkout. Refresh the affected evidence. If the underlying design changed, carry forward the goal and verified constraints into a new session. | [1.7](sections/section1_agents.md#17-manage-session-continuity) |

## 2. Tools and MCP

| Symptom | What to check | Lesson |
|---|---|---|
| A single tool accepts a mode for searching, ranking or approving requests. | Separate these operations when their inputs or permissions differ. A ranking worker should have no route to the approval action. | [2.1](sections/section2_tools.md#21-define-boundaries-between-tools) |
| The model keeps using a local search even though the MCP index can trace symbol references. | Inspect the tool description for the index’s unique capability. Give an example of a cross-package reference that a literal search would miss. | [2.1](sections/section2_tools.md#21-define-boundaries-between-tools) |
| A specialist asks the coordinator to verify nearly every citation. | Give the specialist a read-only lookup restricted to the supplied source IDs. Measure how many requests still need a broader search. | [2.3](sections/section2_tools.md#23-limit-capabilities-and-choose-the-right-tool-policy) |
| A workflow needs a metadata lookup first, followed by a choice of extraction tools. | On the first request, set `tool_choice` to `{"type":"tool","name":"read_metadata"}`. Check the returned metadata, then change the next request’s policy so the model can select an extractor. | [2.3](sections/section2_tools.md#23-limit-capabilities-and-choose-the-right-tool-policy) |
| An edit matches several identical lines. | Read the surrounding block and include a unique neighboring line in the match. Use a global replacement only if every occurrence should change. | [2.5](sections/section2_tools.md#25-choose-the-smallest-useful-file-operation) |
| A search for direct callers misses a service that imports a renamed wrapper. | Follow re-exports and aliases one module at a time. Search for each public name and check the corresponding tests for indirect callers. | [2.5](sections/section2_tools.md#25-choose-the-smallest-useful-file-operation) |

## 3. Claude Code

| Symptom | What to check | Lesson |
|---|---|---|
| A shared instruction imports a file that exists only on the author’s machine. | Resolve the import relative to the file containing it. Check that the target is tracked and available in a fresh checkout. External imports can require approval. | [3.1](sections/section3_claude_code.md#31-place-instructions-where-readers-need-them) |
| An occasional release procedure consumes context in every session. | Move the procedure into a skill. Keep the short rule that applies to every change in project instructions. | [3.2](sections/section3_claude_code.md#32-package-repeatable-workflows) |
| A review skill can edit the repository even though it lists only read tools. | `allowed-tools` controls which calls can proceed without asking. Use explicit restrictions such as `disallowed-tools` and appropriate permissions for a read-only workflow. Check shell access too. | [3.2](sections/section3_claude_code.md#32-package-repeatable-workflows) |
| A clear rename touches dozens of callers. | Check for incompatible signatures, aliases and public consumers. The number of files alone says little about design uncertainty. Plan first if those dependencies are unresolved. | [3.4](sections/section3_claude_code.md#34-decide-when-to-plan-first) |
| Two fixes change the same calculation. | Describe both failures together and define the expected combined result. For unrelated fixes, apply and verify each independently. | [3.5](sections/section3_claude_code.md#35-refine-against-observable-behavior) |
| CI generates tests that compile but miss the project’s real failure cases. | Supply the fixture conventions, a representative test and a failing input. Check that the new test fails before the fix and passes afterward. | [3.6](sections/section3_claude_code.md#36-make-ci-predictable) |

## 4. Structured output

| Symptom | What to check | Lesson |
|---|---|---|
| Reviewers disagree on whether an issue is critical. | Define severity by observable consequences. For example, distinguish a failed export that can be retried from one that permanently deletes the source record. | [4.1](sections/section4_outputs.md#41-turn-subjective-requests-into-observable-criteria) |
| A document fits no category, or it could fit two. | Provide `other` with a description for an unlisted type and `unclear` for insufficient evidence. Preserve the candidate labels for review when the distinction matters. | [4.3](sections/section4_outputs.md#43-separate-schema-compliance-from-factual-accuracy) |
| The source contains “May 6” but the destination requires a full date. | Specify a normalized format. Use a verified year if available. Otherwise preserve the partial date and mark the year unknown. A retry cannot supply missing evidence. | [4.4](sections/section4_outputs.md#44-validate-and-retry-with-evidence) |
| One review category produces most false alarms. | Record the triggering construct in a field such as `detected_pattern`. Group rejected findings by pattern and revise only the criterion that misfires. | [4.4](sections/section4_outputs.md#44-validate-and-retry-with-evidence) |
| A large batch is ready but the prompt has been tested on one layout. | Run a small sample spanning the expected layouts and edge cases. Inspect errors before submitting the full batch. The Message Batches API discounts token costs by 50%, but processing can take up to 24 hours. | [4.5](sections/section4_outputs.md#45-match-processing-to-latency) |

## 5. Reliability

| Symptom | What to check | Lesson |
|---|---|---|
| A follow-up API call loses the earlier agreement. | Inspect the messages sent on that request. The Messages API is stateless. Include prior turns needed for continuity, and keep exact amounts and identifiers in an authoritative record. | [5.1](sections/section5_context.md#51-preserve-critical-state-across-long-conversations) |
| The context fills with repeated API payloads. | Project each result down to the fields needed for the next decision. Keep the full response available by reference so a later investigation can recover omitted details. | [5.1](sections/section5_context.md#51-preserve-critical-state-across-long-conversations) |
| A long report consistently misses findings from its middle pages. | Put a short findings index first. Group evidence by topic with page references and check coverage against the source sections. | [5.1](sections/section5_context.md#51-preserve-critical-state-across-long-conversations) |
| A frustrated caller describes a routine problem without asking for a person. | Offer a concrete resolution within policy. Escalate when the caller requests a person or the case exceeds the agent’s authority. Tone alone cannot establish either condition. | [5.2](sections/section5_context.md#52-clarify-and-escalate-at-decision-boundaries) |
| A worker crashes after processing most of a large archive. | Save completed item IDs, source revisions, output locations and remaining work in a durable checkpoint. On recovery, verify existing outputs before scheduling unfinished items. | [5.4](sections/section5_context.md#54-explore-large-codebases-selectively) |
| Overall accuracy is 98%, but a rare supplier’s forms fail often. | Break down errors by supplier, template and field. Sample each group, including confident predictions. A high-volume supplier can dominate the overall score. | [5.5](sections/section5_context.md#55-calibrate-review-thresholds) |
| Citations disappear even though search workers returned them. | Inspect the coordinator’s output. Keep each claim paired with its source, location and reporting period when passing results between agents. | [5.6](sections/section5_context.md#56-preserve-provenance-and-disagreement) |

[Technical references](sources/official-guide.md#technical-references)
