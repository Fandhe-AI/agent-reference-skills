---
source:
  - https://docs.slack.dev/concepts/agent-design
  - https://docs.slack.dev/surfaces/split-view
  - https://docs.slack.dev/concepts/app-design
  - https://docs.slack.dev/concepts/designing-with-block-kit
---

# App and agent design guidelines

Design rules for Slack apps and agents: agent features and split view, trust and data boundaries, messaging etiquette, localization and Block Kit accessibility.

## Signature / Usage

Mark AI-generated messages with a disclaimer in a context block:

```json
{
    "type": "context",
    "elements": [
        {
            "type": "mrkdwn",
            "text": "This tool uses AI to generate responses, so some information may be inaccurate."
        }
    ]
}
```

Cite sources with link formatting inline and list them in a context block at the end.

## Options / Props

| Agent feature | Behaviour |
| --- | --- |
| Code channels | A channel per coding task; outputs (diffs, previews, canvases) go to its Artifacts panel |
| Agent sessions | Call `agents.sessions.create` before posting or streaming so status shows in the sessions list |
| Text streaming | Reply appears progressively; a streamed response is limited to 10 minutes |
| Thinking steps | Task card and plan blocks with `chat.appendStream` |
| Split view | Side pane for private agent conversations; enable under **Agents** in app settings, which also adds a top-bar entry point |
| Suggested prompts | Clickable starters; offer 2–4 specific, contextual ones |

| Area | Rule |
| --- | --- |
| Identity | Name by function, use a clearly non-human avatar, describe what the agent does |
| Data access | Never use anything the invoking user could not open themselves, including huddle transcripts and notes |
| Threads and channels | Reply in threads, batch related notifications, keep private information in DMs, private channels or ephemeral messages |
| Updates | Call `chat.update` at most once every 3 seconds for long messages; `expand: true` on a section block avoids "see more" |
| Formatting | Without Block Kit use Slack `mrkdwn`; the markdown block accepts standard markdown from an LLM |
| Confirmation | Require it, with a preview, before creating, sending or deleting; avoid asking for every action |
| Other agents | Act on `app_mention`, ignore messages with `bot_id` unless they mention you, cap agent-to-agent replies to prevent loops |
| Acting for a user | Label actions "on behalf of [user]" and flag unreviewed AI content; offer a review surface in App Home |
| Failures | Keep completed work, offer 2–3 next steps, separate permanent limits from transient errors |
| Stuck loading state | `agents.sessions.setStatus` with `status: "active"` (or `"suspended"`); legacy `assistant.threads.setStatus` takes an empty string |
| Data retention | Do not store Slack data; keep metadata and fetch in real time |

## Notes

- Workspace guests cannot access apps that have the Agents feature enabled. Guard against prompt injection ([security](https://docs.slack.dev/concepts/security)).
- Split view messaging is detected like a DM. The legacy flow used `assistant_thread_started`; see [migrating](https://docs.slack.dev/ai/migrating-to-agent-messaging).
- Slash commands cannot be invoked in message threads, so they are not supported in the split view container (see [slash commands](./slash-commands.md)).
- Messaging: avoid `@channel`, `@here` and `@everyone` without the installer's permission, do not default to `#general`, offer digests, DM only when the user wrote first, is the sole beneficiary, or the content is confidential.
- Localize with `conversations.info` or `users.info` and `include_locale: true`, or the `locale` in `user_change` events. Use the conversation locale for channel content. Slash command and message action pre-configured text and the app display name cannot be localized.
- Bot usernames: lowercase letters, numbers, underscores, dashes and periods, under 22 characters. App logos should work at 512x512px and 36x36px; do not round corners.
- Accessibility: do not rely on color alone, give every image `alt_text`, never use emoji as controls or bullets, wrap inputs in input blocks (not section or actions) with labels, flash no more than three times per second, and ship a PDF/UA accessible PDF for every chart. Text contrast target is 4.5:1.

## Related

- [Choosing a surface](./surfaces.md)
- [Modals](./modals.md)
- [Developing agents](https://docs.slack.dev/ai/developing-agents)
