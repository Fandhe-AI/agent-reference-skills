---
source: https://antigravity.google/docs/subagents
---

# Subagent invocation, lifecycle, and multi-agent orchestrators

How the parent agent spawns subagents, the built-in subagents, lifecycle states, messaging, nesting limits, permission inheritance, and the Boost / Swarm / Teamwork orchestrators (Antigravity App).

## Signature / Usage

```text
/boost
/swarm
/teamwork
```

## Options / Props

Workspace options for `invoke_subagent`:

| Option | Behavior |
| --- | --- |
| `inherit` | The subagent inherits the same workspace as its parent. |
| `branch` | Creates an isolated Git worktree. |
| `share` | Shares directory storage. |

Built-in subagents:

| Name | Purpose |
| --- | --- |
| `research` | Optimized for codebase research, file navigation, and structural exploration. |
| `browser` | Opens and interacts with web pages for UI playtesting, visual screenshots, and console or network inspection. |
| `image-generator` | Invoked automatically when the main agent delegates an image generation or editing request; checks each result against the brief (up to three attempts per image) and saves images to the conversation's artifact directory. |
| `self` | A direct clone of the calling agent, sharing identical system instructions and toolsets. |

Multi-agent orchestrators:

| Command | Best for | Plan availability |
| --- | --- | --- |
| `/boost` | Problems that are hard rather than broad (tough bugs, race conditions, algorithms). Iterative pipeline where workers implement, challenge, fix, and re-verify. | Paid plans, across the Antigravity App and CLI. |
| `/swarm` | Tasks that are broad and divide cleanly across independent files, packages, or investigation tracks. Named workers and a verifier on a shared live message board. | All plans across the App and CLI (on business and enterprise accounts, when allowed by organization admin settings). |
| `/teamwork` | Long-horizon, multi-milestone projects (repository migrations, simulations, formal proofs). Scoping interview, specialized roles, milestone audit gates in a dedicated project directory. | Paid plans, across the App and CLI. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Invocation: the parent agent calls `invoke_subagent` to spawn a concurrent session with a dedicated role and initial prompt. The subagent runs at the specified model tier but does not inherit the parent's conversation history. A parent can invoke multiple subagents concurrently. Monitor progress in the subagent panel or press Alt + J in the CLI; to message a subagent directly, open its conversation and type in its message box.
- `browser` subagent: in the Antigravity App on personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects, the main agent can launch single or parallel `browser` subagents automatically in the built-in browser, or you can invoke `/browser`; in the Antigravity CLI and on free-tier or unmanaged Google Workspace accounts, invoke `/browser` to connect to Google Chrome.
- Lifecycle: **Running** (actively executing; cancel via **Stop Subagent** in the subagent panel or k in the CLI; the parent can interrupt by sending a message or terminating it); **Idle** (completed, sent a result to its parent and paused; auto re-awakens on a message from another agent and retains prior context); **Killed** (permanently terminated, cannot be re-awoken; temporary Git worktrees are cleaned up; transcripts remain readable in JSONL logs).
- Inter-agent communication: agents send messages using unique agent conversation IDs, to parents, subagents, or peers whose ID is known; messaging an idle subagent re-awakens it; agents can read each other's transcripts.
- Inheritance: subagents inherit the parent's allowed terminal command prefixes, file read/write directory scopes, and sandbox settings. Parents retain full access to subagents' workspaces, including isolated Git worktrees. If a subagent needs user authorization, the request bubbles up to the main UI or subagent panel.
- `/boost` launches a pipeline (`Orchestrator` -> `DeepCoder` or `DeepInvestigator` coordinator -> initial and improvement workers); an initial worker tackles the problem and runs tests, improvement workers challenge and fix the prior attempt, and the orchestrator verifies across rounds.
- `/swarm` turns the conversation into a coordinator that splits a task across named workers, usually with a verifier. Unlike subagents, which report privately to the starting agent, swarm workers coordinate on one shared message board with `@mentions`, and idle workers wait without using tokens until mentioned.
- `/teamwork` runs a scoping interview, then milestone decomposition, parallel implementation, and independent verification checks (`Critic`, `Challenger`, `Auditor`, and `Success Auditor`).
- To run the same task across many files or packages, or to chain staged steps, use Dynamic Workflows (`/run-workflow`): the agent writes a short Python script that starts agents in parallel or in sequence and collects a structured result from each.
- Distinct from Claude Code subagents / agent teams (anthropic-claude-code-extend), OpenAI Codex subagents (openai-codex), OpenCode agents (opencode-usage), and Gemini CLI subagents (google-gemini-cli).
- Source: https://antigravity.google/docs/subagents (retrieved 2026-12-26)
- Nesting depth: the documentation states a maximum of 10 levels; the CLI 1.6.4 release notes say the default maximum in local sessions changed from 10 to 5 (`--remote-agent` sessions keep their existing limits). Source: https://github.com/google-antigravity/antigravity-cli/releases/tag/1.6.4 (retrieved 2026-12-26).

## Related

- [custom-subagents.md](./custom-subagents.md)
- [subagents-cli.md](./subagents-cli.md)
