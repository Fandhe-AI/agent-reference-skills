---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/implement-gcs-sap-content-repository
---

# Use Cloud Storage as a content repository for SAP

Implement Cloud Storage as a content repository for SAP (documents attached to business objects such as invoice attachments, and archived business data) with the on-premises or any cloud edition of the ABAP SDK for Google Cloud. This feature is only available with that edition (the SAP BTP edition does not provide it). Documents up to a maximum file size of 5 TB can be stored (the limit for individual uploads to a Cloud Storage bucket). The SDK is free to install and use; you pay for the data volume in Cloud Storage (pricing: https://cloud.google.com/storage/pricing).

## Signature / Usage

Data flow: documents attached to business objects and business data (archived by the SAP archiving program) go through the SAP ArchiveLink service, the ABAP SDK for Google Cloud and the SAP Internet Communication Manager (ICM) to Cloud Storage. Data is sent through the Cloud Storage API over HTTPS with OAuth-based authentication; TLS protects it in transit and Google encrypts it at rest (Google-managed keys by default; Cloud Key Management Service keys optional).

### Prerequisites

- Enable the Cloud Storage API in the project and create Cloud Storage buckets (choose the storage class; see Storage classes, Bucket naming guidelines and Bucket locations in the Cloud Storage docs).
- Install the latest version of the on-premises or any cloud edition of the SDK: it installs the content repository subpackage. If you use version 1.9 or earlier, update to the latest version (Update ABAP SDK for Google Cloud, `install-config#abap-sdk-update`). Before you update to version 1.16 or later, remove any `cl_http_utility=>escape_url` calls on SDK path or query parameters (the SDK now encodes them, and double encoding causes HTTP 400 or 404 errors). If you use RFC destinations, also grant `S_RFC_ADM` with `ACTVT = 03` on each configured RFC destination to the dialog and background users who call Google Cloud APIs.
- Set up authentication as for other APIs and note the client key; it is used for the content repository configuration.
- The service account of the client key must have `roles/storage.objectCreator` and `roles/storage.admin` on the bucket.

Grant both roles on the bucket to the service account of the client key (replace `SERVICE_ACCOUNT_EMAIL`):

Adapted (not in the official docs): the gcloud help example grants one role to `user:john.doe@example.com`; changed to two bindings for the client key's service account, as the prerequisite above requires.

```bash
gcloud storage buckets add-iam-policy-binding gs://BUCKET \
    --member=serviceAccount:SERVICE_ACCOUNT_EMAIL \
    --role=roles/storage.objectCreator

gcloud storage buckets add-iam-policy-binding gs://BUCKET \
    --member=serviceAccount:SERVICE_ACCOUNT_EMAIL \
    --role=roles/storage.admin
```

### Create a background user

The SDK ships the SICF HTTP handler class `/GOOG/CL_CONTENT_REPO_GCS`; invoking it at runtime requires a background user (see "Creating a Background User" in the SAP documentation). Use the user ID `ARCHIVEUSER`, set an initial password and note the user ID and password for later use.

### Create an SICF node for the SAP ArchiveLink service

1. In SAP GUI open transaction `SICF`, go to the location where you want the node, right-click the parent node and select **New Sub-element**.
2. Enter a name, for example `gcs_archivelink`, and double-click the new service.
3. On the **Logon Data** tab select **Required with Logon Data** in the **Procedure** field and provide the background user `ARCHIVEUSER` and its password.

   From version 1.16 these credentials don't work for certificate uploads or content server administration: requests with anonymous access or preset SICF logon data fail with `HTTP 401` for the ArchiveLink `putCert` command, **Send Certificate** in transaction `OAC0`, and transaction `CSADMIN`. Sign in explicitly with an authorized non-service dialog user for those.
4. On the **Handler list** tab enter `/GOOG/CL_CONTENT_REPO_GCS` and save.

### Create a content repository definition (transaction `OAC0`)

Click **New Entries** and enter: a name and description; **Document area** = **ARCHIVELINK**; **Storage type** = **HTTP content server**; **Version no.** = your content server version; **HTTP server** = the HTTP hostname of your SAP system; **Port number** = the HTTP port (for an HTTPS port enter it in **SSL port number**); **HTTP Script** = the SICF node name with its path, for example `sap/bc/gcs_archivelink` (used for internal communication between the SAP application and the content server SICF node). Save.

### Configure the content repository for Cloud Storage

In SAP GUI run `/GOOG/SDK_IMG` (or `SPRO`, then **SAP Reference IMG**), go to **ABAP SDK for Google Cloud > Basic Settings > Content Repository: Configuration**, click **New Entries**, enter the fields in the table below and save.

Warning: do not modify the **Cloud Storage bucket** and **Data file naming convention** fields once the repository is in use; changing them after the repository is active loses access to data already stored in it.

### Use cases

- Store documents attached to business objects: in transaction `OAC3` select the business object and configure the content repository you created (SAP documentation: How to configure the Archivelink scenario).
- Archive business data: in SAP Archive Administration (`SARA`) configure the content repository (SAP documentation: Archive Administration).

## Options / Props

### Content repository configuration fields

| Field | Data type | Description |
| --- | --- | --- |
| Content repository | String | The name of the content repository definition. |
| Google Cloud Key Name | String | The client key configured for authentication to Google Cloud. |
| Cloud Storage bucket | String | The name of the Cloud Storage bucket where you want to store your SAP data. |
| Data file naming convention | String | File naming convention for data files in the bucket: **Store data file as `DOC_ID`-data** or **Store data file as data**. |

### Enhancement exits

All enhancement points are in the class `/GOOG/CL_CONTENT_REPO_GCS`, enhancement spot `/GOOG/ES_CONTENT_REPO_GCS`.

| Function | Method | Option |
| --- | --- | --- |
| Additional preprocessing in the `DOC_SEARCH` method | `DOC_SEARCH` | `/GOOG/POST_PROCESS_DOC_SEARCH` |
| Additional preprocessing in the `APPEND` method | `APPEND` | `/GOOG/PRE_PROCESS_APPEND` |
| Additional post processing after the `APPEND` method | `APPEND` | `/GOOG/POST_PROCESS_APPEND` |
| Additional preprocessing in the `PROCESS_CREATE` method | `PROCESS_CREATE` | `/GOOG/PRE_PROCESS_CREATE` |
| Additional post processing in the `PROCESS_CREATE` method | `PROCESS_CREATE` | `/GOOG/POST_PROCESS_CREATE` |
| Additional preprocessing in the `PROCESS_CREATE_POST` method | `PROCESS_CREATE_POST` | `/GOOG/PRE_PROCESS_CREATE_POST` |
| Additional post processing in the `PROCESS_CREATE_POST` method | `PROCESS_CREATE_POST` | `/GOOG/POST_PROCESS_CREATE_POST` |
| Additional post processing in the `PROCESS_GET` method | `PROCESS_GET` | `/GOOG/POST_PROCESS_GET` |
| Additional preprocessing in the `PROCESS_UPDATE` method | `PROCESS_UPDATE` | `/GOOG/PRE_PROCESS_UPDATE` |
| Additional post processing in the `PROCESS_UPDATE` method | `PROCESS_UPDATE` | `/GOOG/POST_PROCESS_UPDATE` |
| Additional preprocessing in the `PROCESS_UPDATE_POST` method | `PROCESS_UPDATE_POST` | `/GOOG/PRE_PROCESS_UPDATE_POST` |
| Additional post processing in the `PROCESS_UPDATE_POST` method | `PROCESS_UPDATE_POST` | `/GOOG/POST_PROCESS_UPDATE_POST` |
| Additional post processing after deletion | `PROCESS_DELETE` | `/GOOG/POST_PROCESS_DELETE` |

### Behavior in version 1.16 and later

- ArchiveLink signature verification is improved so that requests are validated consistently.
- Document downloads through `PROCESS_GET` are always served as file attachments, not rendered inline in a browser.
- Uploads and downloads keep accented and other non-ASCII filenames (browser downloads no longer replace them with `#`), and multipart `POST` uploads and updates no longer cause `HTTP 404` on download. Documents uploaded earlier with `PUT` need no migration.
- With the `toOffset` parameter, `PROCESS_GET` sends an HTTP `Range` header (`bytes=FROM-TO`) to Cloud Storage instead of downloading the whole object, which speeds up partial reads such as SAP archive delete jobs with `VERI_DELE` enabled.

## Notes

- Source (on-premises or any cloud edition v1.16): https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/implement-gcs-sap-content-repository (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (update cautions, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/add-iam-policy-binding (gcloud 593.0.0 help; the source page has no code of its own). Adapted from the help: the help's example user is replaced by the client key's service account, and a second binding adds `roles/storage.admin`, because the source requires both roles for that service account.
- Source inconsistency: the source's enhancement-exit table describes `/GOOG/POST_PROCESS_DOC_SEARCH` as "Additional preprocessing in the `DOC_SEARCH` method", although the option name says post-processing. It is kept as the source writes it.
- Warning from the source: "Before you start using the content repository, carefully consider your **Cloud Storage bucket** and **data file naming convention**. Don't modify these fields once the repository is in use. If you change these fields after the repository becomes active, then you lose access to your data that is already stored in the repository."
- Permissive access, as the source writes it: the service account needs `roles/storage.admin` (Storage Admin) in addition to `roles/storage.objectCreator`. The source also advises least privilege: only the necessary service accounts get `WRITE` and `READ` permissions, and human viewing gets strict `VIEW` or `READ` permissions on the bucket. Cloud Storage roles are covered by the gcp-storage skill.
- The background user `ARCHIVEUSER` password is set by you; the source gives no value and states none to copy. Treat it as a credential.
- Custom code in the enhancement points is your responsibility. The source states: "You assume the responsibility for any custom code written within the implementation of these enhancement points. We strongly recommend that you test your custom code thoroughly in a non-production environment before deploying it to production. Google Cloud does not provide support for custom features."
- Community resources named by the source: if you used the standalone GitHub resource (https://github.com/GoogleCloudPlatform/abap-sdk-sample-archivelink-content-repository), migrate to the GA version described here (migration guide PDF in that repository); demos: https://www.youtube.com/watch?v=-DAt2N-q98o and https://www.youtube.com/watch?v=_VgixubN0bU.
- Cloud Storage itself (buckets, storage classes, locations) is covered by the gcp-storage skill; Cloud KMS keys by gcp-security.
- The source also shows the SAP GUI click-paths in more detail and an architecture diagram (omitted).
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/whats-new#version-1-16 (What's new, version 1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [abap-sdk-developer-code-constructs.md](./abap-sdk-developer-code-constructs.md)
- [abap-sdk-developer-errors-and-logging.md](./abap-sdk-developer-errors-and-logging.md)
- [abap-sdk-developer-tools-and-customization.md](./abap-sdk-developer-tools-and-customization.md)
