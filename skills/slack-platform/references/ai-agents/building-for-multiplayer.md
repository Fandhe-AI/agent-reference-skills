---
source: https://docs.slack.dev/ai/building-for-multiplayer
---

# Building agents for multiplayer

Rules for agents that several people trigger, steer or watch in the same conversation: entry points, identity, approvals and privacy.

## Signature / Usage

Take the requester from `event.user`, not from `authorizations` or message text:

```json
{
    "event": {
        "type": "app_mention",
        "user": "U061F7AUR",
        "text": "<@U0LAN0Z89> what is the best way to create a dashboard?",
        "ts": "1515449522.000016",
        "channel": "C123ABC456"
    },
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false
        }
    ]
}
```

## Options / Props

| Entry point | Setup |
| --- | --- |
| One-to-one DM | Messages tab on, `message.im` with `im:history` |
| On mention in channel (agent must be a member) | `app_mentions:read`, `app_mention` event |
| Ambient listening | Bot `message` events for the conversation types supported |
| Project channel | [Code channels](https://docs.slack.dev/ai/slack-code); close when done |

## Notes

**When to respond**

- In channels act on mentions and reply with `thread_ts`. With `message` events, treat unmentioned messages as context; tell newcomers what the agent does via `chat.postEphemeral`.
- In code channels the agent may answer unmentioned, but not messages clearly meant for a teammate.
- Ignore bot messages unless they mention you, cap replies to agents to avoid loops, and on being added post once, mentioning who added you.

**Identity and access**

- Track the requester per message. `initiator_user_id` is the session owner (thread root author for stream-created sessions), not necessarily the asker.
- When streaming in a channel, set `recipient_user_id` to the requester and give each person their own stream; others may see only the final message.
- Use only what the requester could access. Get consent before acting for someone and label it as on behalf of the user; keep a person accountable.
- Fetch data with the Real-time Search API or Slack MCP server, then `conversations.history` / `conversations.replies`.
- An `action_token` covers one message: use each person's own. Searches from a public channel return public results only; from Slack Connect, only that channel.
- Connect third-party accounts per user, prompted by ephemeral message or DM.

**Several people**

- Acknowledge quickly and name whom you answer. Session status and titles are visible channel-wide.
- The starter can follow up; unless allowed otherwise, others' messages inform but do not direct the task. Ask when requests conflict.
- Validate instruction sources to resist [prompt injection](../auth/security-best-practices.md).

**Approvals and stopping**

- Anyone can click a button: check `user.id` from `block_actions` against permitted approvers, re-check access, record the approver.
- In message metadata approvals, an empty `approvers` list lets anyone approve ([schema](../messaging/message-metadata.md)).
- Honor `agent_session_stopped` from anyone in the thread and say who stopped it; offer mute or ignore options.

**Privacy**

- Do not carry private or DM context into shared places; keep shared memory separate from personal memory.
- Send private data only by DM, private channel or ephemeral message (delivery not guaranteed, not retrievable). Let users review before posting results built from their access.
- Tell members if data leaves Slack. In Slack Connect, assume other organizations see every reply.
- Store metadata and fetch data live; do not bulk-ingest or index, set lookback or API caps, avoid constant polling.

## Related

- [Agent sessions](./agent-sessions.md)
- [Governance and trust](./agent-governance.md)
- [Agent design](https://docs.slack.dev/concepts/agent-design)
