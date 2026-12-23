---
source: https://docs.cloud.google.com/sdk/docs/authenticate
---

# Authenticate for the gcloud CLI: workloads and service accounts

How automated workloads authenticate the gcloud CLI: Workload Identity Federation, service account impersonation, and service account keys (part 3 of 4 of the official Authenticate page). On a resource with a Compute Engine metadata server, the attached service account is used by default.

## Signature / Usage

### Workload Identity Federation

A workload can access resources directly as a principal of a workload identity pool, or impersonate a service account. Direct access is recommended; use impersonation only when Google Cloud APIs don't support Workload Identity Federation. Create a credential configuration file for your identity provider, then define its path in one of three ways.

- Environment variable: set `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` to the path (clear it to stop).
- Configuration property (unset it to stop):

```
gcloud config set auth/credential_file_override CONFIGURATION_PATH
```

```
gcloud config unset auth/credential_file_override
```

- `gcloud auth login` with `--cred-file`:

```
gcloud auth login \
    --cred-file=CONFIGURATION_PATH
```

> **Caution:** Any user with access to your file system can use the stored access credentials created by `gcloud auth login`. Strictly separate human and workload use, and don't use `gcloud auth login` for automated workloads on remote systems with persistent storage. Where possible, use a secret manager in combination with environment variables instead.

### Service account impersonation

For resource access that isn't ordinarily available to your principal, the page recommends Privileged Access Manager instead of impersonation. If that doesn't fit:

1. Make sure the Service Account Credentials API is enabled.
2. Grant the principal the Service Account Token Creator role (`roles/iam.serviceAccountTokenCreator`, containing `iam.serviceAccounts.getAccessToken`) on the service account.
3. Authenticate for the gcloud CLI with that principal.

For all commands, set the `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` environment variable, or set the property:

```
gcloud config set auth/impersonate_service_account SERVICE_ACCOUNT_EMAIL
```

```
gcloud config unset auth/impersonate_service_account
```

For a single command:

```
gcloud compute instances list \
    --impersonate-service-account=SERVICE_ACCOUNT_EMAIL
```

### Service account key

Use Workload Identity Federation for most workloads outside Google Cloud; use keys only for isolated external environments that don't support it. Keys don't expire unless revoked manually.

> **Caution:** Service account keys introduce risks that need to be managed carefully.

Create the key, store it in a secure location, then set `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` to its path, or set the property, or sign in with `--cred-file`:

```
gcloud config set auth/credential_file_override KEY_PATH
```

```
gcloud auth login \
    --cred-file=KEY_PATH
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `auth/credential_file_override` | property | Credential file used for authentication |
| `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE` | environment variable | Credential file used for authentication |
| `auth/impersonate_service_account` | property | Service account impersonated by default |
| `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` | environment variable | Service account impersonated |
| `--cred-file` | flag (`gcloud auth login`) | Credential configuration file or service account key file |
| `--impersonate-service-account` | global flag | Impersonate for one command |

## Notes

- For P12 (legacy format) service account keys, use `gcloud auth activate-service-account`.
- The scripting page uses `gcloud auth activate-service-account --key-file [KEY_FILE]` for key files (see scripting-gcloud.md).
- Scope: key lifecycle, impersonation design, and Workload Identity Federation setup belong to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/sdk/docs/authenticate (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [authorizing-user-account.md](./authorizing-user-account.md)
- [authorizing-workforce-identity-federation.md](./authorizing-workforce-identity-federation.md)
- [authorizing-accounts-credentials.md](./authorizing-accounts-credentials.md)
- [scripting-gcloud.md](./scripting-gcloud.md)
