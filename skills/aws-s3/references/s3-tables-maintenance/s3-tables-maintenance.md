---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html
---

# Maintenance for tables

## Signature / Usage

S3 Tables offers maintenance operations to enhance the management and performance of your individual tables. The following options are enabled by default for all tables in table buckets. You can edit or disable these by specifying maintenance configuration files for your S3 table.

Editing this configuration requires the `s3tables:GetTableMaintenanceConfiguration` and `s3tables:PutTableMaintenanceConfiguration` permissions.

> [!NOTE]
> You can track S3 Tables automated maintenance operations on your tables through CloudTrail logs, for more information, see [CloudTrail management events for S3 Tables maintenance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-logging.html#s3-tables-maintenance-events).

### Compaction

Compaction is configured at the table level and combines multiple smaller objects into fewer, larger objects to improve Apache Iceberg query performance. When combining objects, compaction also applies the effects of row-level deletes in your table.

Compaction is enabled by default for all tables, with a default target file size of 512MB, or a custom value you specify between 64MB to 512MB. The compacted files are written as the most recent snapshot of your table.

> [!NOTE]
> Compaction is supported on Apache Parquet, Avro, and ORC file types.

#### Compaction Strategies

You can choose from multiple compaction strategies which can further increase query performance depending on your query patterns and table sort order.

S3 Tables supports these compaction strategies for tables:
- **Auto (Default)**
  - Amazon S3 selects the best compaction strategy based on your table sort order. This is the default compaction strategy for all tables.
  - For tables with a defined sort order in their metadata, `auto` will automatically apply `sort` compaction.
  - For tables without a sort order, `auto` will default to using `binpack` compaction.
- **Binpack**
  - Combines small files into larger files, typically targeting sizes over 100MB, while applying any pending deletes. This is the default compaction strategy for unsorted tables.
- **Sort**
  - Organizes data based on specified columns which are sorted automatically by hierarchy during compaction, improving query performance for filtered operations. This strategy is recommended when your queries frequently filter on specific columns. When you use this strategy, S3 Tables automatically applies hierarchical sorting on columns when a `sort_order` is defined in table properties.
- **Z-order**
  - Optimizes data organization by blending multiple attributes into a single scalar value that can be used for sorting, allowing efficient querying across multiple dimensions. This strategy is recommended when you need to query data across multiple dimensions simultaneously. This strategy requires you to define a sort order in your Iceberg table properties using the `sort_order` table property.

Compaction will incur additional costs. The `z-order` and `sort` compaction strategies may incur a higher cost than `binpack`. For more information, see the pricing information in the [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

#### Compaction Examples

The following examples show configurations for table compaction.

**To configure the compaction target file size by using the AWS CLI**
The minimum target compaction file size is 64MB; the maximum is 512MB.
The following example will change the target file size to 256MB using the `PutTableMaintenanceConfiguration` API.

```bash
aws s3tables put-table-maintenance-configuration \
   --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket1}} \
   --type icebergCompaction \
   --namespace {{mynamespace}} \
   --name {{testtable}} \
   --value='{"status":"enabled","settings":{"icebergCompaction":{"targetFileSizeMB":256}}}'
```
For more information, see [put-table-maintenance-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3tables/put-table-maintenance-configuration.html) in the *AWS CLI Command Reference*.

**To configure the compaction strategy by using the AWS CLI**
The following example will change the compaction strategy to `sort` using the `PutTableMaintenanceConfiguration` API. When setting compaction you can choose from the following compaction strategies: `auto`,`binpack`,`sort`, or `z-order`
To set the compaction strategy to `sort` or `z-order` you need the following prerequisites:
- A sort order defined in your Iceberg table properties.
- The `s3tables:GetTableData` permission.

```bash
aws s3tables put-table-maintenance-configuration \
   --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket \
   --type icebergCompaction \
   --namespace {{mynamespace}} \
   --name {{testtable}} \
   --value='{"status":"enabled","settings":{"icebergCompaction":{"strategy":"sort"}}}'
```
For more information, see [put-table-maintenance-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3tables/put-table-maintenance-configuration.html) in the *AWS CLI Command Reference*.

**To disable compaction by using the AWS CLI**
The following example will disable compaction using the `PutTableMaintenanceConfiguration` API.

```bash
aws s3tables put-table-maintenance-configuration \
   --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket \
   --type icebergCompaction \
   --namespace {{mynamespace}} \
   --name {{testtable}} \
   --value='{"status":"disabled","settings":{"icebergCompaction":{"targetFileSizeMB":256}}}'
```
For more information, see [put-table-maintenance-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3tables/put-table-maintenance-configuration.html) in the *AWS CLI Command Reference*.

### Snapshot management

Snapshot management determines the number of active snapshots for your table. This is based on the `MinimumSnapshots` (1 by default) and `MaximumSnapshotAge` (120 hours by default). Snapshot management expires and removes table snapshots based on these configurations.

When a snapshot expires, Amazon S3 marks any objects referenced only by that snapshot as noncurrent. These noncurrent objects are deleted after the number of days specified by the `NoncurrentDays` property in your unreferenced file removal policy.

> [!NOTE]
> Deletes of noncurrent objects are permanent with no way to recover these objects.

To view or recover objects that has been marked as noncurrent you must contact AWS Support. For information about contacting AWS Support, see [Contact AWS](https://aws.amazon.com/contact-us/) or the [AWS Support Documentation](https://aws.amazon.com/documentation/aws-support/).

Snapshot management determines the objects to delete from your table with references only to that table. References to these objects from outside the table will not prevent snapshot management from deleting them.

> [!NOTE]
> Snapshot management does not support retention values that you configure as Apache Iceberg table properties in the `metadata.json` file or through an `ALTER TABLE SET TBLPROPERTIES` SQL command. If any of the following conditions exist, snapshot management will fail for the entire table and Amazon S3 will not expire or remove any snapshots:
> **User-defined tags or branches** – If any user-defined tag or branch exists on the table, snapshot management will fail for the entire table. This applies even if the tag or branch has a short retention period. To restore automated snapshot expiration, remove all user-defined tags and branches from the table.
> **Iceberg snapshot retention table properties** – If the `history.expire.max-snapshot-age-ms` or `history.expire.min-snapshots-to-keep` property is set as an Apache Iceberg table property, snapshot management will fail for the entire table regardless of the configured value. To restore automated snapshot expiration, remove these properties:

  ```sql
  ALTER TABLE {{mydb}}.{{mytable}} UNSET TBLPROPERTIES ('history.expire.max-snapshot-age-ms');
  ALTER TABLE {{mydb}}.{{mytable}} UNSET TBLPROPERTIES ('history.expire.min-snapshots-to-keep');
  ```
To diagnose snapshot management failures, use the `GetTableMaintenanceJobStatus` API or run the following AWS CLI command. If snapshot management has failed, the response includes a `Failed` status with a message that describes the cause of the failure.

```bash
aws s3tables get-table-maintenance-job-status \
    --table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}} \
    --namespace {{my_namespace}} \
    --name {{my_table}}
```

You can only configure snapshot management at the table level. For more information, see the pricing information in the [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

#### Snapshot Management Examples

The following examples show configurations for table snapshot management.

**To configure the snapshot management by using the AWS CLI**
The following example will set the `MinimumSnapshots` to 10 and the `MaximumSnapshotAge` to 2500 hours using the `PutTableMaintenanceConfiguration` API.

```bash
aws s3tables put-table-maintenance-configuration \
--table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket \
--namespace {{my_namespace}} \
--name {{my_table}} \
--type icebergSnapshotManagement \
--value '{"status":"enabled","settings":{"icebergSnapshotManagement":{"minSnapshotsToKeep":10,"maxSnapshotAgeHours":2500}}}'
```

**To disable snapshot management by using the AWS CLI**
The following example will disable snapshot management using the `PutTableMaintenanceConfiguration` API.

```bash
aws s3tables put-table-maintenance-configuration \
--table-bucket-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/amzn-s3-demo-table-bucket \
--namespace {{my_namespace}} \
--name {{my_table}} \
--type icebergSnapshotManagement \
--value '{"status":"disabled","settings":{"icebergSnapshotManagement":{"minSnapshotsToKeep":1,"maxSnapshotAgeHours":120}}}'
```

For more information, see [put-table-maintenance-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3tables/put-table-maintenance-configuration.html) in the *AWS CLI Command Reference*.

### Consideration and limitations

To learn more about additional consideration and limits for compaction and snapshot management, see [Considerations and limitations for maintenance jobs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-considerations.html).

> [!NOTE]
> S3 Tables applies the parquet's row-group-default size of 128 MB.

## Notes

- Corrected from the official docs: the source says "`FAILED`"; the `JobStatus` enum of the Amazon S3 Tables API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json, as recorded in `references/api/s3tables/shapes-1.md`) has the values `Not_Yet_Run`, `Successful`, `Failed`, and `Disabled`, so the body uses `Failed`.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-maintenance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snapshot expiration and unreferenced file removal permanently delete the objects they remove and the objects cannot be recovered; review the `put-table-maintenance-configuration` examples and keep their `--table-bucket-arn`, `--namespace` and `--name` targets when adapting them.

## Related

- [s3-tables-maintenance](./README.md)
- [S3 Tables maintenance](./s3-tables-maintenance-overview.md)
- [S3 Tables maintenance job status](./s3-tables-maintenance-status.md)
- [Maintenance for table buckets](./s3-table-buckets-maintenance.md)
- [Record expiration for tables](./s3-tables-record-expiration.md)
- [Considerations and limitations for maintenance jobs](./s3-tables-considerations.md)
- [Cost optimization for tables with Intelligent-Tiering](./tables-intelligent-tiering.md)
- [Table namespaces](./s3-tables-namespace.md)
- [Creating a namespace](./s3-tables-namespace-create.md)
- [Delete a namespace](./s3-tables-namespace-delete.md)
