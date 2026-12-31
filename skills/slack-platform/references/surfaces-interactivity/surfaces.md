---
source:
  - https://docs.slack.dev/surfaces
  - https://docs.slack.dev/concepts/choosing-the-right-surface
  - https://docs.slack.dev/concepts/overview
  - https://docs.slack.dev/surfaces/app-home
---

# Choosing a surface

Surfaces are the UI containers where users meet an app: App Home, canvases, lists, messages, modals and split view.

## Signature / Usage

Surfaces can be combined: a button on a Home tab or message opens a modal, and the submission posts a message elsewhere. A link can also send a user straight to a surface such as the App Home:

```http
slack://app?team={TEAM_ID}&id={APP_ID}&tab=home
```

## Options / Props

| Surface | Use it for | Visibility / persistence | Interactivity | Searchable |
| --- | --- | --- | --- | --- |
| [App Home](./app-home.md) | Personal workspace, dashboards, onboarding, settings, browsing | Private to one user; stateful | Buttons, menus | No |
| [Messages](https://docs.slack.dev/messaging) | Notifications, conversation, link records, quick actions | Shared in channel or DM; chronological | Buttons, menus, thread replies | Yes |
| [Modals](./modals.md) | Forms, multi-step focused tasks, confirmations, detail views | Blocking overlay; temporary | Form inputs | No |
| [Canvases](./canvases.md) | Living documents, rich formatting, co-editing | Shareable; long-lived | Embedded objects, real-time editing | Yes |
| [Lists](./lists.md) | Structured records with typed fields, filtering, views | Shareable; long-lived | Table edits, real-time editing | Yes |
| [Split view pane](./design-guidelines.md) | Agent conversations, contextual details, quick actions beside a conversation | Temporary | Buttons, menus | No |

| Representation | Choose when | Shareability |
| --- | --- | --- |
| Plain text or markdown | Simple conversational messages and notifications | Part of the message |
| Block Kit | No external record behind it, point-in-time alerts, custom layout and interactivity | Only with its original message; not indexed |
| [Work Objects](https://docs.slack.dev/messaging/work-objects-overview) | Entities from a system of record (tickets, files, CRM records) | Permanent deep link that unfurls anywhere; indexed by Enterprise Search |

## Notes

- Most surfaces are built with [Block Kit](https://docs.slack.dev/block-kit); canvases use [markdown](https://docs.slack.dev/messaging/formatting-message-text).
- App Home is not available to apps built with the Deno Slack SDK or to workflows.
- Do not use messages for multi-field forms, modals for passive reading, App Home for shared team content, or lists for unstructured content. Keep the split view pane focused; move complex flows to modals or App Home.
- A Slack app can be created with the [Slack CLI](https://docs.slack.dev/tools/slack-cli) or [app settings](https://api.slack.com/apps). Bolt (JavaScript, Python, Java) is the recommended framework. Appending `.md` to a docs URL returns its markdown.
- The source's Lists section of the surface-choice guide attributes typed fields to "Canvases"; the context shows Lists are meant.

## Related

- [App Home](./app-home.md)
- [Modals](./modals.md)
- [Deep linking](./deep-linking.md)
- [Design guidelines](./design-guidelines.md)
- [Workflows](./workflows.md)
