---
source: https://docs.slack.dev/reference/methods/workflows.triggers.permissions.list
---

# workflows.triggers.permissions.list

Returns a trigger's permission type and, when applicable, the entities with access.

## Signature / Usage

```http
POST https://slack.com/api/workflows.triggers.permissions.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api workflows.triggers.permissions.list` |
| JavaScript (Bolt) | `app.client.workflows.triggers.permissions.list` |
| Python (Bolt) | `app.client.workflows_triggers_permissions_list` |
| Java (Bolt) | `app.client().workflowsTriggersPermissionsList` |

Example success response:

```json
{
  "ok": true,
  "permission_type": "app_collaborators",
  "user_ids": [
    "U01565LTEBD"
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `triggers:read` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `trigger_id` | string | yes | — | Encoded trigger ID. Example: `Ft0000000001`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `trigger_not_found` | The trigger does not exist. |
| `unknown_method` | No such API method. |

## Notes

- The text ties the entity list to type `named_entities`, although the example response has `user_ids` with type `app_collaborators`.
- Meant for Deno Slack SDK apps, authorized through the Slack CLI. The usage text says the required user token scope cannot be added in app settings, although the page lists the scope as a bot token scope.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
