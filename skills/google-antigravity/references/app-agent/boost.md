---
source: https://antigravity.google/docs/boost
---

# Boost deep reasoning (/boost)

The `/boost` slash command activates an on-demand multi-agent reasoning pipeline for challenging software engineering tasks such as complex bugs, race conditions, or intricate refactoring.

## Signature / Usage

Type `/boost` followed by your task prompt in any conversation turn:

```prompt
/boost Investigate the race condition in the session cache and implement a thread-safe fix with tests.
```

In the Antigravity CLI, type `/boost` directly into the terminal user interface (TUI) prompt box:

```prompt
/boost Optimize the matrix transposition algorithm to use SIMD vectorization and benchmark throughput.
```

Example use cases:

```prompt
/boost Reproduce and fix the intermittent deadlock in the connection pool during high connection turnover.
```

```prompt
/boost Implement a lock-free ring buffer for streaming telemetry events and write stress tests.
```

```prompt
/boost Refactor the authentication middleware to use asynchronous token validation without breaking existing routes.
```

```prompt
/boost Trace why HTTP request timeouts spike when batch payload size exceeds 2MB, without modifying code.
```

## Options / Props

Comparison of Antigravity's agent orchestrators and background subagents:

|  | Subagents | Boost (`/boost`) | Swarm (`/swarm`) | Teamwork (`/teamwork`) |
| --- | --- | --- | --- | --- |
| **Best for** | Delegating a focused side task, such as codebase research, browser checks, or a test run | Hard bugs, race conditions, algorithms, and tricky refactors that need deep reasoning | Broad tasks that split cleanly across independent files, packages, or investigation tracks | Multi-milestone projects, repository-scale migrations, simulations, and deep research |
| **How agents coordinate** | Each subagent runs in the background and reports back to the agent that started it | An orchestrator runs an iterative pipeline where workers implement, challenge, fix, and re-verify solutions | A coordinator splits the task across named workers and a verifier that talk on one shared message board | A `Sentinel` and `Project Orchestrator` run specialized roles through a milestone plan with review gates |
| **How you start** | Automatic delegation or `@subagent` mention | `/boost <task>` (starts immediately) | `/swarm <task>` (starts immediately) | `/teamwork <goal>`, followed by a scoping interview |
| **Workspace** | Current workspace (or an isolated branch or working copy when requested) | Current workspace across isolated subagent contexts | Current workspace by default, or per-worker working copies for overlapping edits | Dedicated project directory (`~/teamwork_projects/{PROJECT_NAME}`) with exclusive file ownership |
| **Verification** | Parent agent checks the subagent's reply | Improvement workers try to break prior attempts and run real tests before the orchestrator spot-checks | A dedicated `@verifier` worker reviews diffs and runs tests before sign-off | Independent `Critic`, `Challenger`, `Auditor`, and `Success Auditor` gates verify each milestone |
| **Typical horizon** | Seconds to minutes | Seconds to hours | Minutes to hours | Hours to days |
| **Plan tier** | All plans | Paid plans | All plans | Paid plans |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE. Plan availability: paid plans across the Google Antigravity App and the Antigravity CLI.
- Boost, subagents, and the orchestrators here are Antigravity features; they are separate from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- `/boost` addresses the middle ground between everyday engineering and long-horizon campaigns (repository-scale migrations, large subsystem builds, multi-day research): interactive, high-intensity developer productivity without complex setup or prolonged scoping interviews.

### How Boost works

- Phase 1, goal and strategy formulation: the primary orchestrator receives your prompt, evaluates whether the task requires implementation (`DeepCoder`) or root-cause analysis (`DeepInvestigator`), and hands your verbatim task and relevant conversation context to a pipeline coordinator.
- Phase 2, iterative execution and challenge rounds: the pipeline coordinator dispatches workers in isolated subagent contexts. A first-pass worker explores the codebase, implements a candidate change or traces the root cause, and runs the project's test suite and edge-case checks. Follow-up improvement workers review the original requirements independently, attempt to break or find gaps in the prior worker's output, fix any flaws, and re-run tests.
- Phase 3, independent verification and delivery: the orchestrator spot-checks the code changes and test record against every requirement in your prompt. If any edge case, limitation, or test failure remains, it starts another delegation round. Once all requirements and tests pass, it delivers a concise summary.

### Choosing an approach

- Subagents for focused background delegation while you keep working in the main thread.
- `/boost` when the problem is hard rather than broad: root-cause debugging, race conditions, algorithmic optimization, or tightly coupled refactors.
- `/swarm` when the task is broad and divides cleanly into independent pieces.
- `/teamwork` for long-horizon, multi-milestone projects that need an upfront scoping interview, dedicated project directory, and milestone audit gates.

### Safety and permissions

- Scoped permissions: subagents inherit file access rules and command permission policies configured for your active workspace or project.
- Interactive approvals: when a worker proposes a protected terminal command or file edit outside trusted scopes, the authorization prompt surfaces to your interface for confirmation.
- Context isolation: subagents execute in isolated memory spaces, preventing verbose debug logs and scratch diffs from cluttering your primary chat history.
- Source: https://antigravity.google/docs/boost (retrieved 2026-12-07)

## Related

- [swarm.md](./swarm.md)
- [teamwork.md](./teamwork.md)
- [dynamic-workflows.md](./dynamic-workflows.md)
- [plan.md](./plan.md)
- Antigravity docs (plain text, other scopes): Slash commands catalog (https://antigravity.google/docs/slash-commands), Subagents overview (https://antigravity.google/docs/subagents), Antigravity CLI reference (https://antigravity.google/docs/cli/reference)
