---
source: https://docs.cloud.google.com/iam/docs/workforce-manage-oauth-app
---

# Workforce Identity Federation OAuth applications

Register OAuth clients and client credentials so federated workforce users can sign in to OAuth-based applications (Identity-Aware Proxy and Looker only), and manage the client secret securely.

## Signature / Usage

Create a client:

Adapted (not in the official docs): `--client-type` and `--allowed-grant-types` use the lowercase, hyphenated values listed in `gcloud iam oauth-clients create --help` (`confidential-client`, `authorization-code-grant`).

```bash
gcloud iam oauth-clients create APP_OAUTH_CLIENT_ID \
    --project=PROJECT_ID \
    --location=global \
    --client-type="confidential-client" \
    --display-name="My OAuth application" \
    --description="An application registration for MyApp" \
    --allowed-scopes="https://www.googleapis.com/auth/cloud-platform" \
    --allowed-redirect-uris="REDIRECT_URI" \
    --allowed-grant-types="authorization-code-grant"
```

Adapted (not in the official docs): the request body uses valid JSON (double-quoted keys and strings inside a single-quoted shell string).

```bash
curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -d '{
        "allowedGrantTypes": ["AUTHORIZATION_CODE_GRANT"],
        "allowedRedirectUris": ["REDIRECT_URI"],
        "allowedScopes": ["https://www.googleapis.com/auth/cloud-platform"],
        "clientType": "CONFIDENTIAL_CLIENT",
        "description": "My OAuth client description",
        "disabled": false,
        "displayName": "My OAuth client"}' \
  "https://iam.googleapis.com/v1/projects/PROJECT_ID/locations/global/oauthClients?oauthClientId=APP_OAUTH_CLIENT_ID"
```

List, describe, update, delete a client:

```bash
gcloud iam oauth-clients list \
    --project=PROJECT_ID \
    --location=global
```

```bash
gcloud iam oauth-clients describe APP_OAUTH_CLIENT_ID \
    --project PROJECT_ID \
    --location global
```

```bash
gcloud iam oauth-clients update APP_OAUTH_CLIENT_ID \
    --project=PROJECT_ID \
    --location=global \
    --allowed-redirect-uris="REDIRECT_URI"
```

```bash
gcloud iam oauth-clients delete APP_OAUTH_CLIENT_ID \
    --project PROJECT_ID \
    --location global
```

REST equivalents:

```bash
curl \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  https://iam.googleapis.com/v1/projects/PROJECT_ID/locations/global/oauthClients
```

Adapted (not in the official docs): `allowedRedirectUris` is sent as a string array.

```bash
curl -d'{"allowedRedirectUris":["REDIRECT_URI"]}' \
  -H "Content-Type: application/json" -X PATCH \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  https://iam.googleapis.com/v1/projects/PROJECT_ID/locations/global/oauthClients/APP_OAUTH_CLIENT_ID?update_mask=allowed_redirect_uris
```

```bash
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  https://iam.googleapis.com/v1/projects/PROJECT_ID/locations/global/oauthClients/APP_OAUTH_CLIENT_ID
```

Client credentials (the secret is in `clientSecret` of the describe output):

Adapted (not in the official docs): responses that contain `clientSecret` are captured to an owner-only file inside a fresh private directory (`mktemp -d` creates it with mode `0700`, so no pre-existing file with looser permissions is reused; later examples on this page write to the same file names there and overwrite them) instead of being printed to stdout/CI logs; move the file to a secret store and delete the directory.

```bash
SECRET_DIR="$(mktemp -d)"
```

```bash
(umask 077; gcloud iam oauth-clients credentials create APP_OAUTH_CLIENT_CREDENTIAL_ID \
    --oauth-client=APP_OAUTH_CLIENT_ID \
    --project=PROJECT_ID \
    --display-name='My OAuth client credential' \
    --location='global' > "${SECRET_DIR}/oauth-client-credential.txt")
```

Adapted (not in the official docs): `list` selects only non-secret fields with `--format`, and `update` writes its output (the updated credential, which includes `clientSecret`) to an owner-only file in `SECRET_DIR` instead of printing it.

```bash
gcloud iam oauth-clients credentials list \
    --oauth-client=APP_OAUTH_CLIENT_ID \
    --project=PROJECT_ID \
    --location=global \
    --format="table(name,displayName,disabled)"
```

```bash
(umask 077; gcloud iam oauth-clients credentials describe APP_OAUTH_CLIENT_CREDENTIAL_ID \
    --oauth-client=APP_OAUTH_CLIENT_ID \
    --project=PROJECT_ID \
    --location='global' > "${SECRET_DIR}/oauth-client-credential.txt")
```

```bash
(umask 077; gcloud iam oauth-clients credentials update APP_OAUTH_CLIENT_CREDENTIAL_ID \
    --oauth-client=APP_OAUTH_CLIENT_ID \
    --project=PROJECT_ID \
    --display-name="My new credential name" \
    --location=global > "${SECRET_DIR}/oauth-client-credential-update.txt")
```

Disable (required before deleting), then delete a credential:

```bash
(umask 077; gcloud iam oauth-clients credentials update APP_OAUTH_CLIENT_CREDENTIAL_ID \
    --oauth-client=APP_OAUTH_CLIENT_ID \
    --disabled \
    --project=PROJECT_ID \
    --location=global > "${SECRET_DIR}/oauth-client-credential-update.txt")
```

```bash
gcloud iam oauth-clients credentials delete APP_OAUTH_CLIENT_CREDENTIAL_ID \
    --project=PROJECT_ID \
    --oauth-client=APP_OAUTH_CLIENT_ID \
    --location=global
```

REST credential calls:

```bash
(umask 077; curl -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  -d '{"disabled": false, "displayName": "My OAuth client credential"}' \
  "https://iam.googleapis.com/v1/projects/PROJECT_ID/locations/global/oauthClients/APP_OAUTH_CLIENT_ID/credentials?oauthClientCredentialId=APP_OAUTH_CLIENT_CREDENTIAL_ID" \
  > "${SECRET_DIR}/oauth-client-credential.json")
```

Adapted (not in the official docs): `disabled` is sent as a JSON boolean, and the response (which includes `clientSecret`) is written to an owner-only file in `SECRET_DIR` (created with `mktemp -d` above) instead of being printed.

```bash
(umask 077; curl -d'{"disabled":true}' \
  -H "Content-Type: application/json" -X PATCH \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  https://iam.googleapis.com/v1/projects/PROJECT_ID/locations/global/oauthClients/APP_OAUTH_CLIENT_ID/credentials/APP_OAUTH_CLIENT_CREDENTIAL_ID?update_mask=disabled \
  > "${SECRET_DIR}/oauth-client-credential-update.json")
```

```bash
curl -X DELETE \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: PROJECT_ID" \
  https://iam.googleapis.com/v1/projects/PROJECT_ID/locations/global/oauthClients/APP_OAUTH_CLIENT_ID/credentials/APP_OAUTH_CLIENT_CREDENTIAL_ID
```

## Options / Props

| Name | Description |
|------|-------------|
| `APP_OAUTH_CLIENT_ID` | ID that represents the OAuth client. |
| `APP_OAUTH_CLIENT_CREDENTIAL_ID` | ID that represents the client credential. |
| `PROJECT_ID` | Project in the organization where the workforce pool and provider were created. |
| `--client-type` | `confidential-client` or `public-client` (gcloud help). The REST field `clientType` uses `CONFIDENTIAL_CLIENT` / `PUBLIC_CLIENT`. |
| `--allowed-grant-types` | `authorization-code-grant`, `refresh-token-grant` (gcloud help). The REST field `allowedGrantTypes` uses `AUTHORIZATION_CODE_GRANT` / `REFRESH_TOKEN_GRANT`. |
| `--allowed-scopes` | For example `https://www.googleapis.com/auth/cloud-platform`. |
| `--allowed-redirect-uris` | Redirect URI, e.g. `https://myapp.com/signin-callback`. |
| `update_mask` | REST field mask, e.g. `allowed_redirect_uris`, `display_name`, `disabled`. |

## Notes

- Adapted from the official docs: `credentials update` returns the updated credential including `clientSecret`, so the gcloud update and disable examples write to an owner-only file in `SECRET_DIR`; `credentials list` limits output to `name`, `displayName`, and `disabled` with `--format`.
- Corrected from the official docs: the gcloud example used `--client-type="CONFIDENTIAL_CLIENT"` and `--allowed-grant-types="authorization_code_grant"`; gcloud 593.0.0 `gcloud iam oauth-clients create --help` lists `confidential-client` / `public-client` and `authorization-code-grant` / `refresh-token-grant`.
- OAuth application integration works only with Identity-Aware Proxy and Looker. The `projects.locations.oauthClients` API is only for Workforce Identity Federation; standard OAuth 2.0 client IDs for Google Cloud users or services are under **APIs & Services > Credentials**.
- Prerequisites: an organization, and a workforce identity pool and provider in the same organization (see the Entra ID and Okta pages). Required role: `roles/iam.oauthClientAdmin` on the project.
- For Looker, redirect users to `https://auth.cloud.google/authorize` to get an authorization code, then exchange codes or refresh tokens with the Cloud OAuth API using the client credentials.
- Security: a leaked client ID and secret allows impersonation, unauthorized access, and phishing. Restrict IAM access to the OAuth client API. To rotate the secret: create a new credential, securely distribute the new `clientSecret` to the application and switch it over and verify code exchange and token refresh work with it, and only then disable the old credential and delete it. Store the `clientSecret` securely.
- Adapted from the official docs: credential create / describe examples redirect output (which includes `clientSecret`) to an owner-only file inside a private directory created with `mktemp -d` rather than printing it, to keep the secret out of logs; `umask 077` alone does not change the mode of an existing file, so the files are written only inside the fresh `0700` directory, where the first command on this page that writes each file name creates it (the `describe` example and the second `update` example overwrite the file an earlier example created there).
- Corrected from the official docs: the `credentials update` `--client-id` flag is `--oauth-client`; the REST create bodies use valid JSON; `allowedRedirectUris` is an array in the PATCH example; `disabled` is a JSON boolean in the credential PATCH example.
- The source's REST list-credentials example uses `$PROJECT_ID` in the URL while other examples use `PROJECT_ID`; substitute your project ID consistently.
- Source: https://docs.cloud.google.com/iam/docs/workforce-manage-oauth-app and https://docs.cloud.google.com/iam/docs/workforce-oauth-app (retrieved 2026-11-14; CC BY 4.0, code samples Apache 2.0)

## Related

- [Workforce Identity Federation with Microsoft Entra ID](./workforce-entra-id.md)
- [Workforce Identity Federation with Okta](./workforce-okta.md)
