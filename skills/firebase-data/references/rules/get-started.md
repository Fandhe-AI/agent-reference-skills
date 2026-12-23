---
source: https://firebase.google.com/docs/rules/get-started
---

# Get started with Security Rules

The steps: learn the language, set up Authentication, design data and rules together, access the rules, test, deploy.

## Signature / Usage

Start with content-owner rules (Cloud Storage shown):

Snippet taken from https://firebase.google.com/docs/rules/basics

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

## Options / Props

| Step | Detail |
| --- | --- |
| Understand the language | Realtime Database uses JSON with JavaScript-like expressions; Cloud Firestore and Storage use a superset of CEL |
| Set up Authentication | Identify users; add custom claims if needed |
| Define data and rules structure | For example a role field per user that rules read |
| Access rules | Firebase console (Rules tab) or the rules file named in `firebase.json` |
| Basic rules | Content owner only, mixed access, attribute-based access |
| Test | Emulators for unit tests; the Rules Playground for quick checks |
| Deploy | Console or Firebase CLI |

## Notes

- Edit rules with one method (console or CLI) consistently to avoid overwriting updates. The console always shows the latest deployed version.
- If any rule grants access to a dataset, access is granted; a subpath cannot narrow it.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line.
- Source: https://firebase.google.com/docs/rules/basics (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Basic rules](./basics.md)
- [Manage and deploy](./manage-deploy.md)
- [Emulator setup](./emulator-setup.md)
