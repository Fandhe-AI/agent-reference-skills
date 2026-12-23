---
source: https://docs.cloud.google.com/sdk/docs/authenticate
---

# Authenticate for the gcloud CLI: methods, principals, and user accounts

`gcloud init` authorizes the gcloud CLI for a local development environment, so no separate authentication step is needed. This page covers the other cases: authentication methods, principal types, user-account sign-in, access tokens, and the order in which credentials are evaluated (part 1 of 4 of the official Authenticate page).

## Signature / Usage

### Authentication methods

- **Authorize and store credentials**: for humans in a local development environment. `gcloud auth login` stores credentials in the gcloud CLI configuration directory and they are used until the session expires or you revoke the authorization.
- **Authenticate with a credential file**: for workloads outside Google Cloud. Environment variables or configuration properties point to a Workload Identity Federation credential configuration file or a service account key.
- **Provide an access token**: for highly isolated automated workflows or stateless sessions on shared machines. Set an environment variable to the token string, or point the CLI to a file containing it.

After authenticating you can also let the CLI impersonate a service account. Only one principal is used for any given command (see Credentials priority).

### When you don't need to authenticate

- Immediately after you have initialized the gcloud CLI.
- On a resource that exposes a Compute Engine metadata server (Compute Engine VMs, Cloud Run services, Cloud Build builds): the CLI authenticates as the attached service account, within its access scopes.
- In Cloud Shell: the CLI authenticates as the principal you signed in to the console with; the first command in a new session prompts you to authorize Cloud Shell.

### Choose the right principal

| Principal | Use |
| --- | --- |
| User account | A Google Account for humans doing interactive work |
| Service account | For workloads; you typically attach it to a resource or impersonate it rather than authenticate as it |
| Workforce Identity Federation | Human users with identities from an external identity provider (OIDC or SAML 2.0) |
| Workload Identity Federation | Workloads outside Google Cloud (X.509 certificates, AWS, Azure, Active Directory, GitHub, GitLab, any OIDC or SAML 2.0 provider) |

### Sign in with a user account (device with a web browser)

```
gcloud auth login
```

Follow the browser-based flow. The authenticated principal becomes the active principal in your active configuration.

> **Caution:** Any user with access to your file system can use the stored access credentials created by `gcloud auth login`. Strictly separate human and workload use, and don't use `gcloud auth login` for automated workloads on remote systems with persistent storage. Where possible, use a secret manager in combination with environment variables instead.

### Device without a browser, other trusted device has the gcloud CLI

Linux and macOS:

```
gcloud auth login \
    --no-browser
```

1. Copy the command that begins with `gcloud auth login --remote-bootstrap="`.
2. On a different, trusted device with a web browser and gcloud CLI 372.0.0 or later, run that command and complete the browser-based flow.
3. Copy the URL that begins with `https://localhost`, paste it at the prompt on the original device, and press Enter.

### Device without a browser, other trusted device has only a browser

```
gcloud auth login \
    --no-launch-browser
```

1. Copy the URL that begins with `https://accounts.google.com/o/oauth2/auth` and open it in the browser of a different, trusted device.
2. Complete the flow, copy the verification code, paste it at the prompt on the original device, and press Enter.

### Use an access token

On a device that is already authenticated, print a token for the active principal:

```
gcloud auth print-access-token
```

An access token bypasses the need to set an active principal and overrides the active principal of the configuration. Access tokens for user accounts have a default lifespan of one hour.

For all commands, set the `CLOUDSDK_AUTH_ACCESS_TOKEN` environment variable to the token string, or store the token in a file and set:

```
gcloud config set auth/access_token_file ACCESS_TOKEN_PATH
```

Stop with `gcloud config unset auth/access_token_file`. For a single command, store the token in a file and pass it:

```
gcloud compute instances list \
    --access-token-file ACCESS_TOKEN_PATH
```

### Credentials priority

The CLI first takes the provided credentials, then checks whether impersonation is requested. Provided credentials are evaluated in this order:

1. `CLOUDSDK_AUTH_ACCESS_TOKEN` environment variable (the token string).
2. Access token files: `--access-token-file` flag, then `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, then the `auth/access_token_file` property.
3. Credential files: `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE`, then the `auth/credential_file_override` property.
4. The active principal set by `gcloud auth login` or the `core/account` property.

The service account to impersonate is determined in this order:

1. `--impersonate-service-account` flag.
2. `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT` environment variable.
3. `auth/impersonate_service_account` property.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `--no-browser` | flag (`gcloud auth login`) | Remote-bootstrap flow through another trusted device with a browser and gcloud CLI 372.0.0 or later |
| `--no-launch-browser` | flag (`gcloud auth login`) | Don't open a browser; open the URL elsewhere and paste the verification code |
| `--access-token-file` | flag | Path to a file containing an access token |
| `auth/access_token_file` | property | Path to a file containing an access token |
| `CLOUDSDK_AUTH_ACCESS_TOKEN` | environment variable | Access token string |

## Notes

- An access token and a token file are bearer credentials: restrict the file permissions and keep them out of logs and version control.
- Release 595.0.0 (2026-12-08): `gcloud auth login` and `gcloud auth application-default login` pass the specified account as the `login_hint` parameter during browser-based sign-in. Release notes: https://docs.cloud.google.com/sdk/docs/release-notes (retrieved 2026-12-24)
- Since release 594.0.0 (2026-11-17), the positional `ACCOUNT_NAME` (formerly `ACCOUNT`) of `gcloud auth login`, `application-default login`, `print-access-token`, `print-identity-token`, and `activate-service-account` takes precedence over `--account`; `--account` applies when it is omitted (same release notes).
- To also access Google Drive (`--enable-gdrive-access`) or to use gcloud as a Docker credential helper (`gcloud auth configure-docker`), see the Source page.
- Scope: this skill covers only the gcloud CLI side. ADC concepts, service account keys, impersonation design, and federation design belong to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/sdk/docs/authenticate (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [authorizing-workforce-identity-federation.md](./authorizing-workforce-identity-federation.md)
- [authorizing-service-accounts.md](./authorizing-service-accounts.md)
- [authorizing-accounts-credentials.md](./authorizing-accounts-credentials.md)
- [configurations.md](./configurations.md)
