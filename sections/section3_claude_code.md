# Section 3 — Claude Code configuration and workflows (20%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Practice by scenario](../practice/README.md)

**Lessons**

- [3.1 Place instructions where readers need them](#31-place-instructions-where-readers-need-them)
- [3.2 Package repeatable workflows](#32-package-repeatable-workflows)
- [3.3 Scope rules to matching files](#33-scope-rules-to-matching-files)
- [3.4 Decide when to plan first](#34-decide-when-to-plan-first)
- [3.5 Refine against observable behavior](#35-refine-against-observable-behavior)
- [3.6 Make CI predictable](#36-make-ci-predictable)

## 3.1 Place instructions where readers need them

A team convention belongs in a tracked project `CLAUDE.md`. A personal formatting preference belongs in `~/.claude/CLAUDE.md`. Use `@` imports for shared standards and focused rules for narrower concerns. Check `/memory` to diagnose why two sessions see different instructions.

**Exam trap.** A tracked instruction can import an untracked dependency. Check the import target from the perspective of a fresh checkout.

### 3.1 The import that disappeared

[Code generation](../practice/README.md#code-generation) · **Select one answer**

A developer’s generated warehouse code uses the correct timestamp helper. A clean checkout gives a teammate different results. Both load the root project instructions, but only the author sees the time-handling standards.

```text
CLAUDE.md: @../team-notes/time.md
git ls-files: CLAUDE.md, docs/decisions.md, src/clock.ts
```

**Which fix makes the standard reproducible for the team?**

- **A** Track the standard in the repository, update the relative import and inspect loaded files with /memory in a clean checkout.
- **B** Ask each developer to export their own notes to the same absolute path.
- **C** Move the standard into the author’s user-level CLAUDE.md.
- **D** Ask Claude to infer the convention from every existing timestamp call.

<details>
<summary>Check your answer and review each option</summary>

**Answer A**

- **A — Correct**. The imported file currently sits outside the checkout. A tracked target makes the instruction available to every contributor.
- **B — Incorrect**. This creates a local dependency and leaves room for different versions of the standard.
- **C — Incorrect**. The teammate would still lack the instruction and the author would apply it to unrelated projects.
- **D — Incorrect**. Legacy calls mix old and new conventions. Inference cannot establish which is mandatory.

</details>

#### Build exercise

Create a relative import in a sample project and inspect the files that a clean checkout can resolve.

<details>
<summary>Expected result</summary>

The tracked standard loads without relying on a sibling directory.

</details>

## 3.2 Package repeatable workflows

Place a team skill in `.claude/skills/audit-lockfile/SKILL.md`. Project commands in `.claude/commands/` also support reusable slash commands. Give a personal variant a unique name. When a long audit produces many intermediate observations, `context: fork` runs the skill in a separate context and returns its result.

**Exam trap.** Loading a procedure and controlling where its output goes are separate decisions. A skill can address both with the right invocation and context settings.

### 3.2 A verbose migration helper

[Code generation](../practice/README.md#code-generation) · **Select two answers**

The team runs a migration audit twice a month. Its instructions occupy most of the root CLAUDE.md, and the audit fills the main conversation with raw scanner logs. Developers still need a short UTC rule on every coding task.

```text
Always required: use UTC for stored events
Audit only: discover adapters, inspect logs, produce a checklist
```

**Which two changes best meet these requirements?**

- **A** Move all instructions into a personal slash command on the lead developer’s machine.
- **B** Keep the UTC convention in project instructions and move the audit procedure into a tracked project skill.
- **C** Add context: fork to the audit skill and specify the checklist and supporting references it should return.
- **D** Put the audit in a rule that loads whenever any source file is read.
- **E** Ask the main session to summarize the full audit after loading every log.

<details>
<summary>Check your answer and review each option</summary>

**Answer B and C**

- **A — Incorrect**. The team loses shared access and the UTC rule stops applying by default.
- **B — Correct**. This preserves an always-relevant rule while loading the longer procedure on demand.
- **C — Correct**. A fork isolates the intermediate exploration while retaining a usable result for the parent.
- **D — Incorrect**. That would load a rarely needed procedure during ordinary coding work.
- **E — Incorrect**. A late summary still consumes the main context during the audit.

</details>

#### Build exercise

Draft the skill’s frontmatter and request a report containing a file path, risk and proposed check for each adapter.

<details>
<summary>Expected result</summary>

A normal coding task sees the UTC convention. The audit returns a short file-linked checklist.

</details>

## 3.3 Scope rules to matching files

A rule for database migrations should activate when Claude works with migrations. Put a Markdown file in `.claude/rules/` with YAML frontmatter containing `paths: ["db/migrations/**/*.sql"]`. Keep conventions that apply everywhere in project instructions.

**Exam trap.** A convention that follows a filename across directories needs a matching path rule. A directory-level instruction may apply to unrelated files.

### 3.3 One convention across many packages

[Code generation](../practice/README.md#code-generation) · **Select one answer**

The food distributor has 22 packages. The team requires scanner integration tests to use a simulated clock. Unit tests use a different fixture, and production code must never import the test helper. Both test types sit beside production files.

```text
packages/a/src/scan.ts
packages/a/src/scan.integration.ts
packages/b/src/scan.unit.ts
```

**Where should the simulated-clock convention live?**

- **A** In a project-wide instruction that describes all clock helpers together.
- **B** In a nested CLAUDE.md next to each existing integration test.
- **C** In a tracked .claude/rules file with a paths pattern matching packages/**/*.integration.ts.
- **D** In the user's private settings with a rule matching all TypeScript files.

<details>
<summary>Check your answer and review each option</summary>

**Answer C**

- **A — Incorrect**. This makes a narrowly scoped testing convention compete with guidance for production code.
- **B — Incorrect**. This creates many copies and applies the rule to unrelated files in the same directories.
- **C — Correct**. A single scoped rule follows the filename pattern across current and future packages.
- **D — Incorrect**. The scope is too broad and the rest of the team cannot rely on the rule.

</details>

#### Build exercise

Test the glob against a new nested integration test, a unit test and the production adapter.

<details>
<summary>Expected result</summary>

Only the integration test matches. A new package needs no copied instructions.

</details>

## 3.4 Decide when to plan first

Use plan mode to explore a change that crosses authentication, storage and deployment boundaries. Identify dependencies, rollback and validation before implementation. A clearly specified typo fix in one file usually needs direct execution and a quick check.

**Exam trap.** A change can be syntactically simple and still alter a public contract. Check whether all callers can move together.

### 3.4 The apparently mechanical rename

[Code generation](../practice/README.md#code-generation) · **Select one answer**

A maintainer asks Claude Code to rename parseLocalTime to parseEventTime across the monorepo. The function is exported from a public package and two scanner versions still call it. The maintainer has not decided whether to maintain the old signature.

```text
Internal callers: 38
External clients: two supported versions
Release requirement: no scanner downtime
```

**What is the best first step?**

- **A** Apply a global rename and use internal tests to identify unsupported clients.
- **B** Implement a permanent alias immediately and make all new clients use the new name.
- **C** Ask parallel workers to rename each package independently and resolve any conflicts during merge.
- **D** Explore public exports and client dependencies in plan mode, propose compatibility options and agree on migration checks before editing.

<details>
<summary>Check your answer and review each option</summary>

**Answer D**

- **A — Incorrect**. Internal tests may miss the external callers that create the compatibility risk.
- **B — Incorrect**. An alias may be appropriate, but its contract and lifetime have not been agreed.
- **C — Incorrect**. The workers would implement a shared interface before the team settles the contract.
- **D — Correct**. The unresolved public contract drives the decision. The number of files alone does not require planning.

</details>

#### Build exercise

Map one public export and its older clients. Specify a test that must pass before removing the alias.

<details>
<summary>Expected result</summary>

The migration plan identifies which client versions still rely on the old behavior.

</details>

## 3.5 Refine against observable behavior

A generated chart clips long labels. Supply a failing example, the expected layout and constraints such as minimum font size. Ask for one focused revision and compare the result with both short and long labels. Keep a regression case for each newly discovered boundary.

**Exam trap.** Two tests can pass separately while the integrated behavior fails. Include the interaction in the regression fixture.

### 3.5 Two fixes break the same timestamp

[Code generation](../practice/README.md#code-generation) · **Select one answer**

Claude Code fixes a scanner that emits offsets, then a separate patch fixes sorting. Each passes its individual test. Combined, the patches convert a timestamp twice and reorder deliveries that arrived at the same instant.

```text
Input A: 08:30+02:00
Input B: 06:30Z
Contract: equal instants retain input order
```

**How should the developer guide the next iteration?**

- **A** Provide both failing paths together and add a regression test for equivalent instants, including the tie-breaking rule.
- **B** Fix the sorting routine again using only UTC fixtures.
- **C** Ask for a more detailed explanation of the time library before applying the same two patches.
- **D** Generate separate changes in independent sessions and select the shorter patch.

<details>
<summary>Check your answer and review each option</summary>

**Answer A**

- **A — Correct**. The example exposes the interaction and defines the behavior the combined patch must preserve.
- **B — Incorrect**. UTC-only fixtures cannot reproduce a double conversion of an offset.
- **C — Incorrect**. Understanding the library may help, but the acceptance test still misses the interaction.
- **D — Incorrect**. Patch length gives no evidence about the behavior of the combined path.

</details>

#### Build exercise

Construct a test with the two inputs in both orders and inspect the stored instants.

<details>
<summary>Expected result</summary>

The two normalized values match, and the sort preserves the original order of each input pair.

</details>

## 3.6 Make CI predictable

Use `claude -p` for noninteractive execution. Pair `--output-format json` with `--json-schema` for structured review findings. Supply project conventions, a diff and prior findings. Validate the output before posting and deduplicate by issue identity across runs. Run review in a separate session from generation.

**Exam trap.** A process that waits for input has a different failure mode from a slow review. Check invocation before tuning timeouts.

### 3.6 A pull request check hangs and reposts issues

[Continuous integration](../practice/README.md#continuous-integration) · **Select two answers**

The payments pipeline invokes Claude Code with a text prompt and waits for the process to exit. A developer adds a timeout, but some runs still hang. When the check succeeds, the bot posts every finding again, including issues already fixed.

```text
Current command: claude "Review the diff"
Comment key: generated prose
Available inputs: current diff, previous findings
```

**Which two changes best address the failures?**

- **A** Pipe a newline into the interactive session and double the job timeout.
- **B** Run with -p and request JSON output validated against a findings schema before publishing.
- **C** Use the exact comment text as a key and ignore every historical match.
- **D** Compare current findings with earlier issue identities and publish only new or still-unresolved items, updating existing threads where possible.
- **E** Reuse the author’s coding conversation to reduce startup time.

<details>
<summary>Check your answer and review each option</summary>

**Answer B and D**

- **A — Incorrect**. This depends on interactive behavior and leaves the process free to wait for more input.
- **B — Correct**. Noninteractive execution addresses the input wait, while a schema gives the publisher a reliable interface.
- **C — Incorrect**. Wording changes can defeat deduplication. A genuinely reintroduced issue may also need a new comment.
- **D — Correct**. This reconciles the current diff with prior feedback and lets resolved issues disappear.
- **E — Incorrect**. The shared conversation does not guarantee noninteractive operation or track publication state.

</details>

#### Build exercise

Simulate a rerun with one resolved issue, one unchanged issue and one new finding. Validate the JSON before updating the review.

<details>
<summary>Expected result</summary>

The new issue gets one comment. The unchanged issue keeps its thread and the resolved one is no longer reported.

</details>

## Worked example — A narrow rule and a repeatable review

A team wants every change to a billing migration to carry a rollback plan. Keep the following example in a project rule such as `.claude/rules/migrations.md`.

```markdown
---
paths:
  - "billing/migrations/**/*.sql"
---

Check the rollback path against existing records.
Flag destructive changes and identify the affected columns.
```

For a separate review step, create `.claude/skills/review-migration/SKILL.md` with the following contents.

```markdown
---
name: review-migration
description: Review a billing migration for data loss and rollback gaps.
context: fork
---

Inspect the migration and the current schema.
Report each affected table, the risky statement, and a reproducible check.
If the schema is unavailable, identify the missing evidence.
```

A reviewer can invoke `/review-migration` with the target file. To enforce a release requirement, use a CI check that fails when a required rollback artifact is absent. Instructions alone cannot guarantee that a file exists.

[Back to the study guide](../README.md) · [Reference documentation](https://code.claude.com/docs/en/memory)
