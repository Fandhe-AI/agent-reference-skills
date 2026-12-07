---
source: https://docs.grok.com/build/agents-window/cloud-agent/capabilities
---

# Subscriptions

Subscriptions let a cloud agent wait for events (CI, review comments, Slack replies, timers) and keep working when they happen, without you re-prompting it.

## Signature / Usage

Describe the wait in your prompt, for example "open a PR and keep CI green" or "ask in #releases and wait for approval". You can also invoke the built-in skill:

```text
/subscribe
```

## Options / Props

Agents can subscribe to events from these integrations:

| Integration | Events |
| :-- | :-- |
| GitHub | Pull request activity (comments, reviews, and lifecycle changes) for one PR, and CI results on a branch. Uses the GitHub integration. |
| Slack | Replies in a thread and messages in a channel. Uses the Slack integration. |
| Linear | Issues created or changing state, and new comments on issues. Uses the Linear integration. |
| Timers | A point in time: a one-off reminder after a delay, or a recurring cron schedule. Recurring loops are also available as the built-in `/loop` skill. |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/capabilities (retrieved 2026-12-07)
- The `/subscribe` and `/loop` skills are Grok Build built-in skills, not Claude Code Agent Skills (skills `anthropic-claude-code-extend`) or Codex skills (`openai-codex`).
- The agent subscribes to an event source, ends its turn, and wakes when a matching event arrives; events land as follow-ups in the same conversation.
- Subscriptions belong to a single agent conversation. Bursts coalesce: several events close together can wake the agent once, and the agent re-reads the source before acting.
- A subscription lasts at most 180 days. Agents also unsubscribe on their own when the wait is over.
- Subscriptions need an agent that a person owns. Agents owned by a service account, including automations set to Run as: Service account, don't get the `/subscribe` skill or the subscription tools.
- **GitHub CI subscriptions**: wait until every check on the commit has completed, then deliver one commit-wide result (success, or failure with the names of the failed checks). A single pending check (for example while a person approves it) holds back the whole result. Finish such checks with GitHub's `action_required` conclusion instead of leaving them pending: the check completes, still requires action, and still blocks merge when required (https://docs.github.com/en/rest/checks/runs#create-a-check-run).

## Related

- [capabilities.md](./capabilities.md)
- [automations.md](./automations.md)
