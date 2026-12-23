---
source: https://antigravity.google/docs/learn/choosing-an-agent-pattern
---

# Choosing an agent pattern

Match Antigravity's setup to the job: a single thread for a small task, Orchestrator for a connected change across files, `/boost` for one tough problem, `/swarm` for separate pieces that must fit together, or `/run-workflow` for repeatable steps across many items.

## Signature / Usage

Settle open questions in one chat before adding extra agents. Run `/grill-me` and `/plan` as separate steps:

```prompt
/grill-me Add a monthly spending summary to our budget tracker, and pause before editing so we can review a plan.
```

```prompt
/plan Turn our agreed decisions into a short plan with files to edit and checks to run.
```

Run the same check across many files:

```prompt
/run-workflow Review every file in docs/ for broken links or missing summaries, and return a one-line pass/fail note per file.
```

## Options / Props

### Compare at a glance

| Pattern | How it works | Speed and quota | Availability |
| --- | --- | --- | --- |
| **Single thread** | 1 helper, 1 model | Lightest; scales with reasoning depth | All plans; App, CLI, IDE extensions |
| **[Orchestrator](../get-started/orchestrator.md)** | Planner + fast executor, 1 chat | Faster than a top model alone | Eligible Pro, Ultra, Enterprise; App, CLI |
| **[`/boost`](../app-agent/boost.md)** | Build, challenge, check in turns | Slower; higher usage | Paid plans; App, CLI, IDE extensions |
| **[`/swarm`](../app-agent/swarm.md)** | Parallel helpers + shared board | Faster overall; idle helpers cost nothing | All plans (Preview); App, CLI, Remote Agents |
| **[Dynamic Workflows (`/run-workflow`)](../app-agent/dynamic-workflows.md)** | Python script runs parallel or staged agents; no shared board | Fast batch runs; can use lighter models per step | All plans; App, CLI, [Python SDK](../sdk/workflows-authoring.md) (`agent.beta.run_workflow`) |

### Match your task

| Task | Start with | Why |
| --- | --- | --- |
| Edit a doc or fix a small typo | **Single thread** | Bounded scope; no hand-offs needed. |
| Add a feature across linked files | **Orchestrator** | Planner guides; executor moves fast. |
| Hunt down a rare, tricky bug | **`/boost`** | Needs test-backed challenge rounds. |
| Build three interacting parts of a feature | **`/swarm`** | Helpers coordinate on a shared board and `@verifier` checks the result. |
| Check three causes of slow startup | **`/swarm`** (read-only) | Investigators share clues on the board so they don't chase the same dead end. |
| Review every file in a folder with the same checklist | **`/run-workflow`** | Script runs agents in parallel and collects a consistent pass/fail note per file. |

### How to start each pattern

| Pattern | Antigravity App | Antigravity CLI |
| --- | --- | --- |
| **Orchestrator** | Open the model menu below the message box and pick **Orchestrator** (save defaults in **Settings** > **Models** > **Orchestrator Settings**). | Run `/model` and choose **Orchestrator**. |
| **Boost** | Type `/boost <task>` in the message box. | Type `/boost <task>` at the prompt. |
| **Swarm** | Type `/swarm <task>` and click **Open the Swarm UI** to follow **Board**, **Members**, and **Graph**. | Type `/swarm <task>`, then run `/swarm board` to view the live board. |
| **Dynamic workflow** | Type `/run-workflow <task>`, approve the generated script if prompted, and expand the workflow step to follow each phase and agent card. | Type `/run-workflow <task>`, approve the generated script if prompted, and press Ctrl + O (or open `/tasks`) to inspect phases and agents. |

## Notes

- Source: https://antigravity.google/docs/learn/choosing-an-agent-pattern (retrieved 2026-12-23)
- Antigravity multi-agent features are separate from those of Claude Code, OpenAI Codex, and OpenCode (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### The patterns

- **Single thread**: the quickest option, uses the least quota, and is the easiest to steer or undo. Before adding extra agents, try turning up reasoning depth (see [Choose a model](../get-started/models.md) and [`/effort`](../cli/command-effort.md)).
- **Orchestrator**: swaps between a stronger planner and a faster executor inside the same reply. Plain questions stay with the planner. It hands back to the planner when something gets tricky or fails twice, and there are no extra helpers to coordinate.
- **`/boost`**: for a problem that is deep rather than wide. Specialist helpers take turns trying a fix, poking holes in it, and re-running checks until it holds up.
- **`/swarm`**: your chat acts as coordinator, assigning helpers that each start fresh and post updates on one shared board using `@mentions`. It usually adds a `@verifier`, and you can request separate file copies for parallel edits or pick another model per helper.
- **`/run-workflow`**: you describe the steps in plain English, and Antigravity writes and runs a short Python script with its built-in Python. Workflow agents report back to the script instead of talking to each other. Unless your permissions already allow it, Antigravity shows you the script to approve before it runs. You can save a script to run again later.

### Tie-breakers

- **Orchestrator vs. `/boost`**: **Orchestrator** for steady multi-file work in one chat; `/boost` when one tough bug needs challenge-and-retry rounds.
- **`/boost` vs. `/swarm`**: depth vs. breadth. `/boost` when everything interacts tightly; `/swarm` when separate parts can move side by side.
- **`/run-workflow` vs. `/swarm`**: fixed script vs. peer collaboration. `/run-workflow` for repeatable steps or the same check across many items; `/swarm` when helpers need a shared board to coordinate or adapt as they go.
- For a single focused side task, [subagents](../customize/custom-subagents.md) work in the background and report straight back. For multi-day projects, large migrations, or deep research that need an upfront scoping interview and milestone review gates, see [`/teamwork`](../app-agent/teamwork.md) (paid plans; App, CLI, IDE extensions).
- For clear, longer work that shouldn't stop early, add [`/goal`](../cli/command-goal.md).

### Common pitfalls

- Don't aim `/swarm` at edits in the same file; use **Orchestrator** or a single thread so helpers don't collide.
- Skip `/boost` for everyday writing or quick edits where there's no test to run.
- Clear up vague requests with `/grill-me` or `/plan` before adding extra helpers.
- Give `/boost` and `@verifier` a concrete check, like a test or checklist.
- To stretch your quota, start in a single thread on a lighter model like **Gemini 4 Hydrogen**, keep `/swarm` to two or three helpers, ask `/run-workflow` to use lighter models for bulk checks, and shrink long chats with [`/compact`](../cli/command-compact.md). Check usage in **Settings** or [`/usage`](../cli/command-usage.md).

### Availability differences between official pages

- Admin settings manage `/swarm` on work accounts.
- The table lists Orchestrator for eligible Pro, Ultra, and Enterprise plans on the App and CLI. The models page also lists Gemini Team plans and Google Workspace pay-as-you-go, plus preset Orchestrator variants on Antigravity Mobile; see [Orchestrator](../get-started/orchestrator.md).

## Related

- [How AI agents work](./how-agents-work.md)
- [Extending Antigravity](./extending-antigravity.md)
- [Build a playable 3D browser world](./build-3d-browser-world.md)
- [Learn overview](./overview.md)
