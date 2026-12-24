---
source: https://firebase.google.com/docs/extensions/users/migrate
---

# Migrate installed extensions to function kits

How to replace an installed extension with a function kit (2nd gen Cloud Functions for Firebase) published on npm, using `ext:migrate` or the kit commands. The example is `firestore-bigquery-export`.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. After that date you cannot update, reconfigure, or uninstall extensions with the console or the CLI, or fetch their configuration, which these steps need. Migrate before then, or [export your configuration](./migration-best-practices.md) now. No published kit: [self-created kit](./users-migrate-self-created.md). Extension authors: [migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

### Find replacements

The console [Extensions page](https://console.firebase.google.com/project/_/extensions) shows whether each installed extension has a kit replacement, and so does the Replacement Kit column of:

```bash
firebase ext:list --project my-project
```

Without a published replacement, fork the extension ([self-created kit](./users-migrate-self-created.md)). Google does not validate or advertise unofficial kits; validate one yourself before migrating to it.

### Before you begin

- Check for custom Docker repository or KMS key (CMEK) system parameters. Kits have no replacement parameters; use the [manual workaround](./faq-and-troubleshooting.md).
- [Set up the CLI](https://firebase.google.com/docs/cli#setup_update_cli) and [initialize a project](https://firebase.google.com/docs/cli#initialize_a_firebase_project). Use `firebase-tools` `>= 15.32.0`. Omit `--project` only if the default in `.firebaserc` is the target.
- Have the [roles](#options--props) below.

### Option A (recommended): `ext:migrate`

Run once per extension instance. It can update the extension, installs and deploys the kit, and uninstalls the extension after you confirm, so confirm the project first.

```bash
firebase ext:migrate --project <project-id>
```

The command walks you through: select an extension with an official replacement; select an instance; update it to the latest version if necessary; install the kit and configure an instance identically; deploy it; verify the deploy and lifecycle hooks; uninstall the extension instance.

To name the extension or instance:

```bash
firebase ext:migrate --extension firebase/firestore-bigquery-export --project <project-id>

# or

firebase ext:migrate --ext-instance firestore-bigquery-export-abcd --project <project-id>
```

To choose a package, for example one Google does not list as official:

```bash
firebase ext:migrate --ext-instance firestore-bigquery-export-abcd --package @firebase-function-kits/firestore-bigquery-export --project <project-id>
```

**Warning:** with `--force`, `ext:migrate` deletes the extension immediately after deploying the replacement, without any verification. This can cause brief downtime even when the migration succeeds, because Eventarc can take a few minutes to provision. Verify the kit (step 4 below) **before** you accept the uninstall prompt.

**Warning:** with `--force`, `ext:migrate` also continues when transferring the Secret Manager secrets to Functions management fails, and then uninstalls the extension. The CLI warns that secrets still labelled `firebase-extensions-managed` at uninstall risk permanent data loss. Run it without `--force` when the extension uses secrets.

### Option B: the kit commands

Write down the extension instance ID and the replacement package name (both from `ext:list`). You can reorder commands or do extra work between the steps, but export the configuration into the kit before you deploy it, and uninstall only after you verify the kit.

#### 1. Upgrade the extension instance to the latest version

You **must** do this: otherwise parameters may differ from what the kit expects. Use the console or the CLI. The deploy applies the whole [manifest](./manifest.md) and can ask to delete unlisted instances, so confirm the project and review that prompt.

Adapted (not in the official docs): the two commands, printed on one line in the official page, are split.

```bash
firebase ext:update <extension-instance-id> --project <project-id>
firebase deploy --only extensions --project <project-id>
```

If you skip this, the CLI prompts you to upgrade when you export.

#### 2. Install the replacement kit instance

```bash
firebase functions:kits:install --template migration --no-configure --package <npm-package-name> --project <project-id>
```

```bash
firebase functions:kits:install --template migration --no-configure --package @firebase-function-kits/firestore-bigquery-export --project my-project
```

Write down the instance ID you choose. This creates `function-kits/<kit-name>/source` with an `index.ts` exporting the package's functions. Follow the kit's README for any extra steps.

#### 3. Configure it identically to the extension

This exports parameters, environment variables, and secret references into `function-kits/<kit-name>/config-<instance-id>/.env.<project-id>`, and, if you accept the CLI prompt and the transfer succeeds, stops Extensions managing the secrets. Confirm the project first, and check the output for secret errors before you uninstall.

```bash
firebase ext:export --mode functions --instance <extension-instance-id> --kit-instance <kit-instance-id> --project <project-id>
```

#### 4. Deploy and verify the kit, with the extension still installed

This creates functions, triggers, and IAM grants, so confirm the project first. New parameters (such as an event trigger location, since 2nd gen functions sit near their event source) are prompted now.

```bash
firebase deploy --only functions:firestore-bigquery-export --project my-project
```

Wait a few minutes for Eventarc to provision before verifying event-triggered kits. In the deploy log, check that lifecycle hooks ran:

```text
i  functions: Executing afterFirstDeploy lifecycle hook targeting: kit-firestore-bigquery-export-initBigQuerySync...
✔  functions: Successfully queued task for lifecycle hook kit-firestore-bigquery-export-initBigQuerySync in queue projects/my-project/locations/europe-west1/queues/kit-firestore-bigquery-export-initBigQuerySync.
```

Follow the Cloud Logging link that the CLI prints and check that the task completed without errors. To retrigger a failed hook (this runs the task in the deployed project; confirm it first):

```bash
firebase functions:lifecycle:run <hook-name> <codebase>
```

For a first deploy:

```bash
firebase functions:lifecycle:run afterFirstDeploy <kit-instance-id>
```

Then check that the **kit** works, not just that one of the two does: the extension is still running. For BigQuery export, rows prove nothing (both write to `*_raw_changelog` and `*_raw_latest`, which deduplicate the same event), so trigger a write and examine the kit's own logs:

```bash
firebase functions:log --only <function name>
```

Find the function names with:

```bash
firebase functions:list | grep kit-<kit instance id>
```

```bash
firebase functions:list | grep kit-firestore-bigquery-export
```

A successful write is logged like this:

```text
2026-09-25T19:52:46.328612Z I kit-firestore-bigquery-export-fsexportbigquery: Started execution of extension
2026-09-25T19:52:46.328644Z I kit-firestore-bigquery-export-fsexportbigquery: {"message":"Firestore event received by onDocumentWritten trigger","document_name":"projects/extensions-eventarc-testing/databases/(default)/documents/exported-messages/cmGP6XLyksqGdw2OgTOq","operation":0,"event_id":"9f59a2a4-1a5e-4c41-a32d-561e3c734502"}
2026-09-25T19:52:46.616064Z I kit-firestore-bigquery-export-fsexportbigquery: Completed execution of extension
```

To stop or undo the migration, see [undoing a migration](./migration-best-practices.md).

#### 5. Uninstall the extension

Only after verification, to stop duplicate processing. This **immediately destroys** the extension instance's resources and service account, so confirm the project and instance ID first. Run step 3 first: uninstalling can permanently destroy secrets that Extensions still manages.

```bash
firebase ext:uninstall <extension-instance-id> --project <project-id> --immediate
```

```bash
firebase ext:uninstall firestore-bigquery-export --project my-project --immediate
```

### Advanced: one instance for several projects

Two instances such as `export-documents-testing` and `export-documents-production` should not become two kit instances in one codebase: each `firebase deploy --project` would create both in both projects. Use **one** kit instance with `config-export-documents/.env.testing` and `.env.production`, passing `--project` on every `ext:migrate` or `functions:kits:install`.

```bash
firebase functions:kits:install --package @firebase-function-kits/firestore-bigquery-export --project testing --no-configure --template migration
```

The exports change secret management as in step 3, so confirm each project first.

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

If you installed the kit for `testing` and run `functions:kits:install` for the same package in `production`, the CLI offers to reuse that instance or install a second one.

## Options / Props

| Role for the migrating account | Condition |
| --- | --- |
| `roles/firebaseextensions.editor` | Always listed |
| `roles/cloudbuild.builds.editor` | Always listed |
| `roles/artifactregistry.writer` | Always listed |
| `roles/run.developer` | Always listed |
| `roles/iam.serviceAccountUser` | Always listed |
| `roles/iam.serviceAccountCreator` | Always listed |
| `roles/cloudfunctions.admin` | If you need `setIamPermissions` for public endpoints |
| `roles/secretmanager.admin` | If using secrets |
| `roles/serviceusage.serviceUsageAdmin` | If you need to enable new APIs |

Which roles are needed depends on what the CLI must create and configure. An account that has installed extensions and deployed functions before usually has most of them; see [granting roles](https://cloud.google.com/iam/docs/grant-role-console).

## Notes

- Source: https://firebase.google.com/docs/extensions/users/migrate (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date)
- Sample CLI output is reduced to the lines the text refers to. The truncated last log line of the official sample is omitted, and `document_name` varies with your configuration.
- The official prose names `firebase functions:logs`; the command in firebase-tools 16.0.1 is `functions:log`.
- `ext:uninstall --immediate` in firebase-tools 16.0.1 warns that uninstalling permanently destroys secrets still labelled `firebase-extensions-managed`; exporting the configuration keeps them only when the secret transfer succeeds (`lib/commands/ext-export.js`: declining the prompt, or a failure with `--force`, still writes the configuration).
- The `--force` behavior on a failed secret transfer is not in the official page; it comes from `lib/extensions/migrate.js` and `lib/commands/ext-migrate.js` in firebase-tools 16.0.1.
- `--immediate` uninstalls an extension however it was installed.

## Related

- [Self-created function kit](./users-migrate-self-created.md)
- [Migration best practices](./migration-best-practices.md)
- [Deprecation FAQ](./faq-and-troubleshooting.md)
