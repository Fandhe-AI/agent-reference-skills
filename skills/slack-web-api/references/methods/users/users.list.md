---
source: https://docs.slack.dev/reference/methods/users.list
---

# users.list

Lists all users in a workspace.

## Signature / Usage

```http
GET https://slack.com/api/users.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.list` |
| JavaScript (Bolt) | `app.client.users.list` |
| Python (Bolt) | `app.client.users_list` |
| Java (Bolt) | `app.client().usersList` |

Example success response:

```json
{
  "ok": true,
  "members": [
    {
      "id": "W012A3CDE",
      "team_id": "T012AB3C4",
      "name": "spengler",
      "deleted": false,
      "color": "9f69e7",
      "real_name": "spengler",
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
    },
    {
      "id": "W07QCRPA4",
      "team_id": "T0G9PQBBK",
      "name": "glinda",
      "deleted": false,
      "color": "9f69e7",
      "real_name": "Glinda Southgood",
      "tz": "America/Los_Angeles",
      "tz_label": "Pacific Daylight Time",
      "tz_offset": -25200,
      "profile": {
        "avatar_hash": "8fbdd10b41c6",
        "image_24": "https://a.slack-edge.com...png",
        "image_32": "https://a.slack-edge.com...png",
        "image_48": "https://a.slack-edge.com...png",
        "image_72": "https://a.slack-edge.com...png",
        "image_192": "https://a.slack-edge.com...png",
        "image_512": "https://a.slack-edge.com...png",
        "image_1024": "https://a.slack-edge.com...png",
        "image_original": "https://a.slack-edge.com...png",
        "first_name": "Glinda",
        "last_name": "Southgood",
        "title": "Glinda the Good",
        "phone": "",
        "skype": "",
        "real_name": "Glinda Southgood",
        "real_name_normalized": "Glinda Southgood",
        "display_name": "Glinda the Fairly Good",
        "display_name_normalized": "Glinda the Fairly Good",
        "email": "glenda@south.oz.coven"
      },
      "is_admin": true,
      "is_owner": false,
      "is_primary_owner": false,
      "is_restricted": false,
      "is_ultra_restricted": false,
      "is_bot": false,
      "updated": 1480527098,
      "has_2fa": false
    }
  ],
  "cache_ts": 1498777272,
  "response_metadata": {
    "next_cursor": "dXNlcjpVMEc5V0ZYTlo="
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
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `cursor` | string | no | — | Pagination cursor: pass the `next_cursor` from an earlier response's `response_metadata`; omit for the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `include_locale` | boolean | no | — | `true` returns users' locales; default `false`. |
| `limit` | number | no | — | Maximum items per response; fewer may come back before the list ends. Without it Slack tries to return everything, which for large sets can fail with `limit_required` or HTTP 500. Example: `20`. |
| `team_id` | string | no | — | Encoded ID of the team whose users are listed; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `limit_required` | Large teams must pass a limit. |
| `missing_argument` | A required argument was omitted. |

## Notes

- Invited and deactivated (deleted) users are included.
- User objects are paginated and unordered.
- The `email` field requires `users:read.email`; `users:read` alone is not enough. Apps created after January 4th, 2017 must request both scopes together during OAuth installation.
- Getting workspace presence through this method is deprecated; use `users.getPresence` or presence subscriptions.
- `team_id` applies to org-level tokens only; with a workspace-level token it is ignored.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
