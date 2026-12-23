---
source: https://firebase.google.com/docs/database/web/structure-data
---

# Structure data

All data is one JSON tree. Keep it flat, because reading a node also downloads all of its children. The same guidance applies to the Web SDK, the Admin SDK and the REST API.

## Signature / Usage

### Avoid nesting

```json
{
  // This is a poorly nested data architecture, because iterating the children
  // of the "chats" node to get a list of conversation titles requires
  // potentially downloading hundreds of megabytes of messages
  "chats": {
    "one": {
      "title": "Historical Tech Pioneers",
      "messages": {
        "m1": { "sender": "ghopper", "message": "Relay malfunction found. Cause: moth." },
        "m2": { ... },
        // a very long list of messages
      }
    },
    "two": { "..." }
  }
}
```

### Flatten (denormalize)

```json
{
  // Chats contains only meta info about each conversation
  // stored under the chats's unique ID
  "chats": {
    "one": {
      "title": "Historical Tech Pioneers",
      "lastMessage": "ghopper: Relay malfunction found. Cause: moth.",
      "timestamp": 1459361875666
    },
    "two": { "..." },
    "three": { "..." }
  },

  // Conversation members are easily accessible
  // and stored by chat conversation ID
  "members": {
    // we'll talk about indices like this below
    "one": {
      "ghopper": true,
      "alovelace": true,
      "eclarke": true
    },
    "two": { "..." },
    "three": { "..." }
  },

  // Messages are separate from data we may want to iterate quickly
  // but still easily paginated and queried, and organized by chat
  // conversation ID
  "messages": {
    "one": {
      "m1": {
        "name": "eclarke",
        "message": "The relay seems to be malfunctioning.",
        "timestamp": 1459361875337
      },
      "m2": { "..." },
      "m3": { "..." }
    },
    "two": { "..." },
    "three": { "..." }
  }
}
```

### Index two-way relationships

```json
// An index to track Ada's memberships
{
  "users": {
    "alovelace": {
      "name": "Ada Lovelace",
      // Index Ada's groups in her profile
      "groups": {
         // the value here doesn't matter, just that the key exists
         "techpioneers": true,
         "womentechmakers": true
      }
    },
    // ...
  },
  "groups": {
    "techpioneers": {
      "name": "Historical Tech Pioneers",
      "members": {
        "alovelace": true,
        "ghopper": true,
        "eclarke": true
      }
    },
    // ...
  }
}
```

To check a membership, read `/users/$uid/groups/$group_id` and test for `null`. Removing Ada from a group means updating both places.

## Options / Props

| Key rule | Value |
| --- | --- |
| Encoding and size | UTF-8, at most 768 bytes |
| Not allowed in keys | `.` `$` `#` `[` `]` `/` and ASCII control characters 0-31 and 127 |
| Not allowed in values | ASCII control characters |
| Nesting | Up to 32 levels |

| Interface | Generated keys |
| --- | --- |
| Web SDK, Admin SDK | `push()` |
| REST API | `POST` |

## Notes

- Granting read or write access at a node also grants it to everything below that node, which is another reason to keep data flat.
- Write the copies of duplicated data in one multi-path `update()` so they stay consistent.
- `"..."` and `{ ... }` in the examples stand for omitted data. The examples are illustrations, not files to import.
- The Web, Admin SDK and REST editions of the official page differ only in their links and in how they name key generation, so they share this page.
- The Realtime Database rules and data examples keep the `//` comments as the official page writes them. They are not strict JSON, so a JSON parser rejects them.
- Source: https://firebase.google.com/docs/database/admin/structure-data (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/structure-data (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/web/read-and-write (atomic multi-path updates, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/web/structure-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Read and write data](./web-read-and-write.md)
- [Lists of data](./web-lists-of-data.md)
- [Limits](./usage-limits.md)
