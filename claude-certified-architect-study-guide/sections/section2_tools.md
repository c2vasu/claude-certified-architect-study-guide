# Section 2 — Tool design and MCP integration (18%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Quick Check](#quick-check)

## 2.1 Define boundaries between tools

A workshop has two tools described as ‘find equipment’. Rename them `list_available_lathes` and `read_maintenance_log`. Describe required identifiers, time formats, output and when each tool applies. Check the system prompt for a broad instruction that routes every equipment question to the same tool.

**Try it.** Try ‘Which machine can I book?’ and ‘Why was L4 offline?’ Expect different tools.

## 2.2 Return actionable failures

A successful search returning zero rows establishes absence within the search scope. A timeout establishes nothing about the records. For execution failures, an MCP tool can return `isError: true` with a category, a safe explanation and a retry hint. Retry a temporary read failure within a budget. Correct invalid inputs or resolve permissions before repeating those requests.

**Try it.** Simulate an empty inventory, a timeout and denied access. The assistant should produce three different outcomes.

## 2.3 Limit capabilities and choose the right tool policy

A report writer needs a read-only verification tool. Keep publishing privileges with the publisher. With the Claude API, `auto` lets the model decide whether to call a tool, `any` requires a tool call and `tool` selects a named tool. A forced lookup still needs a successful result before the application can rely on it.

**Try it.** Offer two tools and require one specific lookup. Verify the selected name and reject a failed lookup as proof of eligibility.

## 2.4 Share integration configuration safely

Put shared Claude Code MCP server definitions in project `.mcp.json` and use environment references such as `${CATALOG_TOKEN}`. Keep experimental user-scoped configuration in `~/.claude.json`. Prefer a maintained integration when it meets the access requirements. A catalog exposed as an MCP resource can describe available datasets before a query runs.

**Try it.** Check a clean checkout with a missing token. The setup should report the missing credential without printing its value.

## 2.5 Choose the smallest useful file operation

Use Glob to locate files by path, Grep to find text, Read to inspect context and Edit for a focused change. Write creates or replaces a file. Bash fits tasks such as invoking the test runner. Follow a symbol from its definition to consumers before replacing a public field.

**Try it.** Find all YAML manifests, locate a renamed key, inspect one occurrence and change only the intended configuration.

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

## Quick Check

Choose one answer before opening the explanation. Revisit the matching subsection for any answer you missed.

### 2.1 Two warehouse tools both say ‘checks stock’. One reads physical counts and the other reads unreserved inventory. What should change first?

- **A** Return longer responses from both tools.
- **B** Always invoke both tools.
- **C** Raise the model temperature.
- **D** Describe the distinct quantities and when each tool applies.

<details>
<summary>Answer and explanation</summary>

**C. Raise the model temperature.** The routing ambiguity comes from overlapping descriptions. The decision depends on the meaning of each quantity.

</details>

### 2.2 A catalog lookup fails because the caller lacks permission. What response best supports recovery?

- **A** Return a permission error with isError true and a nonretryable indication for the current credentials.
- **B** Return an empty list.
- **C** Retry until an item appears.
- **D** Produce a generic timeout message.

<details>
<summary>Answer and explanation</summary>

**A. Return a permission error with isError true and a nonretryable indication for the current credentials.** A denied lookup cannot establish absence. Repeating the same call with unchanged access cannot fix the missing permission.

</details>

### 2.3 The first API turn must call a particular compliance lookup. Several tools are available. What configuration fits?

- **A** Choose auto and increase the token limit.
- **B** Use a named tool choice for the lookup and validate its result.
- **C** Use any and accept whichever tool runs.
- **D** Remove tool descriptions.

<details>
<summary>Answer and explanation</summary>

**A. Choose auto and increase the token limit.** A named choice controls selection. The application still needs to inspect the returned evidence.

</details>

### 2.4 A team wants a shared issue tracker integration with different tokens for each developer. Which setup fits?

- **A** Store a personal server definition on the lead developer's laptop.
- **B** Commit project .mcp.json using an environment variable for each developer's token.
- **C** Put one shared token in the README.
- **D** Insert a token into the team's prompt.

<details>
<summary>Answer and explanation</summary>

**C. Put one shared token in the README.** Project configuration travels with the checkout. Environment expansion keeps individual credentials outside tracked content.

</details>

### 2.5 A service has 400 files. You need to locate references to an obsolete header before making a targeted edit. What is the best first operation?

- **A** Read every file in full.
- **B** Glob for files whose names contain the header.
- **C** Grep for the header within the relevant source paths.
- **D** Write a replacement configuration.

<details>
<summary>Answer and explanation</summary>

**D. Write a replacement configuration.** The target is file content. Grep narrows the set of files to inspect before editing.

</details>

[Back to the study guide](../README.md) · [Reference documentation](https://modelcontextprotocol.io/specification/2025-11-25/server/tools)
