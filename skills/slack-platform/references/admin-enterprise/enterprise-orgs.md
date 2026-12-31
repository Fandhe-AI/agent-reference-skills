---
source:
  - https://docs.slack.dev/enterprise
  - https://docs.slack.dev/enterprise/developing-for-enterprise-orgs
  - https://docs.slack.dev/enterprise/testing-enterprise-org-apps
---

# Developing for Enterprise orgs

An Enterprise org is two or more workspaces with shared user identity and channels that can span them.

## Signature / Usage

`oauth.v2.access` tells whether an install was org-wide (`is_enterprise_install`, `team: null`):

```json
{
    "ok": true,
    "access_token": "xoxb-XXXX",
    "token_type": "bot",
    "scope": "identify,users:read",
    "bot_user_id": "W123ABC456",
    "app_id": "A123ABC456",
    "team": null,
    "enterprise": {
        "id": "E123ABC456",
        "name": "Jesse Slacksalot"
    },
    "is_enterprise_install": true
}
```

Events carry one `authorizations` entry:

```json
{
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "type": "event_callback",
    "authorizations": [
        {
            "enterprise_id": "E324567",
            "team_id": "T423567",
            "user_id": "W43567",
            "is_bot": false,
            "is_enterprise_install": true
        }
    ]
}
```

## Options / Props

Terms:

| Term | Meaning |
| --- | --- |
| Enterprise user ID | Global `U` or `W` ID across workspaces |
| Legacy (local, team) user ID | Pre-migration `U` ID |
| Translation layer | Maps global IDs back to legacy ones |
| Multi-workspace channel | Shared within one org |
| Slack Connect channel | Shared by up to 250 organizations |

`user.enterprise_user` fields: `id`, `enterprise_id`, `enterprise_name`, `is_admin`, `is_owner`, `teams` (workspace IDs).

Message event team fields:

| Field | Meaning |
| --- | --- |
| `team_id` | Team the user is logged into; may vary by session |
| `team` | Workspace where the event happens |
| `source_team` | Originating workspace |
| `user_team` | Sender's team |

Methods needing `team_id` with an org-wide token (ignored for single-workspace tokens, so always pass it):
`bots.info`, `chat.scheduledMessages.list`, `conversations.create`, `conversations.list`, `files.list`, `migration.exchange`, `reactions.list`, `search.all`, `search.files`, `search.messages`, `team.accessLogs`, `team.billableInfo`, `team.integrationLogs`, `team.profile.get`, `users.conversations`, `users.list`, `usergroups.users.update`, `usergroups.users.list`, `usergroups.update`, `usergroups.list`, `usergroups.create`, `usergroups.disable`, `usergroups.enable`.

Workspace tracking:

| Tool | Use |
| --- | --- |
| `team_access_granted`, `team_access_revoked` events | Keep the accessible workspace list current |
| `auth.teams.list` | All workspaces approved for the org-wide token |
| `apps.event.authorizations.list` | Every installation that can see an event |
| `grid_migration_started`, `grid_migration_finished` events | Pause and resume around migration |
| `migration.exchange` | Convert stored local IDs to global IDs |

## Notes

- Store `enterprise_id` (from `auth.test`, `conversations.info`, `team.info`, events) with workspace data; poll `auth.test` since workspaces can join an org later.
- Handle global IDs and users from other workspaces everywhere. `users.list` omits them; use `users.info`.
- Slash commands: enable "Escape channels, users, and links"; only users of the installed workspace can invoke them. Turn on entity resolution for mentions.
- Events are delivered once even for multiple installs in a shared channel.
- Outgoing payloads may carry `context_team_id` for the viewer's perspective (away-hosted shared channels). You may pass `client_context_team_id` to methods that take `channel`.
- Methods without `team_id` can behave inconsistently: a channel in one workspace only returns `team_access_not_granted` when the app is not there. (The source example names `conversations.read`.)
- After an OAuth org install the app is in no workspace; redirect the admin to `https://app.slack.com/manage/ENTERPRISE_ID/integrations/profile/APP_ID/workspaces/add`. Following the OAuth flow is advised for apps offered to other orgs or the Marketplace; apps with custom steps cannot use that option.
- Check the conversation type with `conversations.info` before acting in Slack Connect channels.
- During migration, expect `team_added_to_org`; back off exponentially (1s, 3s, 10s, 30s, 1 minute).
- Disable the translation layer after converting IDs.
- Apps restricted to one workspace by their distribution settings cannot be installed org-wide. Tell Slack if a Marketplace app supports Enterprise orgs.
- Test in a [developer sandbox](https://docs.slack.dev/tools/developer-sandboxes) (six-month default lifespan) or partner sandbox.
- Corrected from the official docs: the Enterprise overview page says Slack Connect channels allow up to 20 organizations; the [Slack Connect page](https://docs.slack.dev/apis/slack-connect) says up to 250.

## Related

- [Organization-ready apps](./organization-ready-apps.md)
- [Channel and user management](./channel-and-user-management.md)
