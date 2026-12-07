---
source: https://antigravity.google/docs/teamwork
---

# Teamwork agent teams (/teamwork)

The `/teamwork` command runs a collaborative multi-agent team designed for large software projects, complex simulations, and deep research tasks that span multiple days.

## Signature / Usage

Start a new conversation and invoke `/teamwork` with your goal:

```prompt
/teamwork Migrate our REST API service from Express to Fastify, including full test coverage, TypeScript typing, and benchmark validation.
```

In the Antigravity CLI, run `/teamwork` at the prompt:

```prompt
/teamwork Design and implement a cycle-accurate memory controller with lockstep simulation tests.
```

## Options / Props

Execution paths:

| Execution Path | Best For | Trigger / Opt-in Signal |
| --- | --- | --- |
| **General (Distributed coding)** | Multi-file SWE, large-scale refactoring, systems simulation, and research. | _Default_ (automatically selected). |
| **Iterative coding (lighter SWE tasks)** | One self-contained change: a bug fix, a small feature, or a contained refactor. This path cannot decompose the task. | Explicit prompt signal (for example, _"keep it small"_, _"keep it focused"_). |
| **Document Review** | Multi-angle critique and synthesis of papers, RFCs, and design docs. | Review requests (for example, _"review this paper"_, _"critique this design doc"_). |
| **Math / Proof** | Mathematical problem solving, formal bounds, and theorem proving. | Math prompts (for example, _"prove theorem X"_, _"verify mathematical bounds"_). |
| **Math / Proof (Large Team)** | High-scale tournament networks for hard conjectures and combinatorial search. | Explicit scale signal (for example, _"Use a very large team of agents"_). |

Integrity modes:

| Mode | Purpose | Verification Behavior |
| --- | --- | --- |
| `development` | Rapid iteration | Lenient. Flags only fabricated outputs and facade implementations; code reuse, libraries, and pre-built frameworks are all permitted. (Default.) |
| `demo` | Reproducible presentation | Moderate. Adds: no copying core logic from open source, no delegating core work to external tools, and no reading test source to reverse-engineer expected behavior. |
| `benchmark` | Thorough evaluation | Maximum strictness. Fully independent, from-scratch implementation; language standard library only. |

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE. Plan availability: paid plans.
- Teamwork roles and agents here are Antigravity features, separate from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Teamwork suits large-scale refactoring and migrations, systems research and simulation, mathematical proofs and research, and long-running projects without context bloat. For the comparison table of Subagents, Boost, Swarm, and Teamwork, see the boost page in this directory.

### Roles

- **Sentinel**: the coordinator that takes over once you approve the prompt. It records your request, routes tasks, posts periodic progress updates, and spawns the Success Auditor before wrapping up.
- **Project Orchestrator**: a dedicated manager that breaks the approved brief into structured milestones, coordinates parallel work tracks, delegates every unit of work, and hands off to a fresh successor between milestones to prevent context degradation.
- **Explorers**: read-only research agents that explore the repository, trace call chains from entry points, and evaluate candidate solutions without modifying any source files.
- **Workers**: implementation agents with terminal and file tools to build components, refactor code, and write unit tests in focused, non-overlapping tracks.
- Adversarial verification gates: **Critic** (independent code reviews: correctness, logical completeness, robustness, interface conformance, code style), **Challenger** (builds adversarial test suites, edge cases, failure-path probes, and worst-case inputs), **Auditor** (validates work against the selected integrity mode and checks test evidence against real command output), **Success Auditor** (the final reviewer spawned by Sentinel; runs a full end-to-end verification pass and must confirm everything works before Sentinel presents the finished project).

### Two-phase workflow

- Phase 1, prompt crafting (scoping interview): the main Antigravity agent interviews you following the principle "specify what, not how": scope and objectives; requirements; independent verification (an objective check for each requirement: a test suite, reference benchmark or metric script, or an independent agent judging against an explicit rubric); acceptance criteria; and the project working directory (default `~/teamwork_projects/{PROJECT_NAME}`). It then creates a reviewable prompt artifact that you approve with a single confirmation.
- Phase 2, autonomous execution: Sentinel hands the project to the Project Orchestrator, which coordinates the team autonomously. Agents share progress through a request artifact (initial prompt, goals, constraints, acceptance criteria), a project plan artifact (milestone roadmap, active workstreams, dependency flow), and a progress artifact (live milestone status and completed tracks).
- Integrity modes: during the Phase 1 interview, your agent asks which shortcuts should be off-limits and maps your answers to a mode, recorded in the prompt artifact. If you rule out all four shortcuts, the run uses `benchmark` mode, and the Auditor disallows mocked test passes and validates ground-truth evaluations against real system execution.

### Safety, workspaces, and isolation

- Dedicated project working directories (default `~/teamwork_projects/{PROJECT_NAME}`) keep your main repository clean.
- Exclusive file ownership: the Project Orchestrator assigns specific files to individual Workers; multiple workers never edit the same file at the same time.
- Per-agent scratch directories for helper scripts, notes, and logs.
- Structured state and artifact handoffs: every state change, command run, review comment, and verification log is recorded in the project plan and progress artifacts. Monitor live progress in the UI subagent panel or CLI status bar.
- Autonomous execution with guardrails: after approval the team works through milestones autonomously, with the Auditor and Success Auditor verifying results before final handoff.
- Antigravity CLI: you can monitor active subagents, jump directly to subagents waiting for approval using Alt + J, or inspect milestone progress in the project plan and progress artifacts in real time.
- Source: https://antigravity.google/docs/teamwork (retrieved 2026-12-07)

## Related

- [boost.md](./boost.md)
- [swarm.md](./swarm.md)
- [dynamic-workflows.md](./dynamic-workflows.md)
- Antigravity docs (plain text, other scopes): How AI agents work (https://antigravity.google/docs/learn/how-agents-work), Custom subagents (https://antigravity.google/docs/subagents), Rules (https://antigravity.google/docs/rules), Antigravity overview (https://antigravity.google/docs/overview)
