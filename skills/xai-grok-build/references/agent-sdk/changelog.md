---
source: https://docs.grok.com/build/agents-window/agent-sdk/changelog
---

# Agent SDK changelog

Release history of `@grok/agent-sdk`, 0.2.29 through 0.7.2.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/agent-sdk/reference/cli (the `update` command):

```text
agent-sdk update
```

## Options / Props

| Version | Date | Sections in the source entry |
| - | - | - |
| 0.7.2 | 2026-11-20 | Behavior changes, New, Fixes |
| 0.7.1 | 2026-11-20 | Fixes |
| 0.7.0 | 2026-11-19 | Minimum versions, Behavior changes, New, Fixes |
| 0.6.0 | 2026-11-03 | Minimum versions, Behavior changes |
| 0.5.0 | 2026-10-28 | Breaking changes, Minimum versions, Behavior changes, New, Fixes |
| 0.4.0 | 2026-10-27 | Breaking changes, Fixes |
| 0.3.0 | 2026-10-25 | GA Release, `persistent` option removed from `defineAgent` |
| 0.2.29 | 2026-10-23 | Bug Fixes |

## Notes

- This page is a version/date/sections table, not a full copy: the individual bullets of each release are not reproduced, except the short Breaking changes and Minimum versions entries below. Read the source page for the complete per-release bullets.
- 0.5.0 Breaking changes (verbatim):
  - No change to which file tools an `fs` agent has or what they do. Their results now use Grok Build's native tool-call shape instead of Agent SDK's earlier MCP-style text, in `tool_call` events, transcripts, and direct tool calls. The same holds without `fs`. Update code that parses these results. For example, a direct `read` call returns `{ status: "success", value: { content } }` instead of numbered lines.
  - With `fs`, a `tools` list gets only the file tools it names. Add `"read"`, `"ls"`, `"glob"`, `"grep"`, `"edit"`, and `"delete"` to keep them.
  - `@grok/agent-sdk/executors` is removed. Remove that import. The npm package has no replacement.
  - `synthesizeFileSystemTools` is removed. Pass your tree as `fs`.
  - `nearestNeighborMissHint` is removed. Read suggests nearby names when a file is missing.
  - `RunnerTurnRequest` carries `fs`, `reportedWorkspacePath`, and `settingSources` instead of `root` and `subagentInherit`.
- 0.4.0 Breaking changes (verbatim): The `FileSystem` type, its helpers, and its errors match the file tools, and the package root exports `readOnlyFs`.
- 0.3.0: GA Release; `persistent` option is removed from `defineAgent`.
- Minimum versions: 0.7.0 requires `@cursor/sdk` 1.4.2, so each model call's usage arrives as a `model_call.completed` event. 0.6.0 requires `@cursor/sdk` 1.3.0. 0.5.0 requires `@cursor/sdk` 1.2.0.
- 0.7.2 note: `channels` is now a reserved agent slug (alongside `v1`, `playground`, and `docs`); `cursorAccount` channel configurations accept up to 50 repositories or projects (up from 20).
- 0.7.0 `New` includes `teamsChannel()` from `@grok/agent-sdk/channels/teams`, `ctx.steer(message, { deliveryId })`, `ReminderHostApi.fireNow(id)`, `ReminderHostApi.createRequest(input)`, `Extension.namespace`, and an optional `agentId` on `launchCloudAgent`.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/changelog (retrieved 2026-12-07)

## Related

- CLI (https://docs.grok.com/build/agents-window/agent-sdk/reference/cli; added to this skill in a later split PR)
- Agent config (https://docs.grok.com/build/agents-window/agent-sdk/reference/agent-config; added to this skill in a later split PR)
- Channels (https://docs.grok.com/build/agents-window/agent-sdk/reference/channels; added to this skill in a later split PR)
