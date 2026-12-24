---
source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting
---

# Extensions deprecation FAQ and troubleshooting

Answers about the shutdown of the Firebase Extensions service, the migration paths, data loss and permission risks, and the manual workaround for custom Docker repositories and KMS keys.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep executing indefinitely, but after that date you cannot update, reconfigure, or uninstall them with the console or the CLI, or download their configuration. Users: [migrate as a user](./users-migrate.md). Extension authors: [migrate as a publisher](./publishers-migrate.md). The official page, retrieved on 2026-12-23, still says that additional migration guidance and tools "will be released in September 2026".

## Signature / Usage

If a kit's lifecycle step (for example resource provisioning) fails or does not run:

1. Verify that the Cloud Functions runtime service account has the required IAM roles. For `firestore-bigquery-export` these include `roles/bigquery.dataEditor` (create resources and insert rows), `roles/bigquery.user` (run jobs and build views), and `roles/cloudtasks.enqueuer` (enqueue the provisioning task).
2. Confirm that the caller has `roles/cloudtasks.enqueuer` permissions.
3. Rerun the lifecycle command. This runs the kit's setup task in the deployed project, so confirm the project the CLI targets first.

   Adapted (not in the official docs): the hook name `afterInstall` is replaced with `afterFirstDeploy`.

   ```bash
   firebase functions:lifecycle:run afterFirstDeploy KIT_INSTANCE_ID
   ```

4. Check Cloud Logging for both the trigger function and the task queue execution.

### Data loss and downtime during migration

- **Trigger disruption:** if old triggers are deleted before new ones are active, events (for example Cloud Firestore document writes) in the gap are **missed and permanently lost**. Deploy the replacement kit and validate it **before** removing the extension.
- **Permission gaps:** if the new codebase lacks IAM permissions, operations such as writing to BigQuery fail silently or crash at runtime. Declarative security should mitigate this if the first kit deploy is done by an account that can query and set roles and generate a service account.

For the Firestore-to-BigQuery export extension, use an **overlap-based cutover** (the default with migration to kits), not a gap-based one:

1. Deploy the replacement function kit while the extension is still installed and running. Wait a few minutes for Eventarc to fully provision.
2. Write a test document to the watched Cloud Firestore collection and verify that the new self-managed function writes a corresponding row (with a new event ID) to the BigQuery changelog table.
3. Once confirmed, immediately uninstall or disable the legacy extension to stop double writing. See [users migration](./users-migrate.md) for the command.
4. Keep the overlap window as short as possible, to limit the cost of duplicate processing and possible duplicate rows in the raw changelog.
5. In most cases the raw changelog table (`*_raw_changelog`) deduplicates by `insertID`, and even with duplicate rows the latest view (`*_raw_latest`) will be correct.

Details, including how to recover from data loss, are in the [kit's README](https://github.com/firebase/extensions/tree/kits/kits/firestore-bigquery-export#migrating-from-the-extension).

### Docker repository or KMS key workaround

Cloud Functions for Firebase does not currently support configuring a Docker repository or KMS key. To keep these settings from an extension, apply them to the new kit's functions with the gcloud CLI.

Prerequisites: first deploy the function kit by following the migration guide, so that the functions exist in Google Cloud. Then define the variables:

Adapted (not in the official docs): the `PROJECT_NUMBER` command substitution is enclosed in double quotes.

```bash
export PROJECT_ID="YOUR_PROJECT_ID"
export FUNCTION_REGION="YOUR_REGION"          # e.g. us-east1
export KIT_NAME="YOUR_KIT_NAME"                # e.g. firestore-bigquery-export
export SOURCE_DIR="YOUR_KIT_SOURCE_DIR"       # e.g. "./function-kits/${KIT_NAME}/source"
export REPO_NAME="YOUR_DOCKER_REPO_NAME"
export KEY_RING="YOUR_KMS_KEY_RING"
export KEY_NAME="YOUR_KMS_KEY_NAME"

# Retrieve Project Number automatically
export PROJECT_NUMBER="$(gcloud projects describe "$PROJECT_ID" --format="value(projectNumber)")"
```

Pre-create `.gcloudignore` in the kit's source root so compiled build files are not ignored by `.gitignore`. This overwrites any existing `.gcloudignore` there.

```bash
cat << 'EOF' > "${SOURCE_DIR}/.gcloudignore"
.gcloudignore
.git
.gitignore

node_modules
#!include:.gitignore
!lib/**
EOF
```

For KMS keys, grant decryption access to the service agents. This changes IAM on the KMS key, so confirm `PROJECT_ID` and the key first.

```bash
for SERVICE_ACCOUNT in \
  "service-${PROJECT_NUMBER}@serverless-robot-prod.iam.gserviceaccount.com" \
  "service-${PROJECT_NUMBER}@gcf-admin-robot.iam.gserviceaccount.com" \
  "service-${PROJECT_NUMBER}@gcp-sa-artifactregistry.iam.gserviceaccount.com"
do
  gcloud kms keys add-iam-policy-binding "$KEY_NAME" \
    --keyring="$KEY_RING" \
    --location="$FUNCTION_REGION" \
    --project="$PROJECT_ID" \
    --member="serviceAccount:${SERVICE_ACCOUNT}" \
    --role="roles/cloudkms.cryptoKeyEncrypterDecrypter"
done
```

For Artifact Registry, grant write access to Cloud Build and read access to Cloud Run. This changes IAM on the repository, so confirm `PROJECT_ID` and the repository first.

```bash
# Grant the Cloud Build / Compute Service Account permission to write images to the repository
gcloud artifacts repositories add-iam-policy-binding "$REPO_NAME" \
  --location="$FUNCTION_REGION" \
  --project="$PROJECT_ID" \
  --member="serviceAccount:${PROJECT_NUMBER}-compute@developer.gserviceaccount.com" \
  --role="roles/artifactregistry.writer"

# Grant Cloud Run permission to pull images from the repository
gcloud artifacts repositories add-iam-policy-binding "$REPO_NAME" \
  --location="$FUNCTION_REGION" \
  --project="$PROJECT_ID" \
  --member="serviceAccount:service-${PROJECT_NUMBER}@serverless-robot-prod.iam.gserviceaccount.com" \
  --role="roles/artifactregistry.reader"
```

Then run this for **each** function in the kit. It deploys over the existing function, so confirm the project, region, and function name first.

Adapted (not in the official docs): `--source` uses `SOURCE_DIR`, the directory where `.gcloudignore` was created, instead of repeating the path.

```bash
gcloud functions deploy FUNCTION_NAME \
  --project="$PROJECT_ID" \
  --region="$FUNCTION_REGION" \
  --source="$SOURCE_DIR" \
  --docker-repository="projects/${PROJECT_ID}/locations/${FUNCTION_REGION}/repositories/${REPO_NAME}" \
  --kms-key="projects/${PROJECT_ID}/locations/${FUNCTION_REGION}/keyRings/${KEY_RING}/cryptoKeys/${KEY_NAME}"
```

Verify that the repository and key were applied:

```bash
gcloud functions describe FUNCTION_NAME \
  --region="$FUNCTION_REGION" \
  --project="$PROJECT_ID" \
  --format="yaml(state, buildConfig.dockerRepository, kmsKeyName)"
```

The workaround breaks in these cases:

1. **New kit instances:** adding an instance in `firebase.json` creates a new Cloud Functions v2 resource that uses Google-managed keys and `gcf-artifacts`. Run `gcloud` for each new instance.
2. **Function recreation:** changing a trigger type (for example HTTPS to Firestore), altering the entry point, or renaming makes the Firebase CLI delete the old function and create a new one, which loses the settings until you run `gcloud` again.
3. **Configuration drift:** the Firebase CLI does not show KMS or Docker repository status in `firebase functions:list` or diff logs.

## Options / Props

| Migration path (officially supported from September 2026) | When to use |
| --- | --- |
| Migrate to an NPM-shared function ("function kit") | Recommended for Stream Firestore to BigQuery and other kits that become available on npm. Core logic is an npm library on the Cloud Functions v2 SDK; you install it, re-export the functions, and deploy them. |
| Fork and self-manage | Recommended for all extensions without a kit on npm. Fork the open-source code, refactor triggers to 2nd gen functions with best-effort AI migration skills or manual guides, and own maintenance. |

## Notes

- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23)
- The official command for the lifecycle step uses the hook `afterInstall`. `firebase functions:lifecycle:run` in firebase-tools 16.0.1 accepts only `afterFirstDeploy` and `afterRedeploy` and throws for any other name.

### Why and what happens

- The service is being sunset because of upcoming changes and deprecations in the underlying Google Cloud infrastructure.
- Deployed extensions run on standard Google Cloud infrastructure (Cloud Functions, Eventarc, Cloud Run, Cloud Tasks) and do not stop on March 31, 2027.
- If you do nothing, after that date you cannot change parameters or environment variables, apply bug fixes, security patches, or dependency upgrades, or download the configuration needed to configure a replacement kit identically.
- Most extensions use the legacy Cloud Functions v1 SDK and older Node.js runtimes. Once Google Cloud fully decommissions those runtimes, the functions may stop running or be disabled. See [Runtime support](https://docs.cloud.google.com/functions/docs/runtime-support).
- v1 standard support ends with the Node.js 22 runtime. Upgrading to v2 during migration is strongly recommended to avoid a second migration, and is **required** for function kits.

### Replacements

- Function kits are distributed with npm and support multiple instances. Publishers decide whether to publish an official replacement; because extensions are open source, any developer can fork one into an unofficial replacement.
- Stream Firestore to BigQuery has been migrated to `@firebase-function-kits/firestore-bigquery-export`.
- You can also [create your own kit](./users-migrate-self-created.md).

### What users should do

- Unused extensions: [uninstall](./manage-installed-extensions.md) them before March 31, 2027. Afterwards the console Uninstall button and CLI commands are removed, and you must delete the Cloud Functions, Secret Manager secrets, Cloud Tasks queues, and custom IAM service accounts manually in the Google Cloud console.
- Actively used extensions: migrating to function kits is strongly recommended. If you do not migrate, update all extensions to the latest version, keep them updated, and [export their configurations](./migration-best-practices.md).
- Questions: the [user guide](./users-migrate.md), then [Firebase Support](https://firebase.google.com/support/troubleshooter/contact).

### Publishers

- Publish function kits on npm. Migrating the extension to 2nd gen functions is a prerequisite; the v2 SDK now supports declarative security and lifecycle events, so core business logic needs minimal changes. See [publisher migration](./publishers-migrate.md), which also explains how to get updates and help.

### Billing

- Migration generally does not change billing: extensions already bill for the underlying resources (function invocations, Cloud Storage, BigQuery storage and queries). Running the old extension and the replacement in parallel can add a small, temporary cost.
- The deprecation affects all Firebase and Google Cloud projects; standard billing and subscription arrangements, including specialized enterprise accounts such as Mandiant, are unaffected. SLA credit requests for deprecation downtime or complex billing exceptions go through normal billing support.

### Secrets, instances, and package managers

- Secrets: `ext:migrate` and `ext:export --mode functions` stop extensions from managing the bound Secret Manager secrets, so they stay in your project after uninstall. Delete them manually in the Google Cloud console if you want them removed. If the secret transfer is declined or fails, the secrets can stay managed by Extensions; see step 3 and the `--force` warning in [the migration guide](./users-migrate.md).
- Multiple instances: each kit has a unique kit instance ID, similar to a codebase and usable interchangeably with codebases in CLI commands. Its deployed functions are prefixed `kit-<instance-id>-`, like `ext-<extension-instance-id>-` for extensions.
- Yarn and other package managers are not supported by kit install, which runs npm commands directly. Alternative: create a source directory, install the kit package yourself, set up builds and exports (see the `index-kit` [templates](https://github.com/firebase/firebase-tools/tree/main/templates/init/functions/typescript) or an npm-installed kit), then install it as a local kit with `--directory` instead of `--package`. You then identify the kit by directory or ID, and can still add and remove instances with the kit commands.

## Related

- [Migrate as a user](./users-migrate.md)
- [Migration best practices](./migration-best-practices.md)
- [Migrate as a publisher](./publishers-migrate.md)
