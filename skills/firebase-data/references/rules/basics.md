---
source: https://firebase.google.com/docs/rules/basics
---

# Basic Security Rules

Common starting points: locked mode, development access, content-owner, mixed public / private and attribute-based access.

## Signature / Usage

### Locked mode (default in production)

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if false;
    }
  }
}
```

```json
{
  "rules": {
    ".read": false,
    ".write": false
  }
}
```

```
service firebase.storage {
  match /b/{bucket}/o {
    match /{allPaths=**} {
      allow read, write: if false;
    }
  }
}
```

### Any signed-in user (development only, not recommended)

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /some_collection/{document} {
      allow read, write: if request.auth != null;
    }
  }
}
```

Update these rules before deploying to production.

### Content owner only

For Cloud Firestore, see the owner-only rules in [Fix insecure Security Rules](../firestore/security-insecure-rules.md).

Realtime Database:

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

Cloud Storage:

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

### Public read, owner write

Adapted (not in the official docs): the missing `;` is added after `allow read: if true`.

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Allow public read access, but only content owners can write
    match /some_collection/{document} {
      // Allow public reads
      allow read: if true;
      // Allow creation if the current user owns the new document
      allow create: if request.auth.uid == request.resource.data.author_uid;
      // Allow updates by the owner, and prevent change of ownership
      allow update: if request.auth.uid == request.resource.data.author_uid
                    && request.auth.uid == resource.data.author_uid;
      // Allow deletion if the current user owns the existing document
      allow delete: if request.auth.uid == resource.data.author_uid;
    }
  }
}
```

```json
{
// Allow anyone to read data, but only authenticated content owners can
// make changes to their data

  "rules": {
    "some_path": {
      "$uid": {
        ".read": true,
        // or ".read": "auth.uid !== null" for only authenticated users
        ".write": "auth.uid === $uid"
      }
    }
  }
}
```

### Roles stored in the database (billed reads)

Adapted (not in the official docs): the `allow` statements outside a document path are removed and the missing `;` is added.

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Alterntatively, for role-based access, assign specific roles to users
    match /some_collection/{document} {
     allow read: if get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == "Reader";
     allow write: if get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == "Writer";
   }
  }
}
```

Adapted (not in the official docs): the path variable `"${subpath}"` is changed to `"$subpath"`.

```json
{
  "rules": {
    "some_path": {
      "$subpath": {
        //
        ".write": "root.child('users').child(auth.uid).child('role').val() === 'admin'",
        ".read": true
      }
    }
  }
}
```

### Custom claims

```json
{
  "rules": {
    "some_path": {
      "$uid": {
        // Create a custom claim for each role or group
        // you want to use
        ".write": "auth.uid !== null && auth.token.writer === true",
        ".read": "auth.uid !== null && auth.token.reader === true"
      }
    }
  }
}
```

Adapted (not in the official docs): the two `match` statements are nested in `match /b/{bucket}/o`.

```
service firebase.storage {
  // Allow reads if the group ID in your token matches the file metadata's `owner` property
  // Allow writes if the group ID is in the user's custom token
  match /b/{bucket}/o {
    match /files/{groupId}/{fileName} {
      allow read: if resource.metadata.owner == request.auth.token.groupId;
      allow write: if request.auth.token.groupId == groupId;
    }
  }
}
```

### Tenancy (Identity Platform)

Adapted (not in the official docs): the unterminated `.read` string is closed and the same tenant condition as `.write` is added to it.

```json
{
  "rules": {
    "some_path": {
      "$uid": {
        // Only allow reads and writes if user belongs to a specific tenant
        ".write": "auth.uid !== null && auth.token.firebase.tenant === 'tenant2-m6tyz'",
        ".read": "auth.uid !== null && auth.token.firebase.tenant === 'tenant2-m6tyz'"
      }
    }
  }
}
```

## Options / Props

| Pattern | When it works | When it does not |
| --- | --- | --- |
| Content owner only | Data is siloed per user | Several users write or read the same data |
| Public read, owner write | Public content edited by its owner (chat, blog) | Several users edit the same data |
| Attribute / role based | Access differs by group or role | Realtime Database and Storage rules cannot call `get()` |

## Notes

- Test mode lets anyone read and write. A deployed app is public even before launch, and rules are the only barrier for direct client access.
- The default locked rules deny all users in Cloud Firestore and Realtime Database. The official page says the Cloud Storage default allows authenticated users only; check the rules the console actually created.
- Storage rules have no database `get()`, but they can call `firestore.get()` / `firestore.exists()`.
- Adapted: the official public-read example lacks the `;` after `allow read: if true`.
- Adapted: `allow` statements directly under `/databases/{database}/documents` do not match any individual document, so they are removed and the remaining statements are terminated with `;`.
- Adapted: a Realtime Database path variable is written `$name`, not `${name}`.
- The official Cloud Firestore content-owner example matches `/some_collection/{userId}/{document}`, an odd number of segments that names no document, and is not shown.
- Adapted: Cloud Storage paths are matched under `/b/{bucket}/o`.
- Multi-tenancy needs Identity Platform.
- The Realtime Database rules examples keep the `//` comments as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Adapted: the official Realtime Database tenant example leaves the `.read` string unterminated; its comment limits reads and writes to the tenant, so `.read` checks the same tenant as `.write`.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. With version 2, a recursive wildcard also matches zero path items. In Cloud Storage, only version 2 lets `allow read` include `list`.
- Source: https://firebase.google.com/docs/storage/security/rules-conditions (`firestore.get`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/security/core-syntax (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/basics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rules and Authentication](./rules-and-auth.md)
- [Insecure rules](./insecure-rules.md)
