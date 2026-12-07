---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-running.html
---

# Running a table migration

## Signature / Usage

**To migrate a table by using the Amazon S3 console**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Table buckets**.

1. Choose the name of the destination table bucket.

1. Choose **Create table**, and then choose **Migrate existing table**.

1. For **Source table**, choose the AWS Glue database and the Apache Hive table that you want to migrate.

1. For **Destination table**, choose the namespace and enter a name for the table.

1. For **IAM role**, choose an existing role that has the required permissions, or choose **Create new IAM role**. For the permissions, see [Required permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-setting-up.html#s3-tables-migrate-required-permissions).

1. For **Report location**, choose the general purpose bucket for the reports. (Optional) Enter a prefix.

1. Choose **Start migration**.

To sync or complete the migration, choose the destination table, and then choose **Sync** or **Complete migration**.

**To migrate a table by using the AWS CLI**

1. Start the migration. Specify the migration role, the destination table, the source AWS Glue table, and where to write the reports. The migration job creates the destination table in the namespace that you specify.

   ```bash
   aws s3tables start-table-migration \
       --role-arn arn:aws:iam::{{111122223333}}:role/{{S3TablesMigrationRole}} \
       --destination-table '{"tableBucketARN":"arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}","namespace":"{{example_namespace}}","name":"{{example_table}}"}' \
       --source-type glueTable --source '{"glueTable":{"catalogId":"{{111122223333}}","databaseName":"{{example_database}}","tableName":"{{example_source_table}}"}}' \
       --migration-output '{"bucket":"arn:aws:s3:::{{amzn-s3-demo-bucket}}","prefixes":{"tableCompatibilityReport":"{{migration-reports}}","objectCompatibilityReport":"{{migration-reports}}","objectMigrationReport":"{{migration-reports}}"}}'
   ```

   The response returns a `migrationId` that you use to track the migration. You can also set the following options in the start command:
   - **Review the compatibility reports before copying data** – Add `--review-migration-plan`, and then approve the migration in step 2.
   - **Specify the destination schema** – Add `schema` to `--destination-table`.
   - **Choose migration policy** – Add `--data-migration '{"migrationPolicies":{"unmatchedSourceFieldsPolicy":"drop","incompatibleValuesPolicy":"setNull"}}'`. For more information, see [Migration policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-how-it-works.html#s3-tables-migrate-migration-policies).
   - **Change compression and compaction** – Add `properties` to `--destination-table`, or `maintenanceSettings` to `--data-migration`. For more information, see [Destination and migration settings](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-setting-up.html#s3-tables-migrate-compaction-settings).

1. (Optional) If you started the migration with `--review-migration-plan`, review the compatibility reports, and then approve the migration. To approve it, set the requested state to `queued`.

   ```bash
   aws s3tables update-table-migration \
       --migration-id {{example-migration-id}} \
       --requested-state queued
   ```

   The migration moves to `queued`, and then to `migrating` when the copy begins. To stop the migration instead, set `--requested-state` to `cancelled`. You can approve a migration only in the `pendingReview` state. For what happens when you cancel a table migration, see [Data from failed or cancelled migrations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-running.html#s3-tables-migrate-failed-data).

1. Monitor the migration until it reaches the `succeeded` state.

   ```bash
   aws s3tables get-table-migration \
       --migration-id {{example-migration-id}}
   ```

   The response includes the migration's state, planning and migration statistics, whether it's a start or a sync, and the location of each report after it's written. If the migration fails, the response also includes a `failureReason`. For more information, see [Troubleshooting](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-running.html#s3-tables-migrate-troubleshooting).

1. (Optional) Sync the table to copy source data that changed since the previous start or sync. Specify the migration role, the destination table ARN, and where to write the reports.

   ```bash
   aws s3tables sync-table-migration \
       --role-arn arn:aws:iam::{{111122223333}}:role/{{S3TablesMigrationRole}} \
       --table-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}/table/{{example-table-id}} \
       --migration-output '{"bucket":"arn:aws:s3:::{{amzn-s3-demo-bucket}}","prefixes":{"tableCompatibilityReport":"{{migration-reports}}","objectCompatibilityReport":"{{migration-reports}}","objectMigrationReport":"{{migration-reports}}"}}'
   ```

   A sync uses the source, migration policy, and settings that you specified when you started the migration. For more information, see [Migration policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-how-it-works.html#s3-tables-migrate-migration-policies). Each sync returns a new `migrationId`, which you monitor the same way as a start. To review the compatibility reports before a sync copies data, add `--review-migration-plan`, and then approve the sync as described in step 2.

1. Verify the destination table.

1. Complete the migration.

   ```bash
   aws s3tables complete-table-migration \
       --table-arn arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-table-bucket}}/table/{{example-table-id}}
   ```

   Completing a migration can't be undone. Completing makes the destination table read-write and turns on automatic table maintenance. After you complete the migration, you can query and write to the table with any engine that supports Apache Iceberg.

### Monitoring a migration

To track a start or sync, call `GetTableMigration` and check `state` and the planning and migration statistics. For each state, see [Migration states](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-running.html#s3-tables-migrate-states). You can also view a migration's state, statistics, and reports in the Amazon S3 console.

### Troubleshooting

When a migration fails, `failureReason` in the `GetTableMigration` response includes a code that tells you where to look:
- **A report found issues (`tableCompatibilityReport`, `objectCompatibilityReport`, `objectMigrationReport`)** – Review the report named in the code, and fix the issues that it lists.
- **Permissions or resources (`rolePermissions`, `sourcePermissions`, `destinationPermissions`, `resourceNotFound`, `reportBucketNotSupported`)** – Check the migration role's trust policy and permissions, the bucket and key policies, and the names, Regions, and requirements of the resources that you specified. The `detail` field names the resource involved.
- **The source can't be migrated (`sourceNotSupported`)** – See [Considerations and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-setting-up.html#s3-tables-migrate-considerations).
- **Internal error (`internalError`)** – Try again, and contact AWS Support if the error persists.

After you fix the cause, continue as described in [Data from failed or cancelled migrations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-running.html#s3-tables-migrate-failed-data).

### Data from failed or cancelled migrations

When a migration fails or is cancelled, the destination table keeps the data that migration already committed. To continue, call `ListTableMigrations` and check `hasValidPlan` for each earlier start or sync:
- If the destination table exists and `hasValidPlan` is `true` for an earlier start or sync, fix the cause of any failure, and then sync the table.
- If the destination table exists but `hasValidPlan` is `false` for every earlier start or sync, fix the cause of the failure, delete the destination table, and then start a new migration.
- If the destination table doesn't exist, start a new migration.

A sync migrates the objects that didn't migrate and any objects that you added, and removes the data of objects that you deleted. You can also delete the destination table at any time. Deleting it deletes the migrated data and ends the migration. To migrate the table again, start a new migration.

## Options / Props

### Migration states

Each start and sync reports its progress as a state.

| State | Description | 
| --- | --- | 
| new | S3 Tables accepted the request and are validating the source and destination. | 
| planning | The migration job is identifying and checking the source objects, and writing the compatibility reports. | 
| pendingReview | Planning is done, and the migration is waiting for you to approve or cancel it. Only when you set reviewMigrationPlan to true. | 
| queued | The migration is approved and waiting to start copying data. | 
| migrating | The migration job is copying data into the destination table and committing it. | 
| succeeded | Every planned object migrated. | 
| failed | The migration stopped because of an error. For the cause, see failureReason. | 
| cancelling | You cancelled the migration, and it's stopping. | 
| cancelled | The migration stopped because you cancelled it. | 

You can cancel a start or sync in the `new`, `planning`, `pendingReview`, `queued`, or `migrating` state.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-running.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-migrate-running.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [tables](./README.md)
- [Tables in S3 table buckets](./s3-tables-tables.md)
- [Creating an Amazon S3 table](./s3-tables-create.md)
- [Migrating tables to S3 Tables](./s3-tables-migrate.md)
- [How to migrate a table to S3 Tables](./s3-tables-migrate-how-it-works.md)
- [Data type mappings for table migration](./s3-tables-migrate-data-type-mappings.md)
- [Migration reports and statistics](./s3-tables-migrate-reports.md)
- [Setting up table migration](./s3-tables-migrate-setting-up.md)
- [Deleting an Amazon S3 table](./s3-tables-delete.md)
- [Viewing details about an Amazon S3 table](./s3-tables-table-details.md)
- [Managing table policies](./s3-tables-table-policy.md)
- [Using tags with S3 tables](./table-tagging.md)
- [Creating tables with tags](./table-create-tag.md)
- [Adding a tag to a table](./table-tag-add.md)
- [Viewing table tags](./table-tag-view.md)
- [Deleting a tag from a table](./table-tag-delete.md)
