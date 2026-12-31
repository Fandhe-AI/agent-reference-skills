---
source: https://docs.slack.dev/reference/methods/admin.barriers.delete
---

# admin.barriers.delete

Deletes an existing information barrier.

## Signature / Usage

```http
POST https://slack.com/api/admin.barriers.delete
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.barriers.delete` |
| JavaScript (Bolt) | `app.client.admin.barriers.delete` |
| Python (Bolt) | `app.client.admin_barriers_delete` |
| Java (Bolt) | `app.client().adminBarriersDelete` |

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
| Bot token scopes | — |
| User token scopes | `admin.barriers:write` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `barrier_id` | — | yes | — | ID of the barrier to delete. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `barrier_not_found` | The barrier to be deleted wasn't found. |
| `feature_not_enabled` | Information barriers are not enabled; contact your CSM. |
| `not_an_admin` | An org admin token is required; this one is not associated with one. |

## Notes

- Success returns HTTP `200 OK`.
- An error is returned if information barriers are not enabled; contact your CSM.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.barriers methods](./README.md)
- [Scopes](../../scopes/README.md)
