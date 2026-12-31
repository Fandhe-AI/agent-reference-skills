---
source: https://docs.slack.dev/messaging/work-objects-implementation
---

# Implementing Work Objects

Send entity metadata with `chat.unfurl` or `chat.postMessage`, and answer `entity_details_requested` with `entity.presentDetails`.

## Signature / Usage

Enable **Work Object Previews** in app settings and choose entity types. Unfurl metadata:

```json
"metadata": {
    "entities": [
        {
            "app_unfurl_url": "https://example.com/document/123",
            "url": "https://example.com/document/123",
            "external_ref": { "id": "123" },
            "entity_type": "slack#/entities/file",
            "entity_payload": {},
            "is_refreshable": false
        }
    ]
}
```

Flexpane metadata drops the `entities` array and `app_unfurl_url`:

```jsonc
"metadata": {
  "entity_type": "slack#/entities/file", // entity type
  "entity_payload": {}, // entity schema
}
```

Restricted or custom error view:

```json
{
  "trigger_id": "1234567890123.1234567890123.abcdef01234567890abcdef012345689",
  "error": {
    "status": "custom_partial_view",
    "custom_title": "Access requested",
    "custom_message": ":hourglass_flowing_sand: The team is reviewing your request. For urgent needs, see [this runbook](https://example.com).",
    "message_format": "markdown"
  }
}
```

## Options / Props

| Entity field | Description |
| --- | --- |
| `app_unfurl_url` | The URL the user posted (from `link_shared`); not needed for `chat.postMessage` |
| `url` | Canonical resource URL opened on click |
| `external_ref.id` / `.type` | Stable unique ID; `type` only if the ID is not globally unique |
| `entity_type` | See [schema](./work-objects-schema.md) |
| `entity_payload` | Displayed data |
| `is_refreshable` | `false` hides refresh and stops auto refresh |

| `entity_details_requested` field | Notes |
| --- | --- |
| `user`, `trigger_id`, `user_locale` | Viewer, reply handle, IETF locale |
| `external_ref` | May be missing, e.g. from some Enterprise Search results |
| `entity_url`, `link`, `app_unfurl_url` | Entity URL, link info, exact unfurled URL |
| `channel`, `message_ts`, `thread_ts` | Absent outside a message context |

## Notes

- Set up link unfurling first; composer unfurls should be supported too. Encode `metadata` as URL-encoded (SDKs do it).
- Subscribe to the bot event `entity_details_requested` for the flexpane. Without flexpane support the unfurl content is shown there.
- Require sign-in with `user_auth_required` and `user_auth_url` on `entity.presentDetails`. `user_auth_required=true` or `error_status=restricted` yield partial views; `custom_partial_view` does so for custom errors and can include actions.
- Refresh: the unfurl footer's refresh button re-sends `link_shared`; unfurls also update after flexpane `entity.presentDetails` calls and, after a delay, block action clicks.
- `metadata_last_modified` triggers a refresh only when greater than the stored value; when the field is absent, Slack relies on `date_updated` instead.
- Flexpane content has a 10 minute TTL. After it, reopening, switching Details/Conversations tabs or refreshing sends the event again; before it only the refresh button does. A red dot marks possibly stale data.

## Related

- [Overview](./work-objects-overview.md)
- [Entity schema and types](./work-objects-schema.md)
- [Editing and actions](./work-objects-editing-actions.md)
- [Unfurling links](./unfurling-links.md)
