---
source: https://firebase.google.com/docs/extensions/publishers/migrate
---

# Migrate a published extension to a function kit

How an extension publisher turns an extension into a 2nd gen Cloud Functions for Firebase package on npm (a function kit), the recommended path. The running example is `firestore-bigquery-export`, published as `@firebase-function-kits/firestore-bigquery-export`.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but users can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Publish a replacement and point users to [users migration](./users-migrate.md).

## Signature / Usage

The official page also describes an agent skill, `extension-to-functions-codebase` in [firebase/agent-skills](https://github.com/firebase/agent-skills), that automates steps 1 through 8. Its install command does not pin a version, so this page covers the manual steps only. Review the source and the instructions of any external skill before installing it.

If you automate the migration with an AI agent, its output is non-deterministic: audit the changes against these steps, test thoroughly (step 9), and learn the new codebase.

### 1. Inventory the extension

Review `extension.yaml` (params, functions, events, IAM roles, APIs, secrets, lifecycle hooks), `functions/`, `README.md` / `PREINSTALL.md` / `POSTINSTALL.md` (setup steps, warnings, billing notes), and `scripts/` (import, backfill, IAM, repair, migration tools). Give every item a destination (see the table below). The BigQuery example has 25 params, the `bigquery.googleapis.com` API, roles `bigquery.dataEditor`, `datastore.user`, `bigquery.user`, one event trigger plus task queue functions, no secrets, and no instance ID reads.

### 2. Update package.json

Use the root `package.json` for one extension; give each extension its own package in a multi-extension repository. Require `firebase-functions` `>= 7.4.0` and `firebase-admin` `>= 14.2.0`, and declare your `firebase-functions` version as a peer dependency too. In `kits/<kit-name>/package.json`, use an exact Node engine such as `"22"` or `"24"`: Cloud Functions rejects ranges like `">=22"`.

```json
{
  "name": "<package-name>",
  "version": "1.0.0",
  "main": "lib/index.js",
  "types": "lib/index.d.ts",
  "exports": {
    ".": {
      "types": "./lib/index.d.ts",
      "default": "./lib/index.js"
    }
  },
  "engines": {
    "node": "22"
  },
  "peerDependencies": {
    "firebase-functions": "^7.4.0"
  },
  "dependencies": {
    "firebase-functions": "^7.4.0",
    "firebase-admin": "^14.2.0"
  }
}
```

### 3. Upgrade 1st gen functions to 2nd gen

See the [upgrade guide](https://firebase.google.com/docs/functions/2nd-gen-upgrade). The [patched event destructuring](https://firebase.google.com/docs/functions/2nd-gen-upgrade#minimize-rewrite-efforts-with-javascript-destructuring) exposes v1 parameters on the event, so business logic can stay unchanged. Before (1st gen):

```ts
import * as functions from "firebase-functions/v1";

export const sync = functions.firestore
  .document("{collectionId}/{documentId}")
  .onWrite(async (change, context) => {
    await handleWrite(change.before, change.after, context.params);
  });
```

After (2nd gen):

```ts
import { onDocumentWritten } from "firebase-functions/firestore";

export const syncV2 = onDocumentWritten(
  { document: "{collectionId}/{documentId}" },
  async ({ change, context }) =>
    await handleWrite(change.before, change.after, context.params)
);
```

2nd gen functions must be co-located with their trigger resources, and the location users selected is preserved, so it can break. If event functions relied on the user-supplied location, add a param for the trigger location and map it to the function region (users are prompted on first deploy).

Adapted (not in the official docs): the imports are added.

```ts
import { onDocumentWritten } from "firebase-functions/firestore";
import { defineString, select } from "firebase-functions/params";

defineString("DATABASE_REGION", {
  label: "Firestore Instance Location",
  description:
    "Where is the Firestore database located? You can check your current database location at https://console.cloud.google.com/firestore/databases. The functions in this kit deploy to the Cloud Run region closest to this location.",
  input: select({
    "Multi-region (Europe - Belgium and Netherlands)": "eur3",
    "Multi-region (United States)": "nam5",
    "Multi-region (Iowa, North Virginia, and Oklahoma)": "nam7",
    "Iowa (us-central1)": "us-central1",
    // More locations...
  })
});

// Firestore multi-region locations are not Cloud Run regions; deploying a
// function to one hard-fails, so they map to a region inside the multi-region.
const MULTI_REGION_TO_FUNCTION_REGION: Record<string, string> = {
  nam5: "us-central1",
  nam7: "us-central1",
  eur3: "europe-west1",
};

/**
 * Maps a Firestore database location to the Cloud Run region the functions
 * should deploy to. The lookup is case-insensitive and ignores surrounding
 * whitespace, as the CLI's own region handling is. Regional locations pass
 * through lowercased; an unset or blank location returns `undefined`, meaning
 * the functions declare no region.
 */
export function firestoreLocationToFunctionRegion(
  location: string | undefined
): string | undefined {
  const normalized = location?.trim().toLowerCase();
  if (!normalized) {
    return undefined;
  }
  return MULTI_REGION_TO_FUNCTION_REGION[normalized] ?? normalized;
}

const functionRegion = firestoreLocationToFunctionRegion(
  process.env.DATABASE_REGION
);

export const fsexportbigquery = onDocumentWritten(
  {
    region: functionRegion,
    // Other configuration
  },
  (event) => handleDocumentWrite(event, getHandlerContext())
);
```

### 4. Convert params and secrets

Each `extension.yaml` param becomes a params-SDK param. **Do not change param or secret names at all**: existing values carry over only when names match. The CLI reads `.env`, `.env.<projectId>`, or prompts.

```ts
import { defineString } from "firebase-functions/params";
import { onDocumentWritten } from "firebase-functions/firestore";

const collectionPath = defineString("COLLECTION_PATH");

// Pass the param directly when used as a placeholder (e.g. trigger path)
export const sync = onDocumentWritten(
  { document: collectionPath },
  async (event) => {
    // Call .value() to read the string inside a handler
    const path = collectionPath.value();
    await handleWrite(path, event);
  }
);
```

A `required: true` param maps to `input: { text: { nonEmpty: true } }`.

The instance ID is not a param (`FIREBASE_` is a reserved `.env` prefix). Read it from the environment; the CLI sets it from the instance key in `firebase.json` during discovery, in the emulator, and in deployed functions:

```ts
// Before
const instanceId = process.env.EXT_INSTANCE_ID;

// After
const instanceId = process.env.FIREBASE_KIT_INSTANCE_ID;
```

It is set only for kits, so treat it as optional or fail fast if you also deploy standalone. Remove any user-facing instance ID param. If it names resources, use non-empty defaults (trigger bindings resolve at discovery), and fail clearly when it is missing:

```ts
// src/config.ts
const instanceId = process.env.FIREBASE_KIT_INSTANCE_ID;

// Non-empty defaults so Pub/Sub trigger bindings resolve during deploy
// discovery without freezing an empty topic name into the manifest.
discoveryTopicName: defineString("DISCOVERY_TOPIC_NAME", {
  default: `kit-${instanceId}-discovery`,
}),
deletionTopicName: defineString("DELETION_TOPIC_NAME", {
  default: `kit-${instanceId}-deletion`,
}),
```

```ts
// ...
const instanceId = process.env.FIREBASE_KIT_INSTANCE_ID;
if (!instanceId) {
  throw new Error(
    "FIREBASE_KIT_INSTANCE_ID is not set. It is provided automatically to " +
      "kit instances by firebase-tools >= 15.32.0; deploy or emulate this " +
      "kit with a supported CLI version."
  );
}
// ...
```

Declare and bind each secret explicitly (the Extensions runtime used to do this):

```ts
import { defineSecret } from "firebase-functions/params";
import { onRequest } from "firebase-functions/https";

const apiKey = defineSecret("API_KEY");
export const fn = onRequest({ secrets: [apiKey] }, handler);
```

**Warning:** secrets could be optional in Extensions but are required in Functions, so users with an unset optional secret must enter a value. To reduce secrets, do it in both an extension update and the kit update.

For a param used inside a trigger path, such as the Trigger Email example:

Adapted (not in the official docs): the template literal `${mailCollection}/{documentId}` is written with the `expr` tag.

```ts
import { defineString, defineSecret, expr } from "firebase-functions/params";
import { onDocumentWritten } from "firebase-functions/firestore";

const mailCollection = defineString("MAIL_COLLECTION", {
  label: "Email documents collection",
  default: "mail"
});

const smtpPassword = defineSecret("SMTP_PASSWORD", { label: "SMTP password" });

export const processQueue = onDocumentWritten(
  { document: expr`${mailCollection}/{documentId}`, secrets: [smtpPassword] },
  async (event) => {
    const collection = mailCollection.value();
    const password = smtpPassword.value();
    // ...
  }
);
```

### 5. Migrate internal task queue calls

As of `firebase-admin` 14.2.0, `taskQueue()` targets queues in the same context by default; remove the instance ID argument (this is safe in the extension too). The resource path, payload, and retry logic stay the same.

```ts
import { getFunctions } from "firebase-admin/functions";

const queue = getFunctions().taskQueue(
  `locations/${process.env.FUNCTION_REGION}/functions/syncBigQuery`
);
await queue.enqueue(taskData);
```

If the call targets a prefixed codebase, the function name is prefixed too (for example `orders-syncBigQuery`). See [task functions](https://firebase.google.com/docs/functions/task-functions).

### 6. Declare required APIs and IAM roles

The CLI creates or updates a managed runtime service account, grants it the union of declared roles, and enables the APIs at deploy. **All functions in the codebase run with those roles**: document this for users.

```ts
import { requiresAPI, requiresRole } from "firebase-functions";

requiresAPI(
  "bigquery.googleapis.com",
  "Needed to write changelog rows and views"
);
requiresRole("roles/bigquery.dataEditor");
requiresRole("roles/datastore.user");
requiresRole("roles/bigquery.user");
```

If the extension publishes Eventarc events, you **also** need the publishing role and API (Extensions handled this without any `extension.yaml` entry):

```ts
if (!!process.env.EVENTARC_CHANNEL) {
  requiresRole("roles/eventarc.publisher");
  requiresAPI(
    "eventarcpublishing.googleapis.com",
    "Publishes the extension's custom events to its Eventarc channel."
  );
}
```

### 7. Convert lifecycle hooks

Delete `getExtensions().runtime()` calls (such as `setProcessingState`, `setFatalError`): they throw in a normally deployed 2nd gen function. Replace `lifecycleEvents` with:

```ts
import { afterFirstDeploy } from "firebase-functions/lifecycle";
import { onTaskDispatched } from "firebase-functions/tasks";

export const runInitialSetup = onTaskDispatched(async (request) => {
  await initializeResources(request.data);
});

afterFirstDeploy({
  task: {
    function: "runInitialSetup",
    body: {}
  }
});
```

For config or code updates:

```ts
import { afterRedeploy } from "firebase-functions/lifecycle";

afterRedeploy({
  task: {
    function: "runInitialSetup",
    body: { reconcile: true }
  }
});
```

Make the actions idempotent. Users may need to rerun them, which runs the task in the deployed project (confirm the project first):

```bash
firebase functions:lifecycle:run afterFirstDeploy CODEBASE_NAME
firebase functions:lifecycle:run afterRedeploy CODEBASE_NAME
```

### 8. Document setup in the package README

Cover: required `.env` values; required secrets and how to migrate existing values; IAM roles; APIs; lifecycle hooks and manual reruns; billing; changes from the extension; and that the CLI sets `FIREBASE_KIT_INSTANCE_ID` and deploys all instance functions with a `kit-<instanceId>-` prefix.

### 9. Test the 2nd gen function

Call `setGlobalOptions` only for standalone deploys; kit users call it in their wrapper and get warnings if it runs twice:

```ts
import { setGlobalOptions } from "firebase-functions";

if (!process.env.FIREBASE_KIT_INSTANCE_ID) {
  setGlobalOptions({
    region: "us-east1",
    maxInstances: 10,
  });
}
```

With `firebase-tools` `>= 15.32.0`, deploy to a test project (this deploys all functions in the project, so confirm it is the test project) and answer the parameter prompts as you would the console install form.

```bash
firebase deploy --only functions
```

End-to-end check: create the `COLLECTION_PATH` collection (`users`) and a document `bigquery-mirror-test`; the raw changelog should hold one creation row and the latest view the latest event. Delete the document: it leaves the latest view and a `DELETE` event is appended to the changelog. The queries are in [self-created kit](./users-migrate-self-created.md).

Differences from the extension: the trigger is `fsexportbigquery` (no prefix outside a kit), not `ext-<instanceId>-fsexportbigquery`; the emulator takes params from `.env.local`, and you can unit test with [`firebase-functions-test`](https://firebase.google.com/docs/functions/unit-testing); if the changelog table is missing, rerun `afterFirstDeploy`; redeploys are non-interactive once `.env` is complete.

### 10. Publish on npm

Publish a release candidate first. Kits install by name and version, so a pre-release tests the real flow without exposing it to `latest` installs. Choose a scoped or unscoped name (scoped packages are private by default: pass `--access public`). Ensure compiled output ships (`.npmignore` or `files`), check with `npm pack --dry-run`, and build in `prepublishOnly`.

```json
{
  "files": ["lib", "README.md", "CHANGELOG.md"],
  "publishConfig": { "access": "public", "tag": "next" },
  "scripts": {
    "build": "tsc -b",
    "prepublishOnly": "npm run build && npm test"
  }
}
```

`"tag": "next"` keeps a plain `npm publish` from overwriting `latest`. The first command below bumps the version and, when `package.json` is at the repository root, commits and tags in Git. The versions in this step are from the official example, which goes from `0.0.2-rc.3` to `0.0.2-rc.4`; use the version of your own package instead (from `1.0.0`, the command gives `1.0.1-rc.0`).

```bash
npm version prerelease --preid rc
```

Publishing is public, so check the package name, version, and contents first.

```bash
npm publish
```

The website can lag a few minutes; `npm view` reads the registry:

```bash
npm view @your-org/your-kit versions dist-tags
```

Only after steps 11 and 12, promote to stable. This publishes and moves the `latest` and `next` tags. Use the release candidate's version without the `-rc.N` suffix, here `0.0.2` for `0.0.2-rc.4`:

```bash
npm version 0.0.2
npm publish --tag latest
npm dist-tag add @your-org/your-kit@0.0.2 next
```

Include `npm-shrinkwrap.json` (highly recommended; the CLI warns without it) to pin tested dependencies and guard against supply chain attacks. It applies verbatim in users' projects, including `npm ci` in the Functions build, where dev-only entries can fail with `EBADPLATFORM`; you may need to strip `"dev": true` entries and `devDependencies` from the published copy. In a monorepo, set `repository.directory` so the npm link points to the right folder.

### 11. Test as a function kit

With `firebase-tools` `>= 15.32.0`, install the published pre-release:

```bash
firebase functions:kits:install --package <your-package-name>@<your-prerelease-version>
```

Then deploy (creates cloud resources; confirm the project):

```bash
firebase deploy --only functions:<your-kit-instance-id>
```

Repeat the step 9 checks. Kit functions are named `kit-<instance-id>-<method-name>`, which allows multiple instances.

### 12. Test migration replacement

Install a working extension instance and follow [users migration](./users-migrate.md), with `firebase ext:migrate --package` or the kit commands.

### 13. Notify users and Google

Add this to the `README.md` of the extension's GitHub repository:

```markdown
<!-- FIREBASE_EXTENSION_REPLACEMENT: extension="<your-extesion-id>" package="<your-npm-package-name>" -->
> [!WARNING]
> **Deprecation Notice:** The Firebase Extension `<your-extension>` is deprecated. Migrate to the [<your-npm-package-name>](<link-to-your-npm-package>) package.
```

Google scans known extension READMEs for the comment and records the replacement in [`replacements.json`](https://github.com/firebase/firebase-tools/blob/be0000e18311c2e843032c26782738fa893cc6c3/src/extensions/replacements.json) in `firebase-tools`, which also shows which README is scanned. The official list is updated weekly.

## Options / Props

| In the extension | In the kit |
| --- | --- |
| `params` | Cloud Functions params (step 4) |
| `type: secret` params | `defineSecret` (step 4) |
| `apis` | `requiresAPI(...)` (step 6) |
| `roles` | `requiresRole(...)` (step 6) |
| `resources` (event and task queue functions) | Exported package functions (step 3) |
| `onInstall` | `afterFirstDeploy` (step 7) |
| `onUpdate` / `onConfigure` | `afterRedeploy` (step 7) |
| `EXT_INSTANCE_ID` | `FIREBASE_KIT_INSTANCE_ID` (step 4) |
| `ext-<instanceId>-<function>` | `<function>`, optionally prefixed |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/migrate (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date)
- `handleDocumentWrite` and `getHandlerContext` in the region example are not `firebase-functions` APIs. They are helpers of the BigQuery kit; `getHandlerContext` is defined in its [`index.ts`](https://github.com/firebase/extensions/blob/b3e42bdc42037f664ed8dd496862adb3814fbcfe/kits/firestore-bigquery-export/src/index.ts). Replace them with your own handler.
- The `expr` change: converting a param to a string in a template literal gives `params.MAIL_COLLECTION` (firebase-functions 7.4.1 `Param.toString()`), not the collection name. `expr` from `firebase-functions/params` builds the path expression.
- Some before/after worked examples and sample CLI output are left out.
- `<your-extesion-id>` is spelled as in the official template.
- For the BigQuery kit, `afterFirstDeploy` targets `initBigQuerySync` and `afterRedeploy` targets `setupBigQuerySync`.
- Migration questions and updates: `firebase-extensions-migrator-support-external@google.com`. To join the group, email `firebase-extensions-migrator-support-external+subscribe@google.com` and **reply** to the membership request email; do not click "Join This Group".

## Related

- [Migrate as a user](./users-migrate.md)
- [Functions in extensions](./publishers-functions.md)
- [Deprecation FAQ](./faq-and-troubleshooting.md)
