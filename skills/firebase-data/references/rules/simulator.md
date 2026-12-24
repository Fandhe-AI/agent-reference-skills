---
source: https://firebase.google.com/docs/rules/simulator
---

# Rules Playground (simulator)

The Rules Playground in the Firebase console checks quickly whether a request would be allowed or denied.

## Signature / Usage

Open the console, select Realtime Database, Cloud Firestore or Storage, click Rules, then Rules Playground. Sample rules for a scenario:

```json
// These rules grant access to a node matching the authenticated
// user's ID from the Firebase auth token
{
  "rules": {
    "users": {
      "$uid": {
        ".read": "$uid === auth.uid",
        ".write": "$uid === auth.uid"
      }
    }
  }
}
```

Adapted (not in the official docs): the HTML entities around `UID` in the comment are written as angle brackets.

```
// Grants a user access to a node matching their user ID
service firebase.storage {
  match /b/{bucket}/o {
    // Files look like: "user/<UID>/file.txt"
    match /user/{userId}/{fileName} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
  }
}
```

Choose the simulation type (for example get), a path, and an authentication provider and user ID, then click Run.

## Options / Props

| Setting | Values |
| --- | --- |
| Operation | Reads or writes |
| Location | A path in the database or bucket |
| Authentication | Unauthenticated, anonymous, or a specific user ID |
| Document data | Fields the rules reference |

## Notes

- To validate behavior fully, run unit tests against the [emulators](./emulator-setup.md).
- Adapted: the official Cloud Storage sample renders `<UID>` as literal HTML entities in its comment.
- The official Cloud Firestore sample (`allow read, write` comparing `request.resource.data.author_uid`) lacks a `;` and reads `request.resource` for reads, so it is not shown.
- The Realtime Database rules examples keep the `//` comments as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line.
- Source: https://firebase.google.com/docs/rules/simulator (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started](./get-started.md)
