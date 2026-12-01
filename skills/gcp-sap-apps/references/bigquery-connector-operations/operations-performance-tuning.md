---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Performance tuning, schema caching, Cache Validations and baseline benchmarks

Operational guidance for version 2.15 (latest) of the BigQuery Connector for SAP: per-table performance options in `LTRS`, table schema caching, Cache Validations and clean-up of Pub/Sub artifacts, plus the baseline numbers Google Cloud observed. The tuning guidance applies only to replication of SAP data to BigQuery. For replication to Cloud Storage the connector delivers JSON files and loading into BigQuery is a separate step, so end-to-end performance depends on the ingestion tools you build after Cloud Storage.

## Signature / Usage

### Set performance options for a table

Large tables (commonly `MSEG`, `ACDOCA`, `MATDOC`) can benefit from ranges and a higher maximum number of parallel replication jobs. Balance the parallel jobs allowed for one table against the total allowed in the mass transfer configuration; your organization might also limit parallel jobs per server.

1. In the SAP GUI, enter transaction `LTRS`.
2. On the **Advanced Replication Settings** screen, specify the ID of the mass transfer settings for the table.
3. In the **Advanced Replication Settings** folder hierarchy, click **Performance Options** to display the tables that have performance options defined.
4. If the table is not listed, right-click **Performance Options** and select **Add Table**.
5. Specify a name for the table.
6. Specify the options as needed (see the options table below).
7. Click **Save**.

### Enable table schema caching (streaming data replication to BigQuery only)

Applies only to streaming data replication to BigQuery (the advanced settings table lists `SCH_CACHE_ENABLE` for that mode only). Table schema caching reduces the number of `tables.get` calls the connector makes to the BigQuery API, which helps you avoid BigQuery API quota limits. The connector stores table schema details in SAP ABAP Shared Objects memory and, if the schema is unchanged, skips the API call that verifies table existence.

1. In the SAP GUI, enter the `/GOOG/SLT_SETTINGS` transaction preceded by `/n`:

```text
/n/GOOG/SLT_SETTINGS
```

2. From the **Settings Table** drop-down menu, select **Parameters**.
3. Click the **Execute** icon.
4. Click the **Insert Row** icon.
5. In the displayed row, set **Parameter Name** to `SCH_CACHE_ENABLE` (the description is populated automatically) and **Parameter Value** to `X` (the advanced settings page lists `True` or `False` as valid values; see Notes).
6. Click **Save**.

### Cache Validations (CDC replication through Pub/Sub only)

Cache Validations caches pipeline validation results after the first successful check, so later data transfer calls skip redundant validation. It is recommended, particularly during the initial load. Enable it with the **Cache Val (Cache Validations)** checkbox in `/GOOG/SLT_SETTINGS`. On the first check the connector confirms the Google Cloud pipeline (Pub/Sub topic, its schema, the BigQuery subscription and the target BigQuery table) is set up and consistent with the SAP table definition; results are then stored in SAP shared memory.

When you change the SAP table definition while Cache Validations is on, the structural change takes effect only after the cached validation expires. To clear the cached results manually, run transaction `SE38` and then program `/GOOG/R_GCP_CLEAR_CACHE`, or run transaction `/GOOG/BQPS_CLR_CACHE`.

### Clean up Google Cloud artifacts

In development environments, program `/GOOG/R_CLEANUP_CPS_ARTIFACTS` deletes the Pub/Sub topic, its Pub/Sub schema and the BigQuery subscription linked to a mass transfer ID.

## Options / Props

### LTRS performance options

| Group | Option | Description |
|---|---|---|
| General Performance Options | No. of Parallel Jobs | Maximum number of parallel replication jobs for the table |
| General Performance Options | Sequence Number | Priority of this table relative to other table replications |
| Initial Load Options | Reading Type | Select **Reading Type 1 Range Calculation** if the table is not too large (see Performance and the LTRS Advanced Replication Settings in the planning guide) |
| Initial Load Options | Package Size | Size in bytes of the portions of records sent to SAP LT Replication Server |
| Initial Load Options | Ranges | If the Reading Type uses ranges, define appropriate ranges |
| Replication Option | Ranges for Logging Table | Specify **No Ranges** for the most reliable option; with **Specify Ranges for Manually**, define appropriate ranges |

### Baseline: CDC replication to BigQuery through Pub/Sub

SAP LT Replication Server was installed on the SAP source system (embedded architecture) on Compute Engine VMs, in the same Google Cloud region as the target BigQuery dataset.

| Source system | Table | Records | Columns | Initial load rate (avg) | Initial load duration (avg) | Source change rate (avg) | Max replication rate (avg) |
|---|---|---|---|---|---|---|---|
| S/4HANA | ACDOCA | 343 million | 477 | 280 million records/hour | 73.5 minutes | 40 million records/hour | 40 million records/hour |
| ECC | MSEG | 300 million | 188 | 308 million records/hour | 58 minutes | 40 million records/hour | 55.2 million records/hour |

### Baseline: streaming data replication to BigQuery

Same test set-up as above.

| Source system | Table | Records | Columns | Initial load rate (avg) | Initial load duration (avg) | Source change rate (avg) | Max replication rate (avg) |
|---|---|---|---|---|---|---|---|
| S/4HANA | ACDOCA | 343 million | 477 | 350 million records/hour | 59 minutes | 50 million records/hour | 50 million records/hour |
| ECC | MSEG | 203 million | 188 | 385 million records/hour | 32 minutes | 50 million records/hour | 69 million records/hour |

Observed performance was better when SAP LT Replication Server ran on its own VM (standalone architecture), the source table had fewer columns, or the records were smaller in bytes. For S/4HANA a standalone architecture gave an initial load rate approximately 42% faster than embedded; for ECC approximately 10% faster, due to independent scaling of the SAP LT Replication Server processes. Your numbers are likely to vary; for systems not running on Google Cloud, network latency and access-token overhead can make rates slower.

### Baseline test system configuration

| Attribute | S/4HANA | ECC |
|---|---|---|
| SAP LT Replication Server architecture | Embedded | Embedded |
| Source system servers | Two application servers on N2-based Compute Engine custom machine types (60 vCPUs, 324 GB, Intel Cascade Lake); one SAP HANA server on `m1-ultramem-80` (80 vCPUs, 1,900 GB, Intel Broadwell) | Two application servers; the source names `n2-highmem-48` and lists 60 vCPUs, 348 GB and Intel Cascade Lake, which do not match each other (see Notes) |
| Software versions | S/4HANA 1909; SAP LT Replication Server S/4CORE 104 SP00 | SAP NetWeaver 7.0 EHP2; SAP LT Replication Server DMIS 2011_1_700 SP17 |
| Table | ACDOCA, general ledger journal entry line item data; 343 million records; 477 columns | MSEG, materials inventory management documents; 203 million records; 188 columns |
| Work processes per application server | 60 Dialog, 220 Background | 60 Dialog, 100 Background |
| Load settings | Jobs 99; Reading type 1 Range; Calculation Auto-ranges | Jobs 99; Reading type 5 Sender; Queue Manual ranges |
| Replication settings | Jobs 99; use Key fields to calculate ranges for logging table; 128 ranges | Jobs 99; Ranges for Logging Table: use Key fields to calculate ranges; 128 ranges |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- `/GOOG/R_CLEANUP_CPS_ARTIFACTS` is strictly for development environments only. The source warns that deleting the Google Cloud pipeline can affect dependent processes, and that if a Pub/Sub topic has multiple subscriptions, running it could orphan those not associated with the specific mass transfer ID, potentially leading to data loss.
- Cache Validations is available only with CDC replication through Pub/Sub. For replication mode, the CDC migration steps say not to select **Cache Val**.
- Schema caching: the advanced settings table lists `SCH_CACHE_ENABLE` with default `False` and valid values `True` or `False` for streaming data replication to BigQuery. This page's step uses the value `X` as the source writes it.
- Source inconsistency: the ECC test environment lists each application server as an `n2-highmem-48` VM with 60 vCPUs and 348 GB of memory, but the `n2-highmem-48` machine type has 48 vCPUs and 384 GB (Compute Engine N2 machine series; also the `n2-highmem-48` row of the SAP HANA planning guide in the gcp-sap skill). The source does not say which values were used for the measurement, so neither the type nor the numbers are given as the tested configuration here.
- Source inconsistency: the schema-caching procedure says to set `SCH_CACHE_ENABLE` to `X`, while the advanced settings table gives `True` or `False` as valid values (default `False`) (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations, retrieved 2026-11-30). Both are kept as written; no source settles it.
- Source inconsistency: the CDC-through-Pub/Sub baseline table gives 300 million records for ECC `MSEG`, while the baseline test system configuration (and the streaming baseline) gives 203 million records for the same table. Both numbers are kept as written.
- Boundary: BigQuery quotas and tables are covered by the gcp-bigquery skill; Pub/Sub topics and schemas by gcp-messaging-workflows; Compute Engine machine types by gcp-compute.
- The source also shows the BigQuery Connector expandable tabs for each source system type; the content is given above as tables.

## Related

- [operations-dynamic-chunk-size-and-advanced-settings.md](./operations-dynamic-chunk-size-and-advanced-settings.md)
- [operations-load-simulation.md](./operations-load-simulation.md)
- [operations-monitoring.md](./operations-monitoring.md)
- Planning (category `bigquery-connector-planning`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#performance
