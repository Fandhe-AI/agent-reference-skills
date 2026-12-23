# Gmail Send, Reply, and Triage

Send and reply to Gmail messages, triage the inbox, and watch for new mail using `gws gmail` helpers.

```bash
# Prerequisites: authenticate with gmail scope
gws auth login -s gmail

# Send a new email
gws gmail +send --to alice@example.com --subject "Q1 Report" --body "Please review the attached report."

# Reply to a message (reply-to-sender only)
gws gmail +reply --message-id MESSAGE_ID --body "Thanks, noted."

# Reply to all recipients
gws gmail +reply-all --message-id MESSAGE_ID --body "Thanks everyone, noted."

# Forward a message to another recipient
gws gmail +forward --message-id MESSAGE_ID --to manager@example.com

# Show an unread inbox summary (triage)
gws gmail +triage

# Stream new incoming emails as NDJSON (live watch)
gws gmail +watch --project my-gcp-project

# Preview a send without delivering (dry-run)
gws gmail +send --to alice@example.com --subject "Test" --body "Hello" --dry-run
```

## Notes

- `MESSAGE_ID` is the Gmail message ID — obtain it from `gws gmail users messages list` or the output of `+triage`.
- `+triage` prints a read-only summary of unread messages (a table by default); `+watch` streams new arrivals as NDJSON until interrupted. `+watch` needs `--project`, `--subscription`, or the `GOOGLE_WORKSPACE_PROJECT_ID` environment variable.
- `+triage` and `+watch` ignore `--dry-run` in v0.22.5: they authenticate and call the APIs.
- `--dry-run` on `+send`, `+reply`, `+reply-all`, and `+forward` prints the request URL and method without sending. It doesn't show the recipients, subject, or message body.
- Source: https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/gmail/mod.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/gmail/triage.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/gmail/watch.rs, https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/executor.rs
- Exit code `2` means auth failed; run `gws auth login -s gmail` to re-authenticate.
