---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token
---

# Access token authentication for the BigQuery Connector for SAP

Access token-based authentication for SAP systems that run on a Compute Engine instance. This page covers the Google Cloud side: APIs, the authorization service account, the Pub/Sub service agent roles and the host VM security options. The SAP side (`/GOOG/CLIENT_KEY`, RFC destinations, TLS, test) is in [authentication-sap-settings-and-test.md](./authentication-sap-settings-and-test.md).

## Signature / Usage

### Enable the Google Cloud APIs

Enable the APIs for your replication path in the project (see the table below). For how to enable APIs, see https://docs.cloud.google.com/apis/docs/getting-started#enabling_apis.

### Create a service account

BigQuery Connector for SAP needs an IAM service account for authentication and authorization. It must be a principal in the project that contains the enabled APIs. If you create it in that project, it is added as a principal automatically. If you create it in another project, grant no roles at creation and add it to the APIs project afterwards (BigQuery Data Editor and BigQuery Job User; for CDC replication through Pub/Sub also Pub/Sub Editor). The source gives no add-to-project roles for file-based replication to Cloud Storage; the roles it lists for that path at service account creation are Storage Object Creator and Storage Object Viewer (see the table below).

### Assign BigQuery roles to the Pub/Sub service agent

For CDC replication through Pub/Sub, Pub/Sub must write to BigQuery through a BigQuery subscription and forward undeliverable messages to a dead-letter topic. Identify the Pub/Sub service agent, which follows the pattern `service-PROJECT_NUMBER@gcp-sa-pubsub.iam.gserviceaccount.com` where `PROJECT_NUMBER` is your Google Cloud project number, and assign it the roles listed in the table below. See also https://docs.cloud.google.com/pubsub/docs/create-bigquery-subscription#assign_bigquery_service_account.

### Check the API access scopes of the host VM

The SAP LT Replication Server host VM must allow full access to the Cloud APIs. Display the current scopes:

```bash
gcloud compute instances describe VM_NAME --zone=VM_ZONE --format="yaml(serviceAccounts)"
```

If the scopes do not include `https://www.googleapis.com/auth/cloud-platform`, change them. Default scopes of a VM created with the default Compute Engine service account look like this:

```yaml
serviceAccounts:
- email: 600915385160-compute@developer.gserviceaccount.com
  scopes:
  - https://www.googleapis.com/auth/devstorage.read_only
  - https://www.googleapis.com/auth/logging.write
  - https://www.googleapis.com/auth/monitoring.write
  - https://www.googleapis.com/auth/servicecontrol
  - https://www.googleapis.com/auth/service.management.readonly
  - https://www.googleapis.com/auth/trace.append
```

If the only scope is `https://www.googleapis.com/auth/cloud-platform`, no change is needed:

```yaml
serviceAccounts:
- email: 600915385160-compute@developer.gserviceaccount.com
  scopes:
  - https://www.googleapis.com/auth/cloud-platform
```

### Change the API access scopes of the host VM

1. If necessary, limit the IAM roles granted to the VM service account (https://docs.cloud.google.com/iam/docs/service-accounts-list-edit#updating).
2. If necessary, stop any SAP software running on the host VM.
3. Stop the VM:

```bash
gcloud compute instances stop VM_NAME --zone=VM_ZONE
```

4. Change the access scopes of the VM:

```bash
gcloud compute instances set-service-account VM_NAME --scopes=cloud-platform --zone=VM_ZONE
```

5. Start the VM:

```bash
gcloud compute instances start VM_NAME --zone=VM_ZONE
```

6. If necessary, start the SAP software on the host VM.

### Enable the host VM to obtain access tokens

1. Create a dedicated IAM service account for the host VM instance (https://docs.cloud.google.com/iam/docs/service-accounts-create#creating).
2. Grant the `Service Account Token Creator` role to it (https://docs.cloud.google.com/iam/docs/granting-changing-revoking-access#grant-single-role).
3. Attach the service account to the VM instance where the SAP workload runs (https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances#using).

The host VM then has permission to create access tokens.

## Options / Props

### APIs to enable by replication path

| Replication path | APIs |
|---|---|
| CDC replication through Pub/Sub | Pub/Sub API; BigQuery API; IAM Service Account Credentials API |
| Streaming data replication | BigQuery API; IAM Service Account Credentials API |
| File-based replication to Cloud Storage | Cloud Storage JSON API; IAM Service Account Credentials API |

### Roles for the authorization service account (same project as the APIs)

| Replication path | Roles |
|---|---|
| CDC replication through Pub/Sub | Pub/Sub Editor; BigQuery Data Editor; BigQuery Job User |
| Streaming data replication | BigQuery Data Editor; BigQuery Job User |
| File-based replication to Cloud Storage | Storage Object Creator; Storage Object Viewer |

### Roles for the Pub/Sub service agent (CDC replication through Pub/Sub)

| Role | Reference |
|---|---|
| BigQuery Data Editor | https://docs.cloud.google.com/iam/docs/roles-permissions/bigquery#bigquery.dataEditor |
| Pub/Sub Publisher | https://docs.cloud.google.com/iam/docs/roles-permissions/pubsub#pubsub.publisher |
| Pub/Sub Subscriber | https://docs.cloud.google.com/iam/docs/roles-permissions/pubsub#pubsub.subscriber |

### Host VM security options

| Requirement | Value |
|---|---|
| Access scopes of the host VM | Allow full access to the Cloud APIs (`https://www.googleapis.com/auth/cloud-platform`) |
| Service account of the host VM | Includes the IAM **Service Account Token Creator** role |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/authentication-access-token (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Caution from the source: the scope change removes restrictions on the API access scopes of the host VM. If you use access scopes to limit access, which is not recommended (https://docs.cloud.google.com/compute/docs/access/service-accounts#scopes_best_practice), consider restricting the IAM permissions of the host VM service account instead. Changing the permissions of a host VM service account changes the permissions of any program or process on the host VM that is not configured to use its own dedicated service account.
- Stopping and restarting the host VM interrupts the SAP LT Replication Server; these steps run against a production SAP landscape and should be tried in a non-production system first.
- The source also shows the Google Cloud console steps for creating the service account, adding it to the target project, checking and changing the access scopes, and creating the BigQuery dataset ("If you're configuring file-based replication to Cloud Storage, then skip this section"); these forms are omitted.
- BigQuery dataset creation requires the proper IAM permissions for BigQuery (https://docs.cloud.google.com/bigquery/docs/datasets#required_permissions); the Dataset ID must be unique (https://docs.cloud.google.com/bigquery/docs/datasets#dataset-naming).
- Boundary: gcloud `compute` commands and Compute Engine service accounts are covered by the gcp-compute skill; IAM roles and service accounts in general by gcp-foundation; BigQuery itself by gcp-bigquery.

## Related

- [authentication-sap-settings-and-test.md](./authentication-sap-settings-and-test.md)
- [jwt-authentication.md](./jwt-authentication.md)
- [jwt-project-specific-service-accounts.md](./jwt-project-specific-service-accounts.md)
