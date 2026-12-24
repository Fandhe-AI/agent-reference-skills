---
source: https://firebase.google.com/docs/rules/insecure-rules
---

# Avoid insecure rules

Common vulnerabilities across products, with fixes. Cloud Firestore specifics are in [Fix insecure Security Rules](../firestore/security-insecure-rules.md).

## Signature / Usage

### Open access (not recommended)

Anyone who guesses the project ID can read, modify or delete data.

```json
{
  // Allow read/write access to all users under any conditions
  // Warning: **NEVER** use this ruleset in production; it allows
  // anyone to overwrite your entire database.

  "rules": {
    ".read": true,
    ".write": true
  }
}
```

```
// Anyone can read or write to the bucket, even non-users of your app.
// Because it is shared with App Engine, this will also make
// files uploaded using App Engine public.
// Warning: This rule makes every file in your Cloud Storage bucket accessible to any user.
// Apply caution before using it in production, since it means anyone
// can overwrite all your files.

service firebase.storage {
  match /b/{bucket}/o {
    match /{allPaths=**} {
      allow read, write;
    }
  }
}
```

### Any signed-in user (not recommended)

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /some_collection/{document} {
      allow read, write: if request.auth.uid != null;
    }
  }
}
```

```json
{
  "rules": {
    ".read": "auth.uid !== null",
    ".write": "auth.uid !== null"
  }
}
```

```
// Only authenticated users can read or write to the bucket
service firebase.storage {
  match /b/{bucket}/o {
    match /{allPaths=**} {
      allow read, write: if request.auth != null;
    }
  }
}
```

### Fix: Cloud Firestore owner-only writes

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Allow only authenticated content owners access
    match /some_collection/{document} {
      // Allow reads and deletion if the current user owns the existing document
      allow read, delete: if request.auth.uid == resource.data.author_uid;
      // Allow creation if the current user owns the new document
      allow create: if request.auth.uid == request.resource.data.author_uid;
      // Allow updates by the owner, and prevent change of ownership
      allow update: if request.auth.uid == request.resource.data.author_uid
                    && request.auth.uid == resource.data.author_uid;

    }
  }
}
```

### Fix: Realtime Database

Content owner only:

```json
{
  "rules": {
    "some_path": {
      "$uid": {
        // Allow only authenticated content owners access to their data
        ".read": "auth !== null && auth.uid === $uid",
        ".write": "auth !== null && auth.uid === $uid"
      }
    }
  }
}
```

### Fix: Cloud Storage

Adapted (not in the official docs): the group-based `match` statement is nested in a `service firebase.storage` block and `match /b/{bucket}/o`.

```
// Allow reads if the group ID in your token matches the file metadata `owner` property
// Allow writes if the group ID is in the user's custom token
service firebase.storage {
  match /b/{bucket}/o {
    match /files/{groupId}/{fileName} {
      allow read: if resource.metadata.owner == request.auth.token.groupId;
      allow write: if request.auth.token.groupId == groupId;
    }
  }
}
```

Mixed public and private:

```
service firebase.storage {
  match /b/{bucket}/o {
    // Files look like: "user/<UID>/file.txt"
    match /user/{userId}/{fileName} {
      allow read;
      allow write: if request.auth.uid == userId;
    }
  }
}
```

### Realtime Database inherited rules (not recommended)

```json
{
  "rules": {
     "foo": {
        // allows read to /foo/*
        ".read": "data.child('baz').val() === true",
        "bar": {
          /* ignored, since read was allowed already */
          ".read": false
        }
     }
  }
}
```

### Closed access

```json
{
  "rules": {
    ".read": false,
    ".write": false
  }
}
```

```
// Access to files through Cloud Storage is completely disallowed.
// Files may still be accessible through App Engine or Google Cloud Storage APIs.

service firebase.storage {
  match /b/{bucket}/o {
    match /{allPaths=**} {
      allow read, write: if false;
    }
  }
}
```

## Options / Props

| Mistake | Fix |
| --- | --- |
| Open access | Rules that follow your data hierarchy, for example per-user ownership |
| Only checking `auth != null` | Further conditions on authentication properties or data |
| Refining access on a child path (Realtime Database) | Grant broadly at parents only what every child allows; add privileges at children |

## Notes

- The official "mixed public and private access" rule `allow write: if request.auth.uid == request.resource.data.author_uid` lets a user overwrite another user's document and is not shown; use separate `create`, `update` and `delete` conditions, as in [the Firestore page](../firestore/security-insecure-rules.md).
- The official Realtime Database "path-delineated" and "mixed public and private" examples use a `"some_path/$uid"` key and are not shown; see the nested form in [Basic rules](./basics.md).
- Adapted: the official group-based Storage example is a bare `match` block; Storage rules are declared in `service firebase.storage` under `match /b/{bucket}/o`.
- The Admin SDKs and Cloud Functions can still access a database that is closed to clients.
- Storage files may remain accessible through App Engine or Cloud Storage APIs even when rules deny all.
- Cloud Storage buckets shared with App Engine make uploaded files public under open rules.
- `get()` / `exists()` in Cloud Firestore rules are billed reads.
- The Realtime Database rules examples keep the `//` comments as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. With version 2, a recursive wildcard also matches zero path items. In Cloud Storage, only version 2 lets `allow read` include `list`.
- Source: https://firebase.google.com/docs/storage/security/core-syntax (`match /b/{bucket}/o`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/insecure-rules (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Basic rules](./basics.md)
- [Simulator](./simulator.md)
- [Unit tests](./unit-tests.md)
