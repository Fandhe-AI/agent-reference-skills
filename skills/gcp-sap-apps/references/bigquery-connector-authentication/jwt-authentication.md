---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt
---

# JWT authentication for the BigQuery Connector for SAP

Authentication to Google Cloud with Google Cloud signed JSON Web Tokens (JWT) that are exchanged for access tokens. It applies when the SAP system runs on-premises, on another cloud provider, in another environment outside Google Cloud, or is managed by SAP through the SAP RISE program (https://www.sap.com/hk/products/erp/rise.html). For one service account per target project (billing and security isolation), see [jwt-project-specific-service-accounts.md](./jwt-project-specific-service-accounts.md).

## Signature / Usage

Steps in order: enable the Google Cloud APIs; create a service account for JWT based token retrieval (grant the role that creates tokens, create a P12 key, enable JWT signing on the SAP LT Replication Server host); configure the security settings on the SAP LT Replication Server host (SSF application, `STRUST` node, key import); create another service account for authorization; create a BigQuery dataset; set up TLS/SSL and HTTPS; specify `/GOOG/CLIENT_KEY` and configure the RFC destinations (see [authentication-sap-settings-and-test.md](./authentication-sap-settings-and-test.md)).

The "Enable the Google Cloud APIs", "Create a service account for authorization" (including adding it to the target project), "Assign BigQuery roles to the Pub/Sub service agent" and "Create a BigQuery dataset" sections are the same as in [access-token-authentication.md](./access-token-authentication.md).

### Create the JWT service account and key

1. Create a service account and select the **Service Account Token Creator** role in the **Grant this service account access to project** panel.
2. Create a P12 service account key for it: on the service account **Keys** tab choose **Add Key** > **Create new key**, accept **P12** as the key type, click **Create**. A private key is saved to your computer. Make a note of the password for the private key file, `notasecret`, and provide the private key and password to your SAP administrator for the import into `STRUST`.

### Enable JWT signing for the service account

Add the parameter `JWT_SERVC_ACCT` to the table `/GOOG/BQ_PARAM`:

1. In the SAP GUI, enter the `/GOOG/SLT_SETTINGS` transaction preceded by `/n`:

```text
/n/GOOG/SLT_SETTINGS
```

2. From the **Settings Table** drop-down menu select **Parameters**, then click the **Execute** icon. The **BigQuery Settings Maintenance - Parameters** screen displays.
3. Click the **Insert Row** icon.
4. In **Parameter Name** enter `JWT_SERVC_ACCT` (the description is populated automatically). In **Parameter Value** enter the email address of the JWT service account.
5. Click **Save**. The settings are stored in `/GOOG/BQ_PARAM`; **Changed By**, **Changed On** and **Changed At** are populated automatically.

### Create the SSF application and enable the `STRUST` node

Each `SSFAPPLIC` entry saves a single service account key. For several Google Cloud projects, create several entries with the same steps.

1. Transaction `SE16`, table `SSFAPPLIC`, create a new entry: **APPLIC** a name such as `ZG_JWT`; select all fields except **B_INCCERTS**, **B_DETACHED**, **B_ASKPWD** and **B_DISTRIB**; **DESCRIPT** `JWT Signature for GCP`; save. The entry becomes a new node in `STRUST`.
2. Transaction `SSFA`, **New Entries**, select `JWT Signature for GCP` in the **SSF Application** drop-down, save. The node `SSF JWT Signature for GCP` is enabled in `STRUST`.

### Import the service account key into `STRUST`

1. Transaction `STRUST`; verify the node `SSF JWT Signature for GCP`.
2. **PSE > Import** and select the private key for your source system type (table below).
3. **PSE > Save as**, select the **SSF Application** option button and the new SSF Application node, save. The key is attached to the node `SSF JWT Signature for GCP`.

### Convert the P12 private key into a PSE key (SAP NetWeaver 7.0x, SAP ECC)

1. Go to the path (replace `SID` with the SAP system ID):

```text
/usr/sap/SID/SYS/exe/run/
```

2. Run the following command after replacing the placeholders:

```bash
sapgenpse import_p12 -p PSE_PATH_AND_FILE_NAME P12_PATH_AND_FILE_NAME.p12
```

3. Enter the password of the P12 private key file, `notasecret`.
4. Create a new PIN for the PSE private key and re-enter it. Make a note of the PIN; you provide it when importing the PSE private key into `STRUST`.

## Options / Props

### Key to import by source system type

| Source system | Key | Password / PIN |
|---|---|---|
| S4/HANA | P12 private key | File password `notasecret` |
| ECC | PSE private key (converted from the P12 key) | The file PIN created during the conversion |

### `sapgenpse import_p12` placeholders

| Placeholder | Description |
|---|---|
| `PSE_PATH_AND_FILE_NAME` | Path and filename for the PSE file |
| `P12_PATH_AND_FILE_NAME` | Path and filename for the P12 key file |

### Parameter in `/GOOG/BQ_PARAM`

| Parameter Name | Parameter Value |
|---|---|
| `JWT_SERVC_ACCT` | Email address of the service account created for JWT based token retrieval |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Service account keys are a security risk if not managed correctly. You are responsible for the security of the private key and for the operations described in Best practices for managing service account keys (https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys). If key creation is prevented, it might be disabled for your organization (https://docs.cloud.google.com/resource-manager/docs/secure-by-default-organizations). A key acquired from an external source must be validated before use (https://docs.cloud.google.com/docs/authentication/external/externally-sourced-credentials).
- `notasecret` is the P12 file password written in the source; the private key itself must be handed to the SAP administrator and protected like any credential.
- The `/GOOG/CLIENT_KEY` entry for this method uses the authorization class `/GOOG/CL_GCP_AUTH_JWT`; the sample RFC destination `GOOG_OAUTH2_TOKEN` and the `googleapis.com/oauth2` service mapping are needed in addition.
- SAP Notes for the P12 to PSE conversion, copied as written in the source: [SAP Note 2148457 - How to convert the keypair of a PKCS#12 / PFX container into a PSE file](https://launchpad.support.sap.com/#/notes/2148457) and [SAP Note 2976401 - "import_p12: Error creating PSE" error during converting keypair of PKCS#12 / PFX container into PSE file](https://launchpad.support.sap.com/#/notes/2976401).
- The source also shows the Google Cloud console steps for creating the service accounts, the key and the dataset, and SAP screenshots; these forms are omitted.
- Boundary: service accounts, keys and IAM roles in general are covered by the gcp-foundation skill.

## Related

- [access-token-authentication.md](./access-token-authentication.md)
- [jwt-project-specific-service-accounts.md](./jwt-project-specific-service-accounts.md)
- [authentication-sap-settings-and-test.md](./authentication-sap-settings-and-test.md)
