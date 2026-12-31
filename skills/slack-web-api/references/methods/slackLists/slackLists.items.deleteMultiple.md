---
source: https://docs.slack.dev/reference/methods/slackLists.items.deleteMultiple
---

# slackLists.items.deleteMultiple

Removes several items from a List in one call.

## Signature / Usage

```http
POST https://slack.com/api/slackLists.items.deleteMultiple
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api slackLists.items.deleteMultiple` |
| JavaScript (Bolt) | `app.client.slackLists.items.deleteMultiple` |
| Python (Bolt) | `app.client.slackLists_items_deleteMultiple` |
| Java (Bolt) | `app.client().slackListsItemsDeleteMultiple` |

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
| `list_id` | string | yes | — | ID of the List that holds the items. Example: `F12345678`. |
| `ids` | array | yes | — | IDs of the items to remove. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `list_not_found` | No such List was found. |
| `permission_denied` | The user is not permitted; for instance, frontline members cannot delete List items. |
| `restricted_action` | An admin has barred the caller from editing lists; this is returned only for lists the caller can see. |
| `team_not_found` | The team could not be located. |
| `user_not_found` | The user cannot be located. |

## Notes

- Lists require a paid Slack plan.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [slackLists methods](./README.md)
- [Scopes](../../scopes/README.md)
