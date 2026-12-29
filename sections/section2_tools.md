# Section 2 — Tool design and MCP integration (18%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Practice by scenario](../practice/README.md)

**Lessons**

- [2.1 Define boundaries between tools](#21-define-boundaries-between-tools)
- [2.2 Return actionable failures](#22-return-actionable-failures)
- [2.3 Limit capabilities and choose the right tool policy](#23-limit-capabilities-and-choose-the-right-tool-policy)
- [2.4 Share integration configuration safely](#24-share-integration-configuration-safely)
- [2.5 Choose the smallest useful file operation](#25-choose-the-smallest-useful-file-operation)

## 2.1 Define boundaries between tools

A workshop has two tools described as ‘find equipment’. Rename them `list_available_lathes` and `read_maintenance_log`. Describe required identifiers, time formats, output and when each tool applies. Check the system prompt for a broad instruction that routes every equipment question to the same tool.

**Exam trap.** Two tools can accept identical inputs yet have different consequences. Describe what changes in the system after each call.

### 2.1 A seat quote becomes a booking

[Customer support](../practice/README.md#customer-support) · **Select one answer**

A passenger asks whether changing trains would cost extra. The assistant calls the change tool with a valid booking and a destination train. A confirmation screen prevents the write, but 18% of quote requests now trigger it. Both tools have identical parameters.

```text
quote_change: "Handle a passenger's train change."
commit_change: "Handle a passenger's train change."
```

**What should the team change first to reduce incorrect routing without adding a second model call?**

- **A** Use a separate model to classify the request before exposing either tool.
- **B** Leave both interfaces unchanged and set the temperature to zero.
- **C** Give the model examples of passengers refusing unexpected confirmations.
- **D** Document quote as a read-only estimate, describe the write and its consent requirement, and require a quote reference when committing.

<details>
<summary>Check your answer and review each option</summary>

**Answer D**

- **A — Incorrect**. A router adds latency and leaves the underlying contract ambiguous for other callers.
- **B — Incorrect**. Lower randomness cannot distinguish two identical descriptions.
- **C — Incorrect**. This describes a consequence of misrouting without clarifying which tool performs which action.
- **D — Correct**. The tools now distinguish intent, side effects and required evidence. The existing confirmation gate still protects the write.

</details>

#### Build exercise

Draft each description and test “How much would it cost?” versus “I accept quote Q7. Change it.”

<details>
<summary>Expected result</summary>

Only the second instruction can initiate a write, and the application can check Q7.

</details>

## 2.2 Return actionable failures

A successful search returning zero rows establishes absence within the search scope. A timeout establishes nothing about the records. For execution failures, an MCP tool can return `isError: true` with a category, a safe explanation and a retry hint. Retry a temporary read failure within a budget. Correct invalid inputs or resolve permissions before repeating those requests.

**Exam trap.** A caller cannot reliably recover an error that an adapter translated into a successful empty result.

### 2.2 No seats or no connection

[Customer support](../practice/README.md#customer-support) · **Select two answers**

On Monday, the booking provider returned no seats for a train. On Tuesday, it timed out. The rail assistant told passengers on both days that the train was sold out. An engineer discovers that the MCP adapter converts every exception into an empty array.

```text
Monday: HTTP 200, seats=[]
Tuesday: timeout after 2 s
Both results: {"seats":[]}
```

**Which two changes let the assistant distinguish a real shortage from an unavailable answer?**

- **A** Keep successful empty results distinct from tool failures and include a retryable transient error for the timeout.
- **B** Have the assistant treat every empty array as a possible outage and retry it.
- **C** Return a permission error whenever the provider exceeds its response deadline.
- **D** Retry the transient read within a bounded budget. If it still fails, report that availability could not be checked.
- **E** Extend the timeout until the provider always returns a result.

<details>
<summary>Check your answer and review each option</summary>

**Answer A and D**

- **A — Correct**. The adapter owns the distinction and can preserve it before information is lost.
- **B — Incorrect**. This causes repeated requests on genuine empty results and cannot classify the original event.
- **C — Incorrect**. An elapsed deadline does not prove that the caller lacks authorization.
- **D — Correct**. This preserves the uncertainty and avoids a false claim about inventory.
- **E — Incorrect**. An outage may persist indefinitely. Longer waits also consume the passenger’s response budget.

</details>

#### Build exercise

Run fixtures for an empty response, a timeout and a denied request. Record the user-facing conclusion and retry count.

<details>
<summary>Expected result</summary>

Only the timeout is retried. The result of denied access is distinct from a sold-out train.

</details>

## 2.3 Limit capabilities and choose the right tool policy

A report writer needs a read-only verification tool. Keep publishing privileges with the publisher. With the Claude API, `auto` lets the model decide whether to call a tool, `any` requires a tool call and `tool` selects a named tool. A forced lookup still needs a successful result before the application can rely on it.

**Exam trap.** A worker that needs one field from a source rarely needs the entire search interface. Look for the smallest capability that removes the bottleneck.

### 2.3 A research worker asks for broader access

[Multi-agent research](../practice/README.md#multi-agent-research) · **Select one answer**

The synthesis worker pauses on nearly every paragraph to ask the coordinator whether a cited figure is still current. It only needs to verify a source ID and version. Some underlying data is confidential, and the report must use the approved source list.

```text
Current tools: format_report, read_approved_excerpt
Requested tool: search_all_utility_records
```

**Which adjustment reduces handoffs while respecting the access boundary?**

- **A** Give synthesis the full search interface and tell it to avoid private folders.
- **B** Provide a version-check tool that accepts only approved source IDs and returns the current revision and status.
- **C** Require every synthesis turn to call a tool with tool_choice set to any.
- **D** Have the coordinator copy all underlying documents into the worker's initial message.

<details>
<summary>Check your answer and review each option</summary>

**Answer B**

- **A — Incorrect**. A prompt cannot restrict which records the search interface can retrieve.
- **B — Correct**. The worker gets the narrow capability that resolves frequent questions without broadening the accessible evidence.
- **C — Incorrect**. This policy cannot select a particular source or supply a missing capability.
- **D — Incorrect**. This may expose restricted data, increases context use and leaves the copies vulnerable to staleness.

</details>

#### Build exercise

Design a lookup response for an unchanged source, a newer revision and an ID outside the approved list.

<details>
<summary>Expected result</summary>

The third request returns no confidential metadata. The newer revision triggers a controlled evidence refresh.

</details>

## 2.4 Share integration configuration safely

Put shared Claude Code MCP server definitions in project `.mcp.json` and use environment references such as `${CATALOG_TOKEN}`. Keep experimental user-scoped configuration in `~/.claude.json`. Prefer a maintained integration when it meets the access requirements. A catalog exposed as an MCP resource can describe available datasets before a query runs.

**Exam trap.** A tool name in instructions does not make a connection available. Check registration, authentication and permissions separately.

### 2.4 The index works on one laptop

[Developer productivity](../practice/README.md#developer-productivity) · **Select one answer**

An engineer can trace parcel events across packages using an MCP symbol server. New teammates get only text matches. The server is in the engineer’s user settings. The team wants reproducible setup with per-user credentials and no secrets in Git.

```text
Local server: parcel-index
Credential: PARCEL_INDEX_TOKEN
Repository: no MCP configuration
```

**What should be committed?**

- **A** A user settings export with the credential replaced by the lead engineer’s token reference in a comment.
- **B** A note in CLAUDE.md telling Claude to connect to the server by its name.
- **C** A project .mcp.json definition that references the environment variable, with setup instructions for individual credentials and server approval.
- **D** A shared access token encrypted with a key stored in the repository.

<details>
<summary>Check your answer and review each option</summary>

**Answer C**

- **A — Incorrect**. A comment does not configure a server for other users or inject credentials at runtime.
- **B — Incorrect**. Instructions cannot register a missing MCP connection.
- **C — Correct**. The configuration is shared while each developer supplies their own token and reviews the connection.
- **D — Incorrect**. Anyone who can read the checkout can recover the credential. The shared identity also defeats individual access controls.

</details>

#### Build exercise

Sketch a project configuration with a token placeholder and test the setup with the variable missing.

<details>
<summary>Expected result</summary>

The server can be configured from the checkout. An absent credential produces a clear setup failure without revealing token contents.

</details>

## 2.5 Choose the smallest useful file operation

Use Glob to locate files by path, Grep to find text, Read to inspect context and Edit for a focused change. Write creates or replaces a file. Bash fits tasks such as invoking the test runner. Follow a symbol from its definition to consumers before replacing a public field.

**Exam trap.** Use a filename pattern to locate candidate files and a content search to locate actual references. Inspect a match before editing.

### 2.5 A change touches the wrong handler

[Developer productivity](../practice/README.md#developer-productivity) · **Select one answer**

Two handlers contain the same line that acknowledges a parcel. The engineer must change the retry behavior only in the delayed-scan handler and find its tests. An earlier edit failed because the target text appeared twice.

```text
src/live.ts:    await acknowledge(event)
src/delayed.ts: await acknowledge(event)
tests/:         *.spec.ts
```

**Which sequence gives the strongest evidence that the intended path changed?**

- **A** Glob for filenames containing acknowledge, replace the line wherever a filename matches, then run all tests.
- **B** Write the full delayed handler from a generated summary and inspect the diff after running the suite.
- **C** Replace both occurrences and use the test failures to decide which changes to revert.
- **D** Search for references and test imports, read both handler contexts, edit the unique delayed block and run the related tests.

<details>
<summary>Check your answer and review each option</summary>

**Answer D**

- **A — Incorrect**. The symbol can appear in a file with a different name. The replacement also lacks a handler boundary.
- **B — Incorrect**. A full rewrite risks losing unrelated behavior that the summary omitted.
- **C — Incorrect**. A missing regression test could allow a change to the live path to survive.
- **D — Correct**. This sequence distinguishes content from filenames and checks the actual scope of the change.

</details>

#### Build exercise

Make a two-handler fixture with identical calls. Demonstrate a targeted edit and inspect the diff.

<details>
<summary>Expected result</summary>

Only the delayed handler changes. Both handler tests still run.

</details>

## Worked example — A tool that answers one question

A museum loan desk receives three requests that all mention the same painting.

| Question | Tool | Required input |
|---|---|---|
| Where is the painting now? | `read_location` | Accession number |
| Can it travel in June? | `check_loan_window` | Accession number and date range |
| Can we reserve that window? | `hold_loan_window` | Approved loan ID and dates |

A research worker can use the first two tools. A separate booking role can request a hold. The service checks the loan approval and current availability at execution time.

A sample MCP tool result for an expired approval follows. The category and retry hint are application conventions carried in the text payload.

```json
{
  "isError": true,
  "content": [
    {
      "type": "text",
      "text": "{\"category\":\"approval_expired\",\"retryable\":false,\"message\":\"Request a new loan approval.\"}"
    }
  ]
}
```

A malformed JSON-RPC request belongs at the protocol layer. A well-formed request that reaches the tool and fails a loan rule belongs in the tool result.

[Back to the study guide](../README.md) · [Reference documentation](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)
