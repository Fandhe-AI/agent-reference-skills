---
source: https://docs.slack.dev/reference/objects/user-object
---

# User object

Describes a workspace member; which fields appear depends on the API and workspace context.

## Signature / Usage

```json
{
    "user": {
        "id": "U123ABC456",
        "team_id": "T123ABC456",
        "name": "sherlock",
        "deleted": false,
        "real_name": "Sherlock Holmes",
        "tz": "Europe/London",
        "tz_offset": 0,
        "profile": {
            "display_name": "sherlock",
            "status_emoji": ":thinking-face:",
            "status_expiration": 0,
            "email": "sholmes@example.com",
            "team": "T0123ABC456"
        },
        "is_admin": false,
        "is_bot": false,
        "updated": 1675264590,
        "enterprise_user": {
            "id": "U123ABC456",
            "enterprise_id": "E123ABC456",
            "teams": [
                "T123ABC456",
                "T789DEF000"
            ]
        }
    }
}
```

## Options / Props

### Common fields

| Field | Type | Description |
| --- | --- | --- |
| `id` | String | Workspace-unique user ID; key on it with `team_id` and treat it as opaque |
| `team_id` | String (`team_id`) | User's workspace |
| `name` | String | Deprecated idea of username; do not use |
| `real_name` | String | Full name (copied from profile) |
| `deleted` | Boolean | `true` when deactivated; otherwise `false` or absent |
| `color` | String | Username color in some clients |
| `profile` | Object | Default profile fields; custom ones come from `users.profile.get` |
| `tz` | String | Timezone region |
| `tz_label` | String | Common timezone name |
| `tz_offset` | Number | Offset from UTC in seconds; shifts silently with DST |
| `locale` | String | IETF language code for the client display language |
| `updated` | Number | Unix time of last update |
| `is_admin` | Boolean | Workspace admin |
| `is_owner` | Boolean | Workspace owner |
| `is_primary_owner` | Boolean | Primary owner |
| `is_restricted` | Boolean | Guest; combine with `is_ultra_restricted` |
| `is_ultra_restricted` | Boolean | Single-channel guest |
| `is_bot` | Boolean | Bot user; `false` for Slackbot |
| `is_app_user` | Boolean | Authorized user of the calling app |
| `is_stranger` | Boolean | From another workspace with no shared channel visible to your app; `false` or absent otherwise |
| `is_invited_user` | Boolean | Present and `true` only until an invited user signs in |
| `is_email_confirmed` | Boolean | Email confirmed |
| `is_external` | Boolean | External to the workspace |
| `is_forgotten` | Boolean | GDPR-forgotten |
| `is_agentforce_bot` | Boolean | Agentforce bot |
| `is_workflow_bot` | Boolean | Workflow bot |
| `is_profile_only_user` | Boolean | Profile-only user (enterprise variant) |
| `has_2fa` | Boolean | Two-factor enabled; visible only to admin callers |
| `two_factor_type` | Enum (String) | `app` or `sms`; only when `has_2fa` is `true` |
| `always_active` | Boolean | Bot set to always active presence |
| `presence` | String | Current presence, e.g. "active", "away" |
| `manual_presence` | String | Manually set presence |
| `first_login` | Integer | Unix time of first login |
| `restricted_user_type` | Integer | Guest type code |
| `suspended` | Boolean | Suspended (non-enterprise variant) |
| `team` | String (`team_id`) | Workspace ID (non-enterprise variant) |
| `teams` | Array of `team_id` | Workspaces (enterprise variant) |
| `team_profile` | Object | Team profile field and section definitions |
| `who_can_share_contact_card` | String | Contact card sharing permission |
| `enterprise_id` | String (`enterprise_id`) | Org ID (enterprise variant) |
| `enterprise_name` | String | Org name (enterprise variant) |

### `enterprise_user`

| Field | Type | Description |
| --- | --- | --- |
| `enterprise_user.id` | String | Org-wide user ID; prefer it over the root `id` when present |
| `enterprise_user.enterprise_id` | String | Org ID |
| `enterprise_user.enterprise_name` | String | Org display name |
| `enterprise_user.is_admin` | Boolean | Org admin |
| `enterprise_user.is_owner` | Boolean | Org owner |
| `enterprise_user.is_primary_owner` | Boolean | Org primary owner |
| `enterprise_user.teams` | String[] | Workspace IDs in the org |

### Profile fields

| Field | Type | Description |
| --- | --- | --- |
| `display_name` | String | Chosen display name; not a unique key |
| `display_name_normalized` | String | Without non-Latin characters |
| `real_name` | String | Updating sets `first_name` and `last_name`; a single name clears `last_name` |
| `real_name_normalized` | String | Without non-Latin characters |
| `first_name` | String | `slackbot` not allowed; updates `real_name` |
| `last_name` | String | `slackbot` not allowed; updates `real_name` |
| `name` | String or null | Profile copy of name |
| `username` | String or null | Username |
| `email` | String | Needs `@` and a domain, no spaces, unique in team; change notifies both addresses and the user; only admins can change it, on paid teams |
| `phone` | String | Any format |
| `skype` | String | Always empty |
| `title` | String | Job title |
| `pronouns` | String | Preferred pronouns |
| `start_date` | String | Join date; requires Slack Atlas |
| `fields` | Object | Custom profile fields |
| `avatar_hash` | String | Picture hash |
| `image_*` | String | `https` URLs of square images at various sizes |
| `image_24` | String (URI) or null | 24px image |
| `image_1024` | String (URI) or null | 1024px image |
| `image_original` | String (URI) or null | Original image |
| `is_custom_image` | Boolean | Custom picture uploaded |
| `last_avatar_image_hash` | String | Previous picture hash |
| `status_text` | String | Up to 100 characters |
| `status_text_canonical` | String or null | System status text |
| `status_emoji` | String | Status emoji such as `:train:` |
| `status_emoji_display_info` | Array of objects | `emoji_name`, optional `display_alias`, `display_url`, `unicode` |
| `status_expiration` | Integer | Unix expiry; `0` or omitted means none |
| `status_clear_on_focus_end` | Boolean | Clear status when focus ends |
| `huddle_state` | Enum | `default_unset`, `in_a_huddle`, `available_for_huddle` |
| `huddle_state_call_id` | String or null | Active huddle call |
| `huddle_state_channel_id` | String or null | Active huddle channel |
| `huddle_state_expiration_ts` | Integer | Huddle state expiry |
| `always_active` | Boolean | Bot set to always active presence |
| `api_app_id` | String (`app_id`) | App of a bot/app user |
| `bot_id` | String (`bot_id`) | Bot ID |
| `is_agentforce_bot` | Boolean | Agentforce bot |
| `is_sidekick_bot` | Boolean | Sidekick bot |
| `is_app_user` | Boolean | Profile copy |
| `is_restricted` | Boolean or null | Profile copy |
| `is_ultra_restricted` | Boolean or null | Profile copy |
| `restricted_user_type` | Integer or null | Profile copy |
| `guest_expiration_ts` | Integer or null | Guest account expiry |
| `guest_invited_by` | String or null | Inviter's user ID |
| `memberships_count` | Integer | Channel memberships |
| `team` | String | Team ID |
| `user_id` | String | Profile copy of user ID |
| `updated` | Integer | Profile update time |
| `who_can_share_contact_card` | String | Contact card sharing permission |

## Notes

- Missing data may be absent, `null` or an empty string.
- Reading `email` via `users.list` and `users.info` requires the `users:read.email` scope; `users:read` alone is not enough.
- Enterprise org apps should review global user IDs: [Enterprise orgs user IDs](https://docs.slack.dev/enterprise/developing-for-enterprise-orgs#user_ids).

## Related

- [Usergroup object](./usergroup-object.md)
- [users.profile.get](https://docs.slack.dev/reference/methods/users.profile.get)
- [Slack Connect members](https://docs.slack.dev/apis/slack-connect#members)
