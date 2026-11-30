---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about
---

# About Service Accounts in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. Apigee hybrid uses Google Cloud service accounts to send log and metrics data, pull trace requests, connect to the API gateway for administrative API requests, execute backups and download proxy bundles. One service account could do all of this, but for production Apigee recommends several service accounts, each assigned to one task with its own roles, which compartmentalizes access.

## Signature / Usage

The `create-service-account` tool ships in the downloaded Helm charts, creates the hybrid component service accounts, assigns the roles and downloads the keys:

```text
APIGEE_HELM_CHARTS_HOME/
└── apigee-operator/
    └── etc/
        └── tools/
            └── create-service-account
```

The commands below call the tool as `./tools/create-service-account`, so run them from `APIGEE_HELM_CHARTS_HOME/apigee-operator/etc/`. Create all individual service accounts for a production environment, assign the IAM roles and download each private key file to the `./tools/service-accounts` directory (the tool's default output directory, `service-accounts/` next to the tool):

Adapted (not in the official docs): `--env prod` replaced by `--prod`, because the `create-service-account` reference documents only the `--prod` and `--non-prod` flags.

```bash
./tools/create-service-account --prod
```

Create a single service account named `apigee-non-prod` with all IAM roles, suitable for demo and test environments but not for production:

Adapted (not in the official docs): `--env non-prod` replaced by `--non-prod`, because the `create-service-account` reference documents only the `--prod` and `--non-prod` flags.

```bash
./tools/create-service-account --non-prod
```

Other ways to create the accounts: the Google Cloud console (the source says it requires the Service Account Admin role or greater; creating a key also needs `iam.serviceAccountKeys.create`, for example Service Account Key Admin `roles/iam.serviceAccountKeyAdmin`, and granting the role in the project needs `resourcemanager.projects.setIamPolicy`, for example Project IAM Admin `roles/resourcemanager.projectIamAdmin`; create each account, select its role, then **Create key** and keep the default JSON key type) or the Cloud Identity and Access Management API.

## Options / Props

### Service accounts and roles used by hybrid components (production)

The names are defaults; you can use any names that are easy to identify with the account's purpose.

| Component | Role | Required for basic install? | Description |
|---|---|---|---|
| `apigee-cassandra` | Storage Object Admin `roles/storage.objectAdmin` | Yes | Allows Cassandra backups to Cloud Storage. |
| `apigee-guardrails` | Service Usage Viewer `roles/serviceusage.serviceUsageViewer` | Yes | Allows the guardrails pod in the `apigee-operator` chart to check that required APIs are enabled in the project. |
| `apigee-logger` | Logs Writer `roles/logging.logWriter` | No | Allows logging data collection. Only required for non-GKE cluster installations. |
| `apigee-mart` | Apigee Connect Agent `roles/apigeeconnect.Agent` | Yes | Allows MART service authentication; the role lets it communicate securely with the Apigee Connect process. |
| `apigee-metrics` | Monitoring Metric Writer `roles/monitoring.metricWriter` | No | Allows metrics data collection. |
| `apigee-mint-task-scheduler` | No role required | No | Identity the `apigee-mint-task-scheduler` image runs as; generates recurring fees for Rate Plans that define them (monetization for Apigee hybrid). |
| `apigee-runtime` | No role required | Yes | Allows the runtime to connect to Google services and custom services on Google Cloud, such as Google Authentication, Google Cloud Trace and Jaeger. If you use Google Cloud Trace or Jaeger, assign the Cloud Trace Agent role (`roles/cloudtrace.agent`) to `apigee-runtime`. |
| `apigee-synchronizer` | Apigee Synchronizer Manager `roles/apigee.synchronizerManager` | Yes | Allows the synchronizer to download proxy bundles and environment configuration data. Also enables operation of the trace feature. |
| `apigee-watcher` | Apigee Runtime Agent `roles/apigee.runtimeAgent` | Yes | Pulls virtual host related changes for an org from the synchronizer and configures the istio ingress. |

The component name is used in the downloaded service account key's file name.

### Single service account for non-production, test and demo

| Component | Roles | Required for basic install? |
|---|---|---|
| `apigee-non-prod` | Apigee Connect Agent, Apigee Runtime Agent, Apigee Synchronizer Manager, Logs Writer, Monitoring Metric Writer, Service Usage Viewer, Storage Object Admin | Or all required SAs above |

## Notes

- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Limit from the source: Google Cloud projects have a limit of 100 service accounts, including the default service accounts (if any).
- Warning from the source: reusing the name of a deleted service account may result in unexpected behavior. If you create a service account and delete it, always recreate it with a unique name.
- A single service account with all roles is for nonproduction, test and demo environments only; it is not recommended for production. Treat the downloaded private key files as secrets (see "Choosing service account authentication methods").
- Corrected from the official docs: the source wrote `./tools/create-service-account --env prod` and `./tools/create-service-account --env non-prod`; the `create-service-account` reference has no `--env` flag (its flags are `--dir`, `--prod`, `--non-prod`, `--name`, `--skip-key-download`, `--help`, `--project-id`).
- Source inconsistency: the console steps tell you to repeat for each account "except the `apigee-mart` account---which has no role associated with it", while the roles table assigns `roles/apigeeconnect.Agent` to `apigee-mart` (and lists `apigee-runtime` as the account with no required role). Kept as the source writes it.
- Corrected from the official docs: "download each account's private key file to the `./service-accounts` directory"; the `create-service-account` reference says the keys go to the `./tools/service-accounts` directory and, without `--dir`, to "the `service-accounts/` directory within the directory where `create-service-account` resides" (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/create-service-account, retrieved 2026-11-30).
- Corrected from the official docs: "you must have the Google Cloud Service Account Admin role or greater" names only one role. The IAM predefined roles pages (https://docs.cloud.google.com/iam/docs/roles-permissions/iam and https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager, retrieved 2026-11-14) list `roles/iam.serviceAccountAdmin` without `iam.serviceAccountKeys.create` and without `resourcemanager.projects.setIamPolicy`, which the console steps need to create a key and select a role for each account; those permissions are in `roles/iam.serviceAccountKeyAdmin` and `roles/resourcemanager.projectIamAdmin`.
- In the console, roles of an existing service account must be changed in the **IAM & Admin** view, not in the **Service accounts** view. Apigee hybrid validates key files and permissions when you apply configuration changes (enabled by default); see the validation page.
- The source also shows the Google Cloud console steps and screenshots.
- Distance line: service accounts and IAM in general are covered by `gcp-foundation`; the machine-generated IAM page for `apigeeconnect` is in `gcp-apigee-ops`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-about (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-service-account.md](./create-service-account.md)
- [sa-authentication-methods.md](./sa-authentication-methods.md)
- [sa-validation.md](./sa-validation.md)
- [helm-reference.md](./helm-reference.md)
