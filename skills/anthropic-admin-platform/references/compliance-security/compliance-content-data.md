<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-content-data, https://platform.claude.com/docs/en/manage-claude/compliance-sessions / last verified: 2026-12-23 -->

# Retrieve and delete chats, files, and projects

Access claude.ai chat content, file attachments, projects, and project attachments through the Compliance API. Session transcripts have their own page (`compliance-sessions.md`). Available only to Claude Enterprise organizations. Required scope: `read:compliance_user_data` (delete endpoints also require `delete:compliance_user_data`); Compliance Access Key only, not Admin API keys.

## Signature / Usage

```bash
# List chats organization-wide, sorted by update time
curl --fail-with-body -sS -G \
  "https://api.anthropic.com/v1/compliance/apps/chats" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21" \
  --data-urlencode "order_by=updated_at" \
  --data-urlencode "updated_at.gte=2025-06-01T00:00:00Z"

# Get one chat's messages, files, generated files, artifacts
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/chats/$chat_id/messages" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21"
```

## Options / Props

| You have | You want | Endpoint |
| --- | --- | --- |
| `claude_file_*` ID | Binary content / metadata | Download file content / Get file metadata |
| `claude_gen_file_*` ID | Tool-generated file content / metadata | Download generated file / Get generated-file metadata |
| `claude_artifact_version_*` ID | Artifact version text / metadata | Download artifact content / Get artifact metadata |
| `claude_proj_doc_*` ID | Project document text / metadata | Get project document content / metadata |

## Notes

- Chat list (organization-wide) defaults to `order_by=created_at`; `order_by=updated_at` recommended for keeping an export current. User-filtered queries (`user_ids[]`, 1-10 values) always sort by `created_at` and support `before_id`; `project_ids[]` filter is only available in user-filtered form.
- Soft-deleted (from claude.ai) chats remain visible with `deleted_at` populated; hard-deleted (via Compliance API or retention expiry) chats are not retrievable.
- Project attachments are one of two types: `project_file` (binary, `claude_file_*`) or `project_doc` (plain text, `claude_proj_doc_*`); branch on the `type` discriminator.
- Session transcripts (local sessions on users' machines and remote sessions in the cloud: Cowork, Claude Tag, and new-experience projects) are documented in `compliance-sessions.md`. The local and remote session endpoints are stable for Cowork, Claude Code, and Claude for Microsoft 365; coverage of Claude Science, Claude in Chrome, and the Claude add-ins for Google Docs, Google Sheets, and Google Slides is in beta.
- Chats in the unified Claude experience are returned by the chat endpoints like any other chat: a chat that continues in a session in the cloud comes back as one chat, with the cloud work appearing in message `content` as `tool_use` / `tool_result` blocks. Coverage of these chats is in beta. Use the chat endpoints, not the remote session endpoints, to retrieve them.
- For a chat in the unified Claude experience, Delete chat also deletes the sessions in the cloud that were started for the chat (not sessions those sessions started).
- Delete endpoints (chat, file, project document, project) are permanent with no recovery window, and a successful delete does not always remove all related content. A classic project cannot be deleted while chats remain attached (409 Conflict); detach or delete them first.

### Claude Docs download (beta)

Claude Docs documents are code artifacts listed by List code artifacts (`artifact_type` = `claude_docs`; `versions` is empty, `published_version_id` is `null`). Download the current text as a ZIP with one Word (.docx) file per tab that holds text (comments, uploaded files, and edit history excluded):

```bash
curl --fail-with-body -sS \
  "https://api.anthropic.com/v1/compliance/apps/code/artifacts/$artifact_id/content?multi_file_format=zip" \
  --header "x-api-key: $ANTHROPIC_COMPLIANCE_ACCESS_KEY" \
  --header "anthropic-version: 2026-10-21" \
  --output claude-docs.zip
```

Adapted (not in the official docs): the preceding command is assembled from the official endpoint path and parameter; the official page shows no example.

### Microsoft Purview sensitivity labels (MIP labels) (beta)

- Labels (Word, Excel, PowerPoint, PDF files uploaded to a chat or project) appear in Get file metadata (chat files), the `files` entries of Get chat messages, and the `claude_file_uploaded` / `claude_project_file_uploaded` / `claude_project_document_uploaded` activities in the Activity Feed. No Purview setup; HIPAA-ready Enterprise and zero-data-retention organizations do not get them. Text from Claude connectors and Word / PowerPoint files in a project (or a chat with code execution off) have no labels. For project files the field is always absent or `null` in file metadata and chat messages.
- Field `purview_sensitivity_labels.type`: `found` (`labels` lists up to 16; may be empty or incomplete), `unreadable`, `not_applicable` (for example images), `not_checked` (for example files over 30 MiB); absent or `null` means no answer recorded. Treat an unknown `type` as `not_checked`. Each entry in `labels` has `label_id` (GUID); the other fields can be `null` or absent. An entry can include `label_name`, the name stored in the file (file metadata and chat messages only, not the Activity Feed; files uploaded before December 9, 2026 have none, and it can differ from the display name in Microsoft Purview, so map `label_id` there). Anyone who can edit the file can change the values before upload.

```json
{
  "purview_sensitivity_labels": {
    "type": "found",
    "labels": [
      {
        "label_id": "1e5447a7-0548-4856-b1af-4c253c3ad016",
        "entra_tenant_id": "f44a5b26-9898-45b5-9cf1-e62a1a758d3c",
        "set_at": "2026-09-30T14:02:11Z",
        "has_protection": false
      }
    ]
  }
}
```

### The new projects experience (beta)

- Project endpoints return classic and new-experience projects in one list; `is_coordinated` is `true` for the new experience (read it, not the ID prefix). New-experience project IDs start with `chan_` instead of `claude_proj_`, and every project-by-ID endpoint accepts both forms.
- A new-experience project holds remote sessions instead of chats (`chats_count` counts them, up to 5,000; see `compliance-sessions.md`). Each save of a file gives it a new ID and the old ID returns 404, so call List project attachments again. A project a user deletes disappears from the API along with its files and sessions (classic projects stay listed with `deleted_at`). Delete project and Delete file also delete these projects and their files (below).

### Delete a project or file in the new projects experience

- Delete project removes the project with its remote sessions, attachments, and the memory Claude keeps for it (a running session stops); Delete file removes one attachment by its current ID. Export first: project sessions (the list can omit some older ones), attachments, and the owner's chats (List chats with the owner in `user_ids[]` and no `project_ids[]`).
- Chats can be affected and are not named in the response: chats of an upgraded classic project and chats opened from a Cowork session may stop taking messages.
- What can remain: some remote sessions, sessions from before an upgrade, some scheduled tasks (which can keep running), published artifacts and local files, the user's original uploads, and some chats.
- Failures: `403` refused by organization settings, `409` project has sessions this API cannot delete, and timeouts / `429` / `5xx` can leave a partial delete (deleted sessions stay deleted). Do not repeat a call that returns `x-should-retry: false`; otherwise back off and repeat (`429`: wait `retry-after`). A `200` means the project is gone; else check Get project details.

### Tags on chats and projects

- Get chat messages and List chats return `tags` (tag key text to value text) for chats outside a project; Get project details returns the project's `tags` (List projects does not). `{}` can also mean tags are not served (deleted chat or project, chat inside a project, organization not eligible), so it does not prove there are none. A `503` is returned when tags cannot be read.
- A tag change might not change `updated_at`: follow `claude_chat_tags_updated` / `claude_project_tags_updated` in the Activity Feed (they list tag key IDs only).

### Content that remains after a delete

- Code artifacts (`cart_` IDs) are not deleted with a chat and are not in a message's `artifacts`; list them with List code artifacts and remove them with Delete code artifact.
- Files Claude gave a user in the unified Claude experience are deleted with the chat (unless used elsewhere in the organization), except files given before October 8, 2026. Delete file does not remove copies in a chat's cloud session or the code-execution copy; delete the chat instead.
- Combining `user_ids[]` with any `updated_at.*` bound is deprecated and is rejected with 400 after September 22, 2026; use the organization-wide `order_by=updated_at` walk and select custodians' chats from it.
- Source: https://platform.claude.com/docs/en/manage-claude/compliance-content-data (retrieved 2026-12-23)

## Related

- [compliance-activity-feed.md](./compliance-activity-feed.md)
- [compliance-org-data.md](./compliance-org-data.md)
- [compliance-errors.md](./compliance-errors.md)
