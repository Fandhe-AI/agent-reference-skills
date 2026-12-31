---
source: https://docs.slack.dev/reference/methods/admin.conversations.createForObjects
---

# admin.conversations.createForObjects

Creates a Salesforce channel for a given Salesforce object ID.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.createForObjects
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.createForObjects` |
| JavaScript (Bolt) | `app.client.admin.conversations.createForObjects` |
| Python (Bolt) | `app.client.admin_conversations_createForObjects` |
| Java (Bolt) | `app.client().adminConversationsCreateForObjects` |

Example success response:

```json
{
  "ok": true,
  "channel_id": "C12345"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.conversations:manage_objects` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Authentication token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `object_id` | string | yes | — | Object or record ID; both 15-digit and 18-digit forms are accepted. Example: `0019000000DmehKAAR`. |
| `salesforce_org_id` | string | yes | — | ID of the Salesforce org, in 15-digit or 18-digit form. Example: `00DGC00000024hsuWY`. |
| `invite_object_team` | boolean | no | `false` | Optionally adds the object's team members to the new Salesforce channel; when true, no more than 100 members are added. Example: `true`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `channel_already_exists` | The object is already linked to another channel. |
| `feature_not_enabled` | The feature is not enabled. |
| `missing_record_channel_config` | The object type does not have Record Channels enabled. |
| `record_not_found` | `salesforce_org_id` or `object_id` is invalid. |
| `restricted_action` | The user has no access to perform the action. |

## Notes

- Needs an `admin.*` scope via OAuth V2. An Enterprise admin or Owner must install the app on the whole org, not on a single workspace.
- The installing Org Admin or Owner needs the Channel Management role with access to Public and Private channels, otherwise installation fails with `not_allowed`.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
