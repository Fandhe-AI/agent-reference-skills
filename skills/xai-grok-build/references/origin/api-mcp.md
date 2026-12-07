---
source: https://docs.grok.com/build/agents-window/api/origin/mcp
---

# Origin MCP server

The Origin MCP server gives agents access to repositories and pull requests hosted on Origin (`origin.cursor.com`): repository browsing and search, commits and branches, pull request reads and writes, reviews and comments, labels, reviewers, and checks. Currently available only in the Agents Window and Grok Bot.

## Signature / Usage

Error result structured content:

```json
{
  "data": {
    "category": "not_found",
    "message": "…",
    "requestId": "6e0d261c-86a2-4383-89f0-9162c1c10662",
    "retryAfterSeconds": 30,
    "rateLimit": { "limit": "…", "remaining": "…", "reset": "…" }
  }
}
```

## Options / Props

Endpoints:

| URL | Tools listed |
| --- | --- |
| `https://api.origin.cursor.com/mcp` | Every tool the caller can use. |
| `https://api.origin.cursor.com/mcp/readonly` | Read-only tools only. Tools that write are hidden and refused. |

Sending the header `x-mcp-readonly: true` to `/mcp` has the same effect as calling `/mcp/readonly`.

## Notes

- Transport: stateless streamable HTTP, tools only. Send each JSON-RPC message as a `POST` with `Content-Type: application/json`; plain JSON back, no sessions or SSE.
- Permissions: calls are attributed to you (from Grok Bot, "`<your name>` via Grok Bot"). Your access and the client's scopes both limit a tool, under the same checks and rate limits as the equivalent Origin API request. Some write actions, such as approving a pull request, are Grok Bot only.
- Confirmation: destructive tools set `_meta["cursor/requiresConfirmation"]: true` in `tools/list`; other clients can use that flag or the `destructiveHint` annotation.
- Errors: a failing tool returns an MCP result with `isError: true`. `category` is one of `not_found`, `forbidden`, `quota_exceeded`, `conflict`, `validation_error`, or `upstream_failure`; `retryAfterSeconds` and `rateLimit` appear only when rate limited. Unknown tools and invalid parameters return JSON-RPC errors.
- Results: data as JSON in the text content and again as structured content `{ "data": … }`. Image tools such as `get_pull_request_attachment` add an `image` block (base64 bytes and `mimeType`).
- Pull request attachments: uploads and agent artifacts appear as cursor.com URLs; fetch them with `get_pull_request_attachment` (the URL appears in that pull request's text, caller can read it). Small images inline; larger files as a short-lived URL.
- Pagination: pass the returned `nextPageToken` as `pageToken` with the same filters.
- This is Origin's MCP server hosted by Grok Build; it is not an MCP server of Claude Code (anthropic-claude-code-extend) or OpenAI Codex (openai-codex), and the protocol itself is in mcp-spec.
- Source: https://docs.grok.com/build/agents-window/api/origin/mcp (retrieved 2026-12-07)

## Related

- [MCP tool reference](./api-mcp-tools.md)
- [Agents and automations](./agents.md)
- [Acting on behalf of users](./api-acting-as-users.md)
