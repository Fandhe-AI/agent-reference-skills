---
source: https://dev.meta.ai/docs/muse-code/configuration
---

# Local memory

Memory is Markdown you keep for the agent, so it recalls durable facts on its own.

## Signature / Usage

Keep an index in `MEMORY.md` and one Markdown file per topic:

```
.agents/memory/
├── MEMORY.md        # index: one line per topic file
└── deploy.md        # a durable note the agent should know
```

## Options / Props

| Scope | Location |
|-------|----------|
| Personal project memory (default) | Stored on your machine outside the repo, private to you, scoped to this project |
| Project memory | Committed to the repo under `<repo>/.agents/memory/`, shared with everyone who clones it |
| Personal memory | Your machine-wide notes, across all projects |

## Notes

- Put durable, project-specific facts here: deployment procedures, the reason a workaround exists, a service's unusual behavior. Facts the agent could get wrong from general knowledge alone are the ones worth recording.
- Muse Code reads committed project memory into the model's context even in an **untrusted** workspace. Skills, rules, and hooks differ: they load only after you trust it. Treat a repo's `MEMORY.md` as a prompt-injection surface, and review it on checkouts you don't control.
- Recall: at the start of a session, Muse Code injects an *index* of your memory: `MEMORY.md` plus a list of the other Markdown files (their paths, not their contents), up to 48 files. The agent reads individual files on demand, and a background observer can insert a relevant note into a turn before the agent answers.
- This is Muse Code's own memory, separate from Claude Code memory (anthropic-claude-code* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-07)

## Related

- [Project instructions with AGENTS.md](./project-instructions-agents-md.md)
- [Trust scopes](./trust-scopes.md)
