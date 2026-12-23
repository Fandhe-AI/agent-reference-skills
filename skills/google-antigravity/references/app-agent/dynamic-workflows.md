---
source: https://antigravity.google/docs/dynamic-workflows
---

# Dynamic Workflows (/run-workflow)

With Dynamic Workflows, the agent writes and runs a short Python script that coordinates many agents for you. Use `/run-workflow` when a task splits into many independent pieces or into staged steps, and you want predictable, scripted control flow instead of a single long conversation.

## Signature / Usage

In any conversation, type `/run-workflow` followed by your task (enter `/run-work` and press Tab to complete the command):

```prompt
/run-workflow Find every TypeScript file changed on this branch, review each one in parallel for missing error handling, and give me a one-line verdict per file.
```

In the Antigravity CLI:

```prompt
/run-workflow Find the Python modules in src/bookstore, then review each module in parallel for unhandled exceptions (read files only) and give me a one-line verdict per module.
```

Example prompts:

```prompt
/run-workflow List the Python files changed since main, then review each file in parallel for unhandled exceptions using the flash model, and log a one-line verdict per file.
```

```prompt
/run-workflow Have a persistent Reviewer agent list the bugs in src/billing, fan out one Fixer agent per bug in parallel, and then ask the same Reviewer to confirm that every bug it found is fixed.
```

```prompt
/run-workflow For each package under packages/, start one agent in an isolated branch workspace to replace the deprecated request() helper with fetchJson(), run npm test in that package, and log a diff summary and the test result.
```

```prompt
/run-workflow Process BUG-1.md and BUG-2.md one at a time: for each bug, have one agent write a failing pytest test and a second agent fix the code until the new test passes.
```

## Options / Props

Choosing between ways to split work across agents:

| Use | When you want |
| --- | --- |
| **Orchestrator** | A single conversation where a top-tier planner model (such as `Gemini Neon`, `Gemini Carbon`, `Gemini Argon`, or `Claude Opus 5.5`) plans and reviews while routing routine tool execution to a faster executor model (such as `Gemini Helium` or `Gemini Hydrogen`). |
| **Subagents** | To delegate one task, such as a research question or a build, while you keep working. |
| **Dynamic Workflows (`/run-workflow`)** | Predictable, scripted control flow: the same check across a list of files or packages, staged steps in sequence, or a reviewer-and-fixer loop where agents return structured results to a script instead of talking to each other. |
| **`/swarm`** | Peers collaborating on a shared message board to split a feature, bug bash, or investigation and coordinate directly (`@name`). |
| **`/boost`** | Deep reasoning on a hard bug, race condition, or algorithm, with independent verification. |
| **`/teamwork`** | A collaborative agent team for a large, multi-milestone project, starting with a scoping interview. |

## Notes

- Available on: Antigravity App, Antigravity CLI. Plan availability: all plans.
- Dynamic Workflows, subagents, and the built-in `run-workflow` skill are Antigravity features, separate from Claude Code subagents / skills (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Benefits: parallel and sequential phases (`parallel()` / `pipeline()` in named phases); a clean main conversation (each agent works in its own conversation and returns a structured result matching a JSON Schema); single-use and multi-turn agents; reusable scripts.
- Workflow scripts run in a separate Python process. Antigravity includes its own Python, so you don't need to install Python; the first workflow unpacks it. To use a different Python, set the `ANTIGRAVITY_PYTHON` environment variable to the interpreter's name on your `PATH` or its full path (Python 3.8 or later; otherwise the workflow stops with an error that names the variable). On macOS, the App doesn't see environment variables from your shell when you open it from the Dock. If Antigravity's own Python can't start (for example, security software blocks it), workflows fall back to Python 3.8 or later from your `PATH` or common install locations (Homebrew and python.org installs on macOS, the `py` launcher on Windows); if none is found, the workflow stops with a message listing what it tried.

### How it works

1. The agent reads the built-in `run-workflow` skill and writes a Python script for your task.
2. Antigravity shows you the script and asks you to approve it, unless your permission preset already allows it (for example, **Turbo**). To change the plan, deny the request and tell the agent what to adjust.
3. The workflow runs in the background; the workflow step shows each phase, log line, and agent as the script progresses.
4. When the script finishes, the main agent receives the logs and output and summarizes the results.

Agents started by a workflow are full agents with their own conversations. They don't see the script or each other, so the script gives each agent everything it needs in its prompt and asks for a short, well-defined result.

### Antigravity App: launch and monitor

- Before the workflow starts, the agent shows the generated script in an **Allow running this workflow script?** prompt: **Yes, allow this time**; **Yes, and always allow in this conversation**; **Yes, and always allow**; or **No** (and tell the agent what to change).
- The workflow appears as a single step titled with the workflow's description, the current phase, and the finished agent count (for example, `workflow · Review · 3/4 agents`), possibly grouped under a collapsed summary such as **Worked for 19s**. It keeps running in the background: the conversation shows **1 task running**, and the workflow is listed under **Background Tasks** in the **Overview** panel.
- Expand the step to see the **Workflow script** (collapsed by default), **Phases**, **Logs**, **Agent cards** (title = role, icon = state such as running, waiting for approval, or finished), and **Output**.
- Click an agent card to open that agent's conversation in the side panel, where you can read its prompt, watch its tool calls, approve its pending requests, or send it a message. Workflow agents don't appear in your main conversation list.
- To stop a workflow early, stop the conversation; stopping the parent conversation also stops every running workflow agent.

### Antigravity CLI: launch and monitor

- Unless your permission preset already allows it, the CLI shows the generated Python script under **Requesting permission for:** and asks **Run this command?**: **Yes, run command** or **No, cancel**.
- The workflow keeps running in the background. A status row above the prompt shows the description, current phase, and agent count, and the status line shows **1 task(s) · /tasks**. Press Ctrl+O to expand the step into a tree of `▸ Workflow script`, `▸ Logs`, and `▸ Output` rows and each phase's agents with status (**Running**, **Idle**, **Needs approval**, **Canceled**, or finished). When it finishes, the step title changes from **Running** to **Ran**.
- Inspect: run `/tasks` (or press Ctrl+T), highlight the workflow task, press Enter to open **Task Details**; press ↑/↓ (or j/k) to move; Enter on `Workflow script`, `Logs`, or `Output` expands or collapses it; Enter on an agent row opens that agent's conversation; Esc goes back. When a workflow agent is waiting for approval, press Alt+J to jump to it, or Ctrl+K to approve the pending request without leaving the main conversation.

### Permissions

- Antigravity asks you to approve each workflow script before it runs, unless your permission preset already allows it. You can allow it once, for the rest of the conversation, or always. An approval covers that exact script; a command prefix rule can't cover a Python script.
- Each agent that a workflow starts follows your permission preset and asks for approval in its own conversation; the agent waits until you answer.

If your agents need to coordinate with each other while they work (for example, to agree on interfaces or review each other's diffs on a shared message board), use `/swarm` instead of a workflow.

- Source: https://antigravity.google/docs/dynamic-workflows (retrieved 2026-12-23)

## Related

- [dynamic-workflow-scripts.md](./dynamic-workflow-scripts.md)
- [swarm.md](./swarm.md)
- [boost.md](./boost.md)
- [teamwork.md](./teamwork.md)
- Antigravity docs (plain text, other scopes): Custom subagents (https://antigravity.google/docs/subagents), Models and Orchestrator (https://antigravity.google/docs/models#orchestrator), Slash commands (https://antigravity.google/docs/slash-commands), Skills (https://antigravity.google/docs/skills), Workflows to skills migration (https://antigravity.google/docs/migration/workflows-to-skills), Customization discovery (https://antigravity.google/docs/customization-discovery), Permissions (https://antigravity.google/docs/permissions)
