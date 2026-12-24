---
source: https://firebase.google.com/docs/storage/security
---

# Security Rules for Cloud Storage

Rules authorize each upload, download and delete by path, user and file properties.

## Signature / Usage

Access for signed-in users:

```
service firebase.storage {
  match /b/{bucket}/o {
    match /someFolder/{fileName} {
      allow read, write: if request.auth != null;
    }
  }
}
```

Validation of size and type:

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

### Steps

1. Learn the [core syntax](./security-core-syntax.md) and set up Firebase Authentication.
2. Choose file paths that the rules can check, for example with the user ID. Roles can be stored in Cloud Firestore documents.
3. Write rules for the basic cases: content owner only, public read with owner write, attribute-based access.
4. Try them in the Rules Playground and test them with the Local Emulator Suite.
5. Deploy with the console or the CLI, always the same one, so that updates are not overwritten.

## Options / Props

| Layer | Protects |
| --- | --- |
| Firebase Authentication | Identifies the user; fills `request.auth.uid` and `request.auth.token` |
| Security Rules | Which user can access which file |
| VPC Service Controls | Whether data can leave the project's perimeter |

## Notes

- The default rules allow reads and writes for every signed-in user. If anyone can create an account, that is close to public access. Restrict paths to their owner.
- The official validation example has no `request.auth` check, so it lets anyone upload images.
- A rule applies to the paths that its `match` pattern covers. It does not cascade to deeper paths unless the pattern has a recursive wildcard, unlike Realtime Database rules.
- `contentType` comes from the client. It does not prove what the file contains.
- Google Cloud APIs and the Admin SDK bypass these rules.
- In a legacy `*.appspot.com` bucket, the rules also affect App Engine files.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line. In Cloud Storage, only version 2 lets `allow read` include `list`.
- Source: https://firebase.google.com/docs/storage/security/get-started (steps, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/gcp-integration (Google Cloud API access, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/security (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rule conditions](./security-rules-conditions.md)
- [Basic rules](../rules/basics.md)
- [Test with the emulator](../rules/unit-tests.md)
