---
source: https://firebase.google.com/docs/rules/rules-behavior
---

# How Security Rules behave

Rules give path-based permissions to clients that connect to the data directly. This page covers path matching, recursive wildcards and limits.

## Signature / Usage

### Matching subcollections (Cloud Firestore)

Rules apply only at the matched path, so write explicit rules for subcollections:

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /cities/{city} {
      allow read, write: if <condition>;

      // Explicitly define rules for the 'landmarks' subcollection
      match /landmarks/{landmark} {
        allow read, write: if <condition>;
      }
    }
  }
}
```

When several `match` statements match, any true condition grants access:

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Matches any document in the 'cities' collection.
    match /cities/{city} {
      allow read, write: if false;
    }

    // Matches any document in the 'cities' collection.
    match /cities/{document} {
      allow read, write: if true;
    }
  }
}
```

### Recursive wildcards

Version 1 (default) matches one or more path items; the wildcard must be last:

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Matches any document in the cities collection as well as any document
    // in a subcollection.
    match /cities/{document=**} {
      allow read, write: if <condition>;
    }
  }
}
```

Version 2 matches zero or more path items, so the parent collection is included:

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Matches any document in the cities collection as well as any document
    // in a subcollection.
    match /cities/{city}/{document=**} {
      allow read, write: if <condition>;
    }
  }
}
```

Collection group match (version 2):

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    // Matches any document in the songs collection group
    match /{path=**}/songs/{song} {
      allow read, write: if <condition>;
    }
  }
}
```

### Matching file paths (Cloud Storage)

This excerpt shows matching only. In a deployable file, nest it under `service firebase.storage` and `match /b/{bucket}/o`:

```
// Partial match for files that start with "images"
match /images {
  // Exact match for "images/*"
  // e.g. images/profilePhoto.png is matched
  match /{imageId} {
    // This rule only matches a single path segment (*)
    // imageId is a string that contains the specific segment matched
    allow read: if <condition>;
  }

  // Exact match for "images/**"
  // e.g. images/users/user:12345/profilePhoto.png is matched
  // images/profilePhoto.png is also matched!
  match /{allImages=**} {
    // This rule matches one or more path segments (**)
    // allImages is a path that contains all segments matched
    allow read: if <other_condition>;
  }
}
```

### Realtime Database cascade

A rule granted at a parent cannot be revoked at a child:

```json
{
  "rules": {
     "foo": {
        // allows read to /foo/*
        ".read": "data.child('baz').val() === true",
        "bar": {
          // ignored, since read was allowed already
          ".read": false
        }
     }
  }
}
```

Reads are atomic: reading `/records` fails even though `rec1` is readable:

```json
{
  "rules": {
    "records": {
      "rec1": {
        ".read": true
      },
      "rec2": {
        ".read": false
      }
    }
  }
}
```

## Options / Props

| Cloud Firestore limit | Value |
| --- | --- |
| `exists()` / `get()` / `getAfter()` calls, single-document and query requests | 10 |
| Same, multi-document reads, transactions and batched writes | 20 (each operation still limited to 10) |
| Nested `match` depth | 10 |
| Path length in nested `match` statements | 100 segments |
| Path capture variables | 20 |
| Function call depth | 20; the rules conditions page says 10 |
| Function arguments | 7 |
| `let` bindings per function | 10 |
| Recursive or cyclical calls | 0 |
| Expressions evaluated per request | 1,000 |
| Ruleset size | 256 KB source; 250 KB compiled |

| Cloud Storage limit | Value |
| --- | --- |
| `firestore.exists()` / `firestore.get()` calls per single-document and query request | 2 |

| Cloud Storage object | Properties |
| --- | --- |
| `request` | `auth`, `params`, `path`, `resource` (new value, write requests only), `time` |
| `resource` | `name`, `bucket`, `generation`, `metageneration`, `size`, `timeCreated`, `updated`, `md5Hash`, `crc32c`, `etag`, `contentDisposition`, `contentEncoding`, `contentLanguage`, `contentType`, `metadata` |
| `request.resource` | Same as `resource` except `generation`, `metageneration`, `etag`, `timeCreated`, `updated` |

## Notes

- Exceeding a document access limit returns permission denied. Cached access calls do not count.
- Cloud Storage rules do not cascade: they are evaluated only when the request path matches a path with rules. If no rule allows the method, the request is denied.
- Realtime Database `.validate` rules do not cascade either: all of them must pass at every level for a write.
- A Realtime Database read or write fails when no rule at the location or a parent grants it, even if every child is accessible.
- Version 2 is required for [collection group queries](../firestore/query-data-queries.md).
- `resource` describes the file that already exists at the request path, and `request.resource` the file to be written.
- The official page indents the first Cloud Firestore example with non-breaking spaces; they are replaced with regular spaces here.
- The Realtime Database rules examples keep the `//` comments as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. The two examples that need version 2 declare it. The Cloud Storage example is an excerpt and works with both versions. In Cloud Storage, only version 2 lets `allow read` include `list`.
- Source: https://firebase.google.com/docs/rules/rules-behavior (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rules language](./rules-language.md)
- [Basic rules](./basics.md)
