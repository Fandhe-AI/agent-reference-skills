<!-- source: https://platform.claude.com/docs/en/api/compliance/apps/chats/list, https://platform.claude.com/docs/en/api/compliance/apps/chats/delete, https://platform.claude.com/docs/en/api/compliance/apps/chats/messages/list, https://platform.claude.com/docs/en/api/compliance/apps/chats/files/retrieve, https://platform.claude.com/docs/en/api/compliance/apps/chats/files/download, https://platform.claude.com/docs/en/api/compliance/apps/chats/files/delete, https://platform.claude.com/docs/en/api/compliance/apps/chats/generated_files/retrieve, https://platform.claude.com/docs/en/api/compliance/apps/chats/generated_files/download / last verified: 2026-12-23 -->

# Apps Chats Compliance API

Compliance Access Key endpoints for claude.ai chats: metadata listing, deletion, message history, and the files/generated-files attached to or produced within a chat.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/compliance/apps/chats` | List chat metadata (org-wide or per-user), sorted chronologically |
| DELETE | `/v1/compliance/apps/chats/{claude_chat_id}` | Permanently delete a chat and all associated messages/files |
| GET | `/v1/compliance/apps/chats/{claude_chat_id}/messages` | Retrieve message history and file/artifact metadata for a chat |
| GET | `/v1/compliance/apps/chats/files/{claude_file_id}` | Get metadata for a user-uploaded file |
| GET | `/v1/compliance/apps/chats/files/{claude_file_id}/content` | Download a user-uploaded file's binary content |
| DELETE | `/v1/compliance/apps/chats/files/{claude_file_id}` | Permanently delete a file |
| GET | `/v1/compliance/apps/chats/generated-files/{claude_gen_file_id}` | Get metadata for an assistant-generated file |
| GET | `/v1/compliance/apps/chats/generated-files/{claude_gen_file_id}/content` | Download an assistant-generated file's binary content |

```bash
curl https://api.anthropic.com/v1/compliance/apps/chats \
    -H "Authorization: Bearer $ANTHROPIC_COMPLIANCE_API_KEY"
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `after_id` / `before_id` | query, string | Pagination cursors (`last_id`/`first_id`) |
| `created_at.gt/gte/lt/lte` | query, string (RFC 3339) | Filter by creation time |
| `updated_at.gt/gte/lt/lte` | query, string (RFC 3339) | Filter by update time (org-wide queries require `order_by=updated_at`) |
| `limit` | query, number | Max results (default 100, max 1000) |
| `order_by` | query, `"created_at"` \| `"updated_at"` | Sort key; `updated_at` only for org-wide queries |
| `organization_ids[]` | query, array\<string\> | Filter by org ID/UUID |
| `project_ids[]` | query, array\<string\> | Filter by project ID; requires `user_ids[]`, not supported org-wide |
| `user_ids[]` | query, array\<string\> | Filter to specific users (max 10/request); omit for org-wide query |
| `claude_chat_id` | path, string | Tagged ID, e.g. `claude_chat_abc123` |
| `claude_file_id` | path, string | Tagged ID, e.g. `claude_file_abc123`. Also use the file endpoints for any `chat_messages[].generated_files[].id` that starts with `claude_file_`, and for the id of a `project_file` returned by a project's attachments endpoint |
| `claude_gen_file_id` | path, string | Opaque ID, e.g. `claude_gen_file_abc123`, from `chat_messages[].generated_files[].id`; an ID that does not start with `claude_gen_file_` returns 400 |
| `order` | query (messages), `"asc"` \| `"desc"` | Message order within the response; default `asc` (oldest first) |
| `tool_result_max_chars` / `tool_use_input_max_chars` | query (messages), number | Truncation limit per block; pass `-1` to disable |
| `x-api-key` | header, string | API key |
| **Returns (list)** `data[].id` / `name` / `model` / `href` | string | Chat identity and claude.ai deep link |
| `data[].created_at` / `updated_at` / `deleted_at` | string | Timestamps |
| `data[].organization_id` / `organization_uuid` / `project_id` | string | Owning org/project |
| `data[].user` | object `{ id, email_address }` | Creator |
| `has_more` / `first_id` / `last_id` | boolean / string | Pagination (backward pagination only for per-user queries) |
| **Returns (messages)** `chat_messages[]` | array\<object\> | `id`, `role` (`user`/`assistant`), `created_at`, `content[]` (union of `text`/`tool_use`/`tool_result` blocks, each may set `truncated`; `text` blocks also carry `added_as_context` and `thinking_redacted`), `files[]`, `generated_files[]`, `artifacts[]` |
| **Returns (file metadata)** `id` / `filename` / `mime_type` / `size_bytes` / `md5` | string/number | File identity and hash |
| `claude_chat_ids[]` / `message_ids[]` | array\<string\> | Chats/messages referencing this file |
| `purview_sensitivity_labels` | object or null | Microsoft Purview sensitivity labels the file had at upload; tagged union on `type`: `found` (`labels[]`, at most 16: `label_id`, `entra_tenant_id`, `has_protection`, `set_at`), `not_applicable`, `unreadable`, `not_checked`. Also on `chat_messages[].files[]` |
| **Returns (generated-file metadata)** `id` / `claude_chat_id` / `filename` / `mime_type` / `size_bytes` / `md5` | string/number | Generated file identity |
| **Returns (delete)** `id` / `type` | string | `"claude_chat_deleted"` or `"claude_file_deleted"` |

## Notes

- `DELETE` on a chat or file is a **destructive, irreversible operation** — it hard-deletes the chat and all associated messages/files (or the single file).
- `generated-files` uses a hyphen in the path (`generated-files`), unlike other `snake_case` segments.
- Artifacts referenced in `chat_messages[].artifacts[]` are downloaded via the separate apps-artifacts.md endpoints, not this file's endpoints.
- Content endpoints (`/content`) return raw binary/text, not JSON.
- Image downloads: an image file created on or after December 15, 2026 (UTC) downloads as the original file in its own format, with any embedded metadata (location, Content Credentials); an older image, or one whose original is unavailable, usually downloads as a JPEG copy that may be resized and has no such metadata.
- `purview_sensitivity_labels` is `null` when no answer is available (for example the field was not enabled for the organization at upload) and always for a project file. Only `found` with an empty `labels` means no label; test the entries of `labels`, not only `type`. Treat an unrecognized `type` as unknown. The values come from unsigned text inside the file, so they are a signal to alert on, not proof of classification.
- `added_as_context: true` marks a text block added to a human message as context (not typed by the user); the app's own notes are not exported (empty `text`). Always false on the last text block of a message, on assistant messages, and on messages sent before 2026-10-09. `thinking_redacted: true` means content in the assistant's internal-reasoning tags was removed from `text`.
- Deprecation: combining `user_ids[]` with any `updated_at.*` filter on the list endpoint is deprecated and will be rejected with HTTP 400 after 2026-09-22 (the date is as printed in the official page, retrieved 2026-12-10). For incremental polling omit `user_ids[]` and use `order_by=updated_at` with `after_id` pagination; `user_ids[]` with `order_by=updated_at` is already rejected. For org-wide queries, `created_at.*` filters require `order_by=created_at` and `updated_at.*` filters require `order_by=updated_at`. A chat is returned again under `order_by=updated_at` after a new message, a move into or out of a project, or deletion in claude.ai, but not guaranteed after other edits such as a rename.
- A project whose `is_coordinated` is true holds no chats, so its ID adds none to `project_ids[]`.
- `tags` (list and messages): the chat's own tags as key text to value text; empty for a chat that is deleted, in a project, without tags, or whose tags are not served. A label entry can carry `label_name` (file metadata and message files only, not the Activity Feed).
- Source: https://platform.claude.com/docs/en/api/compliance/apps/chats/list, https://platform.claude.com/docs/en/api/compliance/apps/chats/messages/list and https://platform.claude.com/docs/en/api/compliance/apps/chats/files/retrieve (retrieved 2026-12-23)

## Related

- [apps-artifacts.md](./apps-artifacts.md) — artifact versions referenced by chat messages
- [apps-projects.md](./apps-projects.md) — projects that group chats
