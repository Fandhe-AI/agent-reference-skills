---
source: https://firebase.google.com/docs/storage/security/rules-conditions
---

# Conditions in Cloud Storage rules

Check the user, the existing file, the uploaded file and Cloud Firestore documents.

## Signature / Usage

### Signed-in users

```
// Require authentication on all internal image reads
match /internal/{imageId} {
  allow read: if request.auth != null;
}
```

### Owner

```
// Only a user can upload their profile picture, but anyone can view it
match /users/{userId}/profilePicture.png {
  allow read;
  allow write: if request.auth.uid == userId;
}
```

### Group

```
// Allow reads if the group ID in your token matches the file metadata's `owner` property
// Allow writes if the group ID is in the user's custom token
match /files/{groupId}/{fileName} {
  allow read: if resource.metadata.owner == request.auth.token.groupId;
  allow write: if request.auth.token.groupId == groupId;
}
```

### Validation

Adapted (not in the official docs): the rule also requires a signed-in user.

```
service firebase.storage {
  match /b/{bucket}/o {
    match /images/{imageId} {
      // Only allow uploads of any image file that's less than 5MB
      allow write: if request.auth != null
                   && request.resource.size < 5 * 1024 * 1024
                   && request.resource.contentType.matches('image/.*');
    }
  }
}
```

### Cloud Firestore documents

Members of a club:

Adapted (not in the official docs): the missing semicolon after the condition is added.

```
service firebase.storage {
  match /b/{bucket}/o {
    match /users/{club}/files/{fileId} {
      allow read: if club in
        firestore.get(/databases/(default)/documents/users/$(request.auth.uid)).data.memberships;
    }
  }
}
```

Friends of a user:

Adapted (not in the official docs): the missing semicolon after the condition is added.

```
service firebase.storage {
  match /b/{bucket}/o {
    match /users/{userId}/photos/{fileId} {
      allow read: if
        firestore.exists(/databases/(default)/documents/users/$(userId)/friends/$(request.auth.uid));
    }
  }
}
```

### Custom function

Adapted (not in the official docs): the function reads custom metadata from `resource.metadata`, checks `request.auth` for null and is used for reads only.

```
service firebase.storage {
  match /b/{bucket}/o {
    // True if the user is signed in or the requested data is 'public'
    function signedInOrPublic() {
      return request.auth != null || resource.metadata.visibility == 'public';
    }
    match /images/{imageId} {
      allow read: if signedInOrPublic();
    }
    match /mp3s/{mp3Ids} {
      allow read: if signedInOrPublic();
    }
  }
}
```

## Options / Props

| `request` property | Meaning |
| --- | --- |
| `request.auth` | `uid` and `token` of the user, or `null` |
| `request.params` | Query parameters |
| `request.path` | Path of the request |
| `request.resource` | Metadata of the file being uploaded; only on writes |
| `request.time` | Server time |

`resource` is the file that already exists in the bucket. `request.resource` has the same properties, except where noted:

| `resource` property | Type |
| --- | --- |
| `name`, `bucket` | string |
| `size` | int (bytes) |
| `contentType`, `contentDisposition`, `contentEncoding`, `contentLanguage` | string |
| `metadata` | Map of custom metadata |
| `md5Hash`, `crc32c` | string |
| `generation`, `metageneration` | int; not in `request.resource` |
| `etag` | string; not in `request.resource` |
| `timeCreated`, `updated` | timestamp; not in `request.resource` |

## Notes

- A condition that can be true for a signed-out user gives access to signed-out users in that case. An `allow` without a condition, such as `allow read;` in the owner example, is always public. A rule can also restrict access without `request.auth`, for example with file properties. The official page also has an example that lets anyone upload `.txt` files (`allow write: if imageId.matches(".*\\.txt")`). Do not use it in production: anyone could fill the bucket at your cost.
- `allow write` also covers deletes, where there is no uploaded file to check. Use `allow create` for validation and a separate `allow delete`.
- The group rule compares custom metadata that the uploader sets. Validate `request.resource.metadata.owner` on writes.
- Up to two Cloud Firestore documents can be read per evaluation. These reads are billed, and only the default database is available. The console or CLI asks for the permission when you save the first such rule.
- Functions hold `let` bindings (version 2) and one `return`. They cannot loop or recurse. The official pages give different limits: the Cloud Storage page says a call depth of 10 and any number of `let` bindings, and the Rules language page says 20 and 10. Stay within a depth of 10 and 10 bindings to satisfy both.
- Corrected: the official function tests `resource.data.visibility`. `data` belongs to Cloud Firestore; the property table on the same page lists `metadata` for custom values.
- Version: the examples without a `service` line are excerpts. Nest them under `service firebase.storage` and `match /b/{bucket}/o`. No example on this page needs version 2, but put `rules_version = '2';` on the first line of your file. In Cloud Storage, only version 2 lets `allow read` include `list`.
- Source: https://firebase.google.com/docs/rules/rules-language (function limits, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/security/rules-conditions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Core syntax](./security-core-syntax.md)
- [Basic rules](../rules/basics.md)
- [Data validation](../rules/data-validation.md)
