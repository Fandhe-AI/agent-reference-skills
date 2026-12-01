---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/authentication
---

# SAP BTP edition: authenticate with Workload Identity Federation or an API key in Secret Manager

The SAP BTP edition (v1.1) of ABAP SDK for Google Cloud authenticates with tokens through Workload Identity Federation (WIF), using an XSUAA (Authorization and Trust Management) service instance as the IdP, or with an API key stored in Secret Manager for APIs that use keys (for example Google Maps Platform). Everything is configured with SAP communication management apps and the Fiori app **Google SDK: Main Configuration**; the SAP GUI transactions of the on-premises or any cloud edition do not apply.

## Signature / Usage

### Token authentication through WIF

Enable the IAM Service Account Credentials API and the Security Token Service API. Steps:

1. **XSUAA instance (SAP BTP cockpit)**: in your subaccount **Service Marketplace**, create **Authorization & Trust Management Service (XSUAA)** with **Plan** `Application`, **Runtime environment** `Cloud Foundry`, a space and an instance name. Create a service key and note `url`, `clientid` and `clientsecret`.
2. **Service account (Google Cloud)**: create it as a principal of the project that contains the APIs (automatic if created in that project; otherwise add it under **IAM > Grant access**, for example `roles/pubsub.editor` for Pub/Sub). Grant roles per API with least privilege.
3. **Workload Identity Federation (Google Cloud)**: create a pool and an **OpenID Connect (OIDC)** provider with **Issuer (URL)** = the service key `url` with `/oauth/token` appended, **Audience** = **Allowed audience** with the `clientid`, and **OIDC 1** = `assertion.email`. Note Pool ID and Provider ID. You need `roles/iam.workloadIdentityPoolAdmin` and `roles/iam.serviceAccountAdmin`.
4. **Impersonation**: grant `roles/iam.workloadIdentityUser` on the service account to the pool: **Attribute name** `Subject`, **Attribute value** the XSUAA `clientid`.
5. **SDK configuration (SAP Fiori launchpad of the BTP ABAP system)**, communication scenario `/GOOG/COM_SDK_WIF`:
   - **Communication Systems** app: **Host name** = the service key `url` without `https://`, **Port** `443`, outbound user **Authentication method** `User Name and Password` with the `clientid` as user and `clientsecret` as password.
   - **Communication Arrangement** app: **Scenario** `Authentication using Workload Identity Federation` (`/GOOG/COM_SDK_WIF`), select the communication system, enter **Workload Identity Federation Pool ID** and **Workload Identity Federation Provider ID**, and under **Outbound services** set **Path** to `/oauth/token`.
   - **Google SDK: Main Configuration** app: **Create** a client key, enter service account, project ID, project number and **Authentication type** `W` (Workload Identity Federation), select the communication arrangement in the communication map, **Create**, then **Check connection**. A green check means success; otherwise see the BTP troubleshooting page.

### API key stored in Secret Manager

Enable the Secret Manager API, IAM Service Account Credentials API and Security Token Service API. You need `roles/secretmanager.admin`, `roles/iam.workloadIdentityPoolAdmin` and `roles/iam.serviceAccountAdmin`. Steps: the XSUAA instance, service account and WIF pool and provider of the previous section can be reused; then

1. Create the API key (**Credentials > Create Credentials > API key**). By default keys are unrestricted; restrict the key to the APIs it may call.
2. Create a secret and store the key as a version; note the secret name and version. Secret names may use upper and lower case letters, numerals, hyphens and underscores, up to 255 characters.
3. In the **Communication Arrangement** app use **Scenario** `Authentication using API Key with Secret Manager` (`/GOOG/COM_SDK_APIKSM`), the same communication system, and under **Additional properties** the secret name, an optional secret version, and the WIF pool ID and provider ID; **Path** `/oauth/token`. If no version is given the latest secret version is used.
4. In **Google SDK: Main Configuration**, create the client key with **Authentication type** `V` (API Key using Secret Manager), select the communication arrangement, **Create**, **Check connection**.

The command below creates only the secret container, with no version, so it does not store the API key. Add the key as a secret version in the console (as the source does), or create the secret from a file with the help's form `gcloud secrets create my-secret --data-file=/tmp/secret`. Never put the key on the command line, and delete the temporary file afterwards.

```bash
gcloud secrets create my-secret
```

## Options / Props

### Communication management artifacts

| Item | Name | Value |
|---|---|---|
| Communication scenario | `/GOOG/COM_SDK_WIF` | Authentication using Workload Identity Federation. |
| Communication scenario | `/GOOG/COM_SDK_APIKSM` | Authentication using API Key with Secret Manager. |
| Communication system | Host name | Service key `url` without `https://`. |
| Communication system | Port | `443` |
| Outbound services | Path | `/oauth/token` |
| Client key | Authentication type | `W` (Workload Identity Federation) or `V` (API Key using Secret Manager). |
| Client key | Service account / Project ID / Project number | Service account with API access; Google Cloud project ID and number. |

### Required Google Cloud APIs

| Method | APIs |
|---|---|
| WIF | IAM Service Account Credentials API, Security Token Service API |
| API key in Secret Manager | Secret Manager API, IAM Service Account Credentials API, Security Token Service API |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/authentication (SAP BTP edition v1.1; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/secrets/create (gcloud 593.0.0 help); the source creates the secret and version in the console. The source also shows console click-paths for XSUAA, WIF and the Fiori apps (omitted).
- Granting IAM roles to a federated principal (`principal://`) is the recommended WIF practice, but the BTP edition requires service account impersonation because the client key needs a service account email and federated tokens are exchanged through the IAM Service Account Credentials API (source note).
- `roles/secretmanager.admin`, `roles/iam.workloadIdentityPoolAdmin` and `roles/iam.serviceAccountAdmin` are admin roles; the source says to ask your administrator for them.
- The XSUAA `clientsecret` is entered as the communication system's outbound password; keep it in the BTP communication system, not in code.
- The BTP edition's authentication page lists two methods "supported by the SDK": "Authentication using tokens through Workload Identity Federation" and "Authentication using API key stored in Secret Manager". The other methods on this page's siblings (JWT, access tokens, API keys in SSF, OAuth client credentials, Cloud Run function ID tokens) come from the on-premises or any cloud edition's pages.
- WIF and IAM belong to `gcp-foundation`; Secret Manager to `gcp-security`.

## Related

- [authentication-overview.md](./authentication-overview.md)
- [authentication-wif.md](./authentication-wif.md)
- [authentication-api-keys.md](./authentication-api-keys.md)
