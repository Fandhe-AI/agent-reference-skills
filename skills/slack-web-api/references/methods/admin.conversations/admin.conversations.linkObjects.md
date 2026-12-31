---
source: https://docs.slack.dev/reference/methods/admin.conversations.linkObjects
---

# admin.conversations.linkObjects

Links a Salesforce record to a Slack channel.

## Signature / Usage

```http
POST https://slack.com/api/admin.conversations.linkObjects
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.conversations.linkObjects` |
| JavaScript (Bolt) | `app.client.admin.conversations.linkObjects` |
| Python (Bolt) | `app.client.admin_conversations_linkObjects` |
| Java (Bolt) | `app.client().adminConversationsLinkObjects` |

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
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel` | string | yes | — | ID of the Slack channel to link to a Salesforce record. |
| `record_id` | string | yes | — | ID of the Salesforce record; the 15 and 18 digit forms are both accepted. Example: `0019000000DmehKAAR`. |
| `salesforce_org_id` | string | yes | — | ID of the Salesforce org, in 15-digit or 18-digit form. Example: `00DGC00000024hsuWY`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `cannot_convert_default_org_wide_channel` | A default org-wide channel can't be converted. |
| `channel_already_exists` | The object is already linked to another channel. |
| `channel_conversion_incomplete` | Linking is blocked by an active channel conversion. |
| `channel_is_archived` | The channel is archived. |
| `channel_not_found` | The `channel` value is invalid. |
| `channel_not_org_wide_shared` | The channel isn't shared Org-wide. |
| `channel_shared_with_nonapproved_team` | An external team that isn't approved shares the channel. |
| `config_not_found` | The record configuration is missing. |
| `invalid_channel_type` | This type of channel cannot be linked. |
| `name_taken` | That name cannot be used to create a channel. |
| `not_allowed_for_grid_workspace` | The channel type is not permitted for this Enterprise org workspace. |
| `record_channel_already_exists` | The record is already linked to another channel. |
| `record_channel_cannot_be_externally_shared` | The channel is externally shared, so it cannot be linked. |
| `record_not_found` | `record_id` is invalid. |
| `restricted_action` | The user has no access to perform the action. |

## Notes

- Limited to workspaces on Business+ or Enterprise plans.
- Intended for admins turning a regular channel into a Salesforce channel by tying its channel ID to a record ID.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.conversations methods](./README.md)
- [Scopes](../../scopes/README.md)
