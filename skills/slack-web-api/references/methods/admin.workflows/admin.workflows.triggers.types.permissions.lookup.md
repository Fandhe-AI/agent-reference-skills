---
source: https://docs.slack.dev/reference/methods/admin.workflows.triggers.types.permissions.lookup
---

# admin.workflows.triggers.types.permissions.lookup

Returns who is permitted to use each of the given trigger types.

## Signature / Usage

```http
POST https://slack.com/api/admin.workflows.triggers.types.permissions.lookup
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.workflows.triggers.types.permissions.lookup` |
| JavaScript (Bolt) | `app.client.admin.workflows.triggers.types.permissions.lookup` |
| Python (Bolt) | `app.client.admin_workflows_triggers_types_permissions_lookup` |
| Java (Bolt) | `app.client().adminWorkflowsTriggersTypesPermissionsLookup` |

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `client` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `trigger_type_ids` | array | yes | — | Trigger type IDs to look up; minimum `1`, maximum `1000`. Example: `['FTT01', 'FTT02', 'FTT03']`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `restricted_action` | The actor cannot view this resource's permissions. |
| `trigger_type_id_not_found` | The supplied trigger type ID(s) do not correspond to valid trigger types. |

### Warnings

| Code | Meaning |
| --- | --- |
| `one_or_more_trigger_type_ids_not_found` | Some of the IDs do not correspond to a valid trigger type. |

## Notes

- The shape of `output.properties.permissions` depends on a toggle. Off (default, legacy): each trigger type object has a required `permission` plus conditional `user_ids`, `team_ids` and `org_ids`.
- With the toggle on, each trigger type object has a required `permissions` array whose items carry `type`, `permission` and the same conditional ID arrays.
- `type` is one of `trigger_type` (trigger access), `private_channel_access` (private channels) or `private_channel_message_access` (message text in private channels).
- `permission` is `everyone`, `named_entities` or `no_one`. For `named_entities`, at least one of the three ID arrays (in that item, when granular) must be present and non-empty. `org_ids` holds enterprise IDs.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
