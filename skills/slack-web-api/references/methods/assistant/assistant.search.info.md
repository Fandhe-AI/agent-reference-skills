---
source: https://docs.slack.dev/reference/methods/assistant.search.info
---

# assistant.search.info

Returns the search capabilities of a team.

## Signature / Usage

```http
POST https://slack.com/api/assistant.search.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api assistant.search.info` |
| JavaScript (Bolt) | `app.client.assistant.search.info` |
| Python (Bolt) | `app.client.assistant_search_info` |
| Java (Bolt) | `app.client().assistantSearchInfo` |

Example success response:

```json
{
  "ok": true,
  "is_ai_search_enabled": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `search:read.public` |
| User token scopes | `search:read.public` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token that authenticates the request. Example: `xxxx-xxxxxxxxx-xxxx`. |

## Notes

- `is_ai_search_enabled` being true means semantic search is available.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [assistant methods](./README.md)
- [Scopes](../../scopes/README.md)
