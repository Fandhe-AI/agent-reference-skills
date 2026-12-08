---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts-s3.html
---

# Migrate a table using export to S3 and import from S3

## Signature / Usage

**Prerequisites**
- You must enable Point-in-Time Recovery (PITR) for your table in order to perform the export to S3. For more information, see [Enable point-in-time recovery in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery_Howitworks.html).
- Valid IAM permissions to perform the export. For more information, see [Requesting a table export in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport_Requesting.html).
- Valid IAM permissions sufficient to perform the import. For more information, see [Requesting a table import in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Requesting.html).

**Pricing information**

AWS charges for PITR (based on the size of the table and how long PITR is enabled for). If you don't need PITR except for the export, you can turn it off after the export concludes. AWS also charges for requests made against S3, for storing the exported data in S3 and for importing (based on the uncompressed size of the imported data).

For more information about DynamoDB pricing, see [DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/).

> [!NOTE]
> There are limits on the size and number of objects when importing from S3 to DynamoDB. For more information, see [Import quotas](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataImport.Validation.html#S3DataImport.Validation.limits).

### Requesting a table export to Amazon S3

1. Sign in to the AWS Management Console and open the DynamoDB console.

1. In the navigation pane on the left side of the console, choose **Exports to S3**.

1. Choose a source table and destination S3 bucket. Enter the URL of the destination account bucket using the `s3://bucketname/prefix` format. `/prefix` is an optional folder to help keep your destination bucket organized.

1. Choose **Full export**. A full export outputs the full table snapshot of your table, at the point in time you specify.

   1. Select **Current time** to export the latest full table snapshot.

   1. For **Exported file format**, choose between DynamoDB JSON and Amazon Ion. The default option is DynamoDB JSON.

1. Choose **Export** to begin the export.

1. Small table exports should complete in a few minutes, but tables in the terabyte range can take more than an hour.

### Requesting a table import from Amazon S3

1. Sign in to the AWS Management Console and open the DynamoDB console.

1. In the navigation pane on the left side of the console, choose **Import from S3**.

1. On the page that appears, select **Import from S3**.

1. Enter the Amazon S3 source URL. You can also find it by using the **Browse S3** button. The expected path is of the format `s3://bucket/prefix/AWSDynamoDB/<XXXXXXXX-XXXXXX>/data/`.

1. Specify if you are the S3 bucket owner.

1. Under **Import file compression**, select **GZIP** to match the export.

1. Under **Import file format**, select **DynamoDB JSON** to match the export.

1. Select **Next**. For **Specify table details**, choose the options for the new table that will be created to store your data.

1. Select **Next**. For **Configure table settings**, customize any additional table settings if applicable.

1. Select **Next** again to review your import options, then choose **Import** to begin the import task. You see your new table listed under **Imports from S3** with the status **Importing**. You cannot access your table during this time. Small imports should complete in a few minutes, but tables in the terabyte range can take more than an hour.

1. After the import completes, the status shows as **Active**, and you can start using the table.

### Keeping tables in sync during migration

If you can pause write operations on the source table for the duration of the migration, then the source and output should match up exactly after the migration. If you can't pause write operations, the target table would normally be a bit behind the source after the migration. To catch up the source table, you can use streaming (DynamoDB Streams or Kinesis Data Streams for DynamoDB) to replay the writes that happened in the source table since the backup or export. 

You should start reading the stream records prior to the timestamp when you exported the source table to S3. For example, if the export to S3 occurred at 2:00 PM and the import to the target table was concluded at 11:00 PM, you should initiate the DynamoDB stream reading at 1:58 PM. The streaming options for change data capture table summarizes the features of each streaming model.

Using DynamoDB Streams with Lambda offers a streamlined approach for synchronizing data between the source and target DynamoDB tables. You can use a Lambda function to replay each write in the target table.

> [!NOTE]
> Items are kept in the DynamoDB Streams for 24 hours, so you should plan to complete your backup and restore or export and import within that window.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport_Requesting.html

Adapted (not in the official docs): the `--s3-bucket-owner` value `9012345678` (10 digits) is replaced with the 12-digit example account ID `111122223333`.

```
aws dynamodb export-table-to-point-in-time \
  --table-arn arn:aws:dynamodb:us-west-2:111122223333:table/MusicCollection \
  --s3-bucket ddb-export-musiccollection-9012345678 \
  --s3-prefix 2020-Nov \
  --export-format DYNAMODB_JSON \
  --export-time 1604632434 \
  --s3-bucket-owner 111122223333 \
  --s3-sse-algorithm AES256
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts-s3.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport_Requesting.html (retrieved 2026-12-02): the page migrates a table with an export to Amazon S3, and the donor snippet requests that export with the AWS CLI.
- Adapted (not in the official docs): the donor example passes `--s3-bucket-owner 9012345678` (10 digits); the DynamoDB API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json, commit `5f67801`, 2026-11-30) gives `S3BucketOwner` the pattern `^[0-9]{12}$`. The value is replaced with `111122223333`, the account ID used in the table ARN of the same example.

## Related

- [bp-migrating-table-between-accounts-backup](./bp-migrating-table-between-accounts-backup.md)
- [best-practices](./README.md)
