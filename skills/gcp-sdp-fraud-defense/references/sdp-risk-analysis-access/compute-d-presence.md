---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/compute-d-presence
---

# Computing Delta-presence for a Dataset

Delta-presence quantifies the probability that an individual belongs to an analyzed dataset. Like k-map, Sensitive Data Protection estimates it with a statistical model of the attack dataset: public datasets (for example US Census), a custom statistical model (one or more BigQuery tables), or extrapolation from the distribution of values in the input dataset. Other risk methods use an explicitly known attack dataset.

## Signature / Usage

### Create the risk job

Send a request to the following URL, where `PROJECT_ID` is your project identifier. The body is a `CreateDlpJobRequest` whose `riskJob` field holds the `RiskAnalysisJobConfig` (Discovery `dlp.v2.json` `GooglePrivacyDlpV2CreateDlpJobRequest`), as in the `{"riskJob": {...}}` example on [visualizing-re-id-risk.md](./visualizing-re-id-risk.md).

```text
https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs
```

### Get the job results

Replace `PROJECT_ID` and `JOB_ID` (returned when the job started, or found by listing jobs). The results are under the `riskDetails` key, in an `AnalyzeDataSourceRiskDetails` object.

```text
GET https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs/JOB_ID
```

## Notes

- `RiskAnalysisJobConfig` is composed of a `PrivacyMetric` (where you specify a `DeltaPresenceEstimationConfig` to calculate delta-presence), a `BigQueryTable` (`projectId`, `datasetId`, `tableId` of the table to scan) and a set of one or more `Action` objects, run in the order given at the completion of the job: `SaveFindings` (saves the results of the risk analysis scan to a BigQuery table), `PublishToPubSub` (publishes a notification to a Pub/Sub topic) and `JobNotificationEmails` (sends you an email with results).
- Corrected from the official docs: the source also lists `PublishSummaryToCscc` ("Saves a results summary to Security Command Center") and `PublishToStackdriver` ("Saves results to Google Cloud Observability") as actions of the risk job. The actions table on https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-actions (retrieved 2026-11-28) marks "Publish to Security Command Center" and "Publish to Cloud Monitoring" as unavailable for risk analysis, and Discovery `dlp.v2.json` `GooglePrivacyDlpV2PublishSummaryToCscc` says "Compatible with: Inspect" (while `SaveFindings` and `PublishToPubSub` say "Compatible with: Inspect, Risk"), so only the three actions above are listed (see [concepts-actions.md](../sdp-scan-scheduling-hybrid-actions/concepts-actions.md)).
- `DeltaPresenceEstimationConfig`: `quasiIds[]` is required: `QuasiId` objects considered to be quasi-identifiers to scan and use to compute delta-presence; no two columns can have the same tag. A tag can be an infoType (Sensitive Data Protection uses the relevant public dataset as a statistical model of population, including US ZIP codes, region codes, ages and genders), a custom infoType (a custom tag that indicates an auxiliary table, an `AuxiliaryTable` object, with statistical information about the possible values of the column), or the `inferred` tag (if no semantic tag is indicated; the statistical model is inferred from the distribution of values in the input data). `regionCode` is an ISO 3166-1 alpha-2 region code for statistical modeling, required if no column is tagged with a region-specific infoType (for example, a US ZIP code) or a region code. `auxiliaryTables[]` are `StatisticalTable` objects; each custom tag used to tag a quasi-identifier column (from `quasiIds[]`) must appear in exactly one column of one auxiliary table.
- Source inconsistency: for a custom infoType tag the source names an `AuxiliaryTable` object, while `auxiliaryTables[]` is described as `StatisticalTable` objects.
- Only the DLP API or supported client libraries can compute delta-presence values; Sensitive Data Protection in the Google Cloud console does not support it.
- Prematurely canceling an operation midway through a job still incurs costs for the portion of the job that was completed. Pricing: https://cloud.google.com/sensitive-data-protection/pricing
- If there are configuration or permission issues with the Pub/Sub topic, Sensitive Data Protection retries sending the notification for up to two weeks, then discards it.
- Before you begin: enable billing and Sensitive Data Protection (`dlp.googleapis.com`), select a BigQuery table (the metric is estimated by scanning it) and decide which datasets model the attack dataset.
- The page has no full request body example; the source shows only the URLs above. Try risk jobs in a disposable project first.
- Pub/Sub details are in the `gcp-messaging-workflows` skill.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/compute-d-presence (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-risk-analysis.md](./concepts-risk-analysis.md)
- [compute-k-map.md](./compute-k-map.md)
- [compute-risk-analysis.md](./compute-risk-analysis.md)
