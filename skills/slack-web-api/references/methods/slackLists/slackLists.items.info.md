---
source: https://docs.slack.dev/reference/methods/slackLists.items.info
---

# slackLists.items.info

Fetches a single row of a List.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.items.info
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.items.info` |
| JavaScript (Bolt) | `app.client.slackLists.items.info` |
| Python (Bolt) | `app.client.slackLists_items_info` |
| Java (Bolt) | `app.client().slackListsItemsInfo` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `lists:read` |
| User token scopes | `lists:read` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `list_id` | string | yes | — | The List's ID. Example: `F1234567`. |
| `id` | string | yes | — | ID of the row to fetch. Example: `Rec014K005UQJ`. |
| `include_is_subscribed` | boolean | no | `false` | When `true`, the row includes `is_subscribed` data. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `list_not_found` | No such List was found. |
| `record_deleted` | The record was deleted. |
| `record_not_found` | No such record exists in the List. |
| `team_not_found` | The team could not be located. |
| `user_not_found` | The user cannot be located. |

## Notes

- Lists require a paid Slack plan.
- The returned item uses the item object format from the Lists guide.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
