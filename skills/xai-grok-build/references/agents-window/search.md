---
source: https://docs.grok.com/build/agents-window/agent/tools/search
---

# Search

Agent finds code with Instant Grep (exact and regex matching) and can delegate broad searches to an Explore subagent.

## Signature / Usage

Instant Grep supports full regex and word-boundary matching, so Agent can construct patterns such as:

```text
import.*PaymentService
```

```text
PaymentFailedError
```

## Notes

- Instant Grep is a custom search engine that outperforms `ripgrep` on large codebases. It runs automatically; no configuration needed.
- Privacy: Instant Grep builds and queries its index on your machine. Grok Build does not upload file paths or code to build a search index and does not store embeddings of your codebase for search. When Agent opens a match, that file content can still be included in the model request (see Data Use, https://cursor.com/data-use).
- Explore subagent: runs in its own context window with a faster model, executes many parallel searches and returns only the relevant findings. Agent uses it automatically when a task benefits from broad search; you can request it directly: "use a subagent to find all the places we validate user input."
- Multi-root workspaces are supported; each workspace folder's context is available to Agent. Features that rely on a single git root, like worktrees, are disabled for multi-root workspaces. Cloud Agents do not support multi-root workspaces.
- The source text still contains Cursor names and URLs (cursor.com changelog and data-use links).
- Distinct from Claude Code, OpenAI Codex, and OpenCode search tools and subagents; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/tools/search (retrieved 2026-12-07)

## Related

- [Subagents](./subagents.md)
- [Agent overview](./agent-overview.md)
