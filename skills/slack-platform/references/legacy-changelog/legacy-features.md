---
source:
  - https://docs.slack.dev/legacy
  - https://docs.slack.dev/legacy/legacy-app-migration/differences-between-classic-apps-and-granular-slack-apps
  - https://docs.slack.dev/legacy/legacy-app-migration/migrating-classic-apps
  - https://docs.slack.dev/legacy/legacy-authentication
  - https://docs.slack.dev/legacy/legacy-authentication/legacy-oauth-scopes
  - https://docs.slack.dev/legacy/legacy-authentication/legacy-sign-in-with-slack
  - https://docs.slack.dev/legacy/legacy-bot-users
  - https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-bot-users
  - https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-incoming-webhooks
  - https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-migration
  - https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-outgoing-webhooks
  - https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-slash-commands
  - https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-tokens
  - https://docs.slack.dev/legacy/legacy-dialogs
  - https://docs.slack.dev/legacy/legacy-dialogs/upgrading-outmoded-dialogs-to-modals
  - https://docs.slack.dev/legacy/legacy-messaging
  - https://docs.slack.dev/legacy/legacy-messaging/legacy-adding-menus-to-messages
  - https://docs.slack.dev/legacy/legacy-messaging/legacy-interactive-message-field-guide
  - https://docs.slack.dev/legacy/legacy-messaging/legacy-making-messages-interactive
  - https://docs.slack.dev/legacy/legacy-messaging/legacy-message-buttons
  - https://docs.slack.dev/legacy/legacy-messaging/legacy-secondary-message-attachments
  - https://docs.slack.dev/legacy/legacy-messaging/migrating-outmoded-message-compositions-to-blocks
  - https://docs.slack.dev/legacy/legacy-rtm-api
  - https://docs.slack.dev/legacy/legacy-slack-button
---

# Legacy features

Status, dates and replacements for Slack features that are marked legacy; expect eventual deprecation and retirement for most of them.

## Signature / Usage

Classic apps move to granular scopes and the V2 OAuth flow: authorize at `slack.com/oauth/v2/authorize`, then call `oauth.v2.access`. Its response puts the bot token at the top level (token fields omitted here).

```json
{
    "ok": true,
    "token_type": "bot",
    "scope": "commands,incoming-webhook",
    "bot_user_id": "U123ABC456",
    "app_id": "A123ABC456",
    "team": {
        "name": "Slack Softball Team",
        "id": "T123ABC456"
    }
}
```

## Options / Props

### Status and replacement

| Feature | Current status | Date / deadline | Move to | Source |
| --- | --- | --- | --- | --- |
| Workspace apps | Retired | Aug 2021 (per linked changelog) | Slack apps | [legacy](https://docs.slack.dev/legacy) |
| Classic apps | Still run; no new ones; retirement paused | Paused Dec 8, 2025 | Granular-scope Slack app | [migrate](https://docs.slack.dev/legacy/legacy-app-migration/migrating-classic-apps) |
| Classic vs. granular behavior | Reference for migration | Marketplace needs granular permissions since May 27, 2022 | Bot scopes, V2 OAuth | [differences](https://docs.slack.dev/legacy/legacy-app-migration/differences-between-classic-apps-and-granular-slack-apps) |
| OAuth v1 (`oauth/authorize`, `oauth.access`) | Outdated | No date | `oauth/v2/authorize`, `oauth.v2.access` | [auth](https://docs.slack.dev/legacy/legacy-authentication) |
| Legacy Sign in with Slack (`identity.*`) | Outdated | No new apps after July 22, 2021 | OpenID Connect Sign in with Slack | [SIWS](https://docs.slack.dev/legacy/legacy-authentication/legacy-sign-in-with-slack) |
| Scopes `read`, `post`, `client`; `:user` / `:bot` suffixes | Deprecated | No date | Granular scopes such as `channels:history`, `chat:write` | [scopes](https://docs.slack.dev/legacy/legacy-authentication/legacy-oauth-scopes) |
| Slack button (Add to Slack, v1) | Legacy | No date | Slack app with OAuth | [button](https://docs.slack.dev/legacy/legacy-slack-button) |
| Legacy bot users / custom bots | Discontinued per page | Support ends March 31, 2025 | New Slack app | [bot users](https://docs.slack.dev/legacy/legacy-bot-users) |
| Custom integration bots | No new creation | After June 4, 2024 | Slack app with interactivity | [custom bots](https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-bot-users) |
| Custom integration incoming webhooks | Legacy; switch to app-based webhooks | No date | App-based incoming webhooks | [webhooks](https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-incoming-webhooks) |
| Outgoing webhooks | Legacy | No date | Events API, `message.channels` (and `message.groups`, `message.im`, `message.mpim`) | [outgoing](https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-outgoing-webhooks) |
| Custom integration slash commands | Legacy | No date | Slash commands on a Slack app | [commands](https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-slash-commands) |
| Legacy tester tokens | Cannot be created | See 2020 changelog | Slack app tokens | [tokens](https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-tokens) |
| Custom integrations (all) | Migration advised | No date | Slack apps | [migration](https://docs.slack.dev/legacy/legacy-custom-integrations/legacy-custom-integrations-migration) |
| Dialogs (`dialog.open`) | Outmoded, still works | No date | Modals (`views.open`) | [dialogs](https://docs.slack.dev/legacy/legacy-dialogs), [upgrade](https://docs.slack.dev/legacy/legacy-dialogs/upgrading-outmoded-dialogs-to-modals) |
| Secondary attachments | Legacy | No date | Layout blocks | [attachments](https://docs.slack.dev/legacy/legacy-messaging/legacy-secondary-message-attachments) |
| Message buttons / menus / interactive messages | Legacy | No date | Block Kit interactive elements | [buttons](https://docs.slack.dev/legacy/legacy-messaging/legacy-message-buttons), [menus](https://docs.slack.dev/legacy/legacy-messaging/legacy-adding-menus-to-messages), [framework](https://docs.slack.dev/legacy/legacy-messaging/legacy-making-messages-interactive), [fields](https://docs.slack.dev/legacy/legacy-messaging/legacy-interactive-message-field-guide) |
| Outmoded message compositions | Keep working | No date | Blocks | [to blocks](https://docs.slack.dev/legacy/legacy-messaging/migrating-outmoded-message-compositions-to-blocks), [overview](https://docs.slack.dev/legacy/legacy-messaging) |
| RTM API | Classic apps only; granular apps cannot use it | No date | Events API or Socket Mode | [RTM](https://docs.slack.dev/legacy/legacy-rtm-api) |

### Classic app migration

| Topic | Detail |
| --- | --- |
| Start | App Management > **Tools** > **Update to Granular Scopes** (changes only the development workspace) |
| Old tokens | Converted automatically only on the development workspace; other installs must reinstall |
| V1 OAuth after migration | Unusable once the app configuration is migrated |
| Classic bot tokens | Keep working after others install through V2 |
| Public channels | Not joined by default; request `chat:write.public`; custom name/icon needs `chat:write.customize`; `channels:join`, `channels:manage` for joining and creating |
| Token revocation | `auth.revoke` on the bot token removes the bot user and its incoming webhooks; slash commands go too unless a user token with `commands` remains |
| User deactivation | Deactivating the installer no longer affects the app |
| Marketplace | Test with a separate staging app using the same scopes; new classic submissions and updates refused since December 2020 |

### Dialog to modal

| Dialog | Modal |
| --- | --- |
| `dialog.open` | `views.open` (stack of up to 3 views; `views.push`, `views.update`) |
| `elements` (max 10) | `blocks` (max 100) |
| text / textarea | `input` block (`multiline`); a view with `input` blocks needs `submit` |
| `callback_id` per dialog, `name` per element | `callback_id` on the view, `block_id` on blocks, `action_id` on elements |
| `state` | `private_metadata` (3000 characters) |
| `notify_on_cancel` | `notify_on_close` (`view_closed`) |
| `response_url` on submit | Not provided; pass the channel ID in `private_metadata` |

### Limits and behavior while still on legacy

| Area | Limit |
| --- | --- |
| Authorization code | Single use, expires after 10 minutes |
| `redirect_uri` | HTTPS, no `#`; host and port match the callback URL, path under it |
| Dialog `trigger_id` | Expires after 3 seconds (`trigger_expired`) |
| Dialog fields | `title` 24, `callback_id` 255, `submit_label` 48 (one word), `state` 3000 characters; respond within 3 seconds |
| Dialog text / textarea | `max_length` up to 150 / 3000 |
| Attachments and actions | Up to 20 attachments, 5 actions each; `callback_id` required on attachments with buttons or menus |
| Menus | 100 options max; external menu request times out at 3 seconds |
| `response_url` | 5 uses within 30 minutes |
| Attachment messages via Web API | `attachments` is a URL-encoded JSON string |
| Custom webhooks | Runtime `username`, `icon_emoji`, `icon_url` (255 characters), `channel` work only on legacy webhooks, not app webhooks |
| Outgoing webhooks | About 1 per second with bursts; non-200 responses are retried |
| RTM | `rtm.connect` URL single use, valid 30 seconds; messages over 16 KB disconnect; about 1 message per second; no attachments |

## Notes

- Verify requests with the signing secret; the verification `token` field is deprecated.
- Legacy custom integrations cannot use interactive message features or dialogs.
- Legacy bot tokens can call only a restricted set of Web API methods, listed on the source pages.
- Source inconsistency: the differences page still says classic apps lose support in November 2026, and the RTM page says they are soon to be deprecated; the migration page and the [2025 changelog](./changelog-2025.md) say the retirement was paused.

## Related

- [Changelog 2025](./changelog-2025.md)
- [Changelog 2026](./changelog-2026.md)
