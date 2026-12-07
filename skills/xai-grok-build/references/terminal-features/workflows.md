---
source: https://docs.grok.com/build/features/workflows
---

# Workflows

A workflow is a JavaScript module that starts subagents in the background and returns one result. Your session stays free while it runs, and the result appears in the conversation when the run finishes. Workflows are on by default.

## Signature / Usage

If the work splits into many independent pieces and should end in one clear report, ask for a workflow in plain language; Grok plans it as a small script and runs it across parallel agents:

```text
use a workflow to review each feature in this PR
audit every route handler for missing auth checks, and verify each finding
```

A workflow is one `.js` file named after the workflow: `.grok/workflows/<name>.js` at the root of a repository you trust, or `~/.grok/workflows/<name>.js` for every project. For example, save this as `.grok/workflows/survey.js`:

```javascript
/**
 * ---
 * name: survey
 * description: Survey a topic with two agents that read and one that merges
 * phase: Explore -- Two agents read the code, one angle each
 * phase: Report -- One agent merges their notes
 * ---
 */

export default async function survey(args) {
  const topic = args?.query ?? "how this project is built and tested";
  const angles = ["where it lives in the code", "how it is tested"];
  const notes = await Promise.all(
    angles.map((angle, i) => {
      const prompt =
        `Read the files in this repository that matter for: ${topic}. ` +
        `Report ${angle}, with file paths.`;
      return host
        .agent(prompt, { label: `Explore/angle-${i + 1}`, readonly: true })
        .wait();
    }),
  );
  const found = notes
    .filter((note) => note.status === "completed")
    .map((note) => note.text);
  const merge =
    "Merge these notes into one short report that keeps the file paths:";
  const report = await host
    .agent(`${merge}\n\n${found.join("\n\n---\n\n")}`, {
      label: "Report/merge",
      readonly: true,
    })
    .wait();
  return report.text;
}
```

To have Grok write the file instead, run `/create-workflow` followed by what the workflow should do.

Run a workflow by typing its name as a slash command, followed by plain text or a JSON object:

```text
/survey how errors are reported
/workflow survey {"query":"how errors are reported"}
```

Cap a run's agents with `--agent-budget N` (1 to 1,024) before the arguments:

```text
/survey --agent-budget 8 how errors are reported
```

## Options / Props

### Front matter

| Key | Required | Value |
| --- | --- | --- |
| `name` | Yes | Lowercase letters and digits joined by single hyphens. It must match the file name without `.js`. |
| `description` | Yes | What the workflow does. It is also the run's objective when you start the workflow with no arguments. |
| `when_to_use` | No | When the workflow is the right one. |
| `phase` | No | `<title> -- <detail>`; the detail is optional. Repeat the key once per phase, in order, with a different title each time. |

### `host.agent(prompt, options)` options

| Option | Effect |
| --- | --- |
| `label` | The agent's name in the run view. `"Phase/name"` lists the agent under the phase with that title. |
| `readonly` | With `true`, the agent reads and searches files but writes nothing and runs no command, `git` included. Leave it out for an agent that must run a command or edit files; that agent asks you for approval. |
| `schema` | A JSON Schema the agent's answer must match. The outcome's `structured` holds the parsed answer. |
| `model` | The model ID for this agent. Without it, the agent uses the session's model. |

### Commands

| Command | What it does |
| --- | --- |
| `/workflow <name> [args]` | Same as `/<name>`; required when the name is also a Grok command, such as `doctor` |
| `/workflows` | Browse the workflows Grok found; `Enter` opens the selected file |
| `/workflow list` | List every workflow, and each file Grok skipped and why |
| `/workflow runs` | List this session's runs, running and finished |
| `/workflow stop <run>` | Stop a run |
| `/workflow resume <run>` | With `--agent-budget N` and a higher `N`, continue a run that paused at its agent budget |
| `/deep-research <query>` | Start the built-in research workflow |

## Notes

- The file opens with the front-matter comment shown above. Only blank lines and a `#!` line may come before it; an `import` or `"use strict";` above it stops the file from loading. Any other key, or a key other than `phase` given twice, stops the file from loading, and `/<name>` answers with the reason, such as `unknown front-matter key: model`.
- The default export is an async function that receives the run's arguments and returns the run's result. Arguments are `null` when you pass none, a JSON object when you pass one, and `{ query, objective }` holding your text otherwise. `host.agent(prompt, options)` starts one agent, and `.wait()` resolves to its outcome: `status` (`"completed"`, `"failed"`, or `"cancelled"`) and `text`, the agent's answer.
- When you start a Rhai workflow (`.rhai`) by name, Grok converts it to a `.js` file beside it, leaves the `.rhai` file as it is, and starts the new one. If the start sets an agent budget under 1,024, Grok only converts it; run the command again to start it.
- Grok rescans both folders when you open `/workflows`, so open it after you add a file if `/<name>` isn't offered yet.
- Watch and stop: while a run is going, the dock above the prompt lists it under **Workflows**. Press `Tab` until the dock has focus, `↓` to select the run's row, then `Enter` to open the run view. Without the dock, the same rows are in the tasks pane (`Ctrl+G`) under **Workflows**. The run view lists the phases from the front matter, with each agent under the phase its label names. To stop a run, press `x` in the run view or on its dock row. A stopped run can't be resumed, you can't pause a run, and Grok can't stop one for you. Quitting Grok stops every unfinished run, so the first quit press warns you.
- Scripts Grok writes for you: when you ask for a workflow in plain language, Grok writes a script and runs it without saving a file. Its actions follow your permission mode and rules, and Grok asks before it starts one in the background. The run shows as an `Execute` row and in the dock under **Tasks**, where `x` stops it; `/workflow runs` leaves it out. To run it again later, ask Grok to save it as a workflow.
- `/learn` reads your past sessions on this computer and proposes changes to your setup: a skill for a prompt you keep typing, a fix for a skill instruction you keep correcting, and removal of skills, plugins, and MCP servers you never use. It runs as a background workflow with many agents, so Grok shows an estimated cost and asks how far back to read first. It changes nothing before you've seen its report, and by default applies only the changes you pick.
- Limits: workflows start only in agent mode. When two workflows share a name, a built-in such as `deep-research` wins, then the project's, then yours. A run starts as many agents as its code asks for; a run that needs more agents than its budget pauses until you resume it with a higher budget.
- To turn workflows off, set `enabled = false` under `[workflows]` in `~/.grok/config.toml`, or set `GROK_WORKFLOWS=0`.
- Agents a workflow runs have no message box for writing to them directly (see Agent messaging).
- Grok Build workflows are a separate product feature from Claude Code (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill), and OpenCode (opencode-usage skill) features, and from Cloudflare Workflows (cloudflare-stateful skill).
- Source: https://docs.grok.com/build/features/workflows (retrieved 2026-12-07)

## Related

- [Subagents](./subagents.md)
- [Agent messaging](./agent-messaging.md)
- [Background tasks](./background-tasks.md)
