---
source: https://docs.cloud.google.com/sdk/docs/authenticate
---

# Authenticate for the gcloud CLI: Workforce Identity Federation

Signing in to the gcloud CLI with a federated user identity: browser-based sign-in (part 2 of 4 of the official Authenticate page) and headless sign-in with credential configuration files (from the IAM page on obtaining short-lived tokens).

## Signature / Usage

### Browser-based sign-in

You need a workforce identity pool and provider set up for your IdP. Create a login configuration file (add `--activate` to make it the default, so `gcloud auth login` needs no path):

```
gcloud iam workforce-pools create-login-config \
    locations/global/workforcePools/WORKFORCE_POOL_ID/providers/WORKFORCE_PROVIDER_ID \
    --output-file=LOGIN_CONFIG_PATH
```

The file content looks similar to the following. It contains no confidential information.

```
{
  "universe_domain": "googleapis.com",
  "universe_cloud_web_domain": "cloud.google",
  "type": "external_account_authorized_user_login_config",
  "audience": "//iam.googleapis.com/locations/global/workforcePools/WORKFORCE_POOL_ID/providers/WORKFORCE_PROVIDER_ID",
  "auth_url": "https://auth.cloud.google/authorize",
  "token_url": "https://sts.googleapis.com/v1/oauthtoken",
  "token_info_url": "https://sts.googleapis.com/v1/introspect"
}
```

> **Caution:** ensure the contents of this file are correct and then safeguard it, for example by making it read-only and restricting access with an ACL. The file isn't validated; a malicious actor with write access to it can change the endpoints and intercept credentials.

Then sign in using one of these:

- Environment variable: set `CLOUDSDK_AUTH_LOGIN_CONFIG_FILE` to the file path, then run `gcloud auth login` (clear the variable to stop).
- Configuration property, then `gcloud auth login`:

```
gcloud config set auth/login_config_file LOGIN_CONFIG_PATH
```

```
gcloud config unset auth/login_config_file
```

- The flag (if you didn't use `--activate`):

```
gcloud auth login \
    --login-config=LOGIN_CONFIG_PATH
```

> **Caution:** Any user with access to your file system can use the stored access credentials created by `gcloud auth login`. Strictly separate human and workload use, and don't use `gcloud auth login` for automated workloads on remote systems with persistent storage. Where possible, use a secret manager in combination with environment variables instead.

### Headless sign-in: OIDC (file-sourced credentials)

Another process must refresh the token file before the token expires.

```
gcloud iam workforce-pools create-cred-config \
    locations/global/workforcePools/WORKFORCE_POOL_ID/providers/WORKFORCE_PROVIDER_ID \
    --subject-token-type=urn:ietf:params:oauth:token-type:id_token \
    --credential-source-file=PATH_TO_OIDC_ID_TOKEN \
    --workforce-pool-user-project=WORKFORCE_POOL_USER_PROJECT \
    --output-file=config.json
```

`WORKFORCE_POOL_USER_PROJECT` is the project number associated with the workforce pools user project (see Notes about project IDs); the principal must have `serviceusage.services.use` on it. The generated file is similar to:

Adapted (not in the official docs): `credential_source.file` uses `PATH_TO_OIDC_ID_TOKEN`, the same placeholder as the command, instead of the official `PATH_TO_OIDC_CREDENTIALS_FILE`.

```
{
  "type": "external_account",
  "audience": "//iam.googleapis.com/locations/global/workforcePools/WORKFORCE_POOL_ID/providers/WORKFORCE_PROVIDER_ID",
  "subject_token_type": "urn:ietf:params:oauth:token-type:id_token",
  "token_url": "https://sts.googleapis.com/v1/token",
  "workforce_pool_user_project": "WORKFORCE_POOL_USER_PROJECT",
  "credential_source": {
    "file": "PATH_TO_OIDC_ID_TOKEN"
  }
}
```

### Headless sign-in: SAML (file-sourced credentials)

Another process must refresh the file with a new base64-encoded SAML assertion before the old one expires.

```
gcloud iam workforce-pools create-cred-config \
    locations/global/workforcePools/WORKFORCE_POOL_ID/providers/WORKFORCE_PROVIDER_ID \
    --output-file=federation_config.json \
    --credential-source-file=CREDENTIAL_FILE \
    --subject-token-type=urn:ietf:params:oauth:token-type:saml2 \
    --workforce-pool-user-project=WORKFORCE_POOL_USER_PROJECT
```

### Sign in with the credential configuration file

```
gcloud auth login --cred-file=/path/to/config.json
```

Pass the file you generated (`config.json` or `federation_config.json` above). The CLI exchanges your IdP credentials for temporary Google Cloud access tokens. List sessions with `gcloud auth list`, switch with `gcloud config set account`, and end the current session with `gcloud auth revoke`.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `--activate` | flag (`create-login-config`) | Makes the login configuration file the default |
| `--login-config` | flag (`gcloud auth login`) | Login configuration file |
| `auth/login_config_file` | property | Login configuration file used by `gcloud auth login` |
| `CLOUDSDK_AUTH_LOGIN_CONFIG_FILE` | environment variable | Login configuration file path |
| `--subject-token-type` | flag (`create-cred-config`) | `...:id_token` (OIDC) or `...:saml2` (SAML) |
| `--credential-source-file` | flag (`create-cred-config`) | File holding the OIDC token or SAML assertion |
| `--workforce-pool-user-project` | flag (`create-cred-config`) | Client project number used for quota and billing (see Notes about project IDs) |
| `--cred-file` | flag (`gcloud auth login`) | Credential configuration file |

## Notes

- Corrected from the official docs: the OIDC step on the IAM page uses `PATH_TO_OIDC_ID_TOKEN` in the command, `PATH_TO_OIDC_TOKEN` in the replacement list, and `PATH_TO_OIDC_CREDENTIALS_FILE` in the generated file; this page uses `PATH_TO_OIDC_ID_TOKEN` throughout.
- The IAM page describes `WORKFORCE_POOL_USER_PROJECT` as the project number or ID, but the `gcloud iam workforce-pools create-cred-config` help defines `--workforce-pool-user-project` as the client project number; passing a project ID is unverified.
- The IAM page also describes URL-sourced and executable-sourced credentials; the gcloud CLI does not support executable-sourced credential types.
- Workforce Identity Federation design (pools, providers, IdP setup) belongs to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/sdk/docs/authenticate (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/workforce-obtaining-short-lived-credentials (retrieved 2026-12-24; headless sections)

## Related

- [authorizing-user-account.md](./authorizing-user-account.md)
- [authorizing-service-accounts.md](./authorizing-service-accounts.md)
- [authorizing-accounts-credentials.md](./authorizing-accounts-credentials.md)
