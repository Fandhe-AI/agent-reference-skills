---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects-inspection-job
---

# Add Knowledge Catalog Aspects From an Inspection Job

Inspect a BigQuery table with Sensitive Data Protection and publish the results to Knowledge Catalog. The `Sensitive Data Protection job result` aspect is added to the Knowledge Catalog entry of the BigQuery table, in the same project and region as the table.

## Signature / Usage

### Create an inspection job that publishes to Knowledge Catalog (REST)

Sends a `projects.locations.dlpJobs.create` request. Replace `PROJECT_ID`, `LOCATION` (for example `europe-west1` or `us`), `BIGQUERY_DATASET_NAME` and `BIGQUERY_TABLE_NAME`.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/dlpJobs
```

Request JSON body, saved as `inspect-request.json`:

```json
{
              "inspectJob":
              {
                "storageConfig":
                {
                  "bigQueryOptions":
                  {
                    "tableReference":
                    {
                      "projectId": "PROJECT_ID",
                      "datasetId": "BIGQUERY_DATASET_NAME",
                      "tableId": "BIGQUERY_TABLE_NAME"
                    }
                  }
                },
                "inspectConfig":
                {
                  "infoTypes":
                  [
                    {
                      "name": "EMAIL_ADDRESS"
                    },
                    {
                      "name": "PERSON_NAME"
                    },
                    {
                      "name": "US_SOCIAL_SECURITY_NUMBER"
                    },
                    {
                      "name": "PHONE_NUMBER"
                    }
                  ],
                  "includeQuote": true,
                  "minLikelihood": "UNLIKELY",
                  "limits":
                  {
                    "maxFindingsPerRequest": 100
                  }
                },
                "actions":
                [
                  {
                    "publishFindingsToDataplexCatalog": {}
                  }
                ]
              }
            }
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "x-goog-user-project: PROJECT_ID" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @inspect-request.json \
     "https://dlp.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION/dlpJobs"
```

### Example search queries (Knowledge Catalog Search field)

Entries of all tables that have the `Sensitive Data Protection job result` aspect:

```text
aspect:sensitive-data-protection-job-result
```

Entries of inspected tables that have findings, and that have no findings:

```text
aspect:sensitive-data-protection-job-result.hasFindings=True
```

```text
aspect:sensitive-data-protection-job-result.hasFindings=False
```

Entries of tables inspected fully (row by row), and inspected through sampling:

```text
aspect:sensitive-data-protection-job-result.isFullScan=True
```

```text
aspect:sensitive-data-protection-job-result.isFullScan=False
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- `Sensitive Data Protection job result` aspect fields: **Job Name** (the full resource name of the inspection job, for example `projects/example-project/locations/us/dlpJobs/i-8992079400000000000`); **InfoType Counts** (the infoType names that the job searched for, as specified in the inspection configuration, and the count of findings for each; an infoType that has no findings has a count of `0`); **End Time** (the date and time the job ended); **Is Full Scan** (whether the job scanned all the rows in the table; `False` if sampling is enabled, for example); **Has Findings** (whether the job detected any of the infoTypes it scanned for).
- Roles for viewing aspects, on the table: Dataplex Catalog Viewer (`roles/dataplex.catalogViewer`) and BigQuery Data Viewer (`roles/bigquery.dataViewer`); required permissions `dataplex.entries.list`, `dataplex.entries.get`, `bigquery.datasets.get`, `bigquery.tables.get`.
- Console: on **Create job or job trigger**, enable **Publish to Knowledge Catalog** under **Add actions**; the job runs immediately. In the API the action is `publishFindingsToDataplexCatalog`.
- When you enable the action on an existing job trigger, it applies to the trigger's new inspection jobs only, not past jobs.
- The Dataplex API must be enabled in each project that contains the data; the source gives a script to enable it across an organization or folder (see [add-aspects.md](./add-aspects.md)) and the roles Cloud Asset Viewer (`roles/cloudasset.viewer`, on the organization or folder) and DLP User (`roles/dlp.user`, on each project).
- The request creates a real inspection job; try it on a disposable table first.
- Searching only finds data you can access through IAM.
- The source also shows a PowerShell form and an example response, which are omitted.
- Deprecated: "To migrate a job trigger that is configured to use the deprecated **Publish to Data Catalog** action, follow these steps:" (https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects-inspection-job, retrieved 2026-11-28): edit the job trigger that is configured to publish inspection results to Data Catalog, then enable **Publish to Knowledge Catalog**. Lifecycle (https://docs.cloud.google.com/sensitive-data-protection/docs/deprecations, retrieved 2026-11-28): "| Send inspection results from Sensitive Data Protection to Data Catalog | February 3, 2025 | September 30, 2025 | Data Catalog is discontinued, and this feature is shut down."
- Distance: Knowledge Catalog is covered by `gcp-knowledge-catalog`; BigQuery by `gcp-bigquery`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects-inspection-job (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [add-aspects.md](./add-aspects.md)
- [dlp-bigquery.md](./dlp-bigquery.md)
