---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-jwt
---

# Authenticate with JSON Web Tokens (JWT)

Authentication for the on-premises or any cloud edition (v1.16) of ABAP SDK for Google Cloud when the SAP system runs on premises, on another cloud provider, outside Google Cloud, or is managed by SAP through SAP RISE. The SDK uses Google-signed JWTs to obtain access tokens; the signing key is a P12 service account key imported into transaction `STRUST`.

## Signature / Usage

### Prerequisites

Confirm the HTTPS port is active in `SMICM`. Firewall rules or proxies on the SAP host must allow egress from the HTTPS port to `https://iamcredentials.googleapis.com` and to the endpoints of the APIs you consume.

### 1. Service account for JWT signing

1. Create a service account and grant it the `Service Account Token Creator` role.
2. Create a P12 key for it (**Keys > Add Key > Create new key**, key type **P12**). Note the private key password `notasecret` (as the source states) and hand key and password to the SAP administrator for the `STRUST` import.
3. In `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) > **ABAP SDK for Google Cloud > Basic Settings > Configure Parameters** > **New Entries**: **Parameter Name** `JWT_SERVC_ACCT`, **Parameter Value** the signing service account name. Save.

### 2. SSF application and STRUST node

1. `SE16`, table `SSFAPPLIC`, new entry: **APPLIC** a name such as `ZG_JWT`; select all fields except **B_INCCERTS**, **B_DETACHED**, **B_ASKPWD** and **B_DISTRIB**; **DESCRIPT** `JWT Signature for GCP`. One `SSFAPPLIC` entry holds one service account key; create one per project key.
2. `SSFA` > **New Entries**: select `JWT Signature for GCP` in **SSF Application**, save. This enables the node `SSF JWT Signature for GCP` in `STRUST`.
3. `STRUST`: verify the node, **PSE > Import** the key (SAP S/4HANA: the P12 key with password `notasecret`; SAP ECC / NetWeaver 7.0x: the PSE key with the PIN set during conversion). Then **PSE > Save as**, select **SSF Application**, choose the `SSF JWT Signature for GCP` node, save.

### Convert the P12 key into a PSE key (SAP NetWeaver 7.0x / SAP ECC)

Go to the path (replace `SID` with the SAP system ID):

```text
/usr/sap/SID/SYS/exe/run/
```

Run the following after replacing the placeholders; enter the P12 password `notasecret`, then create and re-enter a new PIN for the PSE (note it for the `STRUST` import):

```bash
sapgenpse import_p12 -p PSE_PATH_AND_FILE_NAME P12_PATH_AND_FILE_NAME.p12
```

- `PSE_PATH_AND_FILE_NAME`: path and filename for the PSE file.
- `P12_PATH_AND_FILE_NAME`: path and filename for the P12 key file.

SAP references from the source: [SAP Note 2148457 - How to convert the keypair of a PKCS#12 / PFX container into a PSE file](https://launchpad.support.sap.com/#/notes/2148457) and [SAP Note 2976401 - "import_p12: Error creating PSE" error during converting keypair of PKCS#12 / PFX container into PSE file](https://launchpad.support.sap.com/#/notes/2976401).

### 3. APIs and the service account for API access

Enable the IAM Service Account Credentials API plus the other supported APIs you use. Create a second service account for API access, grant it the IAM roles the APIs need (least privilege; use the SDK Role Finder), and, if it was created in another project than the APIs, add it as a principal to the API project (**IAM > Grant access**, for example `roles/pubsub.editor` for Pub/Sub).

### 4. SAP configuration

**Configure Client Key** > **New Entries**, then RFC destinations and **Configure Service Mapping**.

| RFC destination name | Notes |
|---|---|
| `ZGOOG_IAMCREDENTIALS` | Targets the IAM API. |
| `ZGOOG_OAUTH2_TOKEN` | Targets the Google Cloud endpoint for token-based authentication. |
| `ZGOOG_PUBSUB_V1` | Targets the Pub/Sub API. |
| `ZGOOG_BIGQUERY_V2` | Targets the BigQuery API v2. |

| Name | Service Name | RFC Destination |
|---|---|---|
| **Google Cloud Key Name** | `iamcredentials:v1` | `ZGOOG_IAMCREDENTIALS` |
| **Google Cloud Key Name** | `googleapis.com/oauth2` | `ZGOOG_OAUTH2_TOKEN` |
| **Google Cloud Key Name** | `pubsub.googleapis.com` | `ZGOOG_PUBSUB_V1` |
| **Google Cloud Key Name** | `bigquery:v2` | `ZGOOG_BIGQUERY_V2` |

Version 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination.

### 5. Validate

**ABAP SDK for Google Cloud > Utilities > Validate Authentication Configuration**, enter the client key name, **Execute**. A green check in **Result** means the configuration is complete.

## Options / Props

### Client key fields

| Field | Value |
|---|---|
| **Google Cloud Key Name** | Name of the client key configuration. |
| **Google Cloud Service Account Name** | Email of the service account created for API access, for example `sap-example-svc-acct@example-project-123456.iam.gserviceaccount.com`. |
| **Google Cloud Scope** | Default and mandatory `https://www.googleapis.com/auth/cloud-platform`; extra scopes as a comma-separated list. |
| **Project ID** | ID of the project that contains your target APIs. |
| **Command name** | Leave blank. |
| **Authorization Class** | `/GOOG/CL_AUTH_JWT` |
| **Authorization Field** | Leave blank. |
| **Token Refresh Seconds** | Leave blank. |
| **Authorization Parameter 1** | Name of the SSF application created above. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-jwt (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Service account keys are a security risk if not managed correctly (source note). Choose a more secure alternative where possible; if you must use a key, you are responsible for its security (see "Best practices for managing service account keys"). Key creation may be disabled by organization policy ("Managing secure-by-default organization resources"). A key obtained from an external source must be validated before use ("Security requirements for externally sourced credentials"). Workload Identity Federation avoids keys: see `authentication-wif.md`.
- The `STRUST` import sets up signing for the first service account only; the second one is the identity used for API access, named in the client key.
- Sample RFC destinations must be copied to your own `Z` destinations; the source states you must create your own from the sample RFC destinations as templates.
- Source inconsistency: the Service Name values in the table above (`iamcredentials:v1`, `pubsub.googleapis.com`) are written differently from the access-token page (`iamcredentials.googleapis.com`, `pubsub:v1`; see `authentication-access-token.md`). Use the Service Name that the SDK utility **Get RFC Settings for Google Cloud Services** returns for the service (install and configuration category).
- The same RFC destination and service-mapping pattern applies to every method; destination creation steps are in the install and configuration category (RFC destinations).
- The source also shows the console click-paths for service account and key creation (omitted).
- IAM, service accounts and organization policies belong to `gcp-foundation`.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [authentication-overview.md](./authentication-overview.md)
- [authentication-access-token.md](./authentication-access-token.md)
- [authentication-wif.md](./authentication-wif.md)
