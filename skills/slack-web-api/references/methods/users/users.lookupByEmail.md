---
source: https://docs.slack.dev/reference/methods/users.lookupByEmail
---

# users.lookupByEmail

Finds a single user by registered email address.

## Signature / Usage

```http
GET https://slack.com/api/users.lookupByEmail
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.lookupByEmail` |
| JavaScript (Bolt) | `app.client.users.lookupByEmail` |
| Python (Bolt) | `app.client.users_lookupByEmail` |
| Java (Bolt) | `app.client().usersLookupByEmail` |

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
| Bot token scopes | `users:read.email` |
| User token scopes | `users:read.email` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `email` | string | yes | — | Email address of a user in the workspace. Example: `spengler@ghostbusters.example.com`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `enterprise_is_restricted` | The enterprise-level token used is not appropriate for this method. |
| `users_not_found` | The `user` value passed is invalid. |

## Notes

- Requires `users:read.email`; apps created after January 4th, 2017 must request it explicitly during OAuth installation.
- Custom bot users cannot call it.
- Deactivated users yield `users_not_found`; find them by filtering `users.list` results.
- In `profile`, only the `image_*` fields are guaranteed; other default fields may be missing, null or empty strings.
- Use `users.profile.get` for custom profile fields.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
