# Global Flags

Core flags available on every `gws` command for controlling request behavior.

## Signature / Usage

```bash
gws <service> <method> [--dry-run] [--params '<JSON>'] [--json '<JSON>'] [--upload <FILE>]
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `--dry-run` | boolean | Preview the HTTP request without executing it. Prints the request details to stdout. Some helpers ignore it or print something else (see Notes). |
| `--params '<JSON>'` | string (JSON object) | Query or path parameters to include in the request. |
| `--json '<JSON>'` | string (JSON object) | Request body to send as JSON. |
| `--upload <FILE>` | string (file path) | File to attach as a multipart upload. Use together with `--json` to include metadata. |

## Notes

- For Discovery commands (`gws <service> <resource> <method>`), `--dry-run` prints the method, URL, query parameters, and JSON body without calling the API. The output leaves out `--upload` content. `gws` still tries to authenticate first: it continues without credentials if none are configured, and fails if the configured credentials are broken.
- `--dry-run` has no effect on these helpers in v0.22.5: `+triage`, `+watch`, `+agenda`, all `gws workflow` helpers, and all `gws modelarmor` helpers. They accept the flag but authenticate and call the APIs. Three of them write data: `workflow +email-to-task` creates a task, `workflow +file-announce` posts to Chat, and `modelarmor +create-template` creates a template. Without `--subscription`, `gmail +watch` also creates Pub/Sub resources and calls `users.watch` on the mailbox.
- These helpers honor `--dry-run` but don't print the request: `gmail +read` prints placeholder content, and `events +subscribe` and `events +renew` print a summary of the planned actions. The Gmail sending helpers print the request without the recipients, subject, or message body.
- Source (request output and authentication): https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/executor.rs and https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/main.rs
- Source (helpers that ignore the flag; `+agenda` is in `calendar.rs`): https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/workflows.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/modelarmor.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/calendar.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/gmail/triage.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/gmail/watch.rs
- Source (helpers with other output): https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/gmail/read.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/gmail/mod.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/events/subscribe.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/events/renew.rs
- `--params` and `--json` expect valid JSON objects (e.g., `'{"key":"value"}'`).
- `--upload` triggers multipart upload encoding. When combined with `--json`, the JSON becomes the metadata part of the multipart request.

## Related

- [pagination.md](./pagination.md)
- [sanitize-flag.md](./sanitize-flag.md)
