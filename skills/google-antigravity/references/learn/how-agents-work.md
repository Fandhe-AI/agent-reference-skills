---
source: https://antigravity.google/docs/learn/how-agents-work
---

# How AI agents work

An AI agent pairs a reasoning model with tools (reading files, editing code, running terminal commands, inspecting a live browser) so it can observe real feedback and iterate until the task passes.

## Signature / Usage

Compare a focused single-agent prompt with a parallel `/swarm` prompt you can try in any repository:

```prompt
Find all TODO and FIXME comments in this repository, group them by directory, and list the top three with the highest bug risk without editing any files.
```

```prompt
/swarm Audit this repository's tests and docs in parallel: have @test-audit list untested edge cases, @docs-audit check README commands against project scripts, and @verifier cross-check both reports on the board.
```

## Options / Props

### Agent patterns

| Pattern | How it works | Best for | Surfaces | Plans |
| --- | --- | --- | --- | --- |
| **Single agent** | One conversation reads, edits, and verifies sequentially. | Focused bug fixes, single-module edits, and quick prototypes. | All surfaces | All plans |
| **Orchestrator** | Pairs a planner model with a faster executor model inside one conversation. | Everyday feature work and multi-file debugging with lower latency. | App, CLI | Paid Pro, Ultra, Enterprise |
| **Subagents (built-in & custom)** | Main agent delegates scoped tasks (`research`, `browser`, or `.agents/agents/*.md`) to isolated child sessions. | Deep codebase research, browser checks, or reusable audit roles. | App, CLI, IDE extensions | All plans |
| **Swarm (`/swarm`)** | A coordinator splits work across named workers and a `@verifier` on a shared live board. | Broad tasks that divide cleanly across separate files or packages. | App, CLI, Remote Agents | All plans _(Preview)_ |
| **Dynamic workflows (`/run-workflow`)** | Agent writes and runs a Python script coordinating `parallel()` and `pipeline()` agents. | Fan-out audits across many files or repeatable staged pipelines. | App, CLI, Python SDK | All plans |
| **Boost (`/boost`)** | Multi-agent pipeline where workers implement, challenge, fix, and re-verify solutions. | Hard bugs, race conditions, and complex algorithms. | App, CLI, IDE extensions | Paid plans |
| **Teamwork (`/teamwork`)** | Scoping interview followed by milestone orchestration (`Critic`, `Challenger`, `Auditor`) in `~/teamwork_projects/`. | Multi-milestone migrations, simulations, and multi-day projects. | App, CLI, IDE extensions | Paid plans |

## Notes

- Source: https://antigravity.google/docs/learn/how-agents-work (retrieved 2026-12-23)
- Antigravity subagents, hooks, MCP configuration, plugin bundles, and skills are separate from the same-named concepts in Claude Code, OpenAI Codex, and OpenCode (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).
- Each parallel worker runs in its own fresh context window, preventing context bloat. Idle `/swarm` workers sleep on the board without using tokens. Active parallel workers still consume model quota faster than a single conversation.

### The agent loop

1. **Inspect**: the agent reads relevant files, searches symbols, and checks workspace rules and prompt constraints.
2. **Plan**: it chooses which files to change or which diagnostic command to run next.
3. **Call a tool**: it edits a file, runs a test command, queries an MCP server, or opens a page in the browser.
4. **Read the result**: it checks compiler diagnostics, test assertions, console output, or screenshots.
5. **Iterate or finish**: it fixes failures and repeats until verification passes, then summarizes the diff for review.

Example (billing-date bug): the agent reads `src/billing/renewal.ts` and `tests/renewal.test.ts`; spots a local-midnight `Date` call that breaks across daylight saving transitions; updates the calculation to UTC and runs `npm test -- tests/renewal.test.ts`; one edge-case test fails on February 29 leap-year rollover; it clamps month-end dates and re-runs until the tests pass.

### Tools, MCP, and hooks

- **Standardized external tools**: MCP (Model Context Protocol) lets agents discover and call external tools without custom glue code for each service.
- **Global and workspace configs**: configure global MCP servers in `~/.gemini/config/mcp_config.json` or project-scoped servers in `.agents/mcp_config.json`.
- **Curated plugin bundles**: install pre-built bundles of skills, MCP servers, rules, agents, and hooks from the Marketplace or Build with Google.
- **Deterministic lifecycle hooks**: configure Hooks in `.agents/hooks.json` or `~/.gemini/config/hooks.json` to run shell scripts on `PreToolUse` and `PostToolUse`, for example to auto-format files or block risky commands.

### Where you stay in control

- Define boundaries up front with clear prompts, Rules, Hooks, and Permissions.
- Review plans and diffs before accepting edits or running sensitive commands.
- Keep verification objective by anchoring tasks to automated tests and visual checks.

## Related

- [Verification and guardrails](./verification-and-guardrails.md)
- [Context windows and tokens](./context-and-tokens.md)
- [Build a playable 3D browser world](./build-3d-browser-world.md)
