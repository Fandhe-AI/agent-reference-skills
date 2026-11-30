---
source: https://docs.cloud.google.com/apigee/docs/apihub/api-observation-overview
---

# API Observations in API Hub (Preview)

This page applies to **Apigee** and **Apigee hybrid**. The **API observations** feature in API hub helps you find undocumented and unmanaged APIs (shadow APIs) by analyzing network traffic of your ingested data sources, and catalogs them with your known APIs in one view. It evolves from the Shadow API Discovery feature in Apigee. An *API observation* is the result of combining API signals to represent a detected API endpoint and its operations; it is not a complete API definition and can represent one or more potential APIs. The supported data source is Apigee, enabled by attaching an Apigee runtime project to API hub.

## Signature / Usage

### List discovered API observations (REST)

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/discoveredApiObservations"
```

### Get one discovered API observation

Adapted (not in the official docs): added the missing closing `"` after `OBSERVATION_ID` and removed the trailing blank line.

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/discoveredApiObservations/OBSERVATION_ID"
```

### List the API operations of an observation

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/discoveredApiObservations/OBSERVATION_ID/discoveredApiOperations"
```

### Get one API operation

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/discoveredApiObservations/OBSERVATION_ID/discoveredApiOperations/OPERATION_ID"
```

### Configure in the Console

- New Apigee runtime project: **Settings > Project associations > Attach runtime project**, select the project where the Apigee instance is installed, select the **Apigee API Observation** checkbox in **Project association settings**, then **Attach**.
- Existing project: **Project associations > Edit settings**, select the **Apigee API Observation** checkbox, then **Save**.
- Either way, the **Associated plugins** column shows a new **Apigee API Observation** plugin instance.

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `PROJECT_ID` | The name of your API hub host project, selected when API hub was provisioned. |
| `LOCATION` | The location of the host project, chosen when API hub was provisioned. |
| `OBSERVATION_ID` | The ID of the discovered API observation. |
| `OPERATION_ID` | The ID of the API operation. |

### Discovered API observation details (list view)

| Column | Description |
|---|---|
| **Hostname** | The hostname of the data source from which the API observation was collected. |
| **Observations** | Total number of API operations, categorized as known and unknown. |
| **Server IPs** | Comma-separated list of all observed IP addresses. |
| **Source Type** | The primary data source from which the observation was collected. |
| **Project ID** | The Google Cloud project ID associated with the observation. |
| **Source Locations** | Comma-separated list of geographical locations where the observation was detected. |
| **Observed By** | Name and location of the Apigee API Observation job that first detected it (only for Apigee sources). |
| **Last Event Detected (UTC)** | Timestamp of the most recent detection. |

### API operation details

| Field | Description |
|---|---|
| **Path** | The HTTP request path. |
| **Method** | The HTTP request method string. |
| **Count** | Total number of times the operation was observed. |
| **Observation** | **Known** (registered with API hub) or **Unknown** (detected but not registered). |
| **Transaction Request** / **Transaction Response Headers** / **Transaction Response Codes** | Key-value pairs of request headers, response headers and response codes with their counts. |
| **First Seen** / **Last Seen** | Timestamps when the operation was first and last observed. |

### IAM roles and permissions

| IAM role | Permissions |
|---|---|
| **API Management Admin** (`roles/apim.admin`) | `apim.operations.delete`, `apim.operations.cancel`, `apim.observationSources.create`, `apim.observationSources.delete`, `apim.observationJobs.create`, `apim.observationJobs.enable`, `apim.observationJobs.disable`, `apim.observationJobs.delete`, `apim.apiObservations.batchEditTags` |
| **API Management Viewer** (`roles/apim.viewer`) | `resourcemanager.projects.get`, `resourcemanager.projects.list`, `apim.operations.list`, `apim.operations.get`, `apim.locations.list`, `apim.locations.get`, `apim.locations.listApiObservationTags`, `apim.observationSources.list`, `apim.observationSources.get`, `apim.observationJobs.list`, `apim.observationJobs.get`, `apim.apiObservations.list`, `apim.apiObservations.get`, `apim.apiOperations.list`, `apim.apiOperations.get`, `apim.entitlements.get` |
| **Provisioning Admin Role** (`roles/apihub.provisioningAdmin`) | `apihub.runtimeProjectAttachments.create`, `apihub.hostProjects.attach` |
| **Viewer Role** (`roles/apihub.viewer`) | `apihub.discoveredObservations.list`, `apihub.discoveredObservations.get`, `apihub.discoveredOperations.list`, `apihub.discoveredOperations.get` |

### Advanced API Security add-on availability

| Case | Description |
|---|---|
| Subscription customers | The add-on is available with the Apigee organization. |
| Pay-as-you-go customers | The add-on must be enabled for at least one Apigee environment. |
| Google Cloud projects not provisioned for Apigee | Enable the add-on by contacting Apigee Sales. |
| Apigee evaluation environments | Shadow API Discovery is not available. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/apihub/api-observation-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/configure-api-observation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/apihub/manage-api-observation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Preview: API observations in API hub is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- Costs: the feature itself is provided at no direct cost, but it relies on the Apigee Shadow API Discovery feature, part of the paid Apigee Advanced API Security add-on, so you can incur charges related to your Apigee usage (data processing from existing Apigee runtime projects can incur charges or hit quota limits). Activate the add-on by enabling Shadow API Discovery from the **Shadow APIs** page and create observation jobs in Apigee first.
- Stopping collection (detach the runtime project, deselect **Apigee API Observation** in the project association settings, or delete the plugin instance) temporarily stops ingestion of new data and does not delete data already ingested. Deselecting the import configuration does not disable or delete Apigee API observation jobs, so the Shadow API Discovery job keeps running and incurring charges in Apigee until you disable it manually; "Disabling a job preserves its results, while deleting it removes both the job and its associated observation results." Try it in a disposable project first.
- Considerations: the refresh rate for the **API observations** page is 30 minutes; only Apigee runtime projects are supported; custom tags assigned in Apigee runtime projects are not transferred or supported in API hub.
- Corrected from the official docs: the get-observation request URL was written `"https://apihub.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/discoveredApiObservations/OBSERVATION_ID` without the closing `"`.
- The source also shows the Console steps for viewing and analyzing observations (**API observations** in the left navigation, click a **Host name**).
- Distance: the machine-generated API Observation (`apim`) REST and IAM pages are in `gcp-networking`; Shadow API Discovery and observation jobs in Apigee are covered by `gcp-apigee`.
- Source inconsistency: the roles table writes `apihub.runtimeProjectAttachments.create`, `apihub.hostProjects.attach`, `apihub.discoveredObservations.list` / `.get` and `apihub.discoveredOperations.list` / `.get`; the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/apihub, retrieved 2026-11-14) lists `apihub.runTimeProjectAttachments.create`, `apihub.runTimeProjectAttachments.attach`, `apihub.discoveredApiObservations.list` / `.get` and `apihub.discoveredApiOperations.list` / `.get`, and no `apihub.hostProjects.*` permission. Use the reference's names in custom roles.

## Related

- [google-cloud-plugins.md](./google-cloud-plugins.md)
- [api-insights.md](./api-insights.md)
