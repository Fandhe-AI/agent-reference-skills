---
source: https://docs.slack.dev/app-management/quickstart-app-settings
---

# Creating an app from app settings

Manual setup at [api.slack.com/apps](https://api.slack.com/apps) of an app that posts messages, listens for events and uses an incoming webhook.

## Signature / Usage

1. **Create New App** > **Pick features**, enter a name, choose the development workspace, then **Create**.
2. Under **OAuth & Permissions** > **Bot Token Scopes**, add scopes.
3. **Install to Workspace** and allow; copy the token from **OAuth Tokens**.
4. Invite the app to a channel:

```
/invite @Grocery Reminders
```

5. Enable **Incoming Webhooks**, add a webhook for a channel, reinstall, then POST to it:

```
POST https://hooks.slack.com/services/...
Content-type: application/json
{
    "text": "Gotta get the bread and milk!"
}
```

## Options / Props

| Scope | Purpose |
| --- | --- |
| `chat:write` | Post messages |
| `chat:write.public` | Post to public channels without joining |
| `channels:read` | Access public channels |
| `app_mentions:read` | Required for the `app_mention` event |

## Notes

- Without `chat:write.public`, the app must join a channel or be invited before posting.
- Prefer bot scopes; use user scopes only to act as a specific user (post as them, set their status).
- Keep tokens secret: never commit them; read them from environment variables.
- Events: **Event Subscriptions** > **Enable Events**, subscribe as the bot user (for example `app_mention`), then reinstall for the new scope. HTTP apps need a Request URL served by your own server; Socket Mode apps do not.
- New Slack apps cannot use the RTM API; only legacy apps can call `rtm.connect`.
- The source calls `conversations.join` a scope; it is linked to an API method page.

## Related

- [Quickstart](./quickstart.md)
- [Distribution](./distribution.md)
- [Incoming webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks)
