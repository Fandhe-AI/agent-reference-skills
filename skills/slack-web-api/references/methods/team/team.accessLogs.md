---
source: https://docs.slack.dev/reference/methods/team.accessLogs
---

# team.accessLogs

Retrieves a workspace's user access logs.

## Signature / Usage

```http
GET https://slack.com/api/team.accessLogs
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api team.accessLogs` |
| JavaScript (Bolt) | `app.client.team.accessLogs` |
| Python (Bolt) | `app.client.team_accessLogs` |
| Java (Bolt) | `app.client().teamAccessLogs` |

Example success response:

```json
{
  "ok": true,
  "logins": [
    {
      "user_id": "U45678",
      "username": "alice",
      "date_first": 1422922864,
      "date_last": 1422922864,
      "count": 1,
      "ip": "127.0.0.1",
      "user_agent": "SlackWeb Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_2) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/41.0.2272.35 Safari/537.36",
      "isp": "BigCo ISP",
      "country": "US",
      "region": "CA"
    },
    {
      "user_id": "U12345",
      "username": "white_rabbit",
      "date_first": 1422922493,
      "date_last": 1422922493,
      "count": 1,
      "ip": "127.0.0.1",
      "user_agent": "SlackWeb Mozilla/5.0 (iPhone; CPU iPhone OS 8_1_3 like Mac OS X) AppleWebKit/600.1.4 (KHTML, like Gecko) Version/8.0 Mobile/12B466 Safari/600.1.4",
      "isp": "BigCo ISP",
      "country": "US",
      "region": "CA"
    }
  ],
  "paging": {
    "count": 100,
    "total": 2,
    "page": 1,
    "pages": 1
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `before` | — | no | `now` | Inclusive end of the time range for returned logs. Besides values like the example, the official page names `now`. Example: `1457989166`. |
| `count` | string | no | `100` | Count value used for paging. |
| `page` | string | no | `1` | Page number used for paging. |
| `cursor` | string | no | — | Pagination cursor taken from the previous `response_metadata.next_cursor`. Optional to send, but paging is mandatory: without it you only get the first page. Example: `dXNlcjpVMDYxTkZUVDI=`. |
| `limit` | integer | no | — | Maximum items to return, possibly fewer even before the list ends. Setting it switches to cursor-based instead of classic pagination. Example: `20`. |
| `team_id` | string | no | — | Encoded ID of the team whose logs to fetch; required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_cursor` | The `cursor` is invalid or has stopped being valid. |
| `invalid_limit` | The `limit` value is not valid. |
| `invalid_team_id` | `team_id` is not valid in the context of this token. |
| `missing_argument` | A required argument was omitted. |
| `missing_scope` | The token has not obtained the scopes needed for this method. |
| `not_allowed_token_type` | The token type used to call the method is invalid. |
| `over_pagination_limit` | Pagination is capped at 1000 items per page and 100 pages. |
| `paid_only` | Available to paid teams only. |
| `token_revoked` | The token has been revoked. |

## Notes

- Needs a paid plan, else `paid_only`. Entries are grouped by user, IP address and user agent, covering logins and other API calls made when accessing Slack.
- Entry fields include `date_first` and `date_last` (Unix timestamps), `count`, `ip`, `user_agent`, and best-guess `isp`, `country` and `region`.
- `team_id` only applies to org-level tokens. On Enterprise Grid, a workspace ID yields only team site and 3rd-party app access; omitting it yields full org data (desktop, mobile, web).
- To go further back, set `before` to the oldest timestamp returned.
- Classic paging maxima: `count` `1000`, `page` `100`. Cursor paging (`limit` below `1000`, then `response_metadata.next_cursor`) is advised if you hit status `500` or `fatal_error`.
- For richer login events such as `user_login_failed` with auth method and account type, see the Audit Logs API.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [team methods](./README.md)
- [Scopes](../../scopes/README.md)
