---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-provision
---

# Provision an organization with data residency

How to provision an Apigee organization with data residency at rest only, or with advanced data residency (storage, processing and transmission), including the Assured Workloads folder, the jurisdictional console, regional endpoints and EU externally backed CMEK keys.

## Signature / Usage

### Data residency at rest only

Use one of the available paid organization provisioning options and select the **Enable data residency** checkbox during provisioning.

### Advanced data residency with the regional endpoint

Use `apigee.CONTROL_PLANE_LOCATION.rep.googleapis.com`. If you use a location prohibited by the organization policies you receive a `Permission Denied` error. The following command creates an organization in the US region with CMEK enabled. Its variables (`PROJECT_ID`, `BILLING_TYPE`, `NETWORK_NAME`, `CONTROL_PLANE_KEY_ID`, `CONSUMER_DATA_REGION`, `CONSUMER_DATA_KEY_ID`, `RUNTIMEDB_KEY_ID`) are set as in the command-line provisioning steps (see the `apigee-provisioning-cli` category). The keys these IDs name must already exist, with `roles/cloudkms.cryptoKeyEncrypterDecrypter` granted to the Apigee service agent, before you send the request: create them as in the command-line provisioning steps, or, for externally backed EU keys, as in the next section.

Adapted (not in the official docs): the missing `\` after `-X POST` was added, the `#` comments inside the JSON body (not valid JSON) were removed, and `"$PROJECT_ID"` and `"$BILLING_TYPE"` were written as `"'"$PROJECT_ID"'"` and `"'"$BILLING_TYPE"'"` like the other values, because variables inside the single-quoted body are not expanded.

```bash
curl "https://apigee.us.rep.googleapis.com/v1/organizations?parent=projects/$PROJECT_ID" \
  -X POST \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "'"$PROJECT_ID"'",
    "runtimeType": "CLOUD",
    "billingType": "'"$BILLING_TYPE"'",
    "controlPlaneEncryptionKeyName" : "'"$CONTROL_PLANE_KEY_ID"'",
    "apiConsumerDataLocation" : "'"$CONSUMER_DATA_REGION"'",
    "apiConsumerDataEncryptionKeyName" : "'"$CONSUMER_DATA_KEY_ID"'",
    "authorizedNetwork" : "'"$NETWORK_NAME"'",
    "runtimeDatabaseEncryptionKeyName" : "'"$RUNTIMEDB_KEY_ID"'"
  }'
```

### Create CMEK keys with external protection level (EU)

Repeat the following four steps for each key: the control plane, API consumer data, runtime database and runtime disk encryption keys. You must set up an External Key Manager (EKM) first.

```bash
gcloud kms keyrings create DATA_KEY_RING \
      --location LOCATION \
      --project=PROJECT_ID
```

```bash
gcloud kms keys create DATA_KEY_NAME \
      --keyring=DATA_KEY_RING \
      --location LOCATION \
      --purpose encryption \
      --protection-level external \
      --skip-initial-version-creation \
      --default-algorithm external-symmetric-encryption \
      --project PROJECT_ID
```

```bash
gcloud kms keys versions create \
  --key DATA_KEY_NAME \
  --keyring DATA_KEY_RING \
  --location LOCATION \
  --external-key-uri "EKM_URI" \
  --primary \
  --project PROJECT_ID
```

Adapted (not in the official docs): `$project`, which is not defined anywhere in the page, was replaced by the `PROJECT_ID` placeholder used by the other flags, and the `--member` value, which contains a command substitution, is double-quoted.

```bash
gcloud kms keys add-iam-policy-binding DATA_KEY_NAME \
      --location LOCATION \
      --keyring DATA_KEY_RING \
      --member "serviceAccount:service-$(gcloud projects describe PROJECT_ID --format="value(projectNumber)")@gcp-sa-apigee.iam.gserviceaccount.com" \
      --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
      --project PROJECT_ID
```

### View the control plane location

```bash
gcloud auth login
```

Since the information is metadata and not customer core content, you can use the global or the regional endpoint.

```bash
curl -X GET https://apigee.googleapis.com/v1/organizations/PROJECT_ID:getProjectMapping \
    -H "Authorization: Bearer $(gcloud auth print-access-token)"
```

Adapted (not in the official docs): the missing comma after `"projectId": "my-project"` was added so the response example is valid JSON.

```json
{
  "organization": "my-project",
  "projectIds": [
    "my-project"
  ],
  "projectId": "my-project",
  "location": "us"
}
```

## Options / Props

### Steps for advanced data residency

| # | Step | Description | Performed by |
|---|---|---|---|
| 1 | Create an Assured Workloads folder | Create an Assured Workload folder in your Google Cloud organization to set and enforce organization policies that restrict resource usage to allowed locations. | Google Cloud admin with **Assured Workloads Administration** permission |
| 2 | Provision with advanced data residency | Provision your paid organization using a paid provisioning option; use the jurisdictional console for the UI or the regional endpoint for the APIs, based on your control plane location. | Apigee Organization admin |

### Key command placeholders

| Placeholder | Description |
|---|---|
| `DATA_KEY_RING` | Name of the control plane, API consumer data, runtime database or runtime disk key ring. |
| `DATA_KEY_NAME` | Name of the control plane, API consumer data, runtime database or runtime disk key. |
| `LOCATION` | Cloud KMS location of the key ring. Control plane encryption key: multi-region `us` or `europe`. API consumer data, runtime database and runtime disk keys: single-region `europe-*` or `us-*`, for example `europe-west1`, `us-central1`. |
| `EKM_URI` | The EKM URI. |
| `PROJECT_ID` | The Google Cloud project ID. |

### Fields the jurisdictional console sets automatically

| Field | Behavior |
|---|---|
| Enable data residency | Selected and can't be deselected. |
| Control plane hosting jurisdiction | Options filtered by the jurisdictional console in use. |
| Other region selectors | Show only locations within the selected control plane hosting jurisdiction. |

### Organization fields in the create request

| Field | Source's comment / value |
|---|---|
| `runtimeType` | `CLOUD`; hybrid organizations aren't supported. |
| `billingType` | Eval organizations aren't supported (the Apigee v1 Discovery enum values are `SUBSCRIPTION`, `EVALUATION`, `PAYG`). |
| `apiConsumerDataLocation` | Must be a single region in US. |
| `authorizedNetwork` | Must be created in the US region. |

## Notes

- Before provisioning with the EU jurisdictional console you must manually create CMEK keys with external protection level using the gcloud CLI: the EU jurisdictional console can't create externally backed keys. Set up Cloud EKM first (Cloud External Key Manager and Set up Cloud EKM via the internet).
- Corrected from the official docs: the source's request writes `-X POST` without a trailing `\`, has `# Hybrid organizations aren't supported`, `# Eval organizations aren't supported`, `# Must be single region in US` and `# Must be created in the US region` comments inside the JSON, and uses `"name": "$PROJECT_ID"` and `"billingType": "$BILLING_TYPE"` inside the single-quoted body; the comments' content is in the table above. The Discovery document marks the organization's `name` as output only; it is kept as the source writes it.
- Corrected from the official docs: the source's last key command uses `$(gcloud projects describe $project --format="value(projectNumber)")`; `$project` is not defined, and `PROJECT_ID` is used.
- Adapted from the official docs: the `--member` value with the command substitution is double-quoted (`--member "serviceAccount:service-$(...)@gcp-sa-apigee.iam.gserviceaccount.com"`), as the other key bindings in the `apigee-provisioning-cli` category quote their values.
- Corrected from the official docs: the source's getProjectMapping response example has no comma after `"projectId": "my-project"`.
- Deprecated: the Apigee v1 Discovery document marks `projectIds` as deprecated: "DEPRECATED: Use `project_id`. An Apigee Organization is mapped to a single project." The response example still shows it.
- Optional gcloud CLI setup: the CLI usually detects the regional endpoint automatically, which works if the Apigee organization name matches the project name. If they differ (for example after migrating the organization), pass `--organization` with each command, or override the endpoint with `gcloud config set api_endpoint_overrides/apigee https://apigee.us.rep.googleapis.com/`.
- Migrate to advanced data residency: move the project to an Assured Workload folder; if you created the organization before advanced data residency was generally available, reconfigure your global networking resources into the required jurisdiction. You can't migrate a global Apigee organization; create a new organization in the Assured Workload folder.
- The Assured Workloads folder creation needs the Assured Workloads Administration permission; Assured Workloads is covered by `gcp-security-compliance`, Cloud KMS and EKM by `gcp-security`.
- The new keys are tied to the organization at creation and cannot be changed later; the Apigee service agent role grants access to the key. Try the flow in a disposable project first.
- Flags checked against the gcloud 593.0.0 help for `gcloud kms keyrings create`, `gcloud kms keys create`, `gcloud kms keys versions create` and `gcloud kms keys add-iam-policy-binding`.
- The Apigee v1 Discovery document describes the organization's `analyticsRegion` as "Required. DEPRECATED: This field will eventually be deprecated and replaced with a differently-named field. Primary Google Cloud region for analytics data storage."; the data residency request body omits it, as the source does.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-provision (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [drz-concepts.md](./drz-concepts.md)
- [cmek-concepts.md](./cmek-concepts.md)
- [configure-hosting.md](./configure-hosting.md)
