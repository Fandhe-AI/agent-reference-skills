<!-- source: https://platform.claude.com/docs/en/api/migration-2026-10-21 / last verified: 2026-12-10 -->

# Migrating to API version 2026-10-21

Code changes for moving from `anthropic-version: 2023-06-01` to `2026-10-21` (released 2026-10-21 together with new SDK/CLI majors).

## Signature / Usage

```bash
curl https://api.anthropic.com/v1/messages \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 1000,
    "messages": [
      {
        "role": "user",
        "content": "What should I search for to find the latest developments in renewable energy?"
      }
    ]
  }'
```

Snippet taken from https://platform.claude.com/docs/en/get-started (request without sampling parameters).

SDK users: upgrade to the first versions that send `2026-10-21` by default — Python SDK 2.0.0, TypeScript SDK 1.0.0, C# SDK 13.0.0, Go SDK 2.0.0, Java SDK 3.0.0, PHP SDK 1.0.0, Ruby SDK 2.0.0, `ant` CLI 2.0.0 (per the 2026-10-21 release notes). Without an SDK, set the `anthropic-version` header. Release the upgrade together with the fixes below, and test against `2026-10-21` first.

## Options / Props

### Breaking changes: Messages API

Apply to `POST /v1/messages`, token counting, and each request of a Message Batch created with `2026-10-21`.

| Change | Effect in `2026-10-21` |
|---|---|
| `document` block directly in an `assistant` message | 400 error. Send documents in `user` messages (a document nested in another block, such as a web fetch tool result Claude returned, is still accepted) |
| `citations` on `text` blocks in `user` messages (including inside `search_result` blocks) | 400 error when the array is non-empty. Citations on `assistant` text blocks and `"citations": {"enabled": true}` on documents / search results still work |
| `temperature`, `top_p`, `top_k` | Removed: a request that sends any of them returns 400, even at the default value. Without them requests sample with the defaults (`temperature` 1.0). A request that relied on a lowered `temperature` loses that effect; keep it on `2023-06-01` or stop sending the parameter |

### Breaking changes: Admin API / Claude Enterprise Analytics API (renamed response fields)

| Endpoints | Old name | New name |
|---|---|---|
| RBAC groups (create/list/retrieve/update) | `roles` | `role_ids` |
| RBAC group members (list/add/remove response) | `group_id` | `rbac_group_id` |
| RBAC roles (list/retrieve) | `name` | `display_name` |
| Organization / workspace rate limits (list, set response) | `group_type` | `group.type` |
| API keys (list/retrieve/update) | `workspace_id` | `scope` |
| Enterprise Analytics per-user usage / cost reports | `actor.email` | `actor.email_address` |
| Enterprise Analytics activity summaries | `summaries` | `data` |

API key `scope`: for a workspace-scoped key (including the default workspace) `scope.workspace_id` is the real workspace ID; an organization-scoped key has `{"type": "organization"}` with no `workspace_id`. The old `null` `workspace_id` no longer identifies the Default Workspace; look up its ID with List Workspaces and `include_default=true`.

### SDK and CLI changes

`MessageParam` became a union with one type per role (`UserMessageParam`, `AssistantMessageParam`, `SystemMessageParam`; `BetaMessageParam` likewise). Request payloads are unchanged, but type annotations and constructors are not:

```python
# Before
message = MessageParam(role="user", content="Hello")

# After
message: MessageParam = {"role": "user", "content": "Hello"}
```

The new SDK/CLI majors also have breaking changes independent of the API version, are licensed under Apache 2.0 (previously MIT), and no longer expose `temperature` / `top_p` / `top_k` or the old field names. See the official page for the per-language (TypeScript, C#, Go, Java, PHP, Ruby) code changes.

## Notes

- Amazon Bedrock: `2026-10-21` is available only for Claude 4.7 and later models. Keep calls to Claude 4.6 and earlier on Bedrock (`bedrock-runtime`) on the version they use today (SDK: stay on the current SDK version).
- The new SDKs and CLI send the API key as `Authorization: Bearer <key>` instead of `X-Api-Key` (the Claude API accepts either), as recorded in `versioning.md`.
- `/claude-api api-version` (Claude Code skill) is the official shortcut for upgrading code.
- SDK-level error classes per error code were added on 2026-11-04 (release notes); see `api-basics/errors.md`.
- Source: https://platform.claude.com/docs/en/api/migration-2026-10-21 (retrieved 2026-12-10); https://platform.claude.com/docs/en/release-notes/overview (2026-10-21, 2026-11-04)

## Related

- [versioning.md](./versioning.md)
- [errors.md](./errors.md)
