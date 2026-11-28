---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/dlp-bigquery
---

# Sensitive Data Protection With BigQuery

Index of pages on using Sensitive Data Protection with BigQuery: a quickstart, how-to guides for inspection, scan results and re-identification risk analysis, tutorials, best practices and community contributions.

## Signature / Usage

The source page has no code. The block below is the request body of an inspection job for a BigQuery table (it also publishes the results to Knowledge Catalog), from the page on adding aspects from an inspection job.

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

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects-inspection-job (retrieved 2026-11-28).
- Quickstart: `schedule-inspection-scan` schedules periodic inspection of a Cloud Storage bucket, a BigQuery table, or a Datastore kind; detailed instructions are in `creating-job-triggers`.
- Inspection guides: `inspecting-storage` (a one-time job that searches for sensitive data in a Cloud Storage bucket, a BigQuery table, or a Datastore kind); `creating-job-triggers` (a job trigger that automates the creation of Sensitive Data Protection jobs on a periodic basis).
- Working with scan results: `add-aspects` (Knowledge Catalog aspects added after data profiling); `sending-results-to-scc` (send the findings of a scan to Security Command Center); `analyzing-and-reporting` (use BigQuery to run analytics on findings); `querying-findings` (sample queries for findings in BigQuery).
- Re-identification risk analysis: `compute-risk-analysis` (compute *k*-anonymity, *l*-diversity, *k*-map and *δ*-presence on structured data in a BigQuery table); `compute-stats` (minimum, maximum and quantile values for a BigQuery column); `visualizing_re-id_risk` (measure *k*-anonymity and visualize it in Data Studio).
- Tutorials: `deidentify-bq-tutorial` (de-identify and re-identify data in real-time query results with BigQuery remote functions); a reference architecture in the architecture center for an automated pipeline that de-identifies PII in large-scale datasets.
- Best practices: "Secure a BigQuery data warehouse that stores confidential data" in the architecture center (data governance, de-identification, differential handling of confidential data, column-level access controls).
- Guide names above are the last URL segments under `https://docs.cloud.google.com/sensitive-data-protection/docs/`.
- Community contributions (owned by community members, not the Sensitive Data Protection team): event-driven serverless scheduling with the Cloud Data Loss Prevention API, real-time anomaly detection (Pub/Sub, Dataflow, BigQuery ML, Sensitive Data Protection), and relational database import to BigQuery with Dataflow that tokenizes PII.
- Pricing: inspecting a BigQuery table incurs storage inspection job pricing; saving findings to a BigQuery table incurs BigQuery charges.
- Distance: BigQuery itself is covered by `gcp-bigquery`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/dlp-bigquery (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [add-aspects-inspection-job.md](./add-aspects-inspection-job.md)
- [add-aspects.md](./add-aspects.md)
