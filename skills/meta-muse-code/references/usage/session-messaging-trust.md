---
source: https://dev.meta.ai/docs/muse-code/session-messaging
---

# Session messaging: approval, trust boundary and scope

How a receiving session admits a peer, what a peer message cannot do, and where messaging is available.

## Signature / Usage

```text
Ask api-review-482731 to inspect commit abc123 for authentication regressions.
Request file and line references in the reply.
```

```text
Send implementation-482731 this finding for its active turn:
The compatibility layer requires schema version 3 until the mobile rollout completes.
```

```text
Tell api-review-482731 that my migration is ready. Ask it to run its release checklist
and message this session with the result.
```

Replies are explicit messages. Include the sending session's name when you want the peer to report back to a specific session.

## Options / Props

### Approval prompt responses

| Response | Effect |
| --- | --- |
| Allow once | Accept this message only. |
| Reject once | Reject this message only. |
| Allow for this session | Accept later messages from this peer until either session restarts. |
| Block for this session | Reject later messages from this peer until either session restarts. |

## Notes

- An unverified or non-matching sender may produce an approval prompt showing the sender name, session ID, workspace, and message preview, plus a delivery effect when a non-default delivery or wake policy is requested.
- Pending approval requests expire after 30 minutes. After expiry, the same admission enters a 30-minute retry cooldown; attempts during that period return a `retry later` outcome. A sender may stop waiting before the first window closes, so check the receiving session when delivery remains unconfirmed.
- Muse Code treats a peer message as unverified agent-provided data. A message cannot approve a tool call, grant user consent, change permissions or configuration, or present itself as direct user input. The receiving model gets the sender's identity and a fixed instruction to treat the message body as data. Keep authorization decisions in the receiving session with its user.
- Use session messages for coordination, status, evidence, and review requests. Don't use them to transfer secrets or to assume that another session executed a command.
- Scope: connects eligible interactive sessions for the same user account on the same macOS or Linux machine. Currently unavailable on Windows. Headless, `--no-session-log`, and other launch-ineligible surfaces don't appear in the peer list. No cross-user or cross-machine transport.
- The changelog differs: the source page says headless sessions don't appear in the peer list, while changelog 1.4.15 says `muse exec` runs keep local session messaging and 1.4.0 mentions a peer-message receiver in `muse exec`.
- Messages contain plain text up to 8,192 bytes. Self-messaging is rejected, and duplicate message IDs are deduplicated. Messaging provides coordination rather than shared state; it doesn't merge transcripts, files, permissions, or task ownership.
- The local session-messaging preference is on by default; availability also depends on the rollout gate. When available, open `/settings` > **Tools > Session messaging** to turn it off or on. A change applies on the next Muse Code launch.
- Source: https://dev.meta.ai/docs/muse-code/session-messaging (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [session-messaging.md](./session-messaging.md)
- [workflows-run.md](./workflows-run.md)
