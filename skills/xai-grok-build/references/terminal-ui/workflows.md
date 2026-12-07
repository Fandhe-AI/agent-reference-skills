---
source: https://docs.grok.com/build/modes-and-commands
---

# Workflow commands

Workflows orchestrate a bounded set of subagents in the background: fan out work, verify, then return a result. They are on by default. A workflow is a JavaScript module.

## Signature / Usage

Create one with `/create-workflow` and describe what it should do. Grok saves the file as `.grok/workflows/<name>.js` in the project, or `~/.grok/workflows/<name>.js` for every project.

```text
/create-workflow Review the current branch for bugs, then verify each finding
```

Start a workflow with `/<name>` or `/workflow <name>`, followed by plain text or a JSON object. `/workflows` lists the workflows Grok found, and `/workflow runs` shows this session's runs, running and finished.

```text
/workflow review-changes --agent-budget 32 {"target":"origin/main...HEAD"}
/workflow runs
/workflow resume review-changes --agent-budget 64
/workflow stop review-changes
```

## Notes

- When you start a Rhai workflow (`.rhai`) by name, Grok converts it to a `.js` file beside it and starts that. If the start sets an agent budget under 1,024, Grok only converts it; run the command again to start it.
- `/workflow stop <run>` ends a run for good, and runs can't be paused. `/workflow resume` continues only a run that paused at its agent budget (set with `--agent-budget N` when you start the workflow), and takes a higher budget.
- `/deep-research <query>` starts a built-in research workflow. Disable the feature with `[workflows] enabled = false` in `~/.grok/config.toml`, or `GROK_WORKFLOWS=0`.
- Grok Build workflows and subagents are its own concepts, not Claude Code subagents or OpenAI Codex subagents (see anthropic-claude-code-extend, openai-codex).
- Source: https://docs.grok.com/build/modes-and-commands (retrieved 2026-12-07)

## Related

- [Slash commands](./slash-commands.md)
- [What's new](./whats-new.md)
- [Session modes](./modes.md)
