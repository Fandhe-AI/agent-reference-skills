---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-authentication-methods
---

# Choosing Service Account Authentication Methods in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. Apigee hybrid components use Google Cloud service accounts to authenticate to Google Cloud resources such as Cloud Storage buckets and Cloud Logging. Each service account needs specific IAM roles. This page summarizes the supported ways to supply the credentials and how to choose.

## Signature / Usage

### Kubernetes secrets

Components reference secrets with the `serviceAccountRef` and `envs[].serviceAccountSecretRefs` properties in `overrides.yaml`. Key rotation is manual.

```yaml
logger:
  serviceAccountRef: "my-project-apigee-logger-key"
```

### Service account JSON key files

Place each private key JSON file in a directory accessible by the components and reference it with `serviceAccountPath` and `envs[].serviceAccountPaths`. The paths are relative to the chart directory of the component (for example `apigee-telemetry/` for `logger`, `apigee-env/` for `envs[]`), so a key stored in that directory is referenced by its file name, as in the example below. Key rotation is manual.

```yaml
logger:
  serviceAccountPath: "my-project-apigee-logger.json"
```

### HashiCorp Vault

Create separate Vault secrets, policies and roles for the org-level and env-level components, and reference them with `serviceAccountSecretProviderClass` and `envs[].serviceAccountSecretProviderClass`.

```yaml
serviceAccountSecretProviderClass: apigee-orgsakeys-spc

envs:
- name: my-env
  serviceAccountSecretProviderClass: apigee-envsakeys-my-env-spc
```

### Workload Identity Federation for GKE

Enable it with the `gcp.workloadIdentity.enabled` property. Each Kubernetes service account must be bound to a specific Google Cloud service account; the `helm install` or `helm upgrade` output with the `--dry-run` flag for each chart includes the binding commands for that chart's components.

```yaml
gcp:
  projectID: my-project
  region: us-west1
  workloadIdentity:
    enabled: true
```

### Workload Identity Federation on platforms other than GKE

Enable it with `gcp.federatedWorkloadIdentity.enabled`, `gcp.federatedWorkloadIdentity.audience` and `gcp.federatedWorkloadIdentity.credentialSourceFile`.

```yaml
gcp:
  projectID: my-project
  region: us-west1
  federatedWorkloadIdentity:
    enabled: true
    audience: "//iam.googleapis.com/projects/123123123123/locations/global/workloadIdentityPools/my-wi-pool/providers/my-wi-provider"
    credentialSourceFile: "/var/run/service-account/token"
```

## Options / Props

| Method | Key Storage Location | Platform Compatibility | Key Management |
|---|---|---|---|
| Kubernetes secrets | Kubernetes cluster secrets | Any Kubernetes platform | Kubernetes manages secrets, manual rotation |
| Service account JSON key files | Local file system | Any Kubernetes platform | Manual rotation and distribution |
| Vault | HashiCorp Vault | Any Kubernetes platform | Vault manages secrets, manual rotation |
| Workload Identity Federation for GKE | Google Cloud IAM | Google Kubernetes Engine (GKE) | Google Cloud manages, no key files needed |
| Workload Identity Federation on other platforms | Google Cloud IAM | AKS, EKS, OpenShift, or other Kubernetes platforms | Google Cloud manages, no key files needed |

### Choosing a method

| Deployment | Recommendation in the source |
|---|---|
| GKE | Workload Identity Federation for GKE: secure, streamlined, no key files. |
| Non-GKE Kubernetes (AKS, EKS, OpenShift) | Workload Identity Federation (keyless); the recommended choice for these environments. |
| Neither Workload Identity option is possible | Vault for centralized key management and automation. |
| Simpler deployments or no Vault | Kubernetes secrets (better security than direct file storage). |
| Initial testing or environments where other methods are not feasible | Direct service account key files; requires careful manual key management and rotation. |

## Notes

- The chart-relative rule for `serviceAccountPath` and `serviceAccountPaths` comes from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides (retrieved 2026-11-30): "Provide the names with the path relative to the chart directory."
- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Workload Identity Federation on non-GKE platforms uses your cluster's OIDC provider to set up a trust relationship with Google Cloud and can be combined with credential configuration files (in place of key files), Kubernetes secrets or Vault. After initial setup no service account key files are needed.
- Key files are credentials: the source notes the file-system method requires ensuring the security of the file system, and Kubernetes secrets as a more secure alternative to direct file storage. Vault needs a Vault instance that you set up and maintain.
- The IDs in the YAML (`my-project`, the pool and provider `123123123123`) are placeholders from the source.
- Corrected from the official docs: the source names the environment property `envs[].serviceAccountRefs`; the configuration property reference defines only `envs[].serviceAccountSecretRefs.runtime` and `envs[].serviceAccountSecretRefs.synchronizer` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref, retrieved 2026-11-30), and the overrides page links those entries (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides).
- Distance line: Workload Identity Federation and service accounts in general are covered by `gcp-foundation`; Secret Manager is covered by `gcp-security`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/sa-authentication-methods (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sa-about.md](./sa-about.md)
- [create-service-account.md](./create-service-account.md)
- [sa-validation.md](./sa-validation.md)
- [ports.md](./ports.md)
