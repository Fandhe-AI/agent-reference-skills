<!-- source: https://platform.claude.com/docs/en/manage-claude/inference-hooks-file-checks / last verified: 2026-12-23 -->

# Inference hooks file checks (beta)

Check files that members upload on claude.ai with your AI security server before they are stored. The request, a file frame, holds the file's metadata and sensitivity labels, the member's ID and email (when available), the app, and the conversation ID.

## Signature / Usage

A file frame (`type: "file"`) sent with **Send file content** off:

```json
{
  "type": "file",
  "request_id": "req_def456",
  "actor": { "type": "user", "id": "user_01AbCdEfGhIjKlMnOpQrStUv", "email_address": "alice@example.com" },
  "source": { "application": "claude-ai" },
  "file": {
    "file_name": "q2-report.docx",
    "media_type": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "size_bytes": 48213,
    "sensitivity_labels": {
      "type": "found",
      "labels": [{ "type": "mip", "label_id": "33333333-3333-3333-3333-333333333333", "entra_tenant_id": "44444444-4444-4444-4444-444444444444" }]
    },
    "content": { "type": "not_sent", "reason": "not_enabled" }
  }
}
```

Flow (Check files and Enforce verdicts on, outside shadow mode and inside the rollout percentage): member attaches a file; a file over the size limit is refused by default with no frame; Anthropic reads sensitivity labels; sends the frame (whole file only with Send file content); your server returns a verdict within File verdict timeout; allow proceeds, deny refuses that upload (not stored, not passed to Claude).

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| Check files | switch | Turns file checks on (off by default) |
| Send file content | switch | Adds the whole file as `content: {type: base64, data}` |
| File verdict timeout (ms) | 1-10000 | Default 10000 |
| Largest file size (MB) | 1-30 | Default 30 |
| Files over the limit | Block / Allow with no check | Over-limit file gets no frame |

What a check covers: files attached in a chat or project (a plain text or code file the app reads itself is an exception), connector files stored as files (such as images), project documents saved by a member or written by Claude Code / Cowork on a member's computer, and files Claude saves to a project from its code environment.

## Notes

- Beta for Claude Enterprise; some organizations (for example HIPAA-ready Enterprise plans) cannot use it. File checks share the endpoint, signing secret, Failure handling, shadow mode, rollout percentage and Limit by role with prompt checks. Zero data retention and customer-managed keys do not change how they work.
- Not covered: Claude Code, Cowork, cloud sessions, the new version of projects, Files API, Claude Tag, Claude in Chrome; files over the size limit in shadow mode / outside the rollout / under Allow with no check; content not uploaded on claude.ai (connector fetches, synced sources, Slack / Teams / Discord / email files, meeting content); text the app sends as text (plain text or code files it reads itself, pasted and voice text), which only a prompt check can see. A member who sets out to get around the check can do so.
- A refused file usually shows the member the server's `deny_reason` plus the custom blocked prompt message; some screens and older app versions show a general error or no text.
- A file frame holds the file's metadata and sensitivity labels (content only with Send file content), the member's ID, email address and group names when available, the app used, and the conversation ID if the app sends one.
- Tell members that file details go to your server when they attach the file, not when they send the message.
- Source: https://platform.claude.com/docs/en/manage-claude/inference-hooks-file-checks (retrieved 2026-12-23)

## Related

- [inference-hooks.md](./inference-hooks.md)
- [inference-hooks-configuration.md](./inference-hooks-configuration.md)
- [inference-hooks-endpoint.md](./inference-hooks-endpoint.md)
