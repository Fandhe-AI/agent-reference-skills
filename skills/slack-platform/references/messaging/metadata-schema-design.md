---
source: https://docs.slack.dev/messaging/message-metadata/designing-metadata-event-schema
---

# Designing metadata event schema

Naming and typing conventions for custom metadata events.

## Signature / Usage

```json
{
    "event_type": "job_created",
    "event_payload": {
        "job_id": 12345,
        "date_created": 1623346792
    }
}
```

Manifest event referencing a custom type:

```yaml
    events:
      incident_created:
        title: Incident Created
        description: Event triggered when a new incident is created
        type: object
        required:
          - incident
        properties:
          incident:
            type: "#/types/incident"
```

## Options / Props

| Topic | Convention |
| --- | --- |
| `event_type` | Readable alphanumeric, shaped `<resource>_<past_tense_action>` |
| Property names | snake_case, start with `a-z`, then letters, digits, underscores; no articles |
| Arrays | Plural names; everything else singular, no `_items` / `_objects` suffixes |
| Booleans | Prefix `is_` or `has_`; values `true` / `false` only |
| Counts | `<singular>_count`, integer |
| Dates | `date_<past_verb>` (`date_<resource>_<past_verb>` if context is missing); integer epoch seconds |
| Future times | `<verb>_at`, e.g. `expires_at`, `send_at` |
| Intervals | `date_<noun>_start` and `date_<noun>_end` |
| Relative time | `since` / `until` (inclusive), `before` / `after` (exclusive), integer seconds |
| Enums | Singular name, uppercase string values |
| IDs | `_id` suffix |
| Latitude / longitude | ISO 6709 string, prefer `±DD.DDDD±DDD.DDDD` |
| Message timestamp | Name `message_timestamp`; send as string |
| Null | Omit unset optional fields; never null a required one |

Predefined Slack types include:

| Type |
| --- |
| `slack#/types/channel`, `slack#/types/channel_id` |
| `slack#/types/user`, `slack#/types/user_id` |
| `slack#/types/team`, `slack#/types/team_id` |
| `slack#/types/timestamp` |

## Notes

- Use double quotes for names and string values; leave non-strings unquoted.
- Prefer Slack [types](https://docs.slack.dev/reference/types) and [objects](https://docs.slack.dev/reference/objects) over your own. For external IDs define your own type (e.g. `mybusiness#/types/user_id`).
- Group data only when semantically meaningful. Nested objects without a custom type, and arrays holding objects or arrays, are not supported.
- Source inconsistency: the page also shows nested objects and arrays of objects in its recommended examples.
- Source inconsistency: one DateTime snippet uses `slack#/types/timestamps` (plural) instead of `slack#/types/timestamp`.
- The uppercase enum rule differs from the lowercase values of the standard `notification` and `approval` schemas.

## Related

- [Message metadata](./message-metadata.md)
