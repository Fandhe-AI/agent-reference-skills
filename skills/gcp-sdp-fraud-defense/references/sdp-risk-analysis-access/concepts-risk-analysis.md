---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-risk-analysis
---

# Re-identification Risk Analysis Concepts

Re-identification risk analysis (risk analysis) analyzes sensitive data to find properties that might increase the risk of subjects being identified, or of sensitive information about individuals being revealed. Use it before de-identification to help determine an effective de-identification strategy, or after de-identification to monitor for changes or outliers. Sensitive Data Protection (formerly Cloud Data Loss Prevention) offers four techniques: k-anonymity, l-diversity, k-map and delta-presence.

## Signature / Usage

### Risk job configuration for k-anonymity with an entity ID

Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/visualizing_re-id_risk (the `riskJob` body of a `POST https://dlp.googleapis.com/v2/projects/dlp-demo-2/dlpJobs` request).

Adapted (not in the official docs): the entity ID and quasi-identifier column names are changed from `id` and `job_title` to `user_id` and `title`, the column names of the example dataset on the visualizing_re-id_risk source page.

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

## Options / Props

### Entity ID example data

| User ID | ZIP code |
|---|---|
| 01 | 42000 |
| 02 | 17000 |
| 02 | 42000 |
| 03 | 17000 |
| 03 | 42000 |
| 03 | 42000 |
| 04 | 42000 |
| 04 | 17000 |

## Notes

- Terms: identifiers can be used to uniquely identify an individual (for example, someone's full name or government ID number); quasi-identifiers don't uniquely identify an individual, but, when combined and cross-referenced with individual records, can substantially increase the likelihood that an attacker will be able to re-identify an individual (for example, ZIP codes and ages); sensitive data is data that is protected against unauthorized exposure (attributes like health conditions, salary, criminal offenses, and geographic location are typically considered sensitive data; there can be overlap between identifiers and sensitive data); an equivalence class is a group of rows with identical quasi-identifiers.
- k-anonymity: a dataset is k-anonymous if every combination of values for demographic columns appears for at least k different records; if at least four rows have identical quasi-identifier values, the dataset's k-anonymity value is 4.
- Entity IDs (optional) for k-anonymity: in the example data above, without an entity ID the total user count is 8 although there are 4 actual users (3 people get a k-anonymity value of 3 and 5 people a value of 5). With an entity ID, the multiset of ZIP codes per user is the quasi-identifier, giving three composite values: [42000] for 1 unique user (01), [17000, 42000] for 2 unique users (02 and 04), and [17000, 42000, 42000] for 1 unique user (03).
- l-diversity extends k-anonymity to address homogeneity attacks (predicting sensitive values from the homogeneity of values within a set of k records) and background knowledge attacks (using associations between quasi-identifier values that have a certain sensitive attribute). A dataset has l-diversity if, for every equivalence class, there are at least l unique values for each sensitive attribute; l-diversity = 1 means everyone has the same sensitive attribute, 2 means everyone has one of two, and so on.
- k-map is very similar to k-anonymity, except that it assumes that the attacker most likely doesn't know who is in the dataset; use it if your dataset is relatively small, or if the level of effort involved in generalizing attributes would be too high. Computing a k-map value requires a re-identification dataset: a larger table with which to compare rows in the original dataset; Sensitive Data Protection's risk analysis APIs simulate it. Your data satisfies k-map with value k if every combination of values for the quasi-identifiers appears at least k times in the re-identification dataset.
- k-map worked example from the source: ZIP code 85535 has about 20 residents and probably only one person aged exactly 79, while ZIP code 60629 houses over 100,000 people with approximately 1,000 aged exactly 42; the first row (85535, 79) is easily re-identified but not the second, although by k-anonymity both rows might be completely unique in the larger dataset. Removing the age values gives an estimated k-map value of around 20.
- Delta-presence estimates the risk associated with an attacker who wants to find out whether their target is in the dataset; it is particularly appropriate if all individuals in the dataset share a common sensitive attribute. Like k-map, it requires an attack dataset, which the risk analysis APIs simulate as a population dataset. Your data satisfies delta-presence with value delta if every combination of values for the quasi-identifiers appears at most `delta * k` times in your dataset, where k is the total number of people with these quasi-identifier values in the population dataset; delta is a real number between 0 and 1.
- Delta-presence worked example from the source: two rows (85942, 72) where about 2 people aged 72 live in ZIP 85942, and one row (62083, 53) where about 5 people aged 53 live in ZIP 62083; the dataset doesn't satisfy delta-presence for any delta strictly smaller than 1. After removing the age from the two 85942 rows (80 people live in ZIP 85942), delta is about 2 / 80 = 2.5% for those records and about 1 / 5 = 20% for the 62083 record, so the dataset has a delta-presence value of around 20%.
- Typical uses listed in the source: quantify re-identification vulnerability before sharing data, evaluate disclosure risk against population benchmarks (k-map against public demographic datasets such as US Census data), assess membership disclosure sensitivity with delta-presence, and optimize bucketing, date-shifting and tokenization transformations.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/visualizing_re-id_risk
- Corrected from the official docs: the source JSON uses `"entityId": {"field": {"name": "id"}}` and the quasi-identifier `"name": "job_title"`, while that page's example table and prose name the columns `user_id` and `title` (the prose says the JSON identifies the entity ID as the `user_id` column and the two quasi-identifiers as the `age` and `title` columns); with the source names the job could not resolve the columns of that table, so the JSON uses `user_id` and `title`.
- Results saved to BigQuery use BigQuery (see the `gcp-bigquery` skill for table handling).
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-risk-analysis (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [compute-risk-analysis.md](./compute-risk-analysis.md)
- [compute-k-map.md](./compute-k-map.md)
- [compute-d-presence.md](./compute-d-presence.md)
- [visualizing-re-id-risk.md](./visualizing-re-id-risk.md)
