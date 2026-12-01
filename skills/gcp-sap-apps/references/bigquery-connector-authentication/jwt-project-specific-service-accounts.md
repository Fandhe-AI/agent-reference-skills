---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt-project-specific-sa
---

# JWT authentication with project-specific service accounts

JWT authentication for replication to multiple Google Cloud projects, where a project-specific service account meets the security and billing requirements of each target project. It applies when the SAP system runs on-premises, on another cloud provider, in another environment outside Google Cloud, or is managed by SAP through the SAP RISE program (https://www.sap.com/hk/products/erp/rise.html). For the general JWT setup that can use a single service account across multiple target projects, see [jwt-authentication.md](./jwt-authentication.md).

## Signature / Usage

Steps: enable the Google Cloud APIs; create a service account in each project where data is replicated and a P12 key for it; configure the security settings on the SAP LT Replication Server host (one SSF application per Google Cloud project, key import into `STRUST`); create a BigQuery dataset; set up TLS/SSL and HTTPS; specify `/GOOG/CLIENT_KEY` (one client key per project) and configure the RFC destinations (see [authentication-sap-settings-and-test.md](./authentication-sap-settings-and-test.md)).

Unlike the general JWT setup, there is no separate authorization service account and no `JWT_SERVC_ACCT` step: the project-specific service account holds the roles in the table below: for the CDC and streaming paths both the token creation role (Service Account Token Creator) and the data access roles; for file-based replication to Cloud Storage only the Storage Object Creator and Storage Object Viewer roles, because the source lists no token creator role for that path. The SSF application, `STRUST` node and key import steps are the same as in [jwt-authentication.md](./jwt-authentication.md), repeated for each project. The "Enable the Google Cloud APIs" and "Create a BigQuery dataset" sections are the same as in [access-token-authentication.md](./access-token-authentication.md).

For CDC replication through Pub/Sub, also assign the Pub/Sub service agent of each project (`service-PROJECT_NUMBER@gcp-sa-pubsub.iam.gserviceaccount.com`) the BigQuery Data Editor, Pub/Sub Publisher and Pub/Sub Subscriber roles, so that the BigQuery subscription can write to BigQuery and forward undeliverable messages to the dead-letter topic (steps and role links in [access-token-authentication.md](./access-token-authentication.md); https://docs.cloud.google.com/pubsub/docs/create-bigquery-subscription#assign_bigquery_service_account).

### Create the P12 key

On the **Keys** tab of the service account choose **Add Key** > **Create new key**, accept **P12**, click **Create**. A private key is saved to your computer. Make a note of the password for the private key file, `notasecret`, and give the key and password to your SAP administrator for the `STRUST` import.

### Create a new SSF application for each project

For each Google Cloud project, create an `SSFAPPLIC` entry: transaction `SE16`, table `SSFAPPLIC`, new entry with **APPLIC** a name such as `ZG_JWT`; select all fields except **B_INCCERTS**, **B_DETACHED**, **B_ASKPWD** and **B_DISTRIB**; **DESCRIPT** `JWT Signature for GCP`. Then, in transaction `SSFA`, create a new entry for `JWT Signature for GCP` to enable the node `SSF JWT Signature for GCP` in `STRUST`, and import the key with **PSE > Import** and **PSE > Save as** (**SSF Application** option button).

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
4. Create a new PIN for the PSE private key and re-enter it. Make a note of the PIN; you provide it when importing the PSE key into `STRUST`.

## Options / Props

### Roles for the project-specific service account

| Replication path | Roles |
|---|---|
| CDC replication through Pub/Sub | Service Account Token Creator; Pub/Sub Editor; BigQuery Data Editor; BigQuery Job User |
| Streaming data replication | Service Account Token Creator; BigQuery Data Editor; BigQuery Job User |
| File-based replication to Cloud Storage | Storage Object Creator; Storage Object Viewer |

### `/GOOG/CLIENT_KEY` differences for this method

| Field | Value |
|---|---|
| Authorization Class | `/GOOG/CL_GCP_AUTH_JWT` |
| Authorization Parameter 1 | Name of the SSF application created for this project |
| Token Caching, Token Refresh Seconds | Leave blank |
| Service Account Name | The project-specific service account (email address format) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-jwt-project-specific-sa (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Because you use project-specific service accounts, you must create a separate client key configuration in `/GOOG/CLIENT_KEY` for each Google Cloud project where you replicate data; it maps the target project ID, its authorization service account and its SSF application entry to the connector.
- The roles table lists "Service Account Token Creator" for the Pub/Sub and streaming paths only; the source lists no token creator role for file-based replication to Cloud Storage.
- Service account keys are a security risk if not managed correctly; you are responsible for the security of the private key (https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys). If key creation is prevented, it might be disabled for your organization (https://docs.cloud.google.com/resource-manager/docs/secure-by-default-organizations). A key from an external source must be validated before use (https://docs.cloud.google.com/docs/authentication/external/externally-sourced-credentials).
- `notasecret` is the P12 file password written in the source; protect the key file as a credential.
- SAP Notes for the conversion, copied as written in the source: [SAP Note 2148457 - How to convert the keypair of a PKCS#12 / PFX container into a PSE file](https://launchpad.support.sap.com/#/notes/2148457) and [SAP Note 2976401 - "import_p12: Error creating PSE" error during converting keypair of PKCS#12 / PFX container into PSE file](https://launchpad.support.sap.com/#/notes/2976401).
- The source also shows the Google Cloud console steps and an SAP screenshot; these forms are omitted.
- Boundary: service accounts, keys and IAM roles in general are covered by the gcp-foundation skill.
- Added (not in this page's source): the Pub/Sub service agent roles for CDC replication through Pub/Sub, which the access token and general JWT authentication guides of the connector list (https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token); this page's source does not repeat them.

## Related

- [jwt-authentication.md](./jwt-authentication.md)
- [access-token-authentication.md](./access-token-authentication.md)
- [authentication-sap-settings-and-test.md](./authentication-sap-settings-and-test.md)
