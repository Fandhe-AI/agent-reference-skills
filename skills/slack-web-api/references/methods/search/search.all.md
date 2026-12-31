---
source: https://docs.slack.dev/reference/methods/search.all
---

# search.all

Searches messages and files that match a query (legacy).

## Signature / Usage

```http
GET https://slack.com/api/search.all
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api search.all` |
| JavaScript (Bolt) | `app.client.search.all` |
| Python (Bolt) | `app.client.search_all` |
| Java (Bolt) | `app.client().searchAll` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `search:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `query` | string | yes | — | Search query, which may include booleans and similar operators. Example: `pickleface`. |
| `count` | integer | no | `20` | Count value used for paging. |
| `highlight` | boolean | no | — | `true` adds highlight markers around matching query terms. Example: `true`. |
| `page` | integer | no | `1` | Page number used for paging. |
| `sort` | string | no | `score` | Sort matches by `score` or `timestamp`. Example: `timestamp`. |
| `sort_dir` | string | no | `desc` | Sort direction: `asc` or `desc`. Values: `asc`, `desc`. Example: `asc`. |
| `team_id` | string | no | — | Encoded ID of the team to search. Required with an org token. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `no_query` | The query is missing. |

## Notes

- Legacy method; the Real-time Search API (`assistant.search.context`) is recommended instead.
- Results are grouped by content type, each with paging values `count` (per page), `total`, `page`, `pages` and the top matches; totals are estimates.
- Fetch further pages with `search.messages` or `search.files`, which also document the match formats.
- With a user token, the search filters set in the Slack UI affect results.
- `team_id` is used only with org-level tokens and ignored for workspace tokens.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [search methods](./README.md)
- [Scopes](../../scopes/README.md)
