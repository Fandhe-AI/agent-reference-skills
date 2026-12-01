---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning
---

# Planning: performance, chunk size, quotas and record compression

Performance planning for replication with the BigQuery Connector for SAP. The guidance applies only to replication to BigQuery. For replication to Cloud Storage the connector delivers JSON files and loading into BigQuery is a separate step, so end-to-end performance is driven by the ingestion tools and configuration you use after Cloud Storage.

## Signature / Usage

### General performance best practices

- Run the SAP workload, including the source system and SAP LT Replication Server, on Google Cloud, and create the BigQuery dataset in the same region.
- For CDC replication through Pub/Sub, use a regional Pub/Sub endpoint to keep traffic in the same region.
- If you cannot run on Google Cloud, create the dataset in the region closest to the SAP workload and connect with Cloud Interconnect.
- Use separate dedicated hosts for the SAP source system and SAP LT Replication Server; size SAP LT Replication Server by its *Sizing Guide* (SAP Help Portal, https://help.sap.com/viewer/product/SAP_LANDSCAPE_TRANSFORMATION_REPLICATION_SERVER/LATEST/en-US).
- SAP LT Replication Server settings: parallel jobs; *Reading Type 1* where possible.
- Connector settings: default record compression and default chunk size; avoid custom field names where possible.

Characteristics that can affect performance: on the source server the number of CPUs, memory, the database (SAP HANA, SAP ASE, IBM Db2 and others), the number of columns, the data per record, table metadata such as field name length, and the number of dialog work processes; on SAP LT Replication Server the CPUs, memory, other workloads, dialog and background work processes, the installation architecture, the number of background jobs running and those allocated to the mass transfer on the **Administration** tab of `LTRC`, and the `LTRS` performance settings (**Reading Type**, **Portion Size**); in the replication configuration (`/GOOG/SLT_SETTINGS`) custom names for target fields, record compression, and the chunk size.

### SAP LT Replication Server settings

A standalone architecture usually performs better than an embedded one, where SAP LT Replication Server shares resources with the source system. Set the performance options in transaction `LTRS` under **Advanced Replication Settings** (see the SAP LT Replication Server *Performance Optimization Guide*). Google Cloud recommends, in **Advanced Replication Settings** > **General Performance**: for initial loads from most table types **1 Range Calculation** as **Reading Type**, and **Reading Type 5** for tables too large for it; for replications under **Active Settings**, **Auto Ranges** for the fastest replications or **No Ranges** for more reliable ones. To change the portion size run `LTRS` and adjust **Package Size** under **Performance Options**.

### Network connection performance

Bandwidth and latency affect replication speed and the resources SAP LT Replication Server and the source system hold while waiting for Google Cloud's confirmation. Off Google Cloud, Cloud Interconnect is recommended; Cloud VPN competes with general internet traffic. On Google Cloud, place SAP LT Replication Server and the BigQuery dataset in the same region (https://docs.cloud.google.com/compute/docs/regions-zones#choosing_a_region_and_zone).

### Data transmission: portion size and chunk size

Send as much data as possible per HTTP request, unless record size or Pub/Sub / BigQuery quotas require less. SAP LT Replication Server sends *portions* (sized in bytes or as a product of bytes and records); the connector sends *chunks* (sized by number of records). If the portion is larger than the chunk size the connector sends several chunks per portion; if smaller it sends one chunk per portion with only the records of that portion. Ideally set a portion size that lets the connector create the largest chunks possible without exceeding the Pub/Sub or BigQuery limit on bytes per HTTP request.

If a chunk exceeds the byte limit for HTTP requests you might receive a `quotaExceeded` error or an `invalid` error (records with many fields or large data). Reduce the chunk size in the mass transfer configuration of the table, or enable dynamic chunk size (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#dynamic-chunk-size). Without dynamic chunk size, tables such as `MSEG`, `ACDOCA` and `MATDOC` might need a lower chunk size. You specify the chunk size in the **Chunk Size** field of the table attributes screen of the `/GOOG/SLT_SETTINGS` transaction.

Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (the transaction is entered preceded by `/n`):

```text
/n/GOOG/SLT_SETTINGS
```

Each portion triggers: (1) changed records in the source logging table are sent to SAP LT Replication Server in one portion and are not yet deleted; (2) SAP LT Replication Server requests a new access token; (3) the connector sends an HTTP request to check the structure of the target table; (4) the connector sends the records in as many chunks as needed, each in a separate HTTP request; (5) Google Cloud processes each chunk; (6) an HTTP `OK` status code is returned for each chunk; (7) after Google Cloud receives all records, SAP LT Replication Server deletes the sent records from the logging table.

### Record compression

For CDC replication through Pub/Sub and file-based replication to Cloud Storage, record compression is not supported. For streaming data replication the connector compresses records by default; from version 2.8 of the connector the option is available at table level and at field level. With table-level compression (the default) fields that are empty in the source are omitted and initialized with `null` in the BigQuery table. The **Send Uncompressed Flag** at table and field level controls this (table below). Uncompressed empty fields keep the value they have in the source table, except date fields (`DATE 1970-01-01`) and timestamp fields (`TIMESTAMP 1970-01-01 00:00:00 UTC`). Do not disable record compression at table level for better performance; if only specific fields need uncompressed data select the flag for those fields. Background: https://medium.com/google-cloud/understanding-bigquery-connector-for-saps-compression-feature-969a438c668d.

### Regional Pub/Sub endpoint

To avoid inter-region data transfer costs for CDC replication through Pub/Sub, configure a regional Pub/Sub endpoint: see [planning-networking-and-rfc-destinations.md](./planning-networking-and-rfc-destinations.md).

## Options / Props

### Recommended chunk sizes

| Replication path | Default chunk size | Notes |
|---|---|---|
| CDC replication through Pub/Sub | 1,000 records | Maximum number of records Pub/Sub allows |
| Streaming data replication | 10,000 records | With very few fields or very small values use a larger chunk up to 50,000 records, the BigQuery maximum |
| File-based replication to Cloud Storage | 50,000 records | |

### Reading types

| Table type | Recommended reading type |
|---|---|
| Transparent (small to medium) | Reading Type 1 - Range Calculation |
| Transparent (large) | Only if Reading Type 1 doesn't work, Reading Type 5 - Range Calculation |
| Cluster table | Reading Type 4 - Sender Queue |

### Quotas and limits

| Service | Limit stated in the source |
|---|---|
| BigQuery streaming inserts | HTTP request size fixed to 10 MB; 50,000 records per HTTP request |
| Pub/Sub (CDC data) | HTTP request size fixed to 10 MB; 1,000 records per HTTP request |
| Cloud Storage | Maximum object size 5 TiB; an upload of a larger file fails |

In most cases you can change quotas but not limits; edit quotas on the Quotas page (https://console.cloud.google.com/iam-admin/quotas). See https://docs.cloud.google.com/bigquery/quotas, https://docs.cloud.google.com/pubsub/quotas and https://docs.cloud.google.com/storage/quotas.

### Send Uncompressed Flag behavior

| Table level | Field level | Record compression behavior |
|---|---|---|
| Yes | No | All fields are sent as uncompressed |
| Yes | Yes | All fields are sent as uncompressed |
| No | Yes | Only the selected fields at field level are sent as uncompressed |
| No | No | All fields are sent as compressed |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (the planning source contains no fenced code).
- The BigQuery streaming API quotas and the Pub/Sub API quotas in effect for your project limit how much data can be sent over time and per request (for example bytes per second per project, records per request, request size). BigQuery itself is covered by the gcp-bigquery skill and Pub/Sub by gcp-messaging-workflows.
- `LTRS` and `LTRC` performance settings change a production SAP LT Replication Server; try them in a non-production system first. SAP guidance (Performance Optimization Guide) is in the SAP Help Portal.
- The source shows a screenshot of the record compression example (row 1 all uncompressed with the table flag selected, row 2 all compressed, row 3 only `int2_value`, `curr_value_154`, `currency`, `float_value` and `lang_value` uncompressed at field level); the image is omitted.

## Related

- [planning-networking-and-rfc-destinations.md](./planning-networking-and-rfc-destinations.md)
- [planning-target-properties-and-data-types.md](./planning-target-properties-and-data-types.md)
- [overview-and-installation.md](./overview-and-installation.md)
