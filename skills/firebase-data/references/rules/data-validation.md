---
source: https://firebase.google.com/docs/rules/data-validation
---

# Data validation

Rules can restrict writes using existing data and the incoming data.

## Signature / Usage

### Restrict new data

Cloud Firestore:

Adapted (not in the official docs): the missing `;` is added.

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Disallow
    match /cities/{city} {
      allow create: if !("ranking" in request.resource.data);
    }
  }
}
```

Realtime Database:

Adapted (not in the official docs): the missing closing quote of `.validate` is added.

```json
{
  "rules": {
    // Write is allowed for all paths
    ".write": true,
    // Allows writes only if new data doesn't include a `ranking` child value
    ".validate": "!newData.hasChild('ranking')"
  }
}
```

Cloud Storage:

Adapted (not in the official docs): the missing `;` is added.

```
service firebase.storage {
  match /b/{bucket}/o {
    match /files/{fileName} {
    // Disallow
      allow create: if !("ranking" in request.resource.metadata);
    }
  }
}
```

### Use existing data

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Allow the user to read data if the document has the 'visibility'
    // field set to 'public'
    match /cities/{city} {
      allow read: if resource.data.visibility == 'public';
    }
  }
}
```

```
 service cloud.firestore {
   match /databases/{database}/documents {
    // Make sure all cities have a positive population and
    // the name is not changed
    match /cities/{city} {
      allow update: if request.resource.data.population > 0
                    && request.resource.data.name == resource.data.name;
    }
  }
}
```

Realtime Database `.validate`:

```json
{
  "rules": {
    // write is allowed for all paths
    ".write": true,
    "widget": {
      // a valid widget must have attributes "color" and "size"
      // allows deleting widgets (since .validate is not applied to delete rules)
      ".validate": "newData.hasChildren(['color', 'size'])",
      "size": {
        // the value of "size" must be a number between 0 and 99
        ".validate": "newData.isNumber() &&
                      newData.val() >= 0 &&
                      newData.val() <= 99"
      },
      "color": {
        // the value of "color" must exist as a key in our mythical
        // /valid_colors/ index
        ".validate": "root.child('valid_colors/' + newData.val()).exists()"
      }
    }
  }
}
```

```js
var ref = db.ref("/widget");

// PERMISSION_DENIED: does not have children color and size
ref.set('foo');

// PERMISSION DENIED: does not have child color
ref.set({size: 22});

// PERMISSION_DENIED: size is not a number
ref.set({ size: 'foo', color: 'red' });

// SUCCESS (assuming 'blue' appears in our colors list)
ref.set({ size: 21, color: 'blue'});

// If the record already exists and has a color, this will
// succeed, otherwise it will fail since newData.hasChildren(['color', 'size'])
// will fail to validate
ref.child('size').set(99);
```

Cloud Storage metadata:

```
service firebase.storage {
  match /b/{bucket}/o {
    match /images {
      match /{fileName} {
        // Allow reads if a custom 'visibility' field is set to 'public'
        allow read: if resource.metadata.visibility == 'public';
      }
    }
  }
}
```

Adapted (not in the official docs): the missing `;` is added after the `allow write` condition, and `resource == null` allows the first upload.

```
service firebase.storage {
  match /b/{bucket}/o {
    match /images {
      // Allow write files to the path "images/*", subject to the constraints:
      // 1) File is less than 5MB
      // 2) Content type is an image
      // 3) Uploaded content type matches existing content type, if the file exists
      // 4) Filename (stored in imageId wildcard variable) is less than 32 characters
      match /{imageId} {
        allow read;
        allow write: if request.resource.size < 5 * 1024 * 1024
                     && request.resource.contentType.matches('image/.*')
                     && (resource == null || request.resource.contentType == resource.contentType)
                     && imageId.size() < 32;
      }
    }
  }
}
```

## Options / Props

| Variable | Meaning |
| --- | --- |
| `resource.data` (Firestore) | Fields of the existing document |
| `request.resource.data` (Firestore) | Document state after the pending write |
| `newData` / `data` (Realtime Database) | Data after and before the write |
| `resource` / `request.resource` (Storage) | Metadata of the existing file and of the file being written |

## Notes

- Realtime Database `.validate` runs after `.write` grants access, does not cascade, and is skipped for deletes.
- Server-side validation does not replace client-side input validation.
- The Realtime Database examples set `".write": true` at the root, so anyone can write. They only illustrate validation; in production, restrict `.write` with authentication conditions.
- Adapted: the official storage image example compares `request.resource.contentType` with `resource.contentType` unconditionally. `resource` is the file already at the path, so the comparison denies every first upload. Splitting the rule into `create` and `update` does not help: `create` covers all writes to file contents, overwrites included, and `update` covers metadata only.
- `allow write` also covers deletes, and the docs do not say what `request.resource` holds for a delete. If clients must delete files, add a separate `allow delete` condition and test it in the emulator.
- Adapted: several official examples omit the `;` or a closing quote.
- The Realtime Database rules examples keep the `//` comments and the strings that span lines as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. In Cloud Storage, only version 2 lets `allow read` include `list`.
- Source: https://firebase.google.com/docs/storage/security/core-syntax (`create` / `update`) and https://firebase.google.com/docs/reference/security/storage (`resource == null`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/rules-behavior (`resource`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/data-validation (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rules language](./rules-language.md)
- [Basic rules](./basics.md)
