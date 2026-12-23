---
source: https://firebase.google.com/docs/rules/manage-deploy
---

# Manage and deploy Security Rules

The CLI, console, Admin SDK and REST API all use the same management API: a source becomes an immutable ruleset, and a release deploys it.

## Signature / Usage

### Firebase CLI

Set up each product in the project directory, which also creates its rules file:

Adapted (not in the official docs): the `//` annotation lines (not shell comments) are removed and the commands for the three products are combined.

```bash
firebase init firestore
firebase init database
firebase init storage
```

Adapted (not in the official docs): the `//` annotation lines are removed and the commands for the three products are combined.

```bash
firebase deploy --only firestore:rules
firebase deploy --only firestore:<databaseId>
firebase deploy --only database
firebase deploy --only storage
```

The first command deploys rules for all databases configured in `firebase.json`; the second, for one database.

### Admin SDK (Node.js)

The examples below are ES modules (`.mjs` or `"type": "module"`) that use top-level `await` and need an initialized app (see Notes). The later Cloud Firestore examples reuse the import and `source` of the first one.

Adapted (not in the official docs): an ES module `import` of `getSecurityRules` is added, `admin.securityRules()` is replaced with `getSecurityRules()`, and the commented-out `require('fs')` line is written as an `import`.

```javascript
import { getSecurityRules } from 'firebase-admin/security-rules';

const source = `service cloud.firestore {
  match /databases/{database}/documents {
    match /carts/{cartID} {
      allow create: if request.auth != null && request.auth.uid == request.resource.data.ownerUID;
      allow read, update, delete: if request.auth != null && request.auth.uid == resource.data.ownerUID;
    }
  }
}`;
// Alternatively, load rules from a file
// import fs from 'node:fs';
// const source = fs.readFileSync('path/to/firestore.rules', 'utf8');

await getSecurityRules().releaseFirestoreRulesetFromSource(source);
```

Separate create and release steps:

Adapted (not in the official docs): `admin.securityRules()` is replaced with `getSecurityRules()`.

```javascript
const rf = getSecurityRules().createRulesFileFromSource('firestore.rules', source);
const rs = await getSecurityRules().createRuleset(rf);
await getSecurityRules().releaseFirestoreRuleset(rs);
```

Realtime Database:

Adapted (not in the official docs): an ES module `import` of `getDatabase` is added and `admin.database()` is replaced with `getDatabase()`.

```javascript
import { getDatabase } from 'firebase-admin/database';

const source = `{
  "rules": {
    "scores": {
      ".indexOn": "score",
      "$uid": {
        ".read": "$uid == auth.uid",
        ".write": "$uid == auth.uid"
      }
    }
  }
}`;
await getDatabase().setRules(source);
```

List rulesets:

Adapted (not in the official docs): `admin.securityRules()` is replaced with `getSecurityRules()`, and the call `listRulesetMetadata(pageToken: pageToken)` is changed to `listRulesetMetadata(100, pageToken ?? undefined)`.

```javascript
const allRulesets = [];
let pageToken = null;
while (true) {
  const result = await getSecurityRules().listRulesetMetadata(100, pageToken ?? undefined);
  allRulesets.push(...result.rulesets);
  pageToken = result.nextPageToken;
  if (!pageToken) {
    break;
  }
}
```

### REST API

Create a release for an existing ruleset:

```bash
curl -X POST -d '{
  "name": "projects/secure_commerce/releases/cloud.firestore/east_store"  ,
  "rulesetName": "projects/secure_commerce/rulesets/uuid123"
}' 'https://firebaserules.googleapis.com/v1/projects/secure_commerce/releases'
```

## Options / Props

| Tool | Notes |
| --- | --- |
| Firebase CLI | Version-controlled rules; emulator testing |
| Firebase console | Syntax checks while editing; semantic testing in the Rules Playground; click Publish |
| Admin SDK | `releaseFirestoreRulesetFromSource`, `releaseStorageRulesetFromSource`, `createRuleset`, `deleteRuleset`, `listRulesetMetadata(pageSize?, nextPageToken?)`; no testing |

| REST method | Purpose |
| --- | --- |
| `projects.rulesets.create` / `get` / `list` / `delete` | Manage rulesets; `source.files[]` holds `content`, `name`, `fingerprint`, and `attachment_point` names the database, or is empty for the default release (format: see Notes) |
| `projects.releases.create` / `get` / `list` / `delete` | Deploy a ruleset under a release name |
| `projects.test` | Run a `testSuite` of `testCases` (`expectation`, `request`, `functionMocks`) against a source |

## Notes

- `firebase deploy` overwrites rules edited in the console; keep the local files up to date. `releaseFirestoreRulesetFromSource()`, `releaseStorageRulesetFromSource()` and `setRules()` of the Admin SDK also apply the given source as the complete rules. Save the current rules first with `getFirestoreRuleset()`, `getStorageRuleset()` or `getRules()`.
- Releases take several minutes to propagate.
- Limits: rules under 256 KiB of UTF-8 text; at most 2500 deployed rulesets per project. Delete old rulesets before creating new ones; a ruleset referenced by a release cannot be deleted.
- The console and Admin SDK deploy only to the default database; use the CLI for additional databases.
- The `curl` call omits authentication headers, as the official page does. It creates a release; update an existing one with `PATCH` (`projects.releases.patch`). The release name `projects/<project>/releases/cloud.firestore/(default)` equals `.../cloud.firestore`.
- `attachment_point`: the REST reference gives the format `firestore.googleapis.com/projects/<project number>/databases/<uuid>`, and `firebase-tools` 16.0.1 sends the project number too. The example of the deployment guide (`firestore.googleapis.com/databases/east_store`) leaves the project out. The discovery document names the field `attachmentPoint`.
- REST tests run against production databases and buckets and can incur charges; prefer the emulator.
- The official REST payloads for creating and testing a ruleset are not valid JSON (they read `storage.rules`, put `attachment_point` inside `files`, and embed raw line breaks) and are not shown.
- Cross-service Storage rules that read Cloud Firestore need an IAM permission prompted by the console or CLI. Remove those rule statements before disabling the "Firebase Rules Firestore Service Agent" role.
- Adapted: `listRulesetMetadata(pageToken: pageToken)` is a syntax error; the method takes `(pageSize?, nextPageToken?)`.
- Adapted: `admin.securityRules()` and `admin.database()` are not exported by the root of `firebase-admin` 14.7.0. For Storage rules use `releaseStorageRulesetFromSource()`; the official text names the Firestore method.
- Adapted: the official Admin SDK snippets have no module setup; the `import` lines are added here and the examples are ES modules, so top-level `await` works.
- Before these calls, run `initializeApp()` from `firebase-admin/app` once; for Realtime Database, pass `databaseURL` in its options.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line.
- Source: https://www.npmjs.com/package/firebase-admin/v/14.7.0 (type definitions of the rules methods, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rest/v1/projects.rulesets (`attachment_point`, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/rulesDeploy.ts (`attachment_point` of the CLI, retrieved 2026-12-24)
- Source: https://firebaserules.googleapis.com/$discovery/rest?version=v1 (`Ruleset.attachmentPoint`, `releases.patch`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/manage-deploy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Simulator](./simulator.md)
- [Emulator setup](./emulator-setup.md)
