---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication
---

# Authentication overview (ABAP SDK for Google Cloud)

Applications built with ABAP SDK for Google Cloud must authenticate to Google Cloud APIs. The SDK mainly uses tokens and also supports API keys for the few APIs that use them. This page covers the on-premises or any cloud edition (v1.16) and the SAP BTP edition (v1.1).

## Signature / Usage

### Enable the APIs that token-based methods call

Token exchange needs the IAM Service Account Credentials API (`iamcredentials.googleapis.com`) in every method that impersonates or signs for a service account. Workload Identity Federation also needs the Security Token Service API (`sts.googleapis.com`), and API keys stored in Secret Manager need the Secret Manager API (`secretmanager.googleapis.com`). The source enables them in the console; the same can be done as follows.

```bash
gcloud services enable service1 service2 service3
```

### On-premises or any cloud edition: choose a token method

| SAP system location | Authentication method | Instructions |
|---|---|---|
| SAP RISE, regardless of where the servers are hosted | JSON Web Token (JWT) | `authentication-jwt.md` |
| SAP RISE, regardless of where the servers are hosted | Access tokens through Workload Identity Federation | `authentication-wif.md` |
| SAP system hosted on Compute Engine VMs | Access tokens | `authentication-access-token.md` |
| SAP system hosted on Compute Engine VMs | Access tokens through Workload Identity Federation (VM metadata) | `authentication-wif.md` (VM metadata section) |
| SAP system hosted outside Google Cloud | JSON Web Token (JWT) | `authentication-jwt.md` |
| SAP system hosted outside Google Cloud | Access tokens through Workload Identity Federation (external IdPs) | `authentication-wif.md` (external IdP section) |

### Methods for APIs that require specific authentication

Regardless of where the SAP system is hosted:

- API keys, for APIs that support them (for example Google Maps Platform), stored in SAP SSF or in Secret Manager: `authentication-api-keys.md`. Check the target API's own authentication documentation to see whether it supports API keys.
- OAuth 2.0 client credentials, to call Google Workspace APIs (for example Google Sheets) in the context of an end user; the SAP system must support OAuth 2.0: `authentication-workspace-oauth-and-cloud-run-id-tokens.md`.
- ID tokens, required to invoke Cloud Run functions: `authentication-workspace-oauth-and-cloud-run-id-tokens.md`.

### RFC destination authorization (all methods)

Version 1.16 and later (on-premises or any cloud edition): dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination.

### SAP BTP edition

The SAP BTP edition supports two methods, both configured with the XSUAA service, communication management artifacts and the Fiori app **Google SDK: Main Configuration**: tokens through Workload Identity Federation (communication scenario `/GOOG/COM_SDK_WIF`) and an API key stored in Secret Manager (communication scenario `/GOOG/COM_SDK_APIKSM`). See `authentication-btp.md`.

## Options / Props

### Authentication class by method (on-premises or any cloud edition)

| Method | Authorization Class in the client key |
|---|---|
| Access token on a Compute Engine VM | `/GOOG/CL_AUTH_GOOGLE` |
| JWT | `/GOOG/CL_AUTH_JWT` |
| JWT, ID token for Cloud Run functions | `/GOOG/CL_AUTH_JWT_ID_TOKEN` |
| WIF with VM metadata, access token / ID token | `/GOOG/CL_AUTH_WIF_META_ACCESS` / `/GOOG/CL_AUTH_WIF_META_IDTOKEN` |
| WIF with external IdP | your child class of `/GOOG/CL_AUTH_WIF_BASE` |
| WIF, ID token for Cloud Run functions | your child class of `/GOOG/CL_AUTH_WIF_ID_TOKEN` |
| API key in SAP SSF | `/GOOG/CL_AUTH_API_KEY_SSF` |
| API key in Secret Manager | `/GOOG/CL_AUTH_API_KEY_SM` |
| OAuth 2.0 client credentials | `/GOOG/CL_OAUTH_GOOGLE` |
| ID token on a Compute Engine VM (Cloud Run functions) | `/GOOG/CL_AUTH_ID_TOKEN` |

## Notes

- Source (on-premises or any cloud edition v1.16): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Source (SAP BTP edition v1.1): https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/authentication (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0).
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/services/enable (gcloud 593.0.0 help); replace `service1 service2 service3` with the API service names above. The source enables the APIs in the Google Cloud console only. The source also shows console click-paths (omitted).
- The class names in the "Authentication class by method" table are collected from the per-method pages of the same source; the overview page itself does not list them.
- Enabling and IAM details live in other skills: `gcp-foundation` (IAM, service accounts, Workload Identity Federation, Service Usage) and `gcp-security` (Secret Manager).
- Per-method class reference of the SDK is not collected; the edition's index is https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview).

## Related

- [authentication-access-token.md](./authentication-access-token.md)
- [authentication-jwt.md](./authentication-jwt.md)
- [authentication-wif.md](./authentication-wif.md)
- [authentication-api-keys.md](./authentication-api-keys.md)
- [authentication-workspace-oauth-and-cloud-run-id-tokens.md](./authentication-workspace-oauth-and-cloud-run-id-tokens.md)
- [authentication-btp.md](./authentication-btp.md)
