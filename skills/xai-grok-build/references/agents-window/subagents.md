---
source: https://docs.grok.com/build/agents-window/subagents
---

# Agents Window subagents

Subagents are specialized AI assistants that Grok Build's agent can delegate tasks to. Each operates in its own context window, handles specific work, and returns its result to the parent agent. This page covers the Agents Window; for the Terminal UI see Subagents in the Terminal UI (https://docs.grok.com/build/features/subagents).

## Signature / Usage

Each custom subagent is a markdown file with YAML frontmatter:

```text
---
name: security-auditor
description: Security specialist. Use when implementing auth, payments, or handling sensitive data.
model: inherit
readonly: true
---

You are a security expert auditing code for vulnerabilities.

When invoked:
1. Identify security-sensitive code paths
2. Check for common vulnerabilities (injection, XSS, auth bypass)
3. Verify secrets are not hardcoded
4. Review input validation and sanitization

Report findings by severity:
- Critical (must fix before deploy)
- High (fix soon)
- Medium (address when possible)
```

Create one by asking Agent:

```text
Create a subagent file at .cursor/agents/verifier.md with YAML frontmatter (name, description) followed by the prompt. The verifier subagent should validate completed work, check that implementations are functional, run tests, and report what passed vs what's incomplete.
```

Model with parameters:

```text
---
name: planner
description: Plans complex changes before implementation.
model: claude-opus-5[effort=high]
---

Break the task into a clear, ordered implementation plan.
```

Explicit invocation:

```text
> /verifier confirm the auth flow is complete
> /debugger investigate this error
> /security-auditor review the payment module
```

```text
> Use the verifier subagent to confirm the auth flow is complete
> Have the debugger subagent investigate this error
> Run the security-auditor subagent on the payment module
```

Parallel execution and isolated copies:

```text
> Review the API changes and update the documentation in parallel
```

```text
> Run a swarm of subagents to fix these five flaky tests, each in its own environment
```

Resuming:

```text
> Resume agent abc123 and analyze the remaining test failures
```

## Options / Props

### Configuration fields

| Field | Type | Required | Default | Description |
| :-- | :-- | :-- | :-- | :-- |
| `name` | string | No | Derived from filename | Display name and identifier. Use lowercase letters and hyphens. |
| `description` | string | No | — | Short description shown in Task tool hints. Agent reads this to decide delegation. |
| `model` | string | No | `inherit` | Model to use: `inherit` or a specific model ID. |
| `readonly` | boolean | No | `false` | If `true`, the subagent runs with restricted write permissions (no file edits, no state-changing shell commands). |
| `is_background` | boolean | No | `false` | If `true`, the subagent runs in the background without blocking the parent. |

### Model parameter examples

| Example | Behavior |
| :-- | :-- |
| `composer-2.5[]` | Pins the base model. Empty brackets select the standard variant instead of the fast one. |
| `composer-2.5[fast=false]` | Selects the standard (non-fast) variant explicitly. |
| `claude-opus-5[effort=high]` | Sets reasoning effort to `high`. |
| `claude-opus-5[context=300k]` | Sets the context window to 300k tokens. |
| `claude-opus-5[effort=high,context=300k]` | Combines options. |

### File locations

| Type | Location | Where it loads |
| :-- | :-- | :-- |
| Project subagents | `.cursor/agents/` | Editor, legacy CLI (`cursor-agent`), and Cloud Agents, for the current project |
| | `.claude/agents/` | Current project only (Claude compatibility) |
| | `.grok/agents/` | Same as `.cursor/agents/` (Grok compatibility) |
| User subagents | `~/.cursor/agents/` | Editor, for every project you open, and self-hosted workers |
| | `~/.claude/agents/` | All projects for current user (Claude compatibility) |
| | `~/.grok/agents/` | Editor only (Grok compatibility) |

### Foreground vs background

| Mode | Behavior | Best for |
| :-- | :-- | :-- |
| Foreground | Blocks until the subagent completes. Returns the result immediately. | Sequential tasks where you need the output. |
| Background | Returns immediately. The subagent works independently. | Long-running tasks or parallel workstreams. |

### Built-in subagents on the two surfaces

| | Agents Window | Terminal UI |
|---|---|---|
| Built-ins | **Explore**, **Browser** | `general-purpose`, `explore`, `plan`, plus personas |
| `explore` | Uses a faster model to run many parallel searches | Read, list, and search only |

## Notes

- Context isolation, parallel execution, specialized configuration, and reusability are the main benefits. Subagents start with a clean context; the parent includes relevant information in the prompt.
- Built-ins: **Explore** (searches and analyzes codebases with a faster model) and **Browser** (controls the browser via MCP tools and filters noisy DOM snapshots and screenshots). No configuration needed. Custom subagents live in `.cursor/agents/` and `~/.cursor/agents/` in the Agents Window, `.grok/agents/` and `~/.grok/agents/` in the Terminal UI.
- Use subagents for context isolation, parallel workstreams, specialized multi-step expertise, and independent verification; use a skill for single-purpose, one-shot tasks.
- The `.grok/` folders load when **Include Third-Party Plugins, Skills, and Other Configs** is on in Grok Build Settings > Agents > Third-Party Imports. Hosted Cloud Agents and the legacy CLI don't read subagents from your home folder; commit them to `.cursor/agents/`. `.cursor/` takes precedence over `.claude/` or `.grok/` when names conflict.
- `model` is honored unless the team admin blocked the model, a legacy request-based plan requires Max Mode and it is off, or the model isn't on your plan; Grok Build then falls back to a compatible model. On legacy request-based plans without Max Mode, subagents run using Composer regardless of `model`.
- Parent model and usage pools: the model picker (including Auto) applies to the parent; subagents may run another model. Each request bills at the list price of the model that ran; a named third-party model bills as third-party usage, and on Teams and Enterprise may also incur the Grok Build Token Rate (exempt when cache-read price is strictly below $0.10 per million tokens across every pricing tier). The task card shows which model ran.
- Automatic delegation depends on task complexity, subagent descriptions, and context; include "use proactively" or "always use for" in descriptions to encourage it.
- Isolated project copies: each subagent gets its own branch, either an isolated Git worktree or its own cloud environment (dedicated VM and repository clone); changes stay on each branch until the parent merges.
- Cloud subagents (Agents Window in the desktop app): `/in-cloud` makes the next submitted task run as a cloud subagent on its own VM and branch; `/autopilot` (or the quick-action pill) takes over a pull request. They use the environment configured for your repo, and their MCP servers come from your team's configuration at cursor.com/agents.
- Resuming: each execution returns an agent ID; pass it to resume with full context. Background subagents write their state as they run (output under `~/.cursor/subagents/`).
- Nesting: since Grok Build 2.5 the main agent and its direct subagents can launch subagents, but a subagent launched by another subagent can't launch further ones; needs Task tool access and can be blocked by hooks or tool policies. Subagents inherit all tools from the parent, including MCP tools (except cloud subagents).
- Common patterns: a verification agent (skeptical validator; example `verifier` with name and description frontmatter) and an orchestrator (planner, implementer, verifier). Example subagents in the source: `debugger` (root cause analysis) and `test-runner` (proactively runs tests); `code-reviewer`, `search-agent` (`model: inherit`) and `reasoning-agent` (`model: claude-opus-5`) illustrate model configuration.
- Best practices: focused subagents; invest in descriptions; concise prompts; version-control `.cursor/agents/`; start with Agent-generated drafts; use hooks for file output. Avoid dozens of generic subagents, vague descriptions, overly long prompts, and duplicating slash commands; start with 2-3.
- Cost: subagents consume tokens independently (five in parallel is roughly five times the tokens), add startup overhead, and may be slower than the main agent for simple tasks.
- The source text still contains Cursor names and paths (`.cursor/agents/`, `cursor-agent`, cursor.com/agents).
- Distinct from Claude Code subagents, OpenAI Codex subagents, and OpenCode agents; this page describes Grok Build only (it also reads `.claude/agents/` for compatibility).
- Source: https://docs.grok.com/build/agents-window/subagents (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Skills](./skills.md)
- [Hooks](./hooks.md)
- [Worktrees](./worktrees.md)
- [Agents Window](./agents-window.md)
