# Practice by scenario

[Study guide](../README.md) · [Cheat sheet](../cheat-sheet.md) · [Exam outline](../sources/official-guide.md)

Read the case brief and follow its question links. Each question opens at the production incident, with the decision, options and expandable explanations. For a closed-book run, use the [offline runner](practice.py) from the repository root.

```bash
python3 practice/practice.py
```

Choose one scenario, four randomly selected scenarios, or all six. The runner waits until the end to reveal the answer key and option-level feedback. A two-answer item earns credit only when both choices are correct. Practice scores are raw counts. The short sets do not reproduce the official exam length or scoring.

## Customer support

A regional rail operator uses Claude to handle missed connections. The agent can read reservations, quote alternatives and issue travel credits. Finance requires a verified passenger and an active approval for the exact credit amount. A separate desk handles disputes.

- [1.1 Progress text hides a pending action](../sections/section1_agents.md#11-progress-text-hides-a-pending-action)
- [1.4 An approval that no longer covers the credit](../sections/section1_agents.md#14-an-approval-that-no-longer-covers-the-credit)
- [1.5 A time-zone conversion and a departure cutoff](../sections/section1_agents.md#15-a-time-zone-conversion-and-a-departure-cutoff)
- [2.1 A seat quote becomes a booking](../sections/section2_tools.md#21-a-seat-quote-becomes-a-booking)
- [2.2 No seats or no connection](../sections/section2_tools.md#22-no-seats-or-no-connection)
- [5.1 The corrected amount vanishes](../sections/section5_context.md#51-the-corrected-amount-vanishes)
- [5.2 A passenger wants a person](../sections/section5_context.md#52-a-passenger-wants-a-person)

## Code generation

A team maintains a monorepo for a food distributor. The warehouse service is migrating from local timestamps to UTC. Developers use Claude Code to prepare patches, and individual services still support older handheld scanners.

- [1.7 Two migration designs after a rebase](../sections/section1_agents.md#17-two-migration-designs-after-a-rebase)
- [3.1 The import that disappeared](../sections/section3_claude_code.md#31-the-import-that-disappeared)
- [3.2 A verbose migration helper](../sections/section3_claude_code.md#32-a-verbose-migration-helper)
- [3.3 One convention across many packages](../sections/section3_claude_code.md#33-one-convention-across-many-packages)
- [3.4 The apparently mechanical rename](../sections/section3_claude_code.md#34-the-apparently-mechanical-rename)
- [3.5 Two fixes break the same timestamp](../sections/section3_claude_code.md#35-two-fixes-break-the-same-timestamp)

## Multi-agent research

A public utility commissions a report on outage patterns. A coordinator delegates investigations to workers with different source permissions. The published report must identify its time window, service area and evidence for every comparison.

- [1.2 A missing service area](../sections/section1_agents.md#12-a-missing-service-area)
- [1.3 The wrong outage definition](../sections/section1_agents.md#13-the-wrong-outage-definition)
- [2.3 A research worker asks for broader access](../sections/section2_tools.md#23-a-research-worker-asks-for-broader-access)
- [5.3 An incomplete report looks complete](../sections/section5_context.md#53-an-incomplete-report-looks-complete)
- [5.6 An apparent disagreement about outage length](../sections/section5_context.md#56-an-apparent-disagreement-about-outage-length)

## Developer productivity

An on-call engineer uses Claude Code to trace delayed parcel scans across an unfamiliar repository. The team has a local search tool, a symbol index exposed through MCP and separate read-only access to operational logs.

- [1.6 A delayed scan with two possible causes](../sections/section1_agents.md#16-a-delayed-scan-with-two-possible-causes)
- [2.4 The index works on one laptop](../sections/section2_tools.md#24-the-index-works-on-one-laptop)
- [2.5 A change touches the wrong handler](../sections/section2_tools.md#25-a-change-touches-the-wrong-handler)
- [5.4 The investigation restarts from scratch](../sections/section5_context.md#54-the-investigation-restarts-from-scratch)

## Continuous integration

A payments team runs Claude Code in pull request checks and nightly quality jobs. Reviewers need evidence tied to the current diff. A merge check must finish within three minutes, while the overnight job can finish the next day.

- [3.6 A pull request check hangs and reposts issues](../sections/section3_claude_code.md#36-a-pull-request-check-hangs-and-reposts-issues)
- [4.1 A reviewer cries wolf](../sections/section4_outputs.md#41-a-reviewer-cries-wolf)
- [4.5 The cost target conflicts with merge latency](../sections/section4_outputs.md#45-the-cost-target-conflicts-with-merge-latency)
- [4.6 A green review misses the original assumption](../sections/section4_outputs.md#46-a-green-review-misses-the-original-assumption)

## Structured extraction

A manufacturer extracts data from supplier inspection certificates. The pipeline stores the original scan and a structured record. An incorrect compliance decision is costly. Missing fields and unreadable evidence must remain visible to reviewers.

- [4.2 A stamp that looks like an approval](../sections/section4_outputs.md#42-a-stamp-that-looks-like-an-approval)
- [4.3 A valid record invents a serial number](../sections/section4_outputs.md#43-a-valid-record-invents-a-serial-number)
- [4.4 The same retry produces different facts](../sections/section4_outputs.md#44-the-same-retry-produces-different-facts)
- [5.5 High overall accuracy hides a costly error](../sections/section5_context.md#55-high-overall-accuracy-hides-a-costly-error)
