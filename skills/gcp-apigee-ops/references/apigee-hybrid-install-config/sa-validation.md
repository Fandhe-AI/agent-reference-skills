---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-validation
---

# Service Account Validation in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. Apigee hybrid validates that the location of your service accounts' keys is correct and that the accounts have the proper permissions in your Google Cloud project. Permission validation is enabled by default; the Cloud Resource Manager API must be enabled for validation to work.

## Signature / Usage

### Enable service account permission validation

Make sure the Cloud Resource Manager API is enabled for your Google Cloud project (Console: **APIs & Services > Library**, search "Cloud Resource Manager"), or use gcloud:

```bash
gcloud services enable cloudresourcemanager.googleapis.com --project GCP_PROJECT_ID
```

In your overrides file, add the `validateServiceAccounts` property and set it to `true`:

```text
...
# Enables strict validation of service account permissions.
validateServiceAccounts: true
...
```

### Example error message for a failed permission check

```text
Invalid Metrics Service Account. Service Account
"apigee-metrics@hybrid-project.iam.gserviceaccount.com" is missing 1 or more required
permissions [monitoring.metricDescriptors.create monitoring.metricDescriptors.get monitoring.metricDescriptors.list
monitoring.monitoredResourceDescriptors.get monitoring.monitoredResourceDescriptors.list monitoring.timeSeries.create].
Visit Service accounts and roles used by
hybrid components for more details on setting up Apigee hybrid service account permissions.
```

To address the error, add the required roles to the service account.

### Disable permission validation

```text
...
# Enables strict validation of service account permissions.
validateServiceAccounts: false
...
```

## Options / Props

| Property | Value | Description |
|---|---|---|
| `validateServiceAccounts` | `true` | Validates the service account keys in your overrides file whenever you apply configuration changes to the hybrid runtime components. Enabled by default. |
| `validateServiceAccounts` | `false` | Disables service account permission validation. |

### Validation order when a check fails

| Order | Check |
|---|---|
| 1 | Permission on the project ID. |
| 2 | (UDCA and Synchronizer only) If the project check fails, permission against the Apigee environment's IAM policy. These service accounts are environment scoped and environments support finer-grained permissions. |

## Notes

- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- If validation fails, the runtime deployment stops and `helm upgrade` or `helm install` exits.
- Service account JSON key format validation is always performed; you cannot disable it.
- To update the IAM policy for a specific environment, the source points to the hybrid UI: **Admin > Environments > Access**.
- Warning from the source: reusing the name of a deleted service account may result in unexpected behavior; recreate it with a different name than the original.
- Source inconsistency: the disable instructions name the property `validationServiceAccounts`, while every example (and the enable instructions) use `validateServiceAccounts`. The source's example comment "Enables strict validation of service account permissions." also appears above the `false` value. Both kept as the source writes them.
- Distance line: enabling APIs with `gcloud services` is covered by `gcp-foundation` (Service Usage).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-validation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sa-about.md](./sa-about.md)
- [create-service-account.md](./create-service-account.md)
