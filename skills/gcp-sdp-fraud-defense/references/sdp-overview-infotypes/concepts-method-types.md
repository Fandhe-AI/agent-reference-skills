---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-method-types
---

# Service Method Types

Sensitive Data Protection (formerly Cloud DLP; API `dlp.googleapis.com`) includes different types of methods that you can use to inspect, transform (de-identify), discover, and classify data, both on and off Google Cloud: content methods, storage methods, hybrid methods, and discovery methods.

## Signature / Usage

### Content method call (REST)

Content methods are synchronous and stateless: the data is sent directly in the request to the DLP API, and the inspection findings or transformed data are returned in the API response. The `content.inspect` request below is borrowed from another page of the same documentation (see the Snippet line in Notes).

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:inspect
```

```json
{
  "item": {
    "value": "My phone number is (800) 555-0123."
  },
  "inspectConfig": {
    "infoTypes": [
      {
        "name": "PHONE_NUMBER"
      },
      {
        "name": "US_TOLLFREE_PHONE_NUMBER"
      }
    ],
    "minLikelihood": "POSSIBLE",
    "limits": {
      "maxFindingsPerItem": 0
    },
    "includeQuote": true
  }
}
```

## Notes

- Content methods: synchronous, stateless; the data to be inspected or transformed is sent directly in the request; inspection findings or transformed data are returned in the API response; request data is encrypted in transit and is not stored. REST methods: `content.inspect`, `content.deidentify`, `content.reidentify`, `image.redact`. Use cases in the source: inspect user input in real time (form fields, chat messages, feedback submissions); mask sensitive text before external processing (third-party APIs or LLMs); redact sensitive data from uploaded images (such as JPEG, PNG, or BMP) by overlaying opaque rectangles on detected PII; re-identify tokenized data on demand in authorized server-side workflows; validate data privacy in client-side applications with stateless privacy checks, without provisioning storage or backend jobs.
- Storage methods: inspect data stored on Google Cloud in systems like Cloud Storage, BigQuery, and Firestore in Datastore mode (Datastore). You create a Sensitive Data Protection job with the `dlpJobs` resource; each job runs as a managed service to inspect data and then perform actions such as save or publish findings. Sensitive Data Protection also creates and stores details about the job, including job status, bytes scanned, and summary findings per infoType. Storage details go in the `StorageConfig` object. Use cases in the source: scan petabyte-scale BigQuery datasets with distributed, serverless batch scanning; audit documents, archives, and media files in Cloud Storage buckets; persist findings into BigQuery tables for audit trails; stream scan completion events and high-risk finding alerts to Pub/Sub; configure sampling limits or row limits to estimate risk without scanning entire datasets.
- Hybrid methods: asynchronous API methods that scan payloads of data sent from virtually any source and store the findings in Google Cloud. Like content methods, the data is included in one or more inspection requests; unlike content methods, they do not return inspection results in the API response. Results are processed server-side asynchronously and tabulated and stored like storage methods. You create a hybrid job with the `dlpJobs` resource; it runs as a managed service that listens for inspection requests and performs actions such as save or publish findings. The data source goes in the `hybridOptions` field of `StorageConfig`. Use cases in the source: inspect data in hybrid and multi-cloud environments; audit custom application data pipelines (crawlers, microservices, ETL) without managing local scanner worker fleets; sanitize workloads during cloud migration; centralize multi-cloud compliance reporting in a single BigQuery dataset; process custom file types after extracting text client-side.
- Discovery methods: configure sensitive data discovery to generate data profiles. Discovery can scan data stored on Google Cloud in BigQuery, Cloud SQL, Cloud Storage, and Vertex AI; with a Security Command Center Enterprise activation it can also scan data from other cloud providers. To enable discovery, create a `DiscoveryConfig` resource; discovery runs based on the scope and frequency set in the discovery configuration. Actions after each scan: send results to Security Command Center and Google Security Operations, tag profiled resources to automatically grant or deny IAM access, export data profiles to BigQuery and connect them to Data Studio (premade report or your own queries and reports). Where profiles are stored: see "Data residency considerations" in https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles#data-residency.
- Discovery REST resources: discovery configurations `organizations.locations.discoveryConfigs` and `projects.locations.discoveryConfigs`; connections (relevant only to discovery for Cloud SQL) `organizations.locations.connections` and `projects.locations.connections`; data profiles `projectDataProfiles`, `fileStoreDataProfiles`, `tableDataProfiles`, and `columnDataProfiles`, each under `organizations.locations.` and `projects.locations.`.
- Jobs, discovery configurations, data profiles, and Cloud SQL connections can be managed through the DLP API or Sensitive Data Protection in the Google Cloud console.
- REST references: `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/inspect`, `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/deidentify`, `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/reidentify`, `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.image/redact`, `https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.dlpJobs`.
- Distance lines: Cloud Storage and BigQuery themselves are covered by `gcp-storage` and `gcp-bigquery`; Pub/Sub by `gcp-messaging-workflows`; Security Command Center by `gcp-security-compliance`; Vertex AI (as the twin names it) by `gcp-agent-platform` and `gcp-agent-platform-ml`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-method-types (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-api

## Related

- [sensitive-data-protection-overview.md](./sensitive-data-protection-overview.md)
- [concepts-infotypes.md](./concepts-infotypes.md)
- [inspecting-text.md](../sdp-inspection-templates/inspecting-text.md)
- Inspecting storage and databases: https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-storage
- [data-profiles.md](../sdp-discovery-profiles/data-profiles.md)
