---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli
---

# Provision Apigee with the CLI: encryption keys and organization

Step 5 of the command-line provisioning with VPC peering. Before creating the organization you create Cloud KMS key rings and keys (a runtime database encryption key; with data residency also an API consumer data encryption key, plus a control plane encryption key when the control plane location is `us` or `eu`), grant the Apigee Service Agent access to them, then create the organization with the Apigee organizations API. This page applies to **Apigee**, but not to **Apigee hybrid**; Apigee Edge is documented separately.

## Signature / Usage

`AUTH`, `PROJECT_ID`, `PROJECT_NUMBER`, `ANALYTICS_REGION` and `BILLING_TYPE` are set in install-cli-prerequisites.md.

### Runtime database encryption key

Choose the key location: for a single-region configuration pick a supported KMS regional location; for multi-region pick a multi-regional (such as `us` or `europe`) or dual-regional location.

```bash
RUNTIMEDBKEY_LOCATION=YOUR_RUNTIMEDBKEY_LOCATION
```

Define key ring and key names (the key ring name must be unique to your organization):

```bash
RUNTIMEDB_KEY_RING_NAME=YOUR_DB_KEY_RING_NAME
RUNTIMEDB_KEY_NAME=YOUR_DB_KEY_NAME
```

Create the key ring and the key:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keyrings create "${RUNTIMEDB_KEY_RING_NAME}" \
  --location "${RUNTIMEDBKEY_LOCATION}" --project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys create "${RUNTIMEDB_KEY_NAME}" \
  --keyring "${RUNTIMEDB_KEY_RING_NAME}" \
  --location "${RUNTIMEDBKEY_LOCATION}" \
  --purpose "encryption" \
  --project "${PROJECT_ID}"
```

Get the key ID:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys list \
  --location="${RUNTIMEDBKEY_LOCATION}" \
  --keyring="${RUNTIMEDB_KEY_RING_NAME}" \
  --project="${PROJECT_ID}"
```

The key ID has this syntax:

```text
projects/PROJECT_ID/locations/RUNTIMEDBKEY_LOCATION/keyRings/RUNTIMEDB_KEY_RING_NAME/cryptoKeys/RUNTIMEDB_KEY_NAME
```

Put the key ID in an environment variable and grant the Apigee Service Agent access to the key:

```bash
RUNTIMEDB_KEY_ID=YOUR_RUNTIMEDB_KEY_ID
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys add-iam-policy-binding "${RUNTIMEDB_KEY_NAME}" \
  --location "${RUNTIMEDBKEY_LOCATION}" \
  --keyring "${RUNTIMEDB_KEY_RING_NAME}" \
  --member "serviceAccount:service-${PROJECT_NUMBER}@gcp-sa-apigee.iam.gserviceaccount.com" \
  --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
  --project "${PROJECT_ID}"
```

Typical success response:

```text
Updated IAM policy for key [runtime].
bindings:
- members:
  - serviceAccount:service-1234567890@gcp-sa-apigee.iam.gserviceaccount.com
  role: roles/cloudkms.cryptoKeyEncrypterDecrypter
etag: BwWqgEuCuwk=
version: 1
```

Error the source describes (use the project number, not the project name, in the service account email address):

```text
INVALID_ARGUMENT: Role roles/cloudkms.cryptokms.cryptoKeyEncrypterDecrypter is not supported for this resource.
```

### Consumer data and control plane keys (data residency only)

Without data residency, skip this subsection and go to creating the organization. With data residency, the keys depend on the control plane location:

| Control plane location | Keys to create in this subsection | Organization request |
|---|---|---|
| `us (multiple regions in us)` or `eu (multiple regions in European Union)` | Control plane key and consumer data key (all commands below) | Data residency request with `controlPlaneEncryptionKeyName` and `apiConsumerDataEncryptionKeyName` |
| Any other control plane location | Consumer data key only: skip the commands that use `CONTROL_PLANE_KEY_LOCATION` / `CONTROL_PLANE_KEY_RING_NAME` / `CONTROL_PLANE_KEY_NAME` / `CONTROL_PLANE_KEY_ID` | Data residency request without `controlPlaneEncryptionKeyName` |

The source says this step "is only required if you selected `us (multiple regions in us)` or `eu (multiple regions in European Union)` as your control plane hosting jurisdiction"; that applies to the control plane key only, and the consumer data key is still created for other control plane locations (see Notes).

```bash
CONTROL_PLANE_LOCATION=YOUR_CONTROL_PLANE_LOCATION
CONSUMER_DATA_REGION=YOUR_CONSUMER_DATA_REGION
```

`CONTROL_PLANE_LOCATION` is the Apigee control plane location (also used in `REGIONAL_ENDPOINT`). The Cloud KMS location of the control plane key is a separate value: cmek-concepts.md in the `apigee-provisioning` category gives "The `us` multi-region if the control plane location is the United States (US), or the `europe` multi-region if the control plane location is the European Union (EU)".

| `CONTROL_PLANE_LOCATION` (Apigee) | `CONTROL_PLANE_KEY_LOCATION` (Cloud KMS) |
|---|---|
| `us` | `us` |
| `eu` | `europe` |

Adapted (not in the official docs): a separate variable for the Cloud KMS location of the control plane key.

```bash
CONTROL_PLANE_KEY_LOCATION=YOUR_CONTROL_PLANE_KEY_LOCATION
```

```bash
CONTROL_PLANE_KEY_RING_NAME=YOUR_CONTROL_PLANE_KEY_RING_NAME
CONTROL_PLANE_KEY_NAME=YOUR_CONTROL_PLANE_KEY_NAME
CONSUMER_DATA_KEY_RING_NAME=YOUR_CONSUMER_DATA_KEY_RING_NAME
CONSUMER_DATA_KEY_NAME=YOUR_CONSUMER_DATA_REGION_KEY_NAME
```

Adapted (not in the official docs): the Cloud KMS location is `CONTROL_PLANE_KEY_LOCATION` (`us` or `europe`) instead of `CONTROL_PLANE_LOCATION` (`us` or `eu`), because the Cloud KMS multi-region for the EU control plane is `europe`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keyrings create "${CONTROL_PLANE_KEY_RING_NAME}" \
  --location "${CONTROL_PLANE_KEY_LOCATION}" \
  --project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keyrings create "${CONSUMER_DATA_KEY_RING_NAME}" \
  --location "${CONSUMER_DATA_REGION}" \
  --project "${PROJECT_ID}"
```

Adapted (not in the official docs): the Cloud KMS location is `CONTROL_PLANE_KEY_LOCATION` (`us` or `europe`) instead of `CONTROL_PLANE_LOCATION` (`us` or `eu`), because the Cloud KMS multi-region for the EU control plane is `europe`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys create "${CONTROL_PLANE_KEY_NAME}" \
  --keyring "${CONTROL_PLANE_KEY_RING_NAME}" \
  --location "${CONTROL_PLANE_KEY_LOCATION}" \
  --purpose "encryption" \
  --project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys create "${CONSUMER_DATA_KEY_NAME}" \
  --keyring "${CONSUMER_DATA_KEY_RING_NAME}" \
  --location "${CONSUMER_DATA_REGION}" \
  --purpose "encryption" \
  --project "${PROJECT_ID}"
```

Adapted (not in the official docs): the Cloud KMS location is `CONTROL_PLANE_KEY_LOCATION` (`us` or `europe`) instead of `CONTROL_PLANE_LOCATION` (`us` or `eu`), because the Cloud KMS multi-region for the EU control plane is `europe`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys list \
--location="${CONTROL_PLANE_KEY_LOCATION}" \
--keyring="${CONTROL_PLANE_KEY_RING_NAME}" \
--project="${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys list \
--location="${CONSUMER_DATA_REGION}" \
--keyring="${CONSUMER_DATA_KEY_RING_NAME}" \
--project="${PROJECT_ID}"
```

Key ID syntax:

Adapted (not in the official docs): the location segment is `CONTROL_PLANE_KEY_LOCATION`, the Cloud KMS location of the control plane key, instead of `CONTROL_PLANE_LOCATION`.

```text
projects/PROJECT_ID/locations/CONTROL_PLANE_KEY_LOCATION/keyRings/CONTROL_PLANE_KEY_RING_NAME/cryptoKeys/CONTROL_PLANE_KEY_NAME
```

```text
projects/PROJECT_ID/locations/CONSUMER_DATA_REGION/keyRings/CONSUMER_DATA_KEY_RING_NAME/cryptoKeys/CONSUMER_DATA_KEY_NAME
```

```bash
CONTROL_PLANE_KEY_ID=YOUR_CONTROL_PLANE_KEY_ID
```

```bash
CONSUMER_DATA_KEY_ID=YOUR_CONSUMER_DATA_KEY_ID
```

Grant the Apigee Service Agent access to the keys (the control plane key only for `us` / `eu`):

Adapted (not in the official docs): the Cloud KMS location is `CONTROL_PLANE_KEY_LOCATION` (`us` or `europe`) instead of `CONTROL_PLANE_LOCATION` (`us` or `eu`), because the Cloud KMS multi-region for the EU control plane is `europe`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys add-iam-policy-binding "${CONTROL_PLANE_KEY_NAME}" \
  --location "${CONTROL_PLANE_KEY_LOCATION}" \
  --keyring "${CONTROL_PLANE_KEY_RING_NAME}" \
  --member "serviceAccount:service-$PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com" \
  --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
  --project "${PROJECT_ID}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud kms keys add-iam-policy-binding "${CONSUMER_DATA_KEY_NAME}" \
 --location "${CONSUMER_DATA_REGION}" \
 --keyring "${CONSUMER_DATA_KEY_RING_NAME}" \
 --member "serviceAccount:service-$PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com" \
 --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
 --project "${PROJECT_ID}"
```

### Create the organization

No data residency:

```bash
curl "https://apigee.googleapis.com/v1/organizations?parent=projects/$PROJECT_ID"  \
  -H "Authorization: Bearer $AUTH" \
  -X POST \
  -H "Content-Type:application/json" \
  -d '{
    "name":"'"$PROJECT_ID"'",
    "analyticsRegion":"'"$ANALYTICS_REGION"'",
    "runtimeType":"CLOUD",
    "billingType":"'"$BILLING_TYPE"'",
    "authorizedNetwork":"'"$NETWORK_NAME"'",
    "runtimeDatabaseEncryptionKeyName":"'"$RUNTIMEDB_KEY_ID"'"
  }'
```

Data residency with control plane location `us` or `eu` (`REGIONAL_ENDPOINT` is the regional endpoint required to support data residency: `CONTROL_PLANE_LOCATION-apigee.googleapis.com` for data residency at rest only, or `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com` for advanced data residency, for example `us-apigee.googleapis.com` or `apigee.us.rep.googleapis.com`; see drz-concepts.md in the `apigee-provisioning` category):

```bash
curl "https://REGIONAL_ENDPOINT/v1/organizations?parent=projects/$PROJECT_ID"  \
  -H "Authorization: Bearer $AUTH" \
  -X POST \
  -H "Content-Type:application/json" \
  -d '{
    "name":"'"$PROJECT_ID"'",
    "runtimeType":"CLOUD",
    "billingType":"'"$BILLING_TYPE"'",
    "controlPlaneEncryptionKeyName":"'"$CONTROL_PLANE_KEY_ID"'",
    "apiConsumerDataLocation":"'"$CONSUMER_DATA_REGION"'",
    "apiConsumerDataEncryptionKeyName":"'"$CONSUMER_DATA_KEY_ID"'",
    "authorizedNetwork":"'"$NETWORK_NAME"'",
    "runtimeDatabaseEncryptionKeyName":"'"$RUNTIMEDB_KEY_ID"'"
  }'
```

Data residency with any other control plane location (no control plane key; same `REGIONAL_ENDPOINT` forms):

Adapted (not in the official docs): the data residency request above without `controlPlaneEncryptionKeyName`, which the Apigee v1 Discovery document says is "Only used for the data residency region \"US\" or \"EU\"."; nothing else is changed.

```bash
curl "https://REGIONAL_ENDPOINT/v1/organizations?parent=projects/$PROJECT_ID"  \
  -H "Authorization: Bearer $AUTH" \
  -X POST \
  -H "Content-Type:application/json" \
  -d '{
    "name":"'"$PROJECT_ID"'",
    "runtimeType":"CLOUD",
    "billingType":"'"$BILLING_TYPE"'",
    "apiConsumerDataLocation":"'"$CONSUMER_DATA_REGION"'",
    "apiConsumerDataEncryptionKeyName":"'"$CONSUMER_DATA_KEY_ID"'",
    "authorizedNetwork":"'"$NETWORK_NAME"'",
    "runtimeDatabaseEncryptionKeyName":"'"$RUNTIMEDB_KEY_ID"'"
  }'
```

Quoting inside the single-quoted payload: use double-single-double quotes around variables, as shown here. With plain strings you can use double quotes inside the single-quoted payload.

```text
"'"$PROJECT_ID"'"
```

```text
'{ "name":"my-gcp-project", ... }'
```

The request starts a long-running operation that can take a few minutes. Check the organization (data residency: use `https://REGIONAL_ENDPOINT/v1/organizations/$PROJECT_ID`):

```bash
curl -H "Authorization: Bearer $AUTH" "https://apigee.googleapis.com/v1/organizations/$PROJECT_ID"
```

While creation has not completed you see:

```json
{
  "error": {
    "code": 403,
    "message": "Permission denied on resource \"organizations/apigee-docs-m\" (or it may not exist)",
    "status": "PERMISSION_DENIED"
  }
}
```

A successful (no data residency) response looks like this:

```json
{
  "name": "my-cloud-project",
  "createdAt": "1592586495539",
  "lastModifiedAt": "1592586495539",
  "environments": [],
  "properties": {
    "property": [
      {
        "name": "features.hybrid.enabled",
        "value": "true"
      },
      {
        "name": "features.mart.connect.enabled",
        "value": "true"
      }
    ]
  },
  "analyticsRegion": "us-west1",
  "runtimeType": "CLOUD",
  "subscriptionType": "PAID",
  "caCertificate": "YOUR_CERTIFICATE",
  "authorizedNetwork": "my-network",
  "projectId": "my-cloud-project"
}
```

List the organizations you can access (data residency: `https://REGIONAL_ENDPOINT/v1/organizations/`):

```bash
curl -H "Authorization: Bearer $AUTH" https://apigee.googleapis.com/v1/organizations/
```

## Options / Props

### Organization request fields

| Field | Description |
|-------|-------------|
| `name` | Name of the new organization; must be the same as your project ID. |
| `analyticsRegion` | Physical location where analytics data is stored (no data residency). |
| `runtimeType` | Set to `CLOUD`. |
| `billingType` | Billing type of the organization (`PAYG` or `SUBSCRIPTION`). |
| `authorizedNetwork` | The peering network from the service networking step. Shared VPC format: `projects/HOST_PROJECT_ID/global/networks/NETWORK_NAME`, for example `projects/my-sharedvpc-host/global/networks/mynetwork`. |
| `runtimeDatabaseEncryptionKeyName` | ID of the application encryption key created above, structured like a file path, for example `projects/PROJECT_ID/locations/YOUR_RUNTIMEDBKEY_LOCATION/keyRings/YOUR_DB_KEY_RING_NAME/cryptoKeys/YOUR_DB_KEY_NAME`. |
| `controlPlaneEncryptionKeyName` | Data residency with control plane location `us` or `eu` only: your control plane key ID. Omit it for other control plane locations. |
| `apiConsumerDataLocation` | Data residency: a sub-region for internal resources; see Data residency regions for supported values. |
| `apiConsumerDataEncryptionKeyName` | Data residency (any control plane location): your consumer data region key ID. |

### Key variables

| Name | Meaning |
|------|---------|
| `RUNTIMEDBKEY_LOCATION` | Physical location of the runtime database key ring and key. It can be the same as `$RUNTIME_LOCATION` (a region); there may be a performance benefit if they match. For multi-region in the US the source recommends `us` if possible, otherwise `nam4`. |
| `RUNTIMEDB_KEY_RING_NAME` | Key ring name, unique to your organization. A second or subsequent region cannot reuse another key ring's name. |
| `CONTROL_PLANE_KEY_RING_NAME` / `CONTROL_PLANE_KEY_NAME` | Key ring and key for control plane encryption (control plane location `us` or `eu` only). |
| `CONTROL_PLANE_KEY_LOCATION` | Cloud KMS location of the control plane key ring and key: `us` for the `us` control plane location, `europe` for `eu`. |
| `CONSUMER_DATA_KEY_RING_NAME` / `CONSUMER_DATA_KEY_NAME` | Key ring and key for consumer data region encryption. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Cloud KMS keys encrypt data stored and replicated across runtime and control plane locations (for example KVMs, cache and client secrets). The runtime database encryption key's location supports all Cloud KMS locations that support Cloud HSM and Cloud EKM.
- Creating an organization starts a long-running operation and, for a paid organization, has billing consequences: try it in a disposable project first.
- The Apigee Service Agent gets `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key (an encrypt / decrypt grant on that single key).
- Omitted from the source: the optional `echo` check block, the data residency organization response, the organizations list response, and Console steps. The CMEK troubleshooting page is linked in the source.
- If Apigee returns an HTTP error, the source points to "Creating an Apigee organization" in the installation troubleshooting page. Required permissions: predefined roles, "Provisioning wizard permissions" and "Organization creation permissions (paid org)".
- Suspected error left as written: the list request ends with a slash (`.../v1/organizations/`); the Apigee v1 Discovery document has `organizations.list` at `v1/organizations` (`parent` pattern `^organizations$`).
- Flags checked against the gcloud 593.0.0 help for `gcloud kms keyrings create`, `gcloud kms keys create`, `gcloud kms keys list` and `gcloud kms keys add-iam-policy-binding`; commands were copied as the source writes them.
- The Apigee v1 Discovery document describes the organization's `analyticsRegion` as "Required. DEPRECATED: This field will eventually be deprecated and replaced with a differently-named field. Primary Google Cloud region for analytics data storage."; the data residency request body omits it, as the source does.
- Deprecated: the Apigee v1 Discovery document describes `caCertificate` as "Output only. Deprecated: Use `ca_certificates` instead." and `subscriptionType` as "Output only. DEPRECATED: This will eventually be replaced by BillingType."; the response example still shows both, as the source writes it.
- The Apigee v1 Discovery document describes the organization's `name` as "Output only. Name of the Apigee organization."; the request body sends it, as the source writes it.
- Corrected from the official docs: the source skips the whole control plane and consumer data key step unless the control plane location is `us` or `eu`, yet its data residency request always sends `apiConsumerDataEncryptionKeyName` with `$CONSUMER_DATA_KEY_ID`. The cmek-concepts page (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-concepts, retrieved 2026-11-30; cmek-concepts.md in the `apigee-provisioning` category) says of the control plane encryption key "Apigee uses this key only for those control plane locations" (the `us` and `europe` multi-regions), of the API consumer data encryption key "Apigee uses this key only with data residency", and lists the error "Multi-region control plane key is not valid for this control plane instance. Specify only the \"apiConsumerDataEncryptionKeyName\" field." for a control plane that exists only in a single region. The Apigee v1 Discovery document says `controlPlaneEncryptionKeyName` is "Only used for the data residency region \"US\" or \"EU\"." So for other control plane locations this page creates the consumer data key only and adds a request without `controlPlaneEncryptionKeyName`.
- Corrected from the official docs: the source gives the Shared VPC format as `projects/HOST_PROJECT_ID/REGION/networks/NETWORK_NAME` (the Apigee v1 Discovery document likewise writes `projects/{host-project-id}/{region}/networks/{network-name}` for `authorizedNetwork`), but both give the example `projects/my-sharedvpc-host/global/networks/mynetwork`; VPC networks are global resources whose path is `projects/{project}/global/networks/{network}` (Compute Engine `compute.v1` Discovery document, `networks.get`), and the Shared VPC page uses `projects/$HOST_PROJECT/global/networks/$NETWORK` (https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/shared-vpcs). `global` is shown.
- Adapted from the official docs: the source defines `REGIONAL_ENDPOINT` only as "the regional endpoint required to support data residency"; the two host forms are taken from https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts (retrieved 2026-11-30).
- Corrected from the official docs: the source passes `$CONTROL_PLANE_LOCATION` as the Cloud KMS `--location` of the control plane key ring and key, and as the location in the key ID. The source names the control plane locations `us (multiple regions in us)` and `eu (multiple regions in European Union)`, while the cmek-concepts page (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-concepts, retrieved 2026-11-30) gives the key location as "The `us` multi-region if the control plane location is the United States (US), or the `europe` multi-region if the control plane location is the European Union (EU)", and drz-provision (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-provision, retrieved 2026-11-30) says "For Control plane encryption key, set to one of the following multi-region keys: `us` or `europe`." The KMS commands therefore use a separate `CONTROL_PLANE_KEY_LOCATION`; `CONTROL_PLANE_LOCATION` stays for the Apigee regional endpoint.
- Distance lines: Cloud KMS and CMEK are covered by `gcp-security`; Apigee API proxy development by `gcp-apigee`; Terraform by `gcp-iac`.
- The error text `INVALID_ARGUMENT: Role roles/cloudkms.cryptokms.cryptoKeyEncrypterDecrypter is not supported for this resource.` is quoted as the source writes it; the role granted is `roles/cloudkms.cryptoKeyEncrypterDecrypter`.

## Related

- [install-cli-service-networking.md](./install-cli-service-networking.md)
- [install-cli-instance-environment.md](./install-cli-instance-environment.md)
