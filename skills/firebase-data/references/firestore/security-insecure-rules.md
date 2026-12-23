---
source: https://firebase.google.com/docs/firestore/security/insecure-rules
---

# Fix insecure Security Rules

Default rules for a console-created instance deny all access. Loosening them for development must be undone before production. The [Firestore emulator](./security-test-rules-emulator.md) helps test changes.

## Signature / Usage

### Open access (not recommended)

Anyone who guesses the project ID can read, modify or delete the data. Never deploy this.

```
// Allow read/write access to all users under any conditions
// Warning: **NEVER** use this rule set in production; it allows
// anyone to overwrite your entire database.

service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if true;
    }
  }
}
```

Fix: restrict by data hierarchy, for example content owner only.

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

Or public read with owner-only writes:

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

### Access for any authenticated user (not recommended)

Any signed-in user gets read and write access.

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /some_collection/{document} {
      allow read, write: if request.auth != null;
    }
  }
}
```

Fix: add conditions, for example role-based access (`get` / `exists` in rules are billed as reads).

Adapted (not in the official docs): the missing `;` is added after both `allow` statements.

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Assign roles to all users and refine access based on user roles
    match /some_collection/{document} {
     allow read: if request.auth != null && get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == "Reader";
     allow write: if request.auth != null && get(/databases/$(database)/documents/users/$(request.auth.uid)).data.role == "Writer";

     // Note: Checking for roles in your database using `get` (as in the code
     // above) or `exists` carry standard charges for read operations.
    }
  }
}
```

Attribute-based access:

Adapted (not in the official docs): `allow read: true;` is changed to `allow read: if true;`.

```
// Give each user in your database a particular attribute
// and set it to true/false
// Then, use that attribute to grant access to subsets of data
// For example, an "admin" attribute set
// to "true" grants write access to data

service cloud.firestore {
  match /databases/{database}/documents {
    match /collection/{document} {
      allow write: if get(/databases/$(database)/documents/users/$(request.auth.uid)).data.admin == true;
      allow read: if true;
    }
  }
}
```

### Unverified email addresses

Any user can sign up with an arbitrary email, so a domain check alone is unsafe (not recommended):

Adapted (not in the official docs): `request.auth.email.endsWith(...)` is changed to `request.auth.token.email.matches(...)`, and the missing `;` is added.

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Allow access based on email domain
    match /some_collection/{document} {
     allow read: if request.auth != null
                 && request.auth.token.email.matches('.*@example[.]com');
    }
  }
}
```

Fix: require a verified email.

Adapted (not in the official docs): `request.auth.email_verified` and `request.auth.email` are changed to `request.auth.token.*`, `endsWith(...)` is changed to `matches(...)`, and the missing `;` is added.

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Allow access based on email domain
    match /some_collection/{document} {
     allow read: if request.auth != null
                 && request.auth.token.email_verified
                 && request.auth.token.email.matches('.*@example[.]com');
    }
  }
}
```

### Closed access

Use for server-only backends:

```
// Deny read/write access to all users under any conditions
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if false;
    }
  }
}
```

## Options / Props

| Tool | Use |
| --- | --- |
| Firestore emulator | Automated local unit tests before deploying |
| Rules Playground (console, Rules tab) | Simulate reads / writes at a location with an authentication state and document data |

## Notes

- Adapted: `allow read: true;` lacks `if`; the documented form is `allow <methods> : if <condition>`.
- Adapted: `request.auth.email` / `email_verified` are not request fields; they are claims under `request.auth.token` (Rules reference for `rules.firestore.Request`).
- Adapted: the Rules reference for `rules.String` lists no `endsWith` method; `matches()` tests the whole string against an RE2 expression.
- **The Admin SDKs and Cloud Functions bypass Security Rules** and can still access the database when rules deny clients.
- Confirm that you really want every signed-in user to have access whenever a rule only checks `request.auth != null`.
- Adapted: several official examples omit the `;` that ends an `allow` statement. It is added here, as in the other official Rules examples, so that the rules can be deployed.
- Rules conditions, query rules and IAM for server access are covered by the `gcp-databases-nosql` skill; see also the official [rules conditions](https://firebase.google.com/docs/firestore/security/rules-conditions) page.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. With version 2, a recursive wildcard also matches zero path items.
- Source: https://firebase.google.com/docs/firestore/security/insecure-rules (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Test rules with the emulator](./security-test-rules-emulator.md)
