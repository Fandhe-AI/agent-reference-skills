---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-wif
---

# Authenticate with tokens through Workload Identity Federation

Workload Identity Federation (WIF) lets on-premises or multicloud SAP workloads call Google Cloud APIs without a service account key (on-premises or any cloud edition v1.16). WIF follows the OAuth 2.0 token exchange specification: a credential from your identity provider (IdP) is exchanged at the Security Token Service for a federated access token, which the SDK uses to impersonate a service account and obtain a short-lived access token. Two variants: VM metadata (SAP hosted on Google Cloud but managed by SAP) and external IdPs (AWS, Azure, any OIDC IdP, SAML 2.0).

## Signature / Usage

### WIF with VM metadata

1. **Gather the metadata server details**: in `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) open **ABAP SDK for Google Cloud > Utilities > Get specific metadata values for Google Metadata Server Instance**, select **Numeric Project ID** and **Default Service Account Email**, **Execute**, and note the values.
2. **Configure WIF** (you need `roles/iam.workloadIdentityPoolAdmin` and `roles/iam.serviceAccountAdmin` on the project): create a pool (the name is also the pool ID and cannot be changed later), add an **OpenID Connect (OIDC)** provider with **Issuer (URL)** `https://accounts.google.com`, **Audience** = **Allowed audience** set to the project number of the project you need to access. Under attributes keep **Google 1** = `google.subject` and set **OIDC 1** = `assertion.email`. Note the Pool ID and Provider ID.
3. **Create a service account** with the roles the APIs need; if it is in another project than the APIs, add it as a principal there.
4. **Grant the service account access to the pool**: grant `roles/iam.workloadIdentityUser` on the service account; in **Workload Identity Pools > Grant access**, choose the service account, **Attribute name** `Subject`, **Attribute value** the service account email from the metadata server in double quotes, for example `"svc-acct-compute@example-project-123456.iam.gserviceaccount.com"`.
5. **Configure the client key** (table below).
6. **Validate**: in `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) open **ABAP SDK for Google Cloud > Utilities > Validate Authentication Configuration**, enter the client key name and **Execute**; a green check in the **Result** column means the configuration steps are complete.

Both variants need the IAM Service Account Credentials API (`iamcredentials.googleapis.com`) and the Security Token Service API (`sts.googleapis.com`) enabled; see `authentication-overview.md`.

### WIF with an external IdP

1. Prepare your external IdP. For AWS or Azure follow "Workload Identity Federation with other clouds: prepare"; for other IdPs follow "with other providers: prepare".
2. Create the workload identity pool and provider for your IdP type: for AWS or Azure follow the instructions to [create the workload identity pool and provider](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-other-clouds#create_the_workload_identity_pool_and_provider); for other IdPs follow [create the workload identity pool and provider](https://docs.cloud.google.com/iam/docs/workload-identity-federation-with-other-providers#create_the_workload_identity_pool_and_provider). Do not reuse the VM metadata values above (issuer `https://accounts.google.com`, attribute mapping `assertion.email`); use your IdP's own issuer, audience and attribute settings from those guides. Note the **project number**, **Pool ID** and **Provider ID**.
3. Enable the IAM Service Account Credentials API, the Security Token Service API and other supported APIs; create a service account for the workload and grant it the roles for the APIs.
4. Allow the external workload to impersonate the service account (per the IdP type, as in the Google IAM guides above).
5. Implement ABAP code to retrieve security tokens from the IdP (below).
6. Configure the client key and validate.

Not all Google Cloud products support identity federation; before you start, check the products you call in https://docs.cloud.google.com/iam/docs/federated-identity-supported-services (the source labels this link "Workforce identity federation: supported products and limitations", although this page configures Workload Identity Federation). This procedure calls APIs by impersonating a service account (step 4), not with direct federated access, so check the products for the access method you use.

### RFC destination authorization (both variants)

Version 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination.

### Implement the ABAP token retrieval class

The SDK provides the abstract class `/GOOG/CL_AUTH_WIF_BASE`, which exchanges the IdP token at the Security Token Service and gets an OAuth 2.0 access token from the IAM Service Account Credentials API. Create a child class in your namespace and redefine `GET_EXT_IDP_TOKEN`, populating:

- `CV_TOKEN`: the token from your IdP, as `string`.
- `CV_TOKEN_TYPE`: the token type; supported values: `urn:ietf:params:oauth:token-type:jwt`, `urn:ietf:params:oauth:token-type:id_token`, `urn:ietf:params:aws:token-type:aws4_request`, `urn:ietf:params:oauth:token-type:access_token`, `urn:ietf:params:oauth:token-type:saml2`.

To invoke Cloud Run functions with WIF, create one more child class of the abstract class `/GOOG/CL_AUTH_WIF_ID_TOKEN` and name it in **Authorization Class** of the client key for Cloud Run functions.

The class definition from the source's AWS sample:

```abap
class ZCL_AUTH_WIF_AWS definition
  public
  inheriting from /GOOG/CL_AUTH_WIF_BASE
  final
  create public .

public section.

  types:
    BEGIN OF t_header_field,
      key type string,
      value TYPE string,
    END OF t_header_field .
  types:
    tt_header_field type STANDARD TABLE OF t_header_field WITH DEFAULT KEY .
  types:
    BEGIN OF t_token_request,
     url type string,
     method type string,
     headers type tt_header_field,
   END OF t_token_request ,

   BEGIN OF t_aws_creds_fetch,
      access_key_id TYPE string,
      secret_access_key TYPE string,
   END OF t_aws_creds_fetch.
protected section.

  methods GET_EXT_IDP_TOKEN
    redefinition .
private section.

  class-methods FETCH_DYNAMIC_AWS_CREDS
    changing
      !PC_AWS_CREDS type T_AWS_CREDS_FETCH
    returning
      value(RV_SUCCESS) type FLAG .
ENDCLASS.
```

## Options / Props

### Client key fields

| Field | WIF with VM metadata | WIF with external IdP |
|---|---|---|
| **Google Cloud Key Name** | Name of the client key configuration. | Name of the client key configuration. |
| **Google Cloud Service Account Name** | Email of the service account created to access the APIs, for example `sap-example-svc-acct@example-project-123456.iam.gserviceaccount.com`. | Same. |
| **Google Cloud Scope** | `https://www.googleapis.com/auth/cloud-platform` | Same. |
| **Google Cloud Project Identifier** | ID of the project where you created the workload identity pool. | Same. |
| **Command name** | Leave blank. | Leave blank. |
| **Authorization Class** | `/GOOG/CL_AUTH_WIF_META_ACCESS` (Google-signed OAuth tokens) or `/GOOG/CL_AUTH_WIF_META_IDTOKEN` (Google-signed ID tokens). | The child class that implements `/GOOG/CL_AUTH_WIF_BASE`. |
| **Token Caching** | Recommended after configuration and testing. | Same. |
| **Token Refresh Seconds** | Leave blank. | Leave blank. |
| **Authorization Parameter 1** | Workload identity pool ID. | Workload identity pool ID. |
| **Authorization Parameter 2** | Workload identity provider ID. | Workload identity provider ID. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-wif (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Granting IAM roles directly to a federated principal (`principal://`) is the recommended WIF practice, but the SDK requires IAM service account impersonation because its client key needs a service account email and exchanges federated tokens through the IAM Service Account Credentials API (source note).
- `roles/iam.workloadIdentityPoolAdmin` and `roles/iam.serviceAccountAdmin` are admin roles that let the holder create pools and service accounts; the source says to ask your administrator for them.
- The full AWS sample (`GET_EXT_IDP_TOKEN` request signing and `FETCH_DYNAMIC_AWS_CREDS`) and the Azure sample are in `authentication-wif-idp-samples.md`. The source also shows the console click-paths (omitted).
- The VM metadata variant's ABAP utility reads values from the metadata server; for SAP systems on Google Cloud, a metadata RFC destination uses service number 80 (see the troubleshooting page of the install category).
- WIF and IAM belong to `gcp-foundation`; the product guides "Workload Identity Federation with other clouds / other providers" are linked from the source.
- Source inconsistency: the source sends Workload Identity Federation users to a link titled "Workforce identity federation: supported products and limitations" (https://docs.cloud.google.com/iam/docs/federated-identity-supported-services). Workforce identity federation is for human users; the link target is kept and the body says which access method this procedure uses.

## Related

- [authentication-overview.md](./authentication-overview.md)
- [authentication-wif-idp-samples.md](./authentication-wif-idp-samples.md)
- [authentication-workspace-oauth-and-cloud-run-id-tokens.md](./authentication-workspace-oauth-and-cloud-run-id-tokens.md)
- [authentication-btp.md](./authentication-btp.md)
