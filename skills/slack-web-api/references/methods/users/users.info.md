---
source: https://docs.slack.dev/reference/methods/users.info
---

# users.info

Returns the user object for a workspace member.

## Signature / Usage

```http
GET https://slack.com/api/users.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.info` |
| JavaScript (Bolt) | `app.client.users.info` |
| Python (Bolt) | `app.client.users_info` |
| Java (Bolt) | `app.client().usersInfo` |

Example success response:

```json
{
  "ok": true,
  "user": {
    "id": "W012A3CDE",
    "team_id": "T012AB3C4",
    "name": "spengler",
    "deleted": false,
    "color": "9f69e7",
    "real_name": "Egon Spengler",
    "tz": "America/Los_Angeles",
    "tz_label": "Pacific Daylight Time",
    "tz_offset": -25200,
    "profile": {
      "avatar_hash": "ge3b51ca72de",
      "status_text": "Print is dead",
      "status_emoji": ":books:",
      "real_name": "Egon Spengler",
      "display_name": "spengler",
      "real_name_normalized": "Egon Spengler",
      "display_name_normalized": "spengler",
      "email": "spengler@ghostbusters.example.com",
      "image_original": "https://.../avatar/e3b51ca72dee4ef87916ae2b9240df50.jpg",
      "image_24": "https://.../avatar/e3b51ca72dee4ef87916ae2b9240df50.jpg",
      "image_32": "https://.../avatar/e3b51ca72dee4ef87916ae2b9240df50.jpg",
      "image_48": "https://.../avatar/e3b51ca72dee4ef87916ae2b9240df50.jpg",
      "image_72": "https://.../avatar/e3b51ca72dee4ef87916ae2b9240df50.jpg",
      "image_192": "https://.../avatar/e3b51ca72dee4ef87916ae2b9240df50.jpg",
      "image_512": "https://.../avatar/e3b51ca72dee4ef87916ae2b9240df50.jpg",
      "team": "T012AB3C4"
    },
    "is_admin": true,
    "is_owner": false,
    "is_primary_owner": false,
    "is_restricted": false,
    "is_ultra_restricted": false,
    "is_bot": false,
    "updated": 1502138686,
    "is_app_user": false,
    "has_2fa": false
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `users:read` |
| User token scopes | `users:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `include_locale` | boolean | no | — | `true` returns the user's locale; default `false`. |
| `user` | string | no | — | User to look up. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `too_many_users` | The request includes too many users. |
| `user_not_found` | The `user` value is invalid. |
| `user_not_visible` | The calling user cannot see the requested user. |

## Notes

- In `profile` (`first_name`, `last_name`, `real_name`, `display_name`, `skype`, `image_*`) only `image_*` is guaranteed; unsupplied values may be missing, null or an empty string.
- User object shape varies by API and workspace context, for example for Slack Connect users.
- The `email` field requires `users:read.email`; `users:read` alone is not enough. Apps created after January 4th, 2017 must request both scopes together during OAuth installation.
- For custom profile fields use `users.profile.get`; for presence use `users.getPresence`.
- Users from a foreign workspace in a shared channel carry an `is_stranger` boolean.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
