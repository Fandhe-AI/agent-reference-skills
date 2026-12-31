---
source: https://docs.slack.dev/reference/methods/slackLists.items.delete
---

# slackLists.items.delete

Removes one item from a List.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.items.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.items.delete` |
| JavaScript (Bolt) | `app.client.slackLists.items.delete` |
| Python (Bolt) | `app.client.slackLists_items_delete` |
| Java (Bolt) | `app.client().slackListsItemsDelete` |

Example success response:

```json
{
  "ok": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `lists:write` |
| User token scopes | `lists:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `list_id` | string | yes | — | ID of the List that holds the item. Example: `F12345678`. |
| `id` | string | yes | — | ID of the item to remove. Example: `Rec1234567`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `list_not_found` | No such List was found. |
| `permission_denied` | The user is not permitted; for instance, frontline members cannot delete List items. |
| `record_not_found` | No such record exists in the List. |
| `restricted_action` | An admin has barred the caller from editing lists; this is returned only for lists the caller can see. |
| `team_not_found` | The team could not be located. |
| `user_not_found` | The user cannot be located. |

## Notes

- Lists require a paid Slack plan.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
