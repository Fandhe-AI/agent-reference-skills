---
source: https://firebase.google.com/docs/rules/emulator-reports
---

# Rule coverage reports

The Firestore and Realtime Database emulators report what each subexpression evaluated to and how often each rule was used.

## Signature / Usage

Query the running emulator after the test suite:

Adapted (not in the official docs): the placeholder `<database_name>` in the Cloud Firestore URLs is renamed to `<project_id>`.

```
http://localhost:8080/emulator/v1/projects/<project_id>:ruleCoverage.html
```

```
http://localhost:9000/.inspect/coverage?ns=<database_name>
```

Raw JSON:

Adapted (not in the official docs): the placeholder `<database_name>` is renamed to `<project_id>`.

```
http://localhost:8080/emulator/v1/projects/<project_id>:ruleCoverage
```

```
http://localhost:9000/.inspect/coverage.json?ns=<database_name>
```

A rule that cannot create the document it reads:

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /counters/{counter} {
      allow read;
      allow write: if request.resource.data.value == resource.data.value +1;
    }
  }
}
```

Separate `create` and `update` to fix it:

```
service cloud.firestore {
  match /databases/{database}/documents {
    match /counters/{counter} {
      allow read;
      allow create: if request.resource.data.value == 0;
      allow update: if request.resource.data.value == resource.data.value +1;
    }
  }
}
```

## Options / Props

| Emulator | Report URL |
| --- | --- |
| Cloud Firestore | `/emulator/v1/projects/<project_id>:ruleCoverage` (add `.html` for the browser view), port 8080 |
| Realtime Database | `/.inspect/coverage` (`coverage.json` for raw data) with `?ns=<database_name>`, port 9000 |

## Notes

- With `allow write` alone, the report shows undefined and null-value errors: the document does not exist yet, so `resource.data` cannot be read, and it cannot be created because it does not exist.
- Adapted: in the Cloud Firestore emulator URL the path segment after `projects/` is the project ID.
- Sample projects: <https://github.com/firebase/quickstart-testing>.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line.
- Source: https://firebase.google.com/docs/firestore/security/test-rules-emulator (coverage URL, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/emulator-reports (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Unit tests](./unit-tests.md)
- [Test rules with the emulator](../firestore/security-test-rules-emulator.md)
