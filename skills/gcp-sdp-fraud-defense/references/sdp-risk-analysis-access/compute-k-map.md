---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/compute-k-map
---

# Computing k-map for a Dataset

k-map is similar to k-anonymity, except that it assumes the attacker most likely does not know who is in the dataset. Use it if the dataset is relatively small, or if generalizing attributes would take too much effort. You name the quasi-identifier columns and Sensitive Data Protection statistically models the larger re-identification (attack) dataset; it estimates the metric by scanning a BigQuery table.

## Signature / Usage

### Create the risk job

Compose a request to the `projects.dlpJobs` resource, where `PROJECT_ID` is your project identifier. The body is a `CreateDlpJobRequest` whose `riskJob` field holds the `RiskAnalysisJobConfig` (Discovery `dlp.v2.json` `GooglePrivacyDlpV2CreateDlpJobRequest`), as in the `{"riskJob": {...}}` example on [visualizing-re-id-risk.md](./visualizing-re-id-risk.md). The Python sample below passes the same config as `risk_job`.

```text
https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs
```

### Python client library sample

Requires a Sensitive Data Protection client and Application Default Credentials. Excerpt: the block below is the first part of the source's `k_map_estimate_analysis` sample, from the imports through the `create_dlp_job` call. The rest of the function is left out: a `callback` that, when a Pub/Sub message whose `DlpJobName` attribute equals `operation.name` arrives, acknowledges it, calls `dlp.get_dlp_job` and prints the buckets of `job.risk_details.k_map_estimation_result.k_map_estimation_histogram` (`min_anonymity`, `max_anonymity`, `bucket_size`, and per value bucket `quasi_ids_values` and `estimated_anonymity`); and a `SubscriberClient` subscription that waits `timeout` seconds and prints a message on `concurrent.futures.TimeoutError`.

```python
import concurrent.futures
from typing import List

import google.cloud.dlp
from google.cloud.dlp_v2 import types
import google.cloud.pubsub


def k_map_estimate_analysis(
    project: str,
    table_project_id: str,
    dataset_id: str,
    table_id: str,
    topic_id: str,
    subscription_id: str,
    quasi_ids: List[str],
    info_types: List[str],
    region_code: str = "US",
    timeout: int = 300,
) -> None:
    """Uses the Data Loss Prevention API to compute the k-map risk estimation
        of a column set in a Google BigQuery table.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        table_project_id: The Google Cloud project id where the BigQuery table
            is stored.
        dataset_id: The id of the dataset to inspect.
        table_id: The id of the table to inspect.
        topic_id: The name of the Pub/Sub topic to notify once the job
            completes.
        subscription_id: The name of the Pub/Sub subscription to use when
            listening for job completion notifications.
        quasi_ids: A set of columns that form a composite key and optionally
            their re-identification distributions.
        info_types: Type of information of the quasi_id in order to provide a
            statistical model of population.
        region_code: The ISO 3166-1 region code that the data is representative
            of. Can be omitted if using a region-specific infoType (such as
            US_ZIP_5)
        timeout: The number of seconds to wait for a response from the API.

    Returns:
        None; the response from the API is printed to the terminal.
    """

    # Create helper function for unpacking values
    def get_values(obj: types.Value) -> int:
        return int(obj.integer_value)

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Convert the project id into full resource ids.
    topic = google.cloud.pubsub.PublisherClient.topic_path(project, topic_id)
    parent = f"projects/{project}/locations/global"

    # Location info of the BigQuery table.
    source_table = {
        "project_id": table_project_id,
        "dataset_id": dataset_id,
        "table_id": table_id,
    }

    # Check that numbers of quasi-ids and info types are equal
    if len(quasi_ids) != len(info_types):
        raise ValueError(
            """Number of infoTypes and number of quasi-identifiers
                            must be equal!"""
        )

    # Convert quasi id list to Protobuf type
    def map_fields(quasi_id: str, info_type: str) -> dict:
        return {"field": {"name": quasi_id}, "info_type": {"name": info_type}}

    quasi_ids = map(map_fields, quasi_ids, info_types)

    # Tell the API where to send a notification when the job is complete.
    actions = [{"pub_sub": {"topic": topic}}]

    # Configure risk analysis job
    # Give the name of the numeric column to compute risk metrics for
    risk_job = {
        "privacy_metric": {
            "k_map_estimation_config": {
                "quasi_ids": quasi_ids,
                "region_code": region_code,
            }
        },
        "source_table": source_table,
        "actions": actions,
    }

    # Call API to start risk analysis job
    operation = dlp.create_dlp_job(request={"parent": parent, "risk_job": risk_job})
```

### Get the job results

Replace `PROJECT_ID` and `JOB_ID`. The analysis results are under the `riskDetails` key, in an `AnalyzeDataSourceRiskDetails` object.

```text
GET https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs/JOB_ID
```

## Notes

- `RiskAnalysisJobConfig` is composed of a `PrivacyMetric` (where you specify a `KMapEstimationConfig`), a `BigQueryTable` (`projectId`, `datasetId`, `tableId` of the table to scan) and a set of one or more `Action` objects, run in the order given at the completion of the job: `SaveFindings` (saves the results to a BigQuery table), `PublishToPubSub` (publishes a notification to a Pub/Sub topic) and `JobNotificationEmails` (sends you an email with results).
- Corrected from the official docs: the source also lists `PublishSummaryToCscc` ("Saves a results summary to Security Command Center") and `PublishToStackdriver` ("Saves results to Google Cloud Observability") as actions of the risk job. The actions table on https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-actions (retrieved 2026-11-28) marks "Publish to Security Command Center" and "Publish to Cloud Monitoring" as unavailable for risk analysis, and Discovery `dlp.v2.json` `GooglePrivacyDlpV2PublishSummaryToCscc` says "Compatible with: Inspect" (while `SaveFindings` and `PublishToPubSub` say "Compatible with: Inspect, Risk"), so only the three actions above are listed (see [concepts-actions.md](../sdp-scan-scheduling-hybrid-actions/concepts-actions.md)).
- `KMapEstimationConfig`: `quasiIds[]` is required: `TaggedField` objects considered to be quasi-identifiers to scan and use to compute k-map; no two columns can have the same tag. A tag can be an infoType (Sensitive Data Protection uses the relevant public dataset as a statistical model of population, including US ZIP codes, region codes, ages and genders), a custom infoType (a custom tag that indicates an `AuxiliaryTable` with statistical information about the possible values of the column), or the `inferred` tag (if no semantic tag is indicated; the statistical model is inferred from the distribution of values in the input data). `regionCode` is an ISO 3166-1 alpha-2 region code for statistical modeling, required if no column is tagged with a region-specific infoType (for example, a US ZIP code) or a region code. `auxiliaryTables[]` are `AuxiliaryTable` objects; each custom tag used to tag a quasi-identifier column (from `quasiIds[]`) must appear in exactly one column of one auxiliary table.
- Depending on the type of data, Sensitive Data Protection estimates the re-identification dataset from publicly available datasets (for example, from the US Census), a custom statistical model (for example, one or more BigQuery tables that you specify), or by extrapolating from the distribution of values in your input dataset. This is in contrast to the other risk analysis methods, in which the attack dataset is explicitly known.
- Only the DLP API or supported client libraries can compute k-map values; Sensitive Data Protection in the Google Cloud console does not support it.
- Prematurely canceling an operation midway through a job still incurs costs for the portion of the job that was completed. Try risk jobs in a disposable project first. Pricing: https://cloud.google.com/sensitive-data-protection/pricing
- If there are configuration or permission issues with the Pub/Sub topic, Sensitive Data Protection retries sending the notification for up to two weeks, then discards it.
- The Python sample waits only `timeout` seconds (default 300) for the Pub/Sub notification and prints a message if none arrives. The Go, Java and PHP samples in the source suggest an asynchronous execution model such as Cloud Functions for long jobs.
- The source also shows Go, Java, Node.js, PHP and C# samples and a REST-only description of the job config (omitted).
- Pub/Sub is in the `gcp-messaging-workflows` skill.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/compute-k-map (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-risk-analysis.md](./concepts-risk-analysis.md)
- [compute-d-presence.md](./compute-d-presence.md)
- [compute-risk-analysis.md](./compute-risk-analysis.md)
