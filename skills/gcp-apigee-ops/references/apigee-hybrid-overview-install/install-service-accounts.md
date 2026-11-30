---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-service-accounts
---

# Set up Apigee hybrid service accounts (v1.17)

Step 4 of the Apigee hybrid v1.17 installation: create the Google Cloud service accounts that Apigee hybrid needs and assign IAM roles to them with the `create-service-account` tool shipped in the Apigee Helm charts. The procedure depends on how you authenticate service accounts.

## Signature / Usage

Uses `$APIGEE_HELM_CHARTS_HOME` (the directory where you downloaded the Apigee Helm charts, defined in Step 2) and `$PROJECT_ID` (your Google Cloud project ID). Both variables are optional; if you did not define them, substitute the directory path or project ID.

### The `create-service-account` tool layout

```text
$APIGEE_HELM_CHARTS_HOME/
    └── apigee-operator/
        └── etc/
            └── tools/
                └── create-service-account
```

Verify you can execute it:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" --help
```

If your output says `permission denied`, make the file executable (for example with `chmod` in Linux, MacOS, or UNIX, or with the `icacls` command in Windows):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
chmod +x "${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account"
```

### Kubernetes Secrets, Vault, WIF for GKE, WIF on other platforms: production

Make sure the `PROJECT_ID` environment variable is defined (or add `--project-id PROJECT_ID` to the command):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
echo "${PROJECT_ID}"
```

Create the service accounts (you may be prompted to create each service account; respond with `y`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod \
  --dir "${APIGEE_HELM_CHARTS_HOME}/service-accounts"
```

WIF for GKE does not need the key files. To create the service accounts and assign their IAM roles without downloading JSON keys, run the tool with `--skip-key-download` instead (the source has no example that combines it with `--prod`; for non-prod use `--non-prod --skip-key-download` the same way):

Adapted (not in the official docs): a WIF for GKE variant that adds `--skip-key-download` (from the flag list on this page) and leaves out `--dir`, so no key files are written.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod \
  --skip-key-download
```

Expected key files in the `service-accounts` directory (Kubernetes Secrets and Vault only):

```text
ls $APIGEE_HELM_CHARTS_HOME/service-accounts/
my-project-apigee-cassandra.json    my-project-apigee-mint-task-scheduler.json
my-project-apigee-guardrails.json   my-project-apigee-runtime.json
my-project-apigee-logger.json       my-project-apigee-synchronizer.json
my-project-apigee-mart.json         my-project-apigee-watcher.json
my-project-apigee-metrics.json
```

### Non-prod (same four authentication methods)

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --non-prod \
  --dir "${APIGEE_HELM_CHARTS_HOME}/service-accounts"
```

```text
ls $APIGEE_HELM_CHARTS_HOME/service-accounts/
my-project-apigee-non-prod.json
```

### WIF for GKE and WIF on other platforms: verify the Google service accounts

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts list --project "${PROJECT_ID}"
```

```text
DISPLAY NAME                EMAIL                                                          DISABLED
apigee-cassandra            apigee-cassandra@my-project.iam.gserviceaccount.com            False
apigee-guardrails           apigee-guardrails@my-project.iam.gserviceaccount.com           False
apigee-mart                 apigee-mart@my-project.iam.gserviceaccount.com                 False
apigee-metrics              apigee-metrics@my-project.iam.gserviceaccount.com              False
apigee-mint-task-scheduler  apigee-mint-task-scheduler@my-project.iam.gserviceaccount.com  False
apigee-runtime              apigee-runtime@my-project.iam.gserviceaccount.com              False
apigee-synchronizer         apigee-synchronizer@my-project.iam.gserviceaccount.com         False
apigee-watcher              apigee-watcher@my-project.iam.gserviceaccount.com              False
```

### JSON files: production (one key file per chart directory)

Because Helm does not support referencing files outside of the chart directory, create each service account key file in the chart directory for the corresponding hybrid component:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-cassandra \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-datastore"

"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-guardrails \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-operator"

"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-logger \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-telemetry"

"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-mart \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-org"

"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-metrics \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-telemetry"

"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-runtime \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-env"

"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-synchronizer \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-env"

"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-watcher \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-org"
```

If you are enabling Monetization for Apigee hybrid (Apigee hybrid v1.15.1 and later):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --prod apigee-mint-task-scheduler \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-org"
```

### JSON files: non-prod (one account, copied into each chart)

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
"${APIGEE_HELM_CHARTS_HOME}/apigee-operator/etc/tools/create-service-account" \
  --non-prod \
  --dir "${APIGEE_HELM_CHARTS_HOME}/apigee-datastore"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
ls "${APIGEE_HELM_CHARTS_HOME}/apigee-datastore"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
cp "${APIGEE_HELM_CHARTS_HOME}/apigee-datastore/SA_FILE_NAME" "${APIGEE_HELM_CHARTS_HOME}/apigee-operator/"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
cp "${APIGEE_HELM_CHARTS_HOME}/apigee-datastore/SA_FILE_NAME" "${APIGEE_HELM_CHARTS_HOME}/apigee-telemetry/"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
cp "${APIGEE_HELM_CHARTS_HOME}/apigee-datastore/SA_FILE_NAME" "${APIGEE_HELM_CHARTS_HOME}/apigee-org/"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
cp "${APIGEE_HELM_CHARTS_HOME}/apigee-datastore/SA_FILE_NAME" "${APIGEE_HELM_CHARTS_HOME}/apigee-env/"
```

## Options / Props

### Production service accounts

| Service account | IAM roles | Apigee Helm chart |
|---|---|---|
| `apigee-cassandra` | Storage Object Admin | `apigee-datastore` |
| `apigee-guardrails` | Service Usage Viewer | `apigee-operator` |
| `apigee-logger` | Logs Writer | `apigee-telemetry` |
| `apigee-mart` | Apigee Connect Agent | `apigee-org` |
| `apigee-metrics` | Monitoring Metric Writer | `apigee-telemetry` |
| `apigee-mint-task-scheduler` (required only if you are using Monetization for Apigee hybrid) | No role required | `apigee-org` |
| `apigee-runtime` | No role required | `apigee-env` |
| `apigee-synchronizer` | Apigee Synchronizer Manager, Storage Object Admin | `apigee-env` |
| `apigee-watcher` | Apigee Runtime Agent | `apigee-org` |

### Non-prod service account

| Service account | IAM roles | Apigee Helm charts |
|---|---|---|
| `apigee-non-prod` | Storage Object Admin, Service Usage Viewer, Logs Writer, Apigee Connect Agent, Monitoring Metric Writer, Apigee Synchronizer Manager, Apigee Runtime Agent | `apigee-datastore`, `apigee-operator`, `apigee-telemetry`, `apigee-org`, `apigee-env` |

### `create-service-account` flags

| Flag | Description |
|---|---|
| `--prod` | Creates all the supported production service accounts. This is the default: if you run the tool with neither `--prod` nor `--non-prod`, it behaves as if you passed `--prod`. |
| `--prod SA_NAME` | Creates a single named production service account, for example `--prod apigee-cassandra`. |
| `--non-prod` | Creates a single non-production service account that has all the IAM roles, named `apigee-non-prod`. |
| `--non-prod SA_NAME` | Creates the single non-production service account with the name `SA_NAME` instead of `apigee-non-prod`, for example `--non-prod my-non-prod-sa`. |
| `--name NAME` / `-n NAME` | Names the single created service account `NAME`. It changes only what the account is called, never which IAM roles it receives. Use `--prod SA_NAME --name NAME` to give a single production service account another name. Not valid with a bare `--prod`; with `--non-prod` it takes precedence over a positional `SA_NAME`. |
| `--project-id PROJECT_ID` | Sets the Google Cloud project ID. If both `--project-id` and the `PROJECT_ID` environment variable are set, `--project-id` takes precedence and the tool logs a warning. The tool always logs which project ID source it used and prints the resolved deployment type, project, and output directory before it creates any service accounts. |
| `--dir DIRECTORY` | Writes the service account key files to `DIRECTORY`. |
| `--skip-key-download` | Creates the service accounts and assigns their IAM roles but does not download the JSON key files; use it when you do not need the key files, such as with the Workload Identity Federation for GKE authentication methods. |
| `--help` | Prints the full usage, including the list of supported production service account names. |

### Authentication methods

| Method (selection tab) | Source note |
|---|---|
| Kubernetes secrets | Use `--dir` to create a directory for the key files you store in Kubernetes Secrets. |
| Service account JSON key files ("JSON files") | Key file per chart directory (see above). |
| Vault | Use `--dir` to create a directory for the key files you store in Vault. |
| Workload Identity Federation for GKE ("WIF for GKE") | No key files needed; create the accounts with `--skip-key-download`. The source says you may delete the `service-accounts` directory afterwards; deleting the local directory does not delete the keys from the service accounts, so delete keys you downloaded but do not use with `gcloud iam service-accounts keys delete KEY_ID --iam-account=SA_EMAIL` (see `gcp-foundation`). |
| Workload Identity Federation on other platforms ("WIF on other platforms") | The source states the same optional deletion of the `service-accounts` directory (its wording refers to WIF for GKE). |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. For production installations create a separate service account for each component (runtime, mart, metrics, mint, and so on); for non-prod installations a single service account applies to all components and holds all the roles listed above.
- Key files: JSON key files are credentials. The source lists the authentication methods (Kubernetes secrets, JSON key files, Vault, Workload Identity Federation) and says that `--skip-key-download` "creates the service accounts and assigns their IAM roles but does not download the JSON key files. Use this flag when you do not need the key files, such as with the Workload Identity Federation for GKE authentication methods." The JSON-file method puts one key file inside each chart directory, so keep those directories out of source control.
- Adapted from the official docs: the WIF for GKE variant with `--skip-key-download` is added. The source uses the same `--prod --dir` (or `--non-prod --dir`) command for every authentication method, including WIF for GKE, and only says "You will not need the service account key files for Workload Identity Federation for GKE. You may delete the `service-accounts` directory after you are done."
- Source inconsistency: the WIF verification sample output lists eight service accounts and no `apigee-logger`, while the production key-file steps on the same page create `my-project-apigee-logger.json` and the roles table assigns Logs Writer to `apigee-logger` for `apigee-telemetry`.
- The key file names shown (`my-project-apigee-*.json`) use `my-project` as the project ID; the non-prod copy step uses `SA_FILE_NAME` as a placeholder for the generated file name.
- In the `--prod` examples the tool may prompt to create each service account; respond with `y`.
- The WIF verification step in the source refers to "the Google service accounts" with a stray quotation mark; the Windows `icacls` command and the `tree -P *.json` tip are not reproduced. The sample `ls` output for each chart directory (JSON files, production) is omitted.
- `$APIGEE_HELM_CHARTS_HOME` is left unquoted in the `text` sample outputs (`ls $APIGEE_HELM_CHARTS_HOME/service-accounts/`) as the source writes them; quote it (`"${APIGEE_HELM_CHARTS_HOME}"`) when you run the command, as in the commands above.
- Distance line: service accounts, roles and Workload Identity Federation in general are in `gcp-foundation`; Secret Manager is in `gcp-security`. This page only covers Apigee hybrid's accounts.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-service-accounts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-create-namespace.md](./install-create-namespace.md)
- [install-enable-control-plane-access.md](./install-enable-control-plane-access.md)
- About service accounts (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about
- `create-service-account` (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account
- Service account authentication methods (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-authentication-methods
