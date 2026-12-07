---
source: https://antigravity.google/docs/plan
---

# Plan (/plan)

The `/plan` command facilitates structured planning, codebase exploration, and requirements discovery before jumping directly into code execution.

## Signature / Usage

Type `/plan` followed by your goal in the prompt input:

```prompt
/plan Refactor our authentication middleware to support OIDC token verification with JWKS caching
```

To start an interactive discovery session for the current workspace context without a predefined prompt:

```prompt
/plan
```

In the Antigravity CLI, type `/plan` directly into the interactive prompt:

```prompt
/plan Add rate limiting middleware to all public API endpoints using Redis token buckets
```

You can also run `/plan` without arguments:

```bash
/plan
```

## Options / Props

| Command | Primary Focus | Best For | Plan Tier |
| --- | --- | --- | --- |
| `/plan` | Requirements discovery and reviewable plans | Scoping complex tasks, refactors, and multi-file changes before modifying code | All plans |
| `/grill-me` | Socratic design interviews | Deep requirement alignment and edge-case probing before drafting designs | All plans |
| `/boost` | Multi-agent deep reasoning | Hard concurrency bugs, race conditions, and algorithmic optimizations | Paid plans |
| `/swarm` | Parallel board coordination | Broad tasks that split cleanly across independent files, packages, or investigation tracks | All plans |
| `/teamwork` | Collaborative agent teams | Long-horizon campaigns, repository migrations, and open-ended research | Paid plans |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse, JetBrains, Android Studio, Zed, Xcode), Antigravity IDE.
- This is Antigravity's `/plan`; it is separate from Claude Code's plan mode (anthropic-claude-code-* skills), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- The `/plan` workflow: exploration without side effects (the agent reads files, inspects call graphs, and analyzes dependencies without writing code prematurely); interactive discovery (targeted questions when requirements are underspecified); a reviewable Implementation Plan artifact with task breakdowns and verification checkpoints; user-guided execution (inline comments, adjustments, or **Proceed**).
- When you invoke `/plan`, it runs a multi-phase workflow: analysis and discovery; clarification and interviewing (interactive question prompts and structured options); structured plan creation (an `Implementation Plan` artifact); user review and approval in the review pane.
- Use it for complex refactors, ambiguous requirements, high-risk changes (database migrations, authentication overhauls, security-sensitive patches), and collaborative alignment before any code modifications occur.
- Without arguments, the Antigravity App inspects your current active file and recent conversation history, then asks clarifying questions. The CLI enters planning mode, performs codebase analysis, and renders the structured plan directly in the terminal interface.
- Interacting with plan artifacts: inline comments (highlight text or select specific plan steps); scope adjustments (ask the agent to break down tasks into smaller steps or remove optional work items); artifact review policies (configure whether the agent pauses for plan approval); **Proceed** transitions the agent into execution mode, where it follows the approved plan step-by-step, validating each milestone with tests.
- Source: https://antigravity.google/docs/plan (retrieved 2026-12-07)

## Related

- [implementation-plan.md](./implementation-plan.md)
- [artifact-review.md](./artifact-review.md)
- [boost.md](./boost.md)
- [swarm.md](./swarm.md)
- [teamwork.md](./teamwork.md)
- Antigravity docs (plain text, other scopes): /grill-me (https://antigravity.google/docs/commands/grill-me), Slash commands catalog (https://antigravity.google/docs/slash-commands)
