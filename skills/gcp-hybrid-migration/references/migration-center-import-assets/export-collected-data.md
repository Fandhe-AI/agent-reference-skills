---
source: https://docs.cloud.google.com/migration-center/docs/export-collected-data
---

# Export collected data to Migration Center

After discovery, the `mcdc` CLI exports the collected data to Migration Center for an online assessment, where you can view assets, view insights, create groups of assets and generate total cost of ownership (TCO) reports. The export authenticates with a service account key or a personal account (Application Default Credentials).

## Signature / Usage

### Set up authentication with a service account

Create a service account in the project `PROJECT_ID` that the later commands use:

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the account is created in the project that the role binding and the key name.

```bash
gcloud iam service-accounts create SA_NAME \
    --project=PROJECT_ID \
    --description='SA_DESCRIPTION' \
    --display-name='SA_DISPLAY_NAME'
```

Grant it the `migrationcenter.admin` role:

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member='serviceAccount:SA_NAME@PROJECT_ID.iam.gserviceaccount.com' \
    --role='roles/migrationcenter.admin'
```

Migration Center Admin is an administrator role for all Migration Center resources; the source lists only the four permissions under Options / Props as required for the export. To limit what the key can do, you can grant a custom role with those permissions instead (custom roles: `gcloud iam roles create`, `gcp-foundation`); not confirmed: whether the export needs any permission beyond the four.

Create a service account key, then copy the key file to the machine where you run the `mcdc` CLI:

```bash
gcloud iam service-accounts keys create ~/sa-private-key.json \
 --iam-account=SA_NAME@PROJECT_ID.iam.gserviceaccount.com \
 --billing-project PROJECT_ID
```

### Set up authentication with a personal account

```bash
gcloud --project PROJECT_ID auth application-default login
```

### Export the collected data

```bash
./mcdc export mc --project PROJECT_ID
```

With a service account key, provide the key file path:

```bash
./mcdc export mc --project PROJECT_ID --json-key PATH_TO_JSON_KEY
```

After the export, delete the key file from the machine and delete the key; list the keys to find its `KEY_ID`:

Adapted (not in the official docs): the key deletion is not in the source (see Notes).

```bash
gcloud iam service-accounts keys list --iam-account=SA_NAME@PROJECT_ID.iam.gserviceaccount.com
gcloud iam service-accounts keys delete KEY_ID --iam-account=SA_NAME@PROJECT_ID.iam.gserviceaccount.com
```

## Options / Props

### Required permissions

| Permission | Notes |
|------------|-------|
| `resourcemanager.projects.get` | Included in `migrationcenter.admin` |
| `migrationcenter.sources.create` | Included in `migrationcenter.admin` |
| `migrationcenter.sources.get` | Included in `migrationcenter.admin` |
| `migrationcenter.assets.reportFrames` | Included in `migrationcenter.admin` |

### Placeholders and flags

| Name | Description |
|------|-------------|
| `SA_NAME` | The name you want for the service account. |
| `SA_DESCRIPTION` | An optional description for the service account. |
| `SA_DISPLAY_NAME` | The display name for the service account. |
| `PROJECT_ID` | The name of your project. |
| `PATH_TO_JSON_KEY` | The path to the JSON key file. |
| `--json-key` | Path to the service account key file. |
| `--wait` | Optional: wait for Migration Center to finish processing the assets and check that all the work succeeded. |

## Notes

- Before you begin: complete discovery, activate Migration Center in the Google Cloud console, and enable the Cloud Resource Manager API. To get the permissions, ask your administrator to grant the Migration Center Admin (`migrationcenter.admin`) IAM role on the project. This role is an administrator role for Migration Center; the four permissions above are the ones the source lists as required (see the text under "Set up authentication with a service account").
- Security: service account keys are a security risk if not managed correctly. The source recommends choosing a more secure alternative to service account keys whenever possible, and if you must use a key, you are responsible for the security of the private key (see best practices for managing service account keys: https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys). It is recommended that you set an expiration date for the key; without one the generated key has no expiration and you must delete it manually. A key acquired from an external source must be validated before use. Service account key creation might be disabled for your organization.
- The source recommends creating the service account from Cloud Shell, which already has the Google Cloud CLI; to use your personal account, install and initialize the gcloud CLI.
- After the export completes, the discovery client prints a link to see your assets in Migration Center.
- The source shows Linux and Windows forms of the export commands; only Linux is kept. On Windows, use `mcdc.exe`.
- IAM in general (service accounts, role binding) is covered by the `gcp-foundation` skill.
- Adapted from the official docs: the source creates a service account key for the export and says that without an expiration date "you must delete it manually", but it has no deletion step. The example lists and deletes the key with `gcloud iam service-accounts keys list` / `gcloud iam service-accounts keys delete KEY-ID --iam-account=IAM_ACCOUNT` (gcloud 593.0.0 help, `gcp-foundation`).
- Adapted from the official docs: the source's `gcloud iam service-accounts create SA_NAME` has no `--project` and the page sets no default project, so the account would be created in the gcloud default project, while the role binding and the key use `SA_NAME@PROJECT_ID.iam.gserviceaccount.com`. The command passes `--project=PROJECT_ID`.
- Source: https://docs.cloud.google.com/migration-center/docs/export-collected-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [view-assets.md](./view-assets.md)
- [discover-azure-vms.md](./discover-azure-vms.md)
- [troubleshoot-discovery-client-cli.md](./troubleshoot-discovery-client-cli.md)
