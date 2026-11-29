---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis
---

# Measuring Re-identification and Disclosure Risk

Overview of how Sensitive Data Protection computes four re-identification risk metrics (k-anonymity, l-diversity, k-map, delta-presence) and other statistics for structured data in BigQuery tables, using the same `DlpJob` resource as the risk analysis APIs.

## Signature / Usage

Risk jobs are created by a request to the `projects.dlpJobs` resource. Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/compute-k-map

```text
https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs
```

## Options / Props

### Calculate re-identification risk

| Metric | Description |
|---|---|
| *k*-anonymity | A property of a dataset that indicates the re-identifiability of its records. A dataset is *k* -anonymous if quasi-identifiers for each person in the dataset are identical to at least *k* -- 1 other people also in the dataset. |
| *l*-diversity | An extension of *k* -anonymity that additionally measures the diversity of sensitive values for each column in which they occur. A dataset has *l* -diversity if, for every set of rows with identical quasi-identifiers, there are at least *l* distinct values for each sensitive attribute. |
| *k*-map | Computes re-identifiability risk by comparing a given de-identified dataset of subjects with a larger re-identification---or "attack"---dataset. |
| *δ*-presence | Estimates the probability that a given user in a larger population is present in the dataset. This is used when membership in the dataset is itself sensitive information. |

### Calculate other statistics

| Metric | Description |
|---|---|
| Numerical statistics | Determines minimum, maximum, and quantile values for an individual BigQuery column. |
| Categorical numerical statistics | Computes categorical numerical statistics for the individual histogram buckets within a BigQuery column. |

### Visualize re-identification risk

| Product | Description |
|---|---|
| Data Studio | After calculating *k*-anonymity values for a dataset using Sensitive Data Protection, you can visualize the results in Data Studio. By doing so, you'll also be able to better understand re-identification risk and help evaluate the trade-offs in utility you might be making if you redact or de-identify data. |

## Notes

- Metric pages: k-anonymity https://docs.cloud.google.com/sensitive-data-protection/docs/compute-k-anonymity, l-diversity https://docs.cloud.google.com/sensitive-data-protection/docs/compute-l-diversity, k-map and delta-presence in this category ([compute-k-map.md](./compute-k-map.md), [compute-d-presence.md](./compute-d-presence.md)); numerical and categorical statistics https://docs.cloud.google.com/sensitive-data-protection/docs/compute-stats.
- The risk metrics can also be visualized directly in the Google Cloud console using Sensitive Data Protection (k-anonymity or l-diversity job results), or using other Google Cloud products.
- Input is structured data stored in BigQuery tables.
- Use risk analysis before de-identification to choose a strategy, or after to monitor for changes or outliers.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/compute-risk-analysis (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/compute-k-map
- The `gcp-bigquery` skill covers BigQuery tables used as job input and output.

## Related

- [concepts-risk-analysis.md](./concepts-risk-analysis.md)
- [visualizing-re-id-risk.md](./visualizing-re-id-risk.md)
- [best-practices-costs.md](./best-practices-costs.md)
