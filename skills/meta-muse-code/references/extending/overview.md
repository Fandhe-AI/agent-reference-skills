---
source: https://dev.meta.ai/docs/muse-code/extending
---

# Extending and automating

Take Muse Code past a single interactive session: distribute work across parallel agents, package reusable workflows as skills, wire your own commands into the lifecycle with hooks, connect external tools through MCP, and run the agent non-interactively in CI.

## Signature / Usage

Snippet taken from https://dev.meta.ai/docs/muse-code/extending (Headless and CI section):

```bash
muse exec "Update the changelog for the latest release and run the tests."
```

## Notes

- For structured orchestration with parallel groups, dependent stages, monitoring, and reusable JavaScript definitions, see [workflows](https://dev.meta.ai/docs/muse-code/workflows). To coordinate independent live sessions, use [session messaging](https://dev.meta.ai/docs/muse-code/session-messaging).
- Next steps listed by the source: keep the whole team inside the same [permissions and sandbox boundary](https://dev.meta.ai/docs/muse-code/permissions); build repeatable multi-agent runs with workflows; give skills and subagents project facts in [configuration and context](https://dev.meta.ai/docs/muse-code/configuration); connect external agent tooling to the model from the [coding agents](https://dev.meta.ai/docs/coding-agents) guide.
- Muse Code is a separate product from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage); its skills, hooks, MCP and subagent concepts are not interchangeable with theirs.
- Source: https://dev.meta.ai/docs/muse-code/extending (retrieved 2026-12-07)

## Related

- [subagents.md](./subagents.md)
- [skills.md](./skills.md)
- [hooks.md](./hooks.md)
- [mcp-servers.md](./mcp-servers.md)
- [headless-and-ci.md](./headless-and-ci.md)
