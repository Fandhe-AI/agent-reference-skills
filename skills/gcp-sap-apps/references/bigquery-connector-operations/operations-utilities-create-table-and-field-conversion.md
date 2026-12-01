---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Connector utilities: Create Table tool and Mass Field Conversion tool

The BigQuery Connector for SAP ships utilities for data preparation, validation, transformation and load simulation. This page gives the support matrix and covers the Create Table tool (`/GOOG/CREATE_BQ_TAB`) and the Mass Field Conversion tool (`/GOOG/MASS_CNVT_FMAP`), both for streaming data replication to BigQuery only.

## Signature / Usage

### Create Table tool

SAP SLT prevents creation of target tables in BigQuery for empty source tables. Use the Create Table tool to create those target tables in the BigQuery dataset.

1. In SAP GUI, execute transaction `/GOOG/CREATE_BQ_TAB` preceded by `/n`:

```text
/n/GOOG/CREATE_BQ_TAB
```

2. On the **Create target tables from BQ settings** screen, enter **Mass transfer key** (the key that contains the SAP tables) and **SAP table name** (the SAP tables to create).
3. Click the **Execute** icon. The target tables are created in the BigQuery dataset.
4. Optionally, verify in the BigQuery dataset that the table has the correct schema.

### Mass Field Conversion tool

The connector suggests BigQuery data types automatically for most fields; when you must map fields manually, this tool converts all field mappings of a table to the `STRING` type on BigQuery in the field mapping screen of `/GOOG/SLT_SETTINGS`, instead of assigning each type by hand.

1. In SAP GUI, execute transaction `/GOOG/MASS_CNVT_FMAP` preceded by `/n`:

```text
/n/GOOG/MASS_CNVT_FMAP
```

2. On the **Mass field conversion** screen, enter **Mass transfer key** and **SAP table name** (the tables whose field mappings are to be converted to `STRING`).
3. Click the **Execute** icon. For the selected tables all field mappings are converted to `STRING`.

## Options / Props

### Utility support by replication path

| Utility | Streaming data replication to BigQuery | CDC replication to BigQuery through Pub/Sub | File-based replication to Cloud Storage |
|---|---|---|---|
| Create Table tool | Supported | Not supported | Not supported |
| Mass Field Conversion tool | Supported | Not supported | Not supported |
| Load Simulation tool | Supported | Not supported | Not supported |
| Replication Validation tool | Supported | Not supported | Not supported |
| Stream Records tool | Not supported | Supported | Not supported |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- If a table is already being replicated or has been added for initial load in `LTRC`, do not use the Mass Field Conversion tool on it: it can cause schema mismatch issues. Use it only for SAP tables for which initial load or replication has not started.
- The tools in this table: Load Simulation is in [operations-load-simulation.md](./operations-load-simulation.md); Replication Validation and Stream Records are in [operations-replication-validation-and-stream-records.md](./operations-replication-validation-and-stream-records.md).
- Boundary: BigQuery datasets and table schemas are covered by the gcp-bigquery skill.

## Related

- [operations-load-simulation.md](./operations-load-simulation.md)
- [operations-replication-validation-and-stream-records.md](./operations-replication-validation-and-stream-records.md)
- [operations-field-definitions-and-table-structure.md](./operations-field-definitions-and-table-structure.md)
