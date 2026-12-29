# Claude Certified Architect – Foundations Study Guide

> The **Claude Certified Architect – Foundations** exam is designed for solution architects who build production applications with Claude. It draws on **hands-on experience** with Claude Code, the Claude Agent SDK, the Claude API and the Model Context Protocol (MCP). You’ll decide when to let an agent act, when to enforce a rule in code and when to involve a human.

## 🏅 My Certification

<a href="https://www.credly.com/badges/99704ebf-be3b-499a-b683-975c2b6e31dd/public_url">
  <img src="sources/sources/Claude-Certified-Architect-Foundations-Certificate.png" alt="Claude Certified Architect – Foundations badge" width="850">
</a>

I passed the **Claude Certified Architect – Foundations** exam. [Verify on Credly](https://www.credly.com/badges/99704ebf-be3b-499a-b683-975c2b6e31dd/public_url)

## How to use this guide

Each lesson pairs a concept with an exam trap, a production incident, a decision and a hands-on exercise. Choose your answer before expanding the explanation for each option.

Use the [cheat sheet](cheat-sheet.md) to diagnose a failure quickly. The [exam outline](sources/official-guide.md) links to all 30 objectives.

## Exam at a glance

The [official exam guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) lists these details for CCAR-F, version 1.1, effective November 2026. Check the current guide before booking.

| Exam detail | Format |
|---|---|
| Questions | 60, with single-answer and multiple-response items |
| Scenarios | Four drawn from six possible settings |
| Time | 120 minutes |
| Passing score | 720 on a scaled range of 100–1,000 |

## Exam domains and objectives

| Section | Topic | Approximate exam weight | Practice questions |
|---|---|---:|---:|
| 1 | [Agentic architecture and orchestration](sections/section1_agents.md) | 27% | 7 |
| 2 | [Tool design and MCP integration](sections/section2_tools.md) | 18% | 5 |
| 3 | [Claude Code configuration and workflows](sections/section3_claude_code.md) | 20% | 6 |
| 4 | [Prompt engineering and structured output](sections/section4_outputs.md) | 20% | 6 |
| 5 | [Context management and reliability](sections/section5_context.md) | 15% | 6 |
| | **Total** | **100%** | **30** |

[Practice by scenario](practice/README.md) groups the 30 questions into six case files. Use `python3 practice/practice.py` for an offline session with answers hidden until the end. The set includes 21 single-answer and nine two-answer questions. Each objective appears once, so the practice distribution differs from the exam weights.

## Six open-ended design drills

For each situation, write two actions before opening the worked answer. Identify the evidence that would change your decision.

### 1. Customer support

A passenger wants to cancel a rail ticket and reclaim a seat reservation fee. The booking lookup succeeds, but the fee service times out after a refund request. What two actions should the assistant take?

<details>
<summary>Worked answer</summary>

1. Record the verified booking, cancellation status and refund request ID separately. Confirm only actions with evidence of completion.
2. Reconcile the refund request with the payment service before any retry. If the outcome stays unknown, hand the request ID and attempted action to a specialist.

A timeout can occur after a payment has already been recorded. See [Section 1](sections/section1_agents.md) and [Section 5](sections/section5_context.md).

</details>

### 2. Code generation

A team wants Claude Code to replace a synchronous notification client with a queue. Several consumers assume delivery has completed when the client returns. What two steps should come before a broad rewrite?

<details>
<summary>Worked answer</summary>

1. Trace the callers and identify which ones require confirmed delivery. Document how each caller will handle pending status and failures.
2. Write a small compatibility test for a caller that currently relies on synchronous delivery. Use it to judge the proposed migration before expanding the change.

The queue changes the meaning of a successful return. See [Section 3](sections/section3_claude_code.md).

</details>

### 3. Multi-agent research

A coordinator assigns three workers to compare water use across districts. One worker reports gallons per home, another reports liters per resident, and the third cannot access the latest survey. What two checks will make the synthesis defensible?

<details>
<summary>Worked answer</summary>

1. Ask for the original units, population definitions and periods. Convert only when the source supplies the necessary denominator.
2. Track the unavailable survey separately. Seek a permitted source for that district or explain the coverage gap in the report.

Converting volume alone leaves the population mismatch unresolved. See [Section 1](sections/section1_agents.md) and [Section 5](sections/section5_context.md).

</details>

### 4. Developer productivity

An engineer asks an assistant to investigate intermittent test failures. A tool returns 20,000 log lines and a second tool can restart a shared test cluster. What two changes would help the investigation?

<details>
<summary>Worked answer</summary>

1. Give a worker read-only access to the logs. Request failing test IDs, timestamps and short excerpts keyed to the original records.
2. Keep cluster restart privileges outside the investigation role. Require a separate decision based on the evidence and the effect on other users.

The engineer gets a traceable diagnosis and retains control of the shared cluster. See [Section 2](sections/section2_tools.md).

</details>

### 5. Continuous integration

A code generator wrote a patch and approved it in the same session. On the next push, a review job posts the same finding twice. How would you address both problems?

<details>
<summary>Worked answer</summary>

1. Use an independent review session with the diff, repository standards and acceptance criteria.
2. Emit structured findings and compare them with the previous review using stable issue identities. Publish new findings and update unresolved ones.

The review needs independent evidence, and the publishing step needs a record of earlier comments. See [Section 3](sections/section3_claude_code.md) and [Section 4](sections/section4_outputs.md).

</details>

### 6. Structured extraction

A school extracts grant amounts from applications. Some applicants request zero dollars, others leave the field empty, and a few enter a range. Which two changes preserve the meaning of the original forms?

<details>
<summary>Worked answer</summary>

1. Define distinct states for a stated amount, a range and a missing amount. Preserve the supporting text and the currency when available.
2. Validate the state against the evidence. Check that a range has ordered bounds and send conflicting entries to review.

A single numeric field would collapse several different answers. See [Section 4](sections/section4_outputs.md) and [Section 5](sections/section5_context.md).

</details>

## Resources and contributions

The [source notes](sources/official-guide.md) link to the exam blueprint and product documentation. For corrections, include the objective number, a reproducible example and a primary source. Contribute original exercises using fictional data.

This independent study guide uses original practice material. Anthropic owns its product and certification names.
