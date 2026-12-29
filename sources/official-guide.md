# Exam outline and references

The [Claude Certified Architect – Foundations exam guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946250/Claude_Certified_Architect_-_Foundations_Exam_Guide.pdf) (CCAR-F, version 1.1, November 2026) supplies the objective numbering and approximate weights. The links below use short study labels and point to the corresponding lessons.

## Section 1 — Agentic architecture and orchestration (27%)

- [1.1 Let the response drive the loop](../sections/section1_agents.md#11-let-the-response-drive-the-loop)
- [1.2 Give the coordinator responsibility for coverage](../sections/section1_agents.md#12-give-the-coordinator-responsibility-for-coverage)
- [1.3 Give each worker a complete assignment](../sections/section1_agents.md#13-give-each-worker-a-complete-assignment)
- [1.4 Enforce prerequisites in application code](../sections/section1_agents.md#14-enforce-prerequisites-in-application-code)
- [1.5 Intercept at the right time](../sections/section1_agents.md#15-intercept-at-the-right-time)
- [1.6 Choose a fixed or adaptive sequence](../sections/section1_agents.md#16-choose-a-fixed-or-adaptive-sequence)
- [1.7 Manage session continuity](../sections/section1_agents.md#17-manage-session-continuity)

## Section 2 — Tool design and MCP integration (18%)

- [2.1 Define boundaries between tools](../sections/section2_tools.md#21-define-boundaries-between-tools)
- [2.2 Return actionable failures](../sections/section2_tools.md#22-return-actionable-failures)
- [2.3 Limit capabilities and choose the right tool policy](../sections/section2_tools.md#23-limit-capabilities-and-choose-the-right-tool-policy)
- [2.4 Share integration configuration safely](../sections/section2_tools.md#24-share-integration-configuration-safely)
- [2.5 Choose the smallest useful file operation](../sections/section2_tools.md#25-choose-the-smallest-useful-file-operation)

## Section 3 — Claude Code configuration and workflows (20%)

- [3.1 Place instructions where readers need them](../sections/section3_claude_code.md#31-place-instructions-where-readers-need-them)
- [3.2 Package repeatable workflows](../sections/section3_claude_code.md#32-package-repeatable-workflows)
- [3.3 Scope rules to matching files](../sections/section3_claude_code.md#33-scope-rules-to-matching-files)
- [3.4 Decide when to plan first](../sections/section3_claude_code.md#34-decide-when-to-plan-first)
- [3.5 Refine against observable behavior](../sections/section3_claude_code.md#35-refine-against-observable-behavior)
- [3.6 Make CI predictable](../sections/section3_claude_code.md#36-make-ci-predictable)

## Section 4 — Prompt engineering and structured output (20%)

- [4.1 Turn subjective requests into observable criteria](../sections/section4_outputs.md#41-turn-subjective-requests-into-observable-criteria)
- [4.2 Use examples to teach distinctions](../sections/section4_outputs.md#42-use-examples-to-teach-distinctions)
- [4.3 Separate schema compliance from factual accuracy](../sections/section4_outputs.md#43-separate-schema-compliance-from-factual-accuracy)
- [4.4 Validate and retry with evidence](../sections/section4_outputs.md#44-validate-and-retry-with-evidence)
- [4.5 Match processing to latency](../sections/section4_outputs.md#45-match-processing-to-latency)
- [4.6 Use independent reviews for different failure modes](../sections/section4_outputs.md#46-use-independent-reviews-for-different-failure-modes)

## Section 5 — Context management and reliability (15%)

- [5.1 Preserve critical state across long conversations](../sections/section5_context.md#51-preserve-critical-state-across-long-conversations)
- [5.2 Clarify and escalate at decision boundaries](../sections/section5_context.md#52-clarify-and-escalate-at-decision-boundaries)
- [5.3 Propagate partial failures](../sections/section5_context.md#53-propagate-partial-failures)
- [5.4 Explore large codebases selectively](../sections/section5_context.md#54-explore-large-codebases-selectively)
- [5.5 Calibrate review thresholds](../sections/section5_context.md#55-calibrate-review-thresholds)
- [5.6 Preserve provenance and disagreement](../sections/section5_context.md#56-preserve-provenance-and-disagreement)

## Technical references

- Claude API — [Tool definitions](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools) and [tool call handling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls).
- Claude Agent SDK — [Sessions](https://code.claude.com/docs/en/agent-sdk/sessions) and [hooks](https://code.claude.com/docs/en/hooks).
- Model Context Protocol — [Tools and error handling](https://modelcontextprotocol.io/specification/2025-11-25/server/tools).
- Claude Code — [Memory and rules](https://code.claude.com/docs/en/memory), [skills](https://code.claude.com/docs/en/skills), [MCP configuration](https://code.claude.com/docs/en/mcp) and [CLI reference](https://code.claude.com/docs/en/cli-reference).
- Claude API — [Conversation history](https://platform.claude.com/docs/en/build-with-claude/working-with-messages), [prompting practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) and [batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing).

## Source notes

The Nextworks *Ultimate Anthropic CCA Exam Guide* and the supplied Claude Architect cheat sheet informed the study priorities. The certificate supplied the credential name. The Gen AI Leader repository supplied the folder layout. [AI Cert Guides](https://aicertguides.com/learn) informed the lesson sequence. The [practice cases](../practice/README.md) use original incidents, choices, explanations and exercises. The [cheat sheet](../cheat-sheet.md) groups additional diagnostic examples by domain. The lessons, scenarios and questions here were written for this guide. The source files and personal credential information remain outside the repository.
