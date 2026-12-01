---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Dynamic chunk size and advanced settings parameters

How dynamic chunk size automatically reduces the chunk size when a request exceeds the maximum HTTP request byte size, and how to maintain system-level advanced settings parameters in `/GOOG/SLT_SETTINGS` (stored in `/GOOG/BQ_PARAM`).

## Signature / Usage

### Dynamic chunk size

If a chunk's byte size exceeds the maximum byte size for HTTP requests that BigQuery accepts, you would otherwise reduce the chunk size manually. Dynamic chunk size is an optional setting enabled per table in the mass transfer configuration with transaction `/GOOG/SLT_SETTINGS`. With it, the connector reduces the chunk size and retries until the chunk transfers successfully or the chunk size reaches 1; you might receive an error only if the chunk size reaches 1 and the byte size still exceeds the BigQuery limit.

The final reduced chunk size that succeeded is used for the remaining chunks of that portion and is written to the SAP LT Replication Server application logs as an information message `Dynamic chunking triggered. Chunk size reduced from INITIAL_CHUNK_SIZE_VALUE to FINAL_REDUCED_CHUNK_SIZE_VALUE` (the source shows it as inline code, not a code block).

For later portions and later replications, the connector starts again with the chunk size configured in `/GOOG/SLT_SETTINGS`. By default the chunk size is reduced by 50% after each retry; change that with the `PERC_REDUC_DEF` advanced setting.

Example from the source (CDC replication through Pub/Sub, SAP LT Replication Server portion larger than the connector chunk size, chunk size 1,000 defined in `/GOOG/SLT_SETTINGS`, portion of 2,000 records):

1. The first chunk is 1,000 records; if the HTTP request is greater than 10 MB, the chunk size is reduced by 50% to 500.
2. The 500-record chunk is retried; if still greater than 10 MB, it is reduced by 50% to 250.
3. The 250-record chunk is below 10 MB, so replication succeeds.
4. Later chunks use 250 records while each HTTP request stays below 10 MB; if a later chunk exceeds 10 MB the size is reduced again. The reduced size is used only for the current portion of the current replication.

Dynamic chunk size can increase total replication time, because for every chunk the connector calculates the record count and checks the HTTP request byte size. Use it in specific situations, for example source tables with large variance in sparsity of field data, or long text fields such as `EDID4-SDATA`, `VARI-CLUSTID` and `REPOSRC-DATA`. You can also use it in testing to find an ideal chunk size to define in production.

### Modify advanced settings parameters

Advanced settings apply at system level and are common to all mass transfer keys; without changes the connector uses the defaults.

1. In the SAP GUI, enter the `/GOOG/SLT_SETTINGS` transaction preceded by `/n`:

```text
/n/GOOG/SLT_SETTINGS
```

2. From the **Settings Table** drop-down menu in the launch screen, select **Parameters**.
3. Click the **Execute** icon. The **BigQuery Settings Maintenance - Parameters** screen displays.
4. Click the **Insert Row** icon.
5. In the displayed row, enter the **Parameter Name** (the description is populated automatically) and a **Parameter Value**.
6. Click **Save**. The record is stored in the `/GOOG/BQ_PARAM` configuration table and **Changed By**, **Changed On** and **Changed At** are populated.

## Options / Props

### Maximum chunk size with dynamic chunk size enabled

| Replication path | Limit the maximum chunk size aligns with |
|---|---|
| CDC replication to BigQuery through Pub/Sub | Pub/Sub quota limits: 1,000 records |
| Streaming data replication to BigQuery | BigQuery quota limits: 50,000 records |
| File-based replication to Cloud Storage | Cloud Storage quota limits: 50,000 records |

### Advanced settings parameters

| Parameter name | Description | Default value | Valid value |
|---|---|---|---|
| `CHUNK_SIZE_DEF` | Default chunk size the connector supports; used if no chunk size is maintained in the settings. Use only with streaming data replication to BigQuery. | 10,000 | Within the BigQuery quota limits (https://docs.cloud.google.com/bigquery/quotas) |
| `PERC_REDUC_DEF` | Chunk size percentage reduction when dynamic chunk size is enabled | 50 | 1 to 99 |
| `CMD_EXEC_TRIES` | For SAP systems not running on Google Cloud: number of times the connector retries token retrieval when the operating system command created in transaction `SM69` fails to get an access token | 5 | Minimum `1`; to allow at least one retry set `2`. Set the maximum after analyzing the impact of retries on replication performance |
| `CMD_SECS_DEFLT` | With token caching enabled, the duration in seconds after which the cached token expires | 3500 | 1 to 3599 |
| `SCH_CACHE_ENABLE` | For streaming data replication to BigQuery, enables schema caching, which reduces `tables.get` calls to the BigQuery API | `False` | `True` or `False` |
| `PROCESS_SP_CHAR` | For a Cloud Storage replication target, replaces all control characters in data of type `string` with their UTF-8 encoded values | `False` | `True` or `False` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Google Cloud recommends manually configuring a chunk size close to the ideal chunk size for the data in your table rather than relying on dynamic chunk size (source note).
- Where to enable dynamic chunk size (pages in category `bigquery-connector-config`): CDC through Pub/Sub https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api#configure-connection; streaming https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api#configure-connection; Cloud Storage https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-gcs-file-replication#specify-general-attributes-gcs.
- Google Cloud recommends changing advanced settings only after a comprehensive analysis of the impact on performance; you are responsible for ensuring the new values do not cause failures or performance issues. The source warns: "Don't modify the advanced settings for BigQuery Connector for SAP when an initial load is in progress."
- The source's worked example (10 MB request limit) is for CDC replication through Pub/Sub but words the limit as the maximum byte size for HTTP requests that BigQuery accepts; the source gives no separate Pub/Sub byte limit.
- Source inconsistency: this table gives `True` or `False` as valid values for `SCH_CACHE_ENABLE` (default `False`), while the schema-caching procedure on the performance tuning page says to set **Parameter Value** to `X` (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations, retrieved 2026-11-30). Both are kept as written; no source settles it.
- Boundary: BigQuery quotas and limits are covered by the gcp-bigquery skill; Pub/Sub quotas by gcp-messaging-workflows.

## Related

- [operations-performance-tuning.md](./operations-performance-tuning.md)
- [operations-error-handling-and-enhancements.md](./operations-error-handling-and-enhancements.md)
- Planning (category `bigquery-connector-planning`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#perf-transmission-data-chunk-size
