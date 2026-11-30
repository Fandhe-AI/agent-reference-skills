---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account
---

# create-service-account Tool Reference

Applies to **Apigee hybrid** v1.17. `create-service-account` is a command-line tool provided with Apigee hybrid that creates Google Cloud service accounts with the roles individual hybrid components need and downloads the key files you can use in your overrides file. It creates accounts in your current Google Cloud project or the project you specify.

## Signature / Usage

### Prerequisites

The `gcloud` CLI must be installed. The source says users invoking the tool should have the `Service Account Admin` role, but the tool also downloads keys and assigns the IAM roles listed below to the accounts it creates. The Service Account Admin role (`roles/iam.serviceAccountAdmin`) contains `iam.serviceAccounts.create` but not `iam.serviceAccountKeys.create` or `resourcemanager.projects.setIamPolicy`. Downloading key files needs `iam.serviceAccountKeys.create` (for example Service Account Key Admin, `roles/iam.serviceAccountKeyAdmin`; not needed with `--skip-key-download`), and granting roles in the project's allow policy needs `resourcemanager.projects.setIamPolicy` (for example Project IAM Admin, `roles/resourcemanager.projectIamAdmin`). The project can be set with a `PROJECT_ID` environment variable or the `--project-id` flag; otherwise the current gcloud project is used.

```bash
gcloud config list project
```

```bash
gcloud config set project PROJECT_ID
```

### Location and permissions

The tool is in `$APIGEE_HELM_CHARTS_HOME/apigee-operator/etc/tools/`. Verify that it is executable:

```bash
./create-service-account --help
```

If the output says `permission denied`, make the file executable (for example `chmod` on Linux, macOS or UNIX; Windows Explorer or `icacls` on Windows):

```bash
chmod +x ./create-service-account
```

### Create service accounts for production

The `--help` and `chmod` commands above run in `tools/`; the examples below call the tool as `./tools/create-service-account`, so run them from its parent, `$APIGEE_HELM_CHARTS_HOME/apigee-operator/etc/`.

Creates all service accounts with their default names; the key files are downloaded to `./tools/service-accounts`.

```bash
./tools/create-service-account --prod
```

### Single service account for non-production

Creates one account named `apigee-non-prod` with all the IAM roles and downloads its key to `./tools/service-accounts`.

```bash
./tools/create-service-account --non-prod
```

### Give a single production service account a custom name

```bash
./tools/create-service-account --prod apigee-cassandra --name my-cassandra-sa
```

### Syntax

```text
create-service-account [flags] 
```

## Options / Props

### Flags

| Flag | Values | Description |
|---|---|---|
| `--dir` `-d` | directory name | Output directory for the key files. Created if it does not exist; existing files with the same names are overwritten. Default: the `service-accounts/` directory within the directory where `create-service-account` resides. |
| `--prod` | service account name (optional) | Creates service accounts for a production environment. This is the default when no deployment-type flag is given. With no name it creates all the service accounts used by Apigee hybrid; pass a name (for example `--prod apigee-cassandra`) to create only one. |
| `--non-prod` | service account name (optional) | Creates a single service account with all the IAM roles bound to it. Named `apigee-non-prod` unless you pass a name (for example `--non-prod my-account`). |
| `--name` `-n` | service account name | Changes only what the account is called, never which roles it receives. `--prod SA_NAME --name NAME` creates one production account named NAME with the role of SA_NAME. `--prod --name NAME` with no SA_NAME is an error. `--non-prod SA_NAME --name NAME`: `--name` takes precedence and the tool logs a `[WARNING]`. `--non-prod --name NAME` names the single non-production account NAME. |
| `--skip-key-download` | none | Creates the accounts and assigns roles but does not download JSON key files; use it when you do not need them, such as with the Workload Identity Federation for GKE authentication methods. |
| `--help` `-h` | none | Displays help text. |
| `--project-id` `-i` | project id | Project ID in which to create the accounts. If both the flag and the `PROJECT_ID` environment variable are set, the flag takes precedence and the tool logs a `[WARNING]`. The tool logs which source the ID was read from. If neither is set, the project in your current gcloud configuration is used. |

### Production service accounts created by `--prod`

| Service account | IAM role | Email | Cert file |
|---|---|---|---|
| `apigee-cassandra` | `roles/storage.objectAdmin` | `apigee-cassandra@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-cassandra.json` |
| `apigee-guardrails` | `roles/serviceusage.serviceUsageViewer` | `apigee-guardrails@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-guardrails.json` |
| `apigee-logger` | `roles/logging.logWriter` | `apigee-logger@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-logger.json` |
| `apigee-mart` | `roles/apigeeconnect.Agent` | `apigee-mart@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-mart.json` |
| `apigee-metrics` | `roles/monitoring.metricWriter` | `apigee-metrics@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-metrics.json` |
| `apigee-mint-task-scheduler` | No role assigned | `apigee-mint-task-scheduler@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-mint-task-scheduler.json` |
| `apigee-runtime` | No role assigned | `apigee-runtime@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-runtime.json` |
| `apigee-synchronizer` | `roles/apigee.synchronizerManager` | `apigee-synchronizer@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-synchronizer.json` |
| `apigee-watcher` | `roles/apigee.runtimeAgent` | `apigee-watcher@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-watcher.json` |

### Account created by `--non-prod`

| Service account | IAM roles | Email | Cert file |
|---|---|---|---|
| `apigee-non-prod` | `roles/apigee.runtimeAgent`, `roles/apigee.synchronizerManager`, `roles/apigeeconnect.Agent`, `roles/logging.logWriter`, `roles/monitoring.metricWriter`, `roles/serviceusage.serviceUsageViewer`, `roles/storage.objectAdmin` | `apigee-non-prod@PROJECT_ID.iam.gserviceaccount.com` | `PROJECT_ID-apigee-non-prod.json` |

## Notes

- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- The Project ID is part of the key file name and service account email: for a project `my-hybrid-project`, the logger key file is `my-hybrid-project-apigee-logger.json` and the email is `apigee-logger@my-hybrid-project.iam.gserviceaccount.com`. Before creating anything the tool prints the resolved deployment type, project and output directory.
- The tool cannot create the `apigee-org-admin` service account used to enable synchronizer access; use the Google Cloud console or the IAM APIs.
- The downloaded key files are credentials; protect them (see "Choosing service account authentication methods" for Kubernetes secrets, Vault and keyless options). `--dir` overwrites existing files with the same names.
- `--non-prod` creates one account with all roles; the source does not recommend it for production (see "About service accounts").
- Corrected from the official docs: "users invoking the utility should have the role `Service Account Admin`" names only one role. The IAM predefined roles pages (https://docs.cloud.google.com/iam/docs/roles-permissions/iam and https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager, retrieved 2026-11-14) list `roles/iam.serviceAccountAdmin` without `iam.serviceAccountKeys.create` and without `resourcemanager.projects.setIamPolicy`; `iam.serviceAccountKeys.create` is in `roles/iam.serviceAccountKeyAdmin` and `resourcemanager.projects.setIamPolicy` in `roles/resourcemanager.projectIamAdmin`. The source does not say which API calls the tool makes.
- Distance line: service accounts and IAM roles in general are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sa-about.md](./sa-about.md)
- [sa-authentication-methods.md](./sa-authentication-methods.md)
- [install-download-charts.md](./install-download-charts.md)
