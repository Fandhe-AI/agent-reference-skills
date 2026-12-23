---
source: https://firebase.google.com/docs/reference/rules/rules.firestore
---

# cloud.firestore variables and functions

Variables and functions available inside `service cloud.firestore { ... }`. Use them without a prefix: `get()`, not `firestore.get()`.

## Signature / Usage

Adapted (not in the official docs): the missing semicolon after the condition is added.

```
// Check if another document exists
allow write: if exists(/databases/$(database)/documents/things/other);
```

```
// Get the 'thing1' document from the 'things' collection
get(/databases/$(database)/documents/things/thing1)
```

Adapted (not in the official docs): the missing semicolon after the condition is added.

```
// Limit documents per request to 50
allow list: if request.query.limit <= 50;
```

```
// Make sure that 'myServerTimestampField' was set using a
// server-side timestamp.
request.time == request.resource.data.myServerTimestampField
```

```
// Check 'name' field from the document
resource.data.name == 'John Doe'
```

```
resource['__name__'] ==
  /databases/(default)/documents/collection/$(resource.id)
```

## Options / Props

### Functions

| Function | Returns | Description |
| --- | --- | --- |
| `exists(path)` | Boolean | The document exists |
| `existsAfter(path)` | Boolean | The document exists if the request succeeds |
| `get(path)` | Resource | The document, or null |
| `getAfter(path)` | Resource | The document as if the request had succeeded; for batched writes and transactions |

### `request`

| Property | Type | Description |
| --- | --- | --- |
| `auth` | Map | `uid` and `token` |
| `method` | String | `get`, `list`, `create`, `update`, `delete` |
| `path` | Path | Affected resource |
| `query` | Map | `limit`, `offset`, `orderBy` |
| `resource` | Resource | New value, on writes only |
| `time` | Timestamp | Time when the service received the request |

### `request.auth.token`

| Field | Description |
| --- | --- |
| `email`, `email_verified` | Address, and whether the user confirmed access to it |
| `phone_number`, `name` | If present |
| `sub` | Firebase UID |
| `firebase.identities` | Map of the identities, with keys such as `email`, `phone`, `google.com` |
| `firebase.sign_in_provider` | `custom`, `password`, `phone`, `anonymous`, `google.com`, `facebook.com`, `github.com`, `twitter.com` |
| `firebase.tenant` | Tenant ID, if present |

### `resource`

| Property | Type | Description |
| --- | --- | --- |
| `data` | Map | Fields of the document |
| `id` | String | Document ID |
| `__name__` | Path | Full name of the document |

## Notes

- `request.auth` is null for a request without a user. Check `request.auth != null` first.
- The Pipelines query API does not support the `request.query` properties.
- For writes with server timestamps, `request.time` is equal to the server timestamp.
- `exists()`, `get()` and `getAfter()` read documents, which you pay for, and the number of calls per request is limited. See [Pricing](../firestore/pricing.md) and [Rules behavior](../rules/rules-behavior.md).
- The conditions of the first examples are not enough for user data, because they do not check who sends the request.
- The rules examples are excerpts. Nest them under `service cloud.firestore` and `match /databases/{database}/documents`, in a file that starts with `rules_version = '2';`. They do not need a version 2 feature.
- Source: https://firebase.google.com/docs/reference/rules/rules.firestore.Request (request, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.firestore.Resource (resource, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.firestore (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Path](./path.md)
- [Map](./map.md)
- [Rules and Authentication](../rules/rules-and-auth.md)
