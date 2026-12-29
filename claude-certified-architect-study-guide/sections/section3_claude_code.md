# Section 3 — Claude Code configuration and workflows (20%)

[Study guide](../README.md) · [Exam outline](../sources/official-guide.md) · [Quick Check](#quick-check)

## 3.1 Place instructions where readers need them

A team convention belongs in a tracked project `CLAUDE.md`. A personal formatting preference belongs in `~/.claude/CLAUDE.md`. Use `@` imports for shared standards and focused rules for narrower concerns. Check `/memory` to diagnose why two sessions see different instructions.

**Try it.** Compare what a new contributor and the original maintainer load in the same checkout.

## 3.2 Package repeatable workflows

Place a team skill in `.claude/skills/audit-lockfile/SKILL.md`. Project commands in `.claude/commands/` also support reusable slash commands. Give a personal variant a unique name. When a long audit produces many intermediate observations, `context: fork` runs the skill in a separate context and returns its result.

**Try it.** Invoke a shared audit from a clean checkout and inspect the summary for actionable findings.

## 3.3 Scope rules to matching files

A rule for database migrations should activate when Claude works with migrations. Put a Markdown file in `.claude/rules/` with YAML frontmatter containing `paths: ["db/migrations/**/*.sql"]`. Keep conventions that apply everywhere in project instructions.

**Try it.** Test a migration and a UI component. Check which instructions are relevant to each.

## 3.4 Decide when to plan first

Use plan mode to explore a change that crosses authentication, storage and deployment boundaries. Identify dependencies, rollback and validation before implementation. A clearly specified typo fix in one file usually needs direct execution and a quick check.

**Try it.** List the unknowns that could change the design of a tenant migration. Decide which need an answer before editing.

## 3.5 Refine against observable behavior

A generated chart clips long labels. Supply a failing example, the expected layout and constraints such as minimum font size. Ask for one focused revision and compare the result with both short and long labels. Keep a regression case for each newly discovered boundary.

**Try it.** Try a 60-character label and a single word. A fix for clipping should preserve legibility in both cases.

## 3.6 Make CI predictable

Use `claude -p` for noninteractive execution. Pair `--output-format json` with `--json-schema` for structured review findings. Supply project conventions, a diff and prior findings. Validate the output before posting and deduplicate by issue identity across runs. Run review in a separate session from generation.

**Try it.** Replay the same diff with a previously posted issue. Check that the pipeline avoids a duplicate and reports execution failures separately.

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

## Quick Check

Choose one answer before opening the explanation. Revisit the matching subsection for any answer you missed.

### 3.1 Only one developer's Claude Code session follows the team's testing rule. The rule is in that developer's home directory. What fixes this?

- **A** Ask colleagues to use the developer's session.
- **B** Duplicate the rule across personal settings manually.
- **C** Increase the context window.
- **D** Move the shared rule into tracked project instructions and verify loaded context with /memory.

<details>
<summary>Answer and explanation</summary>

**D. Move the shared rule into tracked project instructions and verify loaded context with /memory.** A project-level instruction makes the convention available from the checkout. A personal file explains the difference.

</details>

### 3.2 A shared skill produces hundreds of analysis lines, while the main conversation needs only the outcome. Which setup fits?

- **A** Use context: fork in a project skill and request a concise result.
- **B** Run the skill in every turn.
- **C** Turn off project instructions.
- **D** Put the entire log in CLAUDE.md.

<details>
<summary>Answer and explanation</summary>

**D. Put the entire log in CLAUDE.md.** A fork isolates intermediate work. The tracked skill gives the team a repeatable entry point.

</details>

### 3.3 Only Terraform files need a rule about provider versions. How should the team scope it?

- **A** Repeat the rule in every project prompt.
- **B** Use a project rule with a paths glob matching Terraform files.
- **C** Add the rule to each developer's personal profile.
- **D** Add a hook that blocks every edit outside infrastructure.

<details>
<summary>Answer and explanation</summary>

**C. Add the rule to each developer's personal profile.** A path-scoped rule loads when relevant files are encountered, reducing unrelated instructions.

</details>

### 3.4 An unfamiliar monorepo needs a change to how customer IDs move between services. The interfaces are poorly documented. What should happen first?

- **A** Generate a patch against the first matching service.
- **B** Replace every matching string.
- **C** Rewrite the database schema before examining callers.
- **D** Explore dependencies in plan mode and agree on migration checks.

<details>
<summary>Answer and explanation</summary>

**B. Replace every matching string.** Unknown dependencies can alter the design. An interface map helps identify consumers and compatibility requirements.

</details>

### 3.5 A generated exporter drops the last row only when the input has no trailing newline. How should you refine it?

- **A** Ask for a complete rewrite with no examples.
- **B** Increase output length.
- **C** Provide the failing input and expected rows, then test both newline variants.
- **D** Ignore the difference in the inputs.

<details>
<summary>Answer and explanation</summary>

**C. Provide the failing input and expected rows, then test both newline variants.** A minimal reproduction gives the next iteration a measurable outcome and protects existing behavior.

</details>

### 3.6 CI runs the same review twice and posts duplicate findings. What change addresses the cause?

- **A** Use stable finding identities and compare against prior review results before posting.
- **B** Reuse the author's entire coding conversation.
- **C** Post only the first item returned.
- **D** Reduce the number of files reviewed.

<details>
<summary>Answer and explanation</summary>

**D. Reduce the number of files reviewed.** The problem occurs at publication. Tracking prior findings supports new issues while avoiding repeated comments.

</details>

[Back to the study guide](../README.md) · [Reference documentation](https://code.claude.com/docs/en/memory)
