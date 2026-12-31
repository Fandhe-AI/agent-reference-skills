---
source: https://docs.slack.dev/reference/methods/users.profile.get
---

# users.profile.get

Returns a user's profile, including custom status.

## Signature / Usage

```http
GET https://slack.com/api/users.profile.get
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.profile.get` |
| JavaScript (Bolt) | `app.client.users.profile.get` |
| Python (Bolt) | `app.client.users_profile_get` |
| Java (Bolt) | `app.client().usersProfileGet` |

Example success response:

```json
{
  "ok": true,
  "profile": {
    "title": "Head of Coffee Production",
    "phone": "",
    "skype": "",
    "real_name": "John Smith",
    "real_name_normalized": "John Smith",
    "display_name": "john",
    "display_name_normalized": "john",
    "fields": {
      "Xf0111111": {
        "value": "Barista",
        "alt": ""
      },
      "Xf0222222": {
        "value": "2022-04-11",
        "alt": ""
      },
      "Xf0333333": {
        "value": "https://example.com",
        "alt": ""
      }
    },
    "status_text": "Watching cold brew steep",
    "status_emoji": ":coffee:",
    "status_emoji_display_info": [],
    "status_expiration": 0,
    "avatar_hash": "123xyz",
    "start_date": "2022-03-21",
    "email": "johnsmith@example.com",
    "pronouns": "they/them/theirs",
    "huddle_state": "default_unset",
    "huddle_state_expiration_ts": 0,
    "first_name": "john",
    "last_name": "smith",
    "image_24": "https://.../...-24.png",
    "image_32": "https://.../...-32.png",
    "image_48": "https://.../...-48.png",
    "image_72": "https://.../...-72.png",
    "image_192": "https://.../....-192png",
    "image_512": "https://.../...-512.png"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `users.profile:read` |
| User token scopes | `users.profile:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `include_labels` | boolean | no | `false` | Adds labels for the IDs in custom profile fields. Heavily rate-limits requests, so not recommended. Example: `true`. |
| `user` | string | no | — | User whose profile to fetch. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `ratelimited` | The method is being called too often. |
| `token_revoked` | The token in use is invalid. |
| `user_not_found` | The `user` value is invalid. |

## Notes

- For frequent calls, cache labels from `team.profile.get`: `include_labels` rate-limits this method severely. Custom fields also come from `team.profile.get`.
- No `email` is returned if the admin Email Display setting is off. Reading your own profile with an `xoxp-` token also omits it without `users:read.email`.
- Default fields: `avatar_hash`, `display_name`, `display_name_normalized`, `email`, `fields`, `first_name`, `image_*`, `last_name`, `phone`, `pronouns`, `real_name`, `real_name_normalized`, `skype` (always empty), `start_date`, `status_emoji`, `status_expiration`, `status_text`, `team`, `title`.
- `display_name` can change at any time; identify users by `id` with `team_id`. The `*_normalized` variants strip non-Latin characters.
- `status_text` is at most 100 characters; `status_expiration` of `0` or omitted never expires. `start_date` needs Slack Atlas.
- Bot users may have `always_active`, which marks activity that overrides normal presence rules.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
