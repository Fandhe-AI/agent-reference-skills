---
source: https://docs.slack.dev/messaging/message-metadata
---

# Message metadata

Structured `event_type` plus `event_payload` attached to a message for apps and Slack to consume.

## Signature / Usage

```http
POST https://slack.com/api/chat.postMessage
Content-Type: application/json; charset=utf-8
Authorization: Bearer xoxb-your-token

{
  "channel": "C0123456789",
  "text": "Your deployment to production is ready for approval.",
  "metadata": {
    "event_type": "approval",
    "event_payload": {
      "approval_type": "action",
      "title": "Approve deployment to production",
      "source": {
        "ref_id": "deploy-7842"
      },
      "urgency": "high",
      "approvers": ["U0123456789"]
    }
  }
}
```

Optional schema validation in the manifest:

```json
{
  "settings": {
    "org_deploy_enabled": true
  },
  "events": {
    "ticket_created": {
      "title": "Ticket created",
      "type": "object",
      "properties": {
        "ticket_id": { "type": "string" },
        "priority": { "type": "string" },
        "assignee": { "type": "slack#/types/user_id" }
      },
      "required": ["ticket_id"]
    }
  }
}
```

Read it back:

```http
GET https://slack.com/api/conversations.history?channel=C0123456789&include_all_metadata=true
```

Subscribe to other apps' events (manifest key `settings.event_subscriptions.metadata_subscriptions`):

```json
{
"metadata_subscriptions": [
    {
    "app_id": "*",
    "event_type": "notification"
    },
    {
    "app_id": "*",
    "event_type": "approval"
    }
]
}
```

## Options / Props

`notification` payload (alert, no decision needed):

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `notification_type` | Enum | Yes | `info`, `warning`, `error`, `success` |
| `title` | String | No | Max 150 characters |
| `source.ref_id` | String | No | External ID |
| `source.ref_url` | String | No | Deep link |
| `urgency` | Enum | No | `low`, `normal`, `high`, `critical` |
| `category` | Enum | No | `status_update`, `alert`, `reminder`, `task_complete`, `agent_update` |
| `expires_at` | Integer | No | Unix timestamp |
| `context` | Object | No | Freeform pairs |

`approval` payload (human decision):

| Field | Type | Required | Values |
| --- | --- | --- | --- |
| `approval_type` | Enum | Yes | `action`, `access`, `resource`, `expense`, `tool_use` |
| `title` | String | Yes | Max 150 characters |
| `source.ref_id`, `source.ref_url` | String | No | External ID and link |
| `urgency` | Enum | No | `low`, `normal`, `high`, `critical` |
| `approvers` | Array of strings | No | User IDs; empty means anyone in the conversation |
| `expires_at` | Integer | No | Auto-expiry time |
| `options.approve_label`, `options.deny_label` | String | No | Max 24; defaults `Approve`, `Deny` |
| `context` | Object | No | Freeform pairs |

Events (scope [`message_metadata:read`](https://docs.slack.dev/reference/scopes/metadata.message.read)):

| Event | When |
| --- | --- |
| `message_metadata_posted` | Metadata posted |
| `message_metadata_updated` | Metadata updated |
| `message_metadata_deleted` | Metadata deleted |

## Notes

- `event_type` allows letters, numbers, underscores and hyphens only; invalid values are ignored with an `invalid_metadata_schema` warning.
- Registering types is not required. Declaring `events` needs org-wide deployment, otherwise the manifest is rejected. A payload that fails its schema is warned about and ignored.
- `metadata_subscriptions` entries take `app_id` and `event_type`; one of the two, not both, may be `*`. Avoid wildcards unless necessary.
- A single `actions` block plus approval metadata surfaces approve/deny buttons in the Activity feed.
- Guidance: add metadata to agent messages, keep titles short, reserve `critical`, set `source.ref_id` and `expires_at`.
- Source inconsistency: the approval heading names the event type `slack_approval`, while the schema and every example use `approval`.
- Source inconsistency: the scope is written `message_metadata:read` but its link slug is `metadata.message.read`.

## Related

- [Designing metadata event schema](./metadata-schema-design.md)
- [Sending messages](./sending-messages.md)
