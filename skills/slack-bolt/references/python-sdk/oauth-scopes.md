---
source: https://docs.slack.dev/tools/python-slack-sdk/tutorial/understanding-oauth-scopes
---

# Choosing OAuth scopes

Derive an app's scopes from the methods it calls and the events it receives.

## Signature / Usage

Scopes go in the `scope` query parameter of the authorize URL:

```
https://slack.com/oauth/v2/authorize?scope=channels:read,groups:read,channels:manage,chat:write&client_id=YOUR_CLIENT_ID&state=STATE_STRING
```

## Options / Props

| Method or event (welcome-bot example) | Scopes |
| --- | --- |
| `conversations.list` (public and private channel names) | `channels:read`, `groups:read` |
| `conversations.create` | `channels:manage` |
| `member_joined_channel` event | `channels:read`, `groups:read` |
| `chat.postMessage` | `chat:write` |

| Query parameter | Description |
| --- | --- |
| `scope` | Comma-separated scopes |
| `client_id` | From **Basic Information** |
| `state` | Optional but recommended against CSRF; check it on return |
| `redirect_uri` | Optional; without it the Redirect URL configured in the app is used |

## Notes

- Events must also be added to the app configuration, not only covered by scopes.
- `im:read` and `mpim:read` are unnecessary when DM names are not needed.
- OAuth is needed to install into other workspaces or distribute through the Slack Marketplace.
- Source defect: the tutorial's redirect handler is indented so that the code after the parameter parsing falls outside the function, and it compares against one module-level `state`. Follow [OAuth](./oauth.md), which issues and consumes a state per installation.

## Related

- [OAuth](./oauth.md)
- [Scopes reference](https://docs.slack.dev/reference/scopes)
