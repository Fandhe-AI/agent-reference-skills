---
source: https://firebase.google.com/docs/extensions/migration-best-practices
---

# Function kit management and migration best practices

After [migrating from an extension](./users-migrate.md), kit instances are standard 2nd gen Cloud Functions. This page covers installing a kit directly from npm, changing its parameters and global options, upgrading it, rolling back, and saving extension configurations for later.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. After that date you cannot update, reconfigure, or uninstall extensions with the console or the CLI, or fetch their configuration. Users: [migrate as a user](./users-migrate.md). Extension authors: [migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

### Install and deploy a kit (without migrating an extension)

Installing writes files into your project (`function-kits/<kit>/source`, `firebase.json`) and runs npm. Confirm the project first.

```bash
firebase functions:kits:install --package <npm-package-name>
```

```bash
firebase functions:kits:install --package @firebase-function-kits/firestore-bigquery-export --project my-project
```

The CLI prompts for a kit name, an instance name, and the parameters, then lists what the first deploy will create, enable, and grant:

```text
i  functions: At the first deploy, the following functions will be created in your project:
- kit-firestore-bigquery-export-fsexportbigquery
- kit-firestore-bigquery-export-initBigQuerySync
- kit-firestore-bigquery-export-setupBigQuerySync
i  functions: At the first deploy, the following Task Queues will be created in your project:
- kit-firestore-bigquery-export-initBigQuerySync
- kit-firestore-bigquery-export-setupBigQuerySync
i  functions: At the first deploy, the following APIs will be enabled in your project:
- bigquery.googleapis.com
- cloudtasks.googleapis.com
i  functions: At the first deploy, the following roles will be granted to the kit service account:
- BigQuery Data Editor
- BigQuery User
- Cloud Datastore User
- Eventarc Event Receiver
- roles/run.invoker
⚠  functions: Please review the changes above. If you do not want them applied to your project, uninstall this kit before running firebase deploy.
```

Deploying creates the functions, a service account with IAM roles, Eventarc triggers, and Cloud Tasks queues, and enables APIs. Review the list above and confirm the project first.

```bash
firebase deploy --only functions:<kit-instance-id>
```

```bash
firebase deploy --only functions:firestore-bigquery-export --project my-project
```

### Uninstall a kit

This deletes all instances, their running resources and configurations, and removes the kit source from disk. Confirm the project first.

```bash
firebase functions:kits:uninstall --kit <kit-id>
```

To remove one instance only (if it is the last one, the whole kit is uninstalled):

```bash
firebase functions:kits:uninstall --instance <kit-instance-id>
```

### Update configuration

Parameters are stored per instance and project, for example `function-kits/firestore-bigquery-export/config-firestore-bigquery-export/.env.my-project`:

```text
DATASET_LOCATION=us
BIGQUERY_PROJECT_ID=my-project
DATABASE=eu-testing
DATABASE_REGION=eur3
COLLECTION_PATH=posts
DATASET_ID=firestore_export
TABLE_ID=posts
FUNCTION_DEFAULT_REGION=us-west1
```

Edit a value directly, or delete its line (for example `COLLECTION_PATH=posts`) and redeploy the instance to be prompted for it.

### Upgrade a kit

Check for outdated packages (including the kit and the Cloud Functions SDK) from `function-kits/<your-kit-id>/source`:

```bash
npm outdated
```

Update to the latest non-breaking version (major versions are excluded). These commands change your local source only.

```bash
npm update --save
```

To update only the kit package:

```bash
npm update <package-name> --save
```

To move to the latest major version, which can introduce breaking changes:

Adapted (not in the official docs): `npm install` replaces `npm update`.

```bash
npm install --save <npm-package-name>@latest
```

Read the release notes first for any steps needed before or after deployment. Then redeploy each instance. The next command redeploys **all** functions in the project, including all kits, so confirm the project first.

```bash
firebase deploy --only functions
```

**Warning:** Google does not review or validate function kits it did not publish. Whenever you update a package, make sure you trust the publisher and verify that the package is uncompromised before deploying it.

### Undo a migration

1. **Reinstall the extension first**, using the kit's `.env` file for the configuration values.
2. After the extension is deployed, uninstall the kit instance. This deletes its running resources and configuration (the whole kit if it is the last instance), so confirm the project first.

```bash
firebase functions:kits:uninstall --instance <kit-instance-id> --project <project-id>
```

**Warning:** do **not** uninstall the kit before reinstalling the extension, or the CLI deletes the `.env` file with your extension's configuration values. If you want to avoid running both at once, back up that `.env` file before uninstalling the kit.

### Save extension configurations for later

After March 31, 2027 you cannot fetch an existing extension configuration. If you cannot migrate before then, save it now.

1. List the instance IDs:

```bash
firebase ext:list --project <project-id>
```

With [jq](https://jqlang.org/) installed, print only the IDs:

```bash
firebase ext:list --json --project <project-id> | jq -r '.result[].instanceId'
```

2. Export each instance. If you accept the CLI prompt and the transfer succeeds, secrets bound to it stop being managed by Extensions (see [FAQ](./faq-and-troubleshooting.md)); check the output for secret errors. Local `.env` files are written, so confirm the project first.

```bash
firebase ext:export --mode functions --project <project-id> --instance <your-instance-id>
```

```bash
firebase ext:export --mode functions --project my-project --instance firestore-bigquery-export
```

Each export creates `<instance-id>/.env.<project-id>` in your Firebase project.

3. Move the exported `.env` files somewhere else until you need them or decide to delete them. The CLI suggests explicitly adding or excluding them from version control.

## Options / Props

| Effect of installing and deploying a kit | Detail |
| --- | --- |
| `function-kits/<kit>/source` | Kit source with an `index.ts` that re-exports the package and sets a parameter for a per-instance location |
| `function-kits/<kit>/config-<instance>/.env.<project-id>` | Entered configuration; new parameters are prompted on the next deploy |
| Google Cloud resources | Service account with IAM roles, functions, Eventarc triggers, Cloud Tasks queues |

## Notes

- Source: https://firebase.google.com/docs/extensions/migration-best-practices (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date)
- Corrected: the official command for the latest major version is `npm update --save <npm-package-name>@latest`. npm 11.6.2 rejects it with `EUPDATEARGS` ("Update arguments must only contain package names"); `npm install --save <npm-package-name>@latest` installs the new major version.
- Sample CLI output is reduced to the lines the text refers to, and the sample `.env` file is shortened.
- To change [global options](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.globaloptions) for an instance, edit `function-kits/<your-kit-id>/source/src/index.ts`. Set values there to share them across all instances; otherwise create [parameters](https://firebase.google.com/docs/functions/config-env#params) set per instance, as documented in `index.ts`.
- The same kit can have several instances in one project (repeat install and deploy), and one instance can be deployed to several projects with different configurations. See the advanced migrations in [users migration](./users-migrate.md).
- Stay up to date with publisher releases, especially security fixes. A tool such as Dependabot can watch the kit directory.

## Related

- [Migrate as a user](./users-migrate.md)
- [Self-created function kit](./users-migrate-self-created.md)
- [Deprecation FAQ](./faq-and-troubleshooting.md)
