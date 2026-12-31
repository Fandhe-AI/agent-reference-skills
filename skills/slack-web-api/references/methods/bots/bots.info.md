---
source: https://docs.slack.dev/reference/methods/bots.info
---

# bots.info

Returns information about a bot user.

## Signature / Usage

```http
GET https://slack.com/api/bots.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api bots.info` |
| JavaScript (Bolt) | `app.client.bots.info` |
| Python (Bolt) | `app.client.bots_info` |
| Java (Bolt) | `app.client().botsInfo` |

Example success response:

```json
{
  "ok": true,
  "bot": {
    "id": "B123456",
    "deleted": false,
    "name": "beforebot",
    "updated": 1449272004,
    "app_id": "A123456",
    "user_id": "U123456",
    "icons": {
      "image_36": "https://...",
      "image_48": "https://...",
      "image_72": "https://..."
    }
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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `bot` | string | no | — | Bot to get information about. Example: `B12345678`. |
| `team_id` | string | no | — | Encoded team or enterprise ID where the bot exists; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bot_not_found` | The `bot` value is invalid. |
| `bots_not_found` | One or more values in `bots` were invalid. |
| `missing_argument` | A required argument was omitted. |
| `team_not_found` | The `team_id` value is invalid. |

## Notes

- Pass `bot` (the `bot_id`, unique per workspace) to get actual bot details; it appears in `bot_message` events and `conversations.history` responses.
- Use `app_id` to tell whether a bot belongs to your app. A bot tied to a bot user also has `user_id`, usable with `users.info`.
- `team_id` matters only for org-level tokens and is ignored for workspace tokens.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [bots methods](./README.md)
- [Scopes](../../scopes/README.md)
