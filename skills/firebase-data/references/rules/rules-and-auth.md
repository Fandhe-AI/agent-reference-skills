---
source: https://firebase.google.com/docs/rules/rules-and-auth
---

# Security Rules and Authentication

Combine Firebase Authentication with rules for user-based and role-based access.

## Signature / Usage

### Match the requesting user

Cloud Firestore:

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Make sure the uid of the requesting user matches name of the user
    // document. The wildcard expression {userId} makes the userId variable
    // available in rules.
    match /users/{userId} {
      allow read, write: if request.auth != null && request.auth.uid == userId;
    }
  }
}
```

Realtime Database:

```json
{
  "rules": {
    "users": {
      "$userId": {
        // grants write access to the owner of this user account
        // whose uid must exactly match the key ($userId)
        ".write": "$userId === auth.uid"
      }
    }
  }
}
```

Cloud Storage:

Adapted (not in the official docs): the `match` statement is nested in `match /b/{bucket}/o`.

```
service firebase.storage {
  match /b/{bucket}/o {
    // Only a user can upload their file, but anyone can view it
    match /users/{userId}/{fileName} {
      allow read;
      allow write: if request.auth != null && request.auth.uid == userId;
    }
  }
}
```

### Custom user information

A field in the user's document (billed as a read):

Adapted (not in the official docs): the stray `:` is removed, the two statements are written as `allow` statements on a document path, and `(database)` is changed to `$(database)`.

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /some_collection/{document} {
      // Remember that, in Cloud Firestore, reads embedded in your rules are billed operations
      allow write: if request.auth != null && get(/databases/$(database)/documents/users/$(request.auth.uid)).data.admin == true;
      allow read: if request.auth != null;
    }
  }
}
```

A custom claim in the token:

Adapted (not in the official docs): the `allow` statements outside a document path are removed.

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Alterntatively, for role-based access, assign specific roles to users
    match /some_collection/{document} {
     allow read: if request.auth.token.reader == "true";
     allow write: if request.auth.token.writer == "true";
   }
  }
}
```

Realtime Database:

```json
{
  "rules": {
    "some_path": {
      "$sub_path": {
      // Create a custom claim for the admin role
      ".write": "auth.uid !== null && auth.token.writer === true",
      ".read": "auth.uid !== null"
      }
    }
  }
}
```

Cloud Storage:

Adapted (not in the official docs): the `match` statement is nested in `match /b/{bucket}/o`.

```
service firebase.storage {
  match /b/{bucket}/o {
    // Create a custom claim for the admin role
    match /files/{fileName} {
      allow read: if request.auth.uid != null;
      allow write: if request.auth.token.admin == true;
    }
  }
}
```

## Options / Props

| `auth.token` field | Description |
| --- | --- |
| `email` | Email address of the account, if present |
| `email_verified` | `true` if the user verified access to the address |
| `phone_number` | Phone number, if present |
| `name` | Display name, if set |
| `sub` | Firebase UID, unique within a project |
| `firebase.identities` | Identities by provider (`email`, `phone`, `google.com`, `facebook.com`, `github.com`, `twitter.com`) |
| `firebase.sign_in_provider` | `custom`, `password`, `phone`, `anonymous`, `google.com`, `facebook.com`, `github.com`, `twitter.com` |
| `firebase.tenant` | Tenant ID, if present |

## Notes

- `auth` has `uid` and `token`, and is `null` for a user who is not signed in.
- `auth.token` also contains any custom claims you set.
- Limit write access further than `auth != null`.
- Adapted: the official Cloud Firestore admin example puts `write:` / `read:` without `allow` in a `match` path ending in `:`, and writes `(database)` without `$`.
- Adapted: `allow` statements placed directly under `/databases/{database}/documents` match no document.
- Adapted: Cloud Storage paths are matched under `/b/{bucket}/o`.
- Custom claim values are compared by type. The official Cloud Firestore example compares `reader` / `writer` with the string `"true"`, while the Realtime Database example compares `writer` with the boolean `true` and the Cloud Storage example compares `admin` with the boolean `true`. Set each claim with the type that your rules compare.
- The Realtime Database rules examples keep the `//` comments as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. In Cloud Storage, only version 2 lets `allow read` include `list`.
- Source: https://firebase.google.com/docs/storage/security/core-syntax (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/rules-and-auth (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Basic rules](./basics.md)
- [Rules language](./rules-language.md)
