---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Replication validation (record count queries) and Stream Records tool

How to compare record counts between the source table, SAP LT Replication Server statistics and the BigQuery table, using SQL queries or the Replication Validation tool (`/GOOG/REPLIC_VALID`, streaming data replication only), and how the Stream Records tool (`/GOOG/BQPS_FLTR_SUBS`, CDC replication through Pub/Sub only) creates a filtered subscription.

## Signature / Usage

### SQL queries for record counts

The queries require the **Extra Fields Flag** to be specified when you set the BigQuery table options during replication configuration; it adds columns (the type of change that triggered replication and a timestamp of when SAP LT Replication Server received the portion). Run them on the BigQuery **SQL Editor** page and compare with the source table or SAP LT Replication Server statistics.

Records inserted in initial load mode carry operation flag `L` when the schema includes the optional `operation_flag` column:

```sql
SELECT COUNT(*)
  FROM
      `PROJECT.DATASET.TABLE`
  WHERE operation_flag = 'L'
```

Records inserted in replication mode carry one of `I` (inserted in the source), `D` (deleted from the source) or `U` (updated in the source). Count them with:

Adapted (not in the official docs): the source writes `WHERE operation_flag = 'I' | 'D' | 'U'`, which is not valid GoogleSQL; the condition is `operation_flag IN ('I', 'D', 'U')`.

```sql
SELECT COUNT(*)
  FROM
      `PROJECT.DATASET.TABLE`
  WHERE operation_flag IN ('I', 'D', 'U')
```

Current count of unique records when CDC is not activated (uses the optional `recordstamp` column and `is_deleted`; the count can differ while the source is updated or replication is active):

```sql
SELECT COUNT(*)
  FROM (
    SELECT
      *,
      ROW_NUMBER() OVER (PARTITION BY KEY_FIELD_1, ..., KEY_FIELD_N ORDER BY recordstamp DESC) row_num
    FROM
      `PROJECT.DATASET.TABLE` )
  WHERE row_num = 1 AND is_deleted = false
```

Current count when CDC is activated:

```sql
SELECT COUNT(*) FROM `PROJECT.DATASET.TABLE`;
```

### Replication Validation tool

Run it periodically to validate that SAP LT Replication Server and the connector replicate records as expected. Start it by entering the custom transaction `/GOOG/REPLIC_VALID` preceded by `/n` in the SAP GUI (step-by-step in the streaming configuration guide). It uses the SQL queries above to count BigQuery records, and flags a report with a red circle when counts do not match exactly. It requires the **Extra Fields Flag**. You can schedule it with the SAP background job feature.

Generate reports individually or all three with **All Checks**; use **Table Names** to limit to specific tables. Display a report with the **Display Report** radio button in **Processing Options**.

### Stream Records tool

Streams records from SAP to Pub/Sub based on criteria. By default it creates a subscription with a filter that streams only deleted records from the SAP source table to BigQuery by using the Storage Write API (gRPC) through Pub/Sub; the filter is customizable.

1. In the SAP GUI, execute the transaction **/GOOG/BQPS_FLTR_SUBS** preceded by `/n`:

```text
/n/GOOG/BQPS_FLTR_SUBS
```

2. On the Stream records screen, enter the fields in the table below.
3. Click the **Execute** icon. For the selected table a subscription is created with the specified filter condition.

## Options / Props

### Replication validation reports

| Report | Compares |
|---|---|
| Initial Load Counts | Records sent by SAP LT Replication Server in load mode vs records loaded into BigQuery |
| Replication Counts | Records sent in replication mode vs records inserted into BigQuery on a specified day |
| Current Counts | Point-in-time records in the source table vs unique records in BigQuery; the source table's current count cannot display a number greater than the 32-bit integer limit (-2,147,483,648 to 2,147,483,647) |

All reports show source counts (SAP LT Replication Server statistics and source table), target counts, the difference (source count minus BigQuery count; a positive value indicates a likely problem), the difference as a percentage of the source count, and a status indicator (green square = equal, red circle = not equal).

### Stream Records tool fields

| Field | Description |
|---|---|
| Mass transfer key | Mass transfer key that contains the SAP tables |
| SAP table name | SAP table names for which the subscription is created (the source's description says the field mappings are to be converted to `STRING`, repeating the Mass Field Conversion text) |
| Filter Subscription ID | Name of the subscription to the existing topic that you need to create |
| Filter Condition | Condition used to create the subscription; default streams only deleted records; filter syntax: https://docs.cloud.google.com/pubsub/docs/subscription-message-filter#filtering_syntax |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the replication-mode query uses `WHERE operation_flag = 'I' | 'D' | 'U'`, which is not valid GoogleSQL; the query above uses `operation_flag IN ('I', 'D', 'U')`, as the BigQuery Toolkit operations page of this skill does. The `KEY_FIELD_1, ..., KEY_FIELD_N` elision is in the source's own block.
- Unequal counts: for Current Counts an unequal value always indicates a problem; for Initial Load or Replication Counts a positive value indicates a likely problem, while a relatively low negative value is not (the target can be slightly higher after momentary connectivity disruptions cause resends). Rerun the report to rule out a transitory issue. For very large tables, or tables with SAP LT Replication Server filters, the tool might not count all records needed for an equal count.
- Replication Validation is not supported for CDC replication through Pub/Sub or file-based replication to Cloud Storage; Stream Records is not supported for streaming or file-based replication.
- Boundary: BigQuery SQL and the Storage Write API are covered by the gcp-bigquery skill; Pub/Sub subscription filters by gcp-messaging-workflows.

## Related

- [operations-utilities-create-table-and-field-conversion.md](./operations-utilities-create-table-and-field-conversion.md)
- [operations-load-simulation.md](./operations-load-simulation.md)
- Planning (category `bigquery-connector-planning`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning#fields-for-changes-and-counts
