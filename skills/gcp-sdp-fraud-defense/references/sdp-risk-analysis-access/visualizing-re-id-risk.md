---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/visualizing_re-id_risk
---

# Visualizing Re-identification Risk with Data Studio

Measure k-anonymity of a dataset with Sensitive Data Protection, save the results to BigQuery, and chart them in Data Studio to see the trade-off between re-identification risk and data utility. The same method works for l-diversity.

## Signature / Usage

### Step 1: Calculate k-anonymity

Send the following JSON to the `DlpJob` resource. The entity ID is the user ID column and the two quasi-identifiers are the age and title columns; results are saved to a new BigQuery table.

```text
POST https://dlp.googleapis.com/v2/projects/dlp-demo-2/dlpJobs
```

Adapted (not in the official docs): the entity ID and quasi-identifier column names are changed from `id` and `job_title` to `user_id` and `title`, the column names of the example dataset.

```json
{
  "riskJob": {
    "sourceTable": {
      "projectId": "dlp-demo-2",
      "datasetId": "dlp_testing",
      "tableId": "dlp_test_data_kanon"
    },
    "privacyMetric": {
      "kAnonymityConfig": {
        "entityId": {
          "field": {
            "name": "user_id"
          }
        },
        "quasiIds": [
          {
            "name": "age"
          },
          {
            "name": "title"
          }
        ]
      }
    },
    "actions": [
      {
        "saveFindings": {
          "outputConfig": {
            "table": {
              "projectId": "dlp-demo-2",
              "datasetId": "dlp_testing",
              "tableId": "test_results"
            }
          }
        }
      }
    ]
  }
}
```

When the job completes, results are written to the BigQuery table `dlp-demo-2.dlp_testing.test_results`.

### Steps 2 and 3: Data Studio

Connect the BigQuery results table to a new Data Studio report, then insert a Combo chart that plots `upper_endpoint` (dimension, sorted ascending) against the `bucket_size` and `bucket_value_count` metrics, shown as percent of total with a running sum and named `Unique row loss` and `Unique quasi-identifier combination loss`, both as lines. The source gives the console click-path with screenshots (omitted).

## Options / Props

### Example dataset (first rows)

| `user_id` | `age` | `title` | `score` |
|---|---|---|---|
| `602-61-8588` | `24` | `Biostatistician III` | `733` |
| `771-07-8231` | `46` | `Executive Secretary` | `672` |
| `618-96-2322` | `69` | `Programmer I` | `514` |
| `...` | `...` | `...` | `...` |

## Notes

- Corrected from the official docs: the source JSON uses `"entityId": {"field": {"name": "id"}}` and the quasi-identifier `"name": "job_title"`, while its example table and prose name the columns `user_id` and `title` (the prose says the JSON identifies the entity ID as the `user_id` column and the two quasi-identifiers as the `age` and `title` columns); with the source names the job could not resolve the columns of that table, so the JSON uses `user_id` and `title`.
- The `user_id` column is not analyzed here; in a real scenario ensure it is redacted or tokenized. The `score` column is proprietary and excluded. The example values are kept exactly as in the source.
- Reading the chart: the y-axis is the potential percentage of data loss (unique rows and unique quasi-identifier combinations) needed to reach the k-anonymity value on the x-axis. Higher k-anonymity means less re-identification risk but more data removed. Bucketing ages (for example 20-25, 25-30, 30-35) or job titles can reduce uniqueness with less loss.
- The Google Cloud console can show k-anonymity and l-diversity job results without Data Studio.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/visualizing_re-id_risk (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Results tables live in BigQuery (see the `gcp-bigquery` skill).

## Related

- [concepts-risk-analysis.md](./concepts-risk-analysis.md)
- [compute-risk-analysis.md](./compute-risk-analysis.md)
