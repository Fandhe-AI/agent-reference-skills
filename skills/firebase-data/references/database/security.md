---
source: https://firebase.google.com/docs/database/security
---

# Security Rules for Realtime Database

Rules decide who can read and write, what valid data looks like and which indexes exist. They run on the server for every request.

## Signature / Usage

Public read, no write, for one path:

```json
{
  "rules": {
    "foo": {
      ".read": true,
      ".write": false
    }
  }
}
```

Each user writes only their own node:

```json
{
  "rules": {
    "users": {
      "$uid": {
        ".write": "$uid === auth.uid"
      }
    }
  }
}
```

Validation:

```json
{
  "rules": {
    "foo": {
      ".validate": "newData.isString() && newData.val().length < 100"
    }
  }
}
```

### Steps

1. Learn the [core syntax](./security-core-syntax.md) and set up Firebase Authentication.
2. Design data and rules together, for example with a role field for each user.
3. Write rules for the basic cases: content owner only, public read with owner write, attribute-based access.
4. Try them in the Rules Playground and test them with the Local Emulator Suite.
5. Deploy with the console or the CLI, always the same one, so that updates are not overwritten.

## Options / Props

| Rule type | Purpose | Cascades |
| --- | --- | --- |
| `.read` | When data may be read | Yes |
| `.write` | When data may be written | Yes |
| `.validate` | Format, child attributes and type of valid data | No; every relevant rule must be true |
| `.indexOn` | Child to index for ordering and querying | — |

## Notes

- By default the rules allow nobody access.
- Access granted at a path applies to everything below it and cannot be revoked by a deeper rule. Cloud Firestore and Cloud Storage rules apply only at the level where they are written.
- `.validate` is evaluated only for non-null values, so it does not run on deletes.
- The console always shows the most recently deployed rules.
- Source: https://firebase.google.com/docs/database/security/get-started (steps, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/security (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rule conditions](./security-rules-conditions.md)
- [Index your data](./security-indexing-data.md)
- [Rules language](../rules/rules-language.md)
- [Test with the emulator](../rules/unit-tests.md)
