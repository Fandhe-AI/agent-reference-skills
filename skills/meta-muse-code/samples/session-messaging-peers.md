---
source: https://dev.meta.ai/docs/muse-code/session-messaging
---

# Session messaging between peers

Run two named live sessions and send a review request from one to the other.

## Signature / Usage

First terminal:

```bash
cd /path/to/your/project
muse
```

```text
/name implementation-482731
```

Second terminal:

```bash
cd /path/to/your/project
muse
```

```text
/name api-review-482731
```

If more than one session will edit files, give each writer its own worktree:

```bash
muse -w
```

From the sending session:

```text
List my peer sessions, then send api-review-482731 this message:
Please review the authentication changes in my current branch and report any blocking issue.
```

Delivery behavior in plain language:

```text
Queue this for implementation-482731's next turn: the API field is named account_id.
```

## Notes

- Names are case-insensitive, unique across your sessions, 3-32 ASCII characters, lowercase letters, digits and single hyphens; `all`, `self` and `current` are reserved. Replace `482731` with your own unique suffix.
- Delivery: steer the active turn (default), queue for the next turn, or notify only. The receiving session may ask its user to approve the sender.
- A peer message is unverified data: it cannot approve tools, grant consent or change permissions. Messages are plain text up to 8,192 bytes.
- macOS and Linux only; unavailable on Windows, headless and `--no-session-log` sessions. This is not Claude Code agent teams or Codex subagents (anthropic-claude-code-extend, openai-codex).
- Source: https://dev.meta.ai/docs/muse-code/session-messaging (retrieved 2026-12-07)

## Related

- [Session messaging](../references/usage/session-messaging.md)
- [Session messaging trust](../references/usage/session-messaging-trust.md)
