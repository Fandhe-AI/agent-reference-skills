---
source: https://docs.slack.dev/reference/methods/workflows.triggers.permissions.add
---

# workflows.triggers.permissions.add

Grants access to run a trigger whose permission type is `named_entities`.

## Signature / Usage

```http
POST https://slack.com/api/workflows.triggers.permissions.add
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api workflows.triggers.permissions.add` |
| JavaScript (Bolt) | `app.client.workflows.triggers.permissions.add` |
| Python (Bolt) | `app.client.workflows_triggers_permissions_add` |
| Java (Bolt) | `app.client().workflowsTriggersPermissionsAdd` |

Example success response:

```json
{
  "ok": true,
  "permission_type": "named_entities",
  "user_ids": [
    "U014KLZE350",
    "U01565LTEBD"
  ],
  "channel_ids": [
    "C014LMDP71R"
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `triggers:write` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `trigger_id` | string | yes | — | Encoded trigger ID. Example: `Ft0000000001`. |
| `user_ids` | array | no | — | Encoded IDs of the users. Example: `U0000000001,U0000000002`. |
| `channel_ids` | array | no | — | Encoded channel IDs, as a list. Example: `C0000000001,C0000000002`. |
| `team_ids` | array | no | — | Encoded workspace IDs, as a list. Example: `T0000000001,T0000000002`. |
| `org_ids` | array | no | — | Encoded organization IDs, as a list. Example: `E00000001,E00000002`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access permissions on this resource. |
| `channel_not_found` | Some of the listed channels couldn't be found. |
| `connected_org_denied` | The workspace admin forbids naming connected organizations as `named_entities`. |
| `connected_team_denied` | The workspace admin forbids naming connected teams as `named_entities`. |
| `connected_user_denied` | The workspace admin forbids naming connected users as `named_entities`. |
| `invalid_permission_type` | For this trigger, set `permission_type` to `named_entities` before adding users. |
| `no_valid_named_entities` | Not one of the given named entities was valid. |
| `org_not_connected` | One or more listed organizations are not connected. |
| `org_not_found` | Some of the listed organizations were not found. |
| `shared_channel_denied` | The workspace admin does not permit shared channels as `named_entities`. |
| `team_not_connected` | At least one listed team is not connected by org. |
| `team_not_found` | Some listed teams could not be located. |
| `too_many_named_entities` | The trigger permissions setting received too many named entities. |
| `trigger_not_found` | The trigger does not exist. |
| `unknown_method` | No such API method. |
| `user_not_found` | Some listed users were not found. |

## Notes

- Access can go to specific users or to everyone in a channel, workspace or org.
- Meant for Deno Slack SDK apps, authorized through the Slack CLI. The usage text says the required user token scope cannot be added in app settings, although the page lists the scope as a bot token scope.
- The response gives the permission type and, where applicable, the entities with access.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [workflows methods](./README.md)
- [Scopes](../../scopes/README.md)
