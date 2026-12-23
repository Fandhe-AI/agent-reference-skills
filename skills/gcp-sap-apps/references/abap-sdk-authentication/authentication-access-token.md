---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-access-token
---

# Authenticate with access tokens for Compute Engine VMs

Token-based authentication for the on-premises or any cloud edition (v1.16) of ABAP SDK for Google Cloud when the SAP system runs on a Compute Engine VM. For an SAP system managed by SAP through SAP RISE, the source says to use JWT or Workload Identity Federation instead.

## Signature / Usage

### Set up authentication

1. Enable the IAM Service Account Credentials API for the project that requires authentication, plus any other supported APIs you plan to use.
2. Create an IAM service account for the host VM and grant it the `Service Account Token Creator` role.
3. Attach that service account to the VM where the SAP workload runs and set the VM access scope to `cloud-platform`. Created in the console, the scope defaults to `cloud-platform`. With the gcloud CLI or Compute Engine API, set `https://www.googleapis.com/auth/cloud-platform` ("Allow full access to all Cloud APIs"), then restart the VM. With several VMs for one SAP installation, repeat on all of them.
4. Create a dedicated IAM service account for API access and grant it the roles the target APIs need (least privilege; use the Role Finder in the SDK). If it lives in another project than the APIs, follow the cross-project section below.
5. In `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) > **ABAP SDK for Google Cloud > Basic Settings > Configure Client Key** > **New Entries**, fill the client key (table below).
6. Create RFC destinations for the APIs (see the install and configuration category: RFC destinations).
7. In **Basic Settings > Configure Service Mapping** > **New Entries**, map RFC destinations. Create your own destinations from the sample ones.
8. Validate: **Utilities > Validate Authentication Configuration**, enter the client key name, **Execute**. A green check in **Result** means success.

Version 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination.

```bash
gcloud iam service-accounts create some-account-name \
    --display-name="My Service Account"
```

### Service mapping example

| Name | Service Name | RFC Destination |
|---|---|---|
| **Google Cloud Key Name** | `iamcredentials.googleapis.com` | `ZGOOG_IAMCREDENTIALS` |
| **Google Cloud Key Name** | `pubsub:v1` | `ZGOOG_PUBSUB_V1` |

### Validate HTTP and HTTPS ports in ICM

For SAP systems on Google Cloud, VM metadata is served by a metadata server that is only reachable over HTTP, so an HTTP port must be active for authentication, and an HTTPS port for the later API calls. In SAP GUI run `SMICM`, then **Goto > Services**; a green check in **Actv** means active. See SAP's "HTTP(S) Settings in ICM" for configuration.

### Set up service accounts in a cross-project environment

Example: a disaster recovery (DR) standby SAP system in one project that must access resources in the primary project. The service account attached to the VM (caller) needs permission to impersonate the service account that can access the APIs.

| Component | Example name | Description |
|---|---|---|
| Source project | `dr-site-proj` | Project where the calling SAP host VM runs. |
| Source service account | `vm-sa@dr-site-proj.iam.gserviceaccount.com` | Attached to the VM; the "caller". |
| Target project | `main-site-proj` | Project containing the target APIs and resources. |
| Target service account | `api-access-sa@main-site-proj.iam.gserviceaccount.com` | Has the IAM roles for the target APIs; the "identity being impersonated". |

1. Source project: stop the VM, edit it, set **Access scopes** to **Allow full access to all Cloud APIs** (`https://www.googleapis.com/auth/cloud-platform`), save, restart.
2. Target project: on the target service account's **Principals with access** tab, grant the source service account's full email the **Service Account Token Creator** role (`roles/iam.serviceAccountTokenCreator`).
3. SAP: in the client key, set **Google Cloud Service Account Name** to the target service account and **Google Cloud Project Identifier** to the target project (`main-site-proj`).

## Options / Props

### Client key fields

| Field | Value |
|---|---|
| **Google Cloud Key Name** | Name of the client key configuration, for example `TEST_PUBSUB`. |
| **Google Cloud Service Account Name** | Service account (email) granted permissions to the APIs, for example `sap-example-svc-acct@example-project-123456.iam.gserviceaccount.com`. In a cross-project setup, the service account used to access the APIs. |
| **Google Cloud Scope** | `https://www.googleapis.com/auth/cloud-platform` |
| **Google Cloud Project Identifier** | ID of the project that contains the target APIs. |
| **Command name** | Leave blank. |
| **Authorization Class** | `/GOOG/CL_AUTH_GOOGLE` |
| **Token Caching** | Whether tokens retrieved from Google Cloud are cached. Enable it after you finish configuring and testing the connection. |
| **Token Refresh Seconds** | Seconds before an access token expires and is refreshed. Default `3500`. |
| **Authorization Parameter 1 / 2** | Leave blank. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-access-token (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Source inconsistency: the Service Name values in the service mapping example (`iamcredentials.googleapis.com`, `pubsub:v1`) are written differently from the JWT page (`iamcredentials:v1`, `pubsub.googleapis.com`; see `authentication-jwt.md`). Use the Service Name that the SDK utility **Get RFC Settings for Google Cloud Services** returns for the service (install and configuration category).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/create (gcloud 593.0.0 help); the source creates the service accounts in the console. The source also shows console click-paths (omitted).
- Granting `Service Account Token Creator` to the VM's service account lets it mint tokens for the impersonated service account; keep it scoped to that target.
- Cross-project guide referenced by the source: "Mastering cross-project service account impersonation in Google Cloud" (https://medium.com/google-cloud/mastering-cross-project-service-account-impersonation-in-google-cloud-265f6f352cf2).
- Compute Engine VM scopes belong to `gcp-compute`; IAM and service accounts to `gcp-foundation`.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [authentication-overview.md](./authentication-overview.md)
- [authentication-jwt.md](./authentication-jwt.md)
- [authentication-wif.md](./authentication-wif.md)
