---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/ingest-user-events-overview
---

# Ingest user events overview

Guidance and general best practices for ingesting user events into AI Commerce Search (formerly Vertex AI Search for commerce / Retail Search; API `retail.googleapis.com`). The ingestion pipeline covers both the product catalog and user events, which are the basis for model training and continuous evaluation. Real-time streaming is the standard choice; bulk import suits historical data. The page also describes a reference architecture for batch event ingestion.

## Signature / Usage

### Bulk import from BigQuery (borrowed example)

Adapted (not in the official docs): removed the `-v` line, which prints the request headers, including the `Authorization: Bearer` access token, to stderr.

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/tmp/my-key.json

curl \
-X POST \
-H "Content-Type: application/json; charset=utf-8" \
-H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
"https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:import" \
--data '{
  "inputConfig": {
    "bigQuerySource": {
      "datasetId": "DATASET_ID",
      "tableId": "TABLE_ID",
      "dataSchema": "SCHEMA_TYPE"
  }
}
}'
```

## Notes

- Ingestion options: bulk import and real-time streaming yield comparable outcomes in model training, KPI measurement and revenue optimization; bulk import might be more efficient for processing volumes of historical data, while streaming is more responsive to users. Of the two, real-time streaming is standard in practical implementations. Unlike the catalog, where a hybrid approach is feasible, a dedicated ingestion strategy is better for user events. The choice depends on the latency target for incorporating user events into model training and the volume of events generated.
- Reference architecture for batch events ingestion, components: Pub/Sub (initial entry point for user events), Dataflow streaming events (continuously reads raw events from Pub/Sub, writes them into BigQuery raw event tables and captures failed events), BigQuery (raw events, transformed events and ingestion metadata), Workflows (orchestrates the hourly batch processing, data integrity and error handling), Cloud Storage (temporary storage for Dataflow and archive of failed event logs) and AI Commerce Search (final destination).
- Step-by-step data flow: (1) events are published to Pub/Sub topics, a Dataflow streaming pipeline writes successful raw events into BigQuery raw event tables and failures into separate raw failed tables; (2) Workflows triggers an hourly scheduled Dataflow pipeline (Incr Batch Events) that transforms events into the AI Commerce Search format in BigQuery curated event tables, with failures in curated failed event tables; (3) Workflows runs a BigQuery stored procedure that creates or updates a view (Incr Update Event View) of the last hour and checks that the number of transformed events is within predefined thresholds; (4) if validation succeeds, Workflows invokes the AI Commerce Search import event API pointing to that view.
- Before you begin: verify that data is completely imported from Google Analytics 4 to BigQuery; check the import status in the console; review the best practices for recording user events before importing historical data. Importing historical catalog data can further enhance user events and improve model accuracy.
- Caution: use a secure form of a unique identifier to keep users anonymous to AI Commerce Search. You are responsible for redacting PII (personally identifiable information), such as email or home addresses, from your data.
- High-traffic events such as weekend sales can trigger a 10 to 20 times surge in user activity, usually as sudden bursts. Plan quotas and ingestion scalability for these spikes; missing events during peaks can hamper model training, degrade search performance and skew KPI measurements. Set up alerting for deteriorating data quality.
- Additional considerations for batch ingestion: security (access controls, encryption), monitoring and logging, cost optimization.
- The source also links Cloud Shell "Guide me" tutorials for importing events from Cloud Storage, BigQuery and inline; they are not reproduced here.
- Distance: Pub/Sub and Workflows themselves are covered by `gcp-messaging-workflows`; BigQuery by `gcp-bigquery`; Cloud Storage by `gcp-storage`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/import-user-events
- Corrected from the official docs: the source command starts `curl \` / `-v \` / `-X POST \`, followed by `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"`; the `-v` line is removed because curl 8.7.1 `man curl` says of `-v, --verbose`: "A line starting with '>' means \"header data\" sent by curl" and "verbose output of curl activities and network traffic might contain sensitive data, including user names, credentials or secret data content" (https://curl.se/docs/manpage.html#-v). Real deployments should not log the access token.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/ingest-user-events-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [record-events.md](./record-events.md)
- [import-user-events.md](./import-user-events.md)
- [manage-user-events.md](./manage-user-events.md)
