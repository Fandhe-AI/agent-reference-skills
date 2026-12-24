---
source: https://dev.meta.ai/docs/muse-code/session-messaging
---

# Session messaging: parallel sessions, names and delivery

Send a bounded piece of context from one live Muse Code session to another. Each session keeps its own transcript, workspace, permissions, and active task while the agents coordinate locally.

## Signature / Usage

Open a separate terminal for each independent stream of work. Session names use a case-insensitive, user-wide namespace. The examples use `482731`; replace it with your own unique value.

```bash
cd /path/to/your/project
muse
```

```text
/name implementation-482731
```

In the sending session:

```text
List my peer sessions, then send api-review-482731 this message:
Please review the authentication changes in my current branch and report any blocking issue.
```

If more than one session will edit files, give each writer its own Git worktree (bare `-w` creates a Muse Code-managed worktree from `HEAD`):

```bash
cd /path/to/your/project
muse -w
```

## Options / Props

### Session name rules

Names are normalized to lowercase before validation, then must:

- Contain 3-32 ASCII characters.
- Start with a lowercase letter.
- Use lowercase letters, digits, and single hyphens.
- Avoid a trailing hyphen or consecutive hyphens.

### Delivery behavior

| Behavior | Description |
| --- | --- |
| Steer the active turn | Add the message to the recipient's current work at its next safe model step (default). |
| Queue for the next turn | Leave the active turn unchanged and deliver the message when the next turn starts. |
| Notify only | Show and record the message without adding it to the recipient model's context. |

## Notes

- Each process creates an independent session with its own transcript, context, task state, and approvals. Sessions started in the same directory share the same working copy; use that for read-only sessions.
- Muse Code uses the session's exact canonical name or full session UUID. Asking it to list peers first avoids sending to a stale or mistyped target. The receiving session may ask its user to approve the sender.
- `/name API-Review-482731` is stored as `api-review-482731`. The names `all`, `self`, and `current` are reserved. An ordinary retained interactive session receives an automatic name when you don't set one. A session started with `muse --no-session-log` has no retained name and cannot participate in peer messaging.
- Names are unique across your Muse Code sessions, not only within one workspace. Renaming leaves previous names reserved to that session (tombstoned); another session cannot claim them, although the original can reclaim them.
- The changelog differs: 1.4.0 says "Allow sessions to share the same name" and "Use Unicode, spaces, punctuation and single words in session names with `/name`", while the source page states the ASCII name rules above and that names are unique. The page also accepts the full session UUID as the target.
- The sender can also request that a session stay idle, wake when idle, or wake at a safe point. Muse Code defaults to waking the recipient when it is idle.
- Muse Code session messaging is its own local feature; it is unrelated to Claude Code, OpenAI Codex or OpenCode inter-agent mechanisms and to MCP or ACP.
- Source: https://dev.meta.ai/docs/muse-code/session-messaging (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [session-messaging-trust.md](./session-messaging-trust.md)
- [session-management.md](./session-management.md)
