---
source: https://firebase.google.com/docs/extensions/users/migrate-self-created
---

# Migrate to a self-created function kit

If a publisher has not published an official replacement kit on npm, fork the extension, convert it into a local function kit, test it, and then cut over.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. After that date you cannot update, reconfigure, or uninstall extensions with the console or the CLI, or fetch their configuration, which these steps need. Migrate before then. With a published kit, use [users migration](./users-migrate.md). Extension authors: [migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

### Before you begin

- Custom Docker repositories and KMS keys (CMEK) need a [manual workaround](./faq-and-troubleshooting.md).
- [Set up the CLI](https://firebase.google.com/docs/cli#setup_update_cli), [initialize a project](https://firebase.google.com/docs/cli#initialize_a_firebase_project), and use `firebase-tools` `>= 15.32.0`. Omit `--project` only if the default in `.firebaserc` is the target.
- Have the migration account roles listed in [users migration](./users-migrate.md): `roles/firebaseextensions.editor`, `roles/cloudbuild.builds.editor`, `roles/artifactregistry.writer`, `roles/run.developer`, `roles/iam.serviceAccountUser`, `roles/iam.serviceAccountCreator`, plus `roles/cloudfunctions.admin` (public endpoints needing `setIamPermissions`), `roles/secretmanager.admin` (secrets), and `roles/serviceusage.serviceUsageAdmin` (enabling new APIs).

You **must** update the extension instance to the latest version first, or the exported configuration may not match the code. Use the [console](https://console.firebase.google.com/project/_/extensions) or the CLI. The deploy applies the whole [manifest](./manifest.md) and can ask to delete unlisted instances, so confirm the project and review that prompt.

Adapted (not in the official docs): the two commands, printed on one line in the official page, are split.

```bash
firebase ext:update <extension-instance-id> --project <project-id>
firebase deploy --only extensions --project <project-id>
```

If you skip this, the CLI prompts you to upgrade when you export.

### Fork the extension into a local kit

The source must be inside your Firebase project. Clone the extension repository from GitHub, then copy its `functions/` folder and `extension.yaml`. Copying overwrites same-named files in the target directory.

```bash
mkdir -p path/to/kit
cp -r /path/to/extension-source/functions/* path/to/kit/
cp /path/to/extension-source/extension.yaml path/to/kit/.
```

Then follow steps 1 through 8 of the [publisher migration guide](./publishers-migrate.md) to convert the code to 2nd gen, keeping parameter and secret names unchanged.

### Support region and advanced parameters

The CLI generates no `index.ts` for a local kit. In the top-level `index.ts`, define `FUNCTION_DEFAULT_REGION` and call `setGlobalOptions` with the `EXT_MIGRATED_SYSTEM_<GLOBAL_OPTION>` variables that `ext:export --mode functions` writes (the CLI's [`index-kit-migration.ts`](https://github.com/firebase/firebase-tools/blob/main/templates/init/functions/typescript/index-kit-migration.ts) template does the same):

```ts
import { setGlobalOptions } from "firebase-functions";
import { MemoryOption, VpcEgressSetting, IngressSetting } from "firebase-functions/v2/options";
import { defineString } from "firebase-functions/params";

export const regionParam = defineString("FUNCTION_DEFAULT_REGION", {
  input: { text: { nonEmpty: true } },
  description: "Global default region where functions should be deployed. Can be overridden per-function.",
});

setGlobalOptions({
  region: regionParam,
  memory: (process.env.EXT_MIGRATED_SYSTEM_MEMORY as MemoryOption) ?? undefined,
  timeoutSeconds: process.env.EXT_MIGRATED_SYSTEM_TIMEOUTSECONDS
    ? Number(process.env.EXT_MIGRATED_SYSTEM_TIMEOUTSECONDS)
    : undefined,
  vpcConnectorEgressSettings:
    process.env.EXT_MIGRATED_SYSTEM_VPCCONNECTOREGRESSSETTINGS &&
    process.env.EXT_MIGRATED_SYSTEM_VPCCONNECTOREGRESSSETTINGS !== "VPC_CONNECTOR_EGRESS_SETTINGS_UNSPECIFIED"
      ? (process.env.EXT_MIGRATED_SYSTEM_VPCCONNECTOREGRESSSETTINGS as VpcEgressSetting)
      : undefined,
  vpcConnector: process.env.EXT_MIGRATED_SYSTEM_VPCCONNECTOR ?? undefined,
  maxInstances: process.env.EXT_MIGRATED_SYSTEM_MAXINSTANCES
    ? Number(process.env.EXT_MIGRATED_SYSTEM_MAXINSTANCES)
    : undefined,
  minInstances: process.env.EXT_MIGRATED_SYSTEM_MININSTANCES
    ? Number(process.env.EXT_MIGRATED_SYSTEM_MININSTANCES)
    : undefined,
  ingressSettings: (process.env.EXT_MIGRATED_SYSTEM_INGRESSSETTINGS as IngressSetting) ?? undefined,
  // Parses a comma-separated string of key:value pairs into a key-value object
  // (for example, "key1:value1,key2:value2" -> { key1: "value1", key2: "value2" }).
  labels: process.env.EXT_MIGRATED_SYSTEM_LABELS
    ? process.env.EXT_MIGRATED_SYSTEM_LABELS.split(",").reduce<Record<string, string> | undefined>(
        (acc, curr) => {
          const [key, value] = curr.split(":");
          const trimmedKey = key?.trim();
          const trimmedValue = value?.trim();
          if (!trimmedKey || !trimmedValue) {
            return acc;
          }
          acc = acc ?? {};
          acc[trimmedKey] = trimmedValue;
          return acc;
        },
        undefined,
      )
    : undefined,
});

// Re-export all functions so the Firebase CLI can deploy them
export * from "./your-functions";
```

### Test the kit in a test project

Move the fork inside your Firebase project if it is outside, then install it as a local kit. The command asks for a kit ID, an instance ID, and a test configuration, and edits `firebase.json`; configuration is stored in `.env` files under `function-kits/<kit-id>/config-<instance-id>`.

```bash
firebase functions:kits:install --directory <path-to-your-fork> --project <test-project-id>
```

Deploying creates cloud resources and IAM grants, so confirm that this is the test project.

```bash
firebase deploy --only functions:<kit-instance-id> --project <test-project-id>
```

For `firestore-bigquery-export`: create the `COLLECTION_PATH` collection (`users`) and a document named `bigquery-mirror-test`; the raw changelog should hold one creation row and the latest view the latest change event. Then delete the document: it leaves the latest view and a `DELETE` event is appended to the changelog.

```sql
SELECT * FROM `PROJECT_ID.analytics.users_raw_changelog`
```

```sql
SELECT * FROM `PROJECT_ID.analytics.users_raw_latest`
```

```sql
SELECT *
   FROM `PROJECT_ID.analytics.users_raw_changelog`
   WHERE document_name = "bigquery-mirror-test"
   ORDER BY timestamp ASC
```

Optional cleanup. This deletes all cloud resources created by the kit deploy and the instance configuration (and the `firebase.json` kit entry if it was the only instance), but not your source directory. Confirm the test project first.

```bash
firebase functions:kits:uninstall --instance <kit-instance-id> --project <test-project-id>
```

### Migrate the live extension

#### 1. Install the replacement kit instance

`--no-configure` skips manual configuration so the next step can export into this instance.

```bash
firebase functions:kits:install --no-configure --directory <path-to-your-fork> --project <project-id>
```

#### 2. Configure it identically to the extension

This writes parameters, environment variables, and secret references to `function-kits/<kit-name>/config-<instance-id>/.env.<project-id>`, and, if you accept the CLI prompt and the transfer succeeds, stops Extensions managing the secrets. Confirm the project first, and check the output for secret errors before you uninstall.

```bash
firebase ext:export --mode functions --instance <extension-instance-id> --kit-instance <kit-instance-id> --project <project-id>
```

#### 3. Deploy and verify, with the extension still installed

This creates functions, triggers, and IAM grants, so confirm the project first. New parameters (such as an event trigger location) are prompted now.

```bash
firebase deploy --only functions:firestore-bigquery-export --project my-project
```

Wait a few minutes for Eventarc before verifying event-triggered kits. Check the deploy log for lifecycle hooks and follow its Cloud Logging link to confirm the task succeeded. To retrigger a hook (it runs in the deployed project; confirm first):

```bash
firebase functions:lifecycle:run <hook-name> <codebase>
```

```bash
firebase functions:lifecycle:run afterFirstDeploy <kit-instance-id>
```

Verify the **kit** itself, because the extension is still working too: BigQuery rows cannot prove it (the tables deduplicate the same event). Trigger a write, then read the kit's logs:

```bash
firebase functions:log --only <function name>
```

```bash
firebase functions:list | grep kit-<kit instance id>
```

```bash
firebase functions:list | grep kit-firestore-bigquery-export
```

Sample log output is in [users migration](./users-migrate.md); undo steps are in [best practices](./migration-best-practices.md).

#### 4. Uninstall the extension

Only after verification. This **immediately destroys** the extension instance's resources and service account, so confirm the project and instance ID first. Export first (step 2): uninstalling can permanently destroy secrets that Extensions still manages.

```bash
firebase ext:uninstall <extension-instance-id> --project <project-id> --immediate
```

```bash
firebase ext:uninstall firestore-bigquery-export --project my-project --immediate
```

### Advanced: one instance for several projects

Replace `export-documents-testing` and `export-documents-production` with **one** kit instance that has `config-export-documents/.env.testing` and `.env.production`; two instances in one codebase would each be deployed to both projects. Pass `--project` on every invocation. The official example installs a published package:

```bash
firebase functions:kits:install --package @firebase-function-kits/firestore-bigquery-export --project testing --no-configure --template migration
```

The exports change secret management, so confirm each project first.

Adapted (not in the official docs): `export-documents-prod` is written as `export-documents-production`, the instance ID listed for this scenario.

```bash
# This creates the export-documents instance with an empty .env.testing file
# for the testing project. Now populate it via export:
firebase ext:export --mode functions --instance export-documents-testing \
  --kit-instance export-documents --project testing

# Repeat the export for production into the same kit instance to create
# .env.production from the export-documents-production instance:
firebase ext:export --mode functions --instance export-documents-production \
  --kit-instance export-documents --project production
```

Installing the same package later for `production` offers to reuse the `testing` instance or create a second one.

## Options / Props

| Difference from testing the extension | Local kit |
| --- | --- |
| Trigger name | `kit-<kit-instance-id>-fsexportbigquery`, not `ext-<instanceId>-fsexportbigquery` |
| Emulator | Runs as standard functions; set parameters in `.env.local`; unit test with [`firebase-functions-test`](https://firebase.google.com/docs/functions/unit-testing) |
| Provisioning | No longer driven by Extensions; if the changelog table is missing, rerun `afterFirstDeploy` (idempotent: reconciles dataset, table, views) |
| Parameters | From `.env`, so redeploys are non-interactive once it is complete |

## Notes

- Source: https://firebase.google.com/docs/extensions/users/migrate-self-created (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date)
- Sample CLI output is left out or linked.
- The official prose names `firebase functions:logs`; the command in firebase-tools 16.0.1 is `functions:log`.
- `ext:uninstall --immediate` in firebase-tools 16.0.1 warns that uninstalling permanently destroys secrets still labelled `firebase-extensions-managed`; exporting the configuration keeps them only when the secret transfer succeeds (`lib/commands/ext-export.js`: declining the prompt, or a failure with `--force`, still writes the configuration).

## Related

- [Migrate to published kits](./users-migrate.md)
- [Publisher migration (steps 1 to 8)](./publishers-migrate.md)
- [Migration best practices](./migration-best-practices.md)
