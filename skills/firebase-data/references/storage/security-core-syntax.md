---
source: https://firebase.google.com/docs/storage/security/core-syntax
---

# Core syntax of Cloud Storage rules

`match` selects files by name and `allow` states which operations are permitted under which condition.

## Signature / Usage

```
service firebase.storage {
  // The {bucket} wildcard matches files in all Cloud Storage buckets
  match /b/{bucket}/o {
    // Match filename
    match /filename {
      allow read: if <condition>;
      allow write: if <condition>;
    }
  }
}
```

### Wildcards

```
// Another way to restrict the name of a file
match /images/{imageId} {
  allow read: if imageId == "profilePhoto.png";
}
```

```
// Partial match for files that start with "images"
match /images {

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

With version 2, the recursive wildcard can be anywhere in the path:

```
rules_version = '2';
service firebase.storage {
 match /b/{bucket}/o {
   // Matches any file in a songs "subdirectory" under the
   // top level of your Cloud Storage bucket.
   match /{prefixSegment=**}/songs/{mp3filenames} {
     allow read, write: if <condition>;
   }
  }
}
```

### Granular operations

Adapted (not in the official docs): the second `match` block is moved out of the first one, and the version line is added, because `list` needs version 2.

```
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    // A read rule can be divided into read and list rules
    match /images/{imageId} {
      // Applies to single file read requests
      allow get: if <condition>;
      // Applies to list and listAll requests (Security Rules Version 2)
      allow list: if <condition>;
    }

    // A write rule can be divided into create, update, and delete rules
    match /images/{imageId} {
      // Applies to writes to file contents
      allow create: if <condition>;

      // Applies to updates to (pre-existing) file metadata
      allow update: if <condition>;

      // Applies to delete operations
      allow delete: if <condition>;
    }
  }
}
```

### Rules are not filters

Adapted (not in the official docs): the version line is added, because the List API needs version 2.

```
rules_version = '2';
service firebase.storage {
  match /b/{bucket}/o {
    // Allow the client to read files with contentType 'image/png'
    match /aFileNamePrefix/{aFileName} {
      allow read: if resource.contentType == 'image/png';
    }
  }
}
```

This request is denied, because the result could contain other files:

Adapted (not in the official docs): the request is rewritten from the namespaced API to the modular API, the prefix is spelled as in the rule, and the rejection is handled.

```js
import { getStorage, ref, listAll } from "firebase/storage";

const storage = getStorage();
const filesRef = ref(storage, "aFileNamePrefix");

listAll(filesRef)
    .then((result) => {
      // Not reached with the rule above.
      console.log("Success: ", result.items);
    })
    .catch((error) => {
      console.error(error.code); // storage/unauthorized
    });
```

## Options / Props

| Pattern | Version 1 | Version 2 |
| --- | --- | --- |
| `{name}` | One path segment | One path segment |
| `{name=**}` | One or more segments; only at the end | Zero or more segments; anywhere, once per `match` |

| Operation | Applies to |
| --- | --- |
| `get` / `list` | One file / `list()` and `listAll()` (version 2 only); `read` covers both |
| `create` | Writing file contents, also over an existing file |
| `update` | Changing the metadata of an existing file |
| `delete` | Deleting |
| `write` | `create`, `update` and `delete` |

## Notes

- Without `rules_version = '2';` in the first line, version 1 applies. Use version 2.
- If several rules match a file, access is allowed when **any** of them is true. A broad `match /images/{imageId=**} { allow read, write: if true; }` therefore overrides a narrower `if false`.
- Buckets have no folders. The path is part of the file name, and rules for `/images` do not apply to `/mp3s`. Nested `match` paths are joined.
- Files that no rule matches are denied.
- Corrected: the official text says that `/images/{imageId}` matches any name with that prefix, including slashes. Its own later example shows that `images/users/user:12345/profilePhoto.png` is matched only by the recursive wildcard.
- Corrected: the official example nests the write rules inside the first `match` block. Nested paths are joined, so they would apply to `/images/{imageId}/images/{imageId}`.
- Corrected: one official version 2 example declares `service cloud.storage`. The service name is `firebase.storage`.
- `<condition>` is a placeholder. Replace it before you deploy the rules.
- The `match` examples without a `service` line are excerpts. Nest them under `service firebase.storage` and `match /b/{bucket}/o`. They work with both versions. Only `list` and a recursive wildcard before the end of the path need version 2, and those examples declare it.
- Source: https://firebase.google.com/docs/storage/security/core-syntax (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rule conditions](./security-rules-conditions.md)
- [Rules behavior](../rules/rules-behavior.md)
- [List files](./web-list-files.md)
