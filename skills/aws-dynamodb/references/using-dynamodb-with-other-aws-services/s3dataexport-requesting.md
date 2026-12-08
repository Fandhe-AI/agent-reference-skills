---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport_Requesting.html
---

# Requesting a table export in DynamoDB

## Signature / Usage

DynamoDB table exports allow you to export table data to an Amazon S3 bucket, enabling you to perform analytics and complex queries on your data using other AWS services such as Athena, AWS Glue, Amazon SageMaker AI, Amazon EMR, and AWS Lake Formation. You can request a table export using the AWS Management Console, the AWS CLI, or the DynamoDB API.

> [!NOTE]
> Requester pays Amazon S3 buckets aren't supported.

DynamoDB supports both full export and incremental export:
- With **full exports**, you can export a full snapshot of your table from any point in time within the point-in-time recovery (PITR) window to your Amazon S3 bucket.
- With **incremental exports**, you can export data from your DynamoDB table that was changed, updated, or deleted between a specified time period, within your PITR window, to your Amazon S3 bucket.
- With **filtered export**, you can export a subset of your DynamoDB table data instead of the entire table. You can apply a filter to both full exports and incremental exports. For more information about how filtered export works, see [Filtering a table export](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Filtered.html).

### Prerequisites

**Enable PITR**

To use the export to S3 feature, you must enable PITR on your table. For details about how to enable PITR, see [Point-in-time recovery](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/PointInTimeRecovery_Howitworks.html). If you request an export for a table that doesn't have PITR enabled, your request will fail with an exception message: “An error occurred (PointInTimeRecoveryUnavailableException) when calling the `ExportTableToPointInTime` operation: Point in time recovery is not enabled for table 'my-dynamodb-table”. You can only request and export from a point in time that is within your configured PITR `RecoveryPeriodInDays`.

**Set up S3 permissions**

You can export your table data to any Amazon S3 bucket you have permission to write to. The destination bucket doesn't need to be in the same AWS Region or have the same owner as the source table owner. Your AWS Identity and Access Management (IAM) policy needs to allow you to be able to perform S3 actions (`s3:AbortMultipartUpload`, `s3:PutObject`, and `s3:PutObjectAcl`) and the DynamoDB export action (`dynamodb:ExportTableToPointInTime`). Here's an example of a sample policy that will grant your user permissions to perform exports to an S3 bucket.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowDynamoDBExportAction",
            "Effect": "Allow",
            "Action": "dynamodb:ExportTableToPointInTime",
            "Resource": "arn:aws:dynamodb:us-east-1:{{111122223333}}:table/my-table"
        },
        {
            "Sid": "AllowS3BucketWrites",
            "Effect": "Allow",
            "Action": [
                "s3:AbortMultipartUpload",
                "s3:PutObject",
                "s3:PutObjectAcl"
            ],
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket}}/*"
        }
    ]
}
```

If you need to write to an Amazon S3 bucket that is in another account or you don't have permissions to write to, the Amazon S3 bucket owner must add a bucket policy to allow you to export from DynamoDB to that bucket. Here's an example policy on the target Amazon S3 bucket.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ExampleStatement",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::123456789012:user/Dave"
            },
            "Action": [
                "s3:AbortMultipartUpload",
                "s3:PutObject",
                "s3:PutObjectAcl"
            ],
            "Resource": "arn:aws:s3:::amzn-s3-demo-bucket/*"
        }
    ]
}
```

Revoking these permissions while an export is in progress will result in partial files.

> [!NOTE]
> You must call `ExportTableToPointInTime` as a principal in the same AWS account as the source table. Although the destination bucket can belong to a different account (as described earlier), the export request itself must originate from the table's account. A request made from a different account fails with a `ValidationException`: "This action is only supported by accounts that match the resource owner's account." To export a table that is owned by another account, assume an IAM role in the table's account and make the export request with that role's credentials. When that role writes to a bucket in a different account, include the bucket owner and grant the role write access in the bucket policy as described above.

> [!NOTE]
> If the table or bucket you're exporting to is encrypted with customer managed keys, that KMS key's policies must give DynamoDB permission to use it. This permission is given through the IAM User/Role that triggers the export job. For more information on encryption including best practices, see [How DynamoDB uses AWS KMS](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/encryption.howitworks.html) and [Using a custom KMS key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/encryption.howitworks.html#managed-key-customer-managed).

### Requesting an export using the AWS Management Console

The following example demonstrates how to use the DynamoDB console to export an existing table named `MusicCollection`.

> [!NOTE]
> This procedure assumes that you have enabled point-in-time recovery. To enable it for the `MusicCollection` table, on the table's **Overview** tab, in the **Table details** section, choose **Enable** for **Point-in-time recovery**.

**To request a table export**

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, choose **Exports to S3**.

1. Select the **Export to S3** button.

1. Choose a source table and destination S3 bucket. If the destination bucket is owned by your account, you can use the **Browse S3** button to find it. Otherwise, enter the URL of the bucket using the `s3://bucketname/prefix format.` the **prefix** is an optional folder to help keep your destination bucket organized.

1. Choose **Full export** or **Incremental export**. A **full export** outputs the full table snapshot of your table as it was at the point in time you specify. An **incremental export** outputs the changes made to your table during the specified export period. Your output is compacted so it only contains the final state of the item from the export period. The item will only appear once in the export even if it has multiple updates within the same export period.

   *Full export*

   1. Select the point in time you want to export the full table snapshot from. This can be any point in time within the PITR window. Alternatively, you can select **Current time** to export the latest snapshot.

   1. For **Exported file format**, choose between **DynamoDB JSON** and **Amazon Ion**. By default, your table will be exported in DynamoDB JSON format from the latest restorable time in the point in time recovery window and encrypted using an Amazon S3 key (SSE-S3). You can change these export settings if necessary.

   > [!NOTE]
   > If you choose to encrypt your export using a key protected by AWS Key Management Service (AWS KMS), the key must be in the same Region as the destination S3 bucket.

   *Incremental export*

   1. Select the **Export period** you want to export the incremental data for. Pick a start time within the PITR window. The export period duration must be at least 15 minutes and be no longer than 24 hours. The export period's start time is inclusive and the end time is exclusive.

   1. Choose between **Absolute mode** or **Relative mode**.

      1. **Absolute mode** will export incremental data for the time period you specify.

      1. **Relative mode** will export incremental data for an export period that is relative to your export job submission time.

   1. For **Exported file format**, choose between **DynamoDB JSON** and **Amazon Ion**. By default, your table will be exported in DynamoDB JSON format from the latest restorable time in the point in time recovery window and encrypted using an Amazon S3 key (SSE-S3). You can change these export settings if necessary.

   > [!NOTE]
   > If you choose to encrypt your export using a key protected by AWS Key Management Service (AWS KMS), the key must be in the same Region as the destination S3 bucket.

   1. For **Export view type**, select either **New and old images** or **New images only**. New image provides the latest state of the item. Old image provides the state of the item right before the specified “start date and time”. The default setting is **New and old images**. For more information on new images and old images, see [Incremental export output](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Output.html#incremental-export-output).

1. (Optional) To export only a subset of your table data, specify a filter for the export. You can provide a filter expression for any attributes, a key condition expression to select items by their partition key value, and a projection expression to choose which attributes to include in the output. For more information about how these expressions work and how they affect the data processed, see [Filtering a table export](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Filtered.html).

1. Choose **Export** to begin.

Exported data isn't transactionally consistent. Your transaction operations can be torn between two export outputs. A subset of items can be modified by a transaction operation reflected in the export, while another subset of modifications in the same transaction isn't reflected in the same export request. However, exports are eventually consistent. If a transaction is torn during an export, you'll have the remaining transaction in your next contiguous export, without duplicates. The time periods used for exports are based on an internal system clock and can vary by one minute of your application’s local clock.

### Getting details about past exports in the AWS Management Console

You can find information about export tasks you've run in the past by choosing the **Exports to S3** section in the navigation sidebar. This section contains a list of all exports you've created in the past 90 days. Select the ARN of a task listed in the **Exports** tab to retrieve information about that export, including any advanced configuration settings you chose. Note that although export task metadata expires after 90 days and jobs older than that are no longer found in this list, the objects in your S3 bucket remain as long as their bucket policies allow. DynamoDB never deletes any of the objects it creates in your S3 bucket during an export.

### Requesting an export using the AWS CLI and AWS SDKs

The following examples show how to export an existing table to an S3 bucket.

> [!NOTE]
> This procedure assumes that you have enabled point-in-time recovery. To enable it for the `MusicCollection` table, run the following command.

```
aws dynamodb update-continuous-backups \
    --table-name MusicCollection \
    --point-in-time-recovery-specification PointInTimeRecoveryEnabled=True
```

**Full export**

#### AWS CLI

> [!NOTE]
> If requesting a cross-account table export, make sure to include the `--s3-bucket-owner` option.

Adapted (not in the official docs): replaced the 10-digit `--s3-bucket-owner` value of the source with the 12-digit placeholder account ID `111122223333`.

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

#### Python

```python
import boto3
from datetime import datetime

client = boto3.client('dynamodb')

client.export_table_to_point_in_time(
    TableArn='arn:aws:dynamodb:us-east-1:111122223333:table/TABLE',
    ExportTime=datetime(2023, 9, 20, 12, 0, 0),
    S3Bucket='bucket',
    S3Prefix='prefix',
    S3SseAlgorithm='AES256',
    ExportFormat='DYNAMODB_JSON'
)
```

#### JavaScript

```javascript
import { DynamoDBClient, ExportTableToPointInTimeCommand } from "@aws-sdk/client-dynamodb";

const client = new DynamoDBClient();

await client.send(new ExportTableToPointInTimeCommand({
    TableArn: "arn:aws:dynamodb:us-east-1:111122223333:table/TABLE",
    ExportTime: new Date("2023-09-20T12:00:00Z"),
    S3Bucket: "bucket",
    S3Prefix: "prefix",
    S3SseAlgorithm: "AES256",
    ExportFormat: "DYNAMODB_JSON"
}));
```

**Incremental export**

#### AWS CLI

```
aws dynamodb export-table-to-point-in-time \
  --table-arn arn:aws:dynamodb:REGION:ACCOUNT:table/TABLENAME \
  --s3-bucket BUCKET --s3-prefix PREFIX \
  --incremental-export-specification ExportFromTime=1693569600,ExportToTime=1693656000,ExportViewType=NEW_AND_OLD_IMAGES \
  --export-type INCREMENTAL_EXPORT
```

#### Python

```python
import boto3
from datetime import datetime

client = boto3.client('dynamodb')

client.export_table_to_point_in_time(
    TableArn='arn:aws:dynamodb:us-east-1:111122223333:table/TABLE',
    IncrementalExportSpecification={
      'ExportFromTime': datetime(2023, 9, 20, 12, 0, 0),
      'ExportToTime': datetime(2023, 9, 20, 13, 0, 0),
      'ExportViewType': 'NEW_AND_OLD_IMAGES'
    },
    ExportType='INCREMENTAL_EXPORT',
    S3Bucket='bucket',
    S3Prefix='prefix',
    S3SseAlgorithm='AES256',
    ExportFormat='DYNAMODB_JSON'
)
```

#### JavaScript

```javascript
import { DynamoDBClient, ExportTableToPointInTimeCommand } from "@aws-sdk/client-dynamodb";

const client = new DynamoDBClient();

await client.send(new ExportTableToPointInTimeCommand({
    TableArn: "arn:aws:dynamodb:us-east-1:111122223333:table/TABLE",
    ExportType: "INCREMENTAL_EXPORT",
    IncrementalExportSpecification: {
        ExportFromTime: new Date("2023-09-20T12:00:00Z"),
        ExportToTime: new Date("2023-09-20T13:00:00Z"),
        ExportViewType: "NEW_AND_OLD_IMAGES"
    },
    S3Bucket: "bucket",
    S3Prefix: "prefix",
    S3SseAlgorithm: "AES256",
    ExportFormat: "DYNAMODB_JSON"
}));
```

**Filtered export**

The following examples export a subset of a table by including a `FilterSpecification` on the export request. Each example uses a key condition expression to select a single partition key value, a filter expression to match a non-key attribute, and a projection expression to choose the attributes in the output. You can apply a `FilterSpecification` to a full export or an incremental export. An expression can be up to 4 KB in size, an attribute name can be up to 250 bytes, an attribute value can be up to 2 MB, and an expression can contain at most 300 operators. When you provide a key condition expression, the partition key can't also appear in the filter expression. For more information, see [Filtering a table export](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Filtered.html).

#### AWS CLI

```
aws dynamodb export-table-to-point-in-time \
  --table-arn arn:aws:dynamodb:us-east-1:111122223333:table/MusicCollection \
  --s3-bucket ddb-export-musiccollection-9012345678 \
  --s3-prefix 2020-Nov \
  --export-format DYNAMODB_JSON \
  --export-time 1604632434 \
  --s3-sse-algorithm AES256 \
  --filter-specification '{
    "KeyConditionExpression": "customer_id = :cid",
    "FilterExpression": "#tier = :premium",
    "ProjectionExpression": "customer_id, #tier",
    "ExpressionAttributeNames": {"#tier": "tier"},
    "ExpressionAttributeValues": {":cid": {"S": "cust-123"}, ":premium": {"S": "premium"}}
  }'
```

#### Python

```python
import boto3
from datetime import datetime

client = boto3.client('dynamodb')

client.export_table_to_point_in_time(
    TableArn='arn:aws:dynamodb:us-east-1:111122223333:table/TABLE',
    ExportTime=datetime(2023, 9, 20, 12, 0, 0),
    S3Bucket='bucket',
    S3Prefix='prefix',
    S3SseAlgorithm='AES256',
    ExportFormat='DYNAMODB_JSON',
    FilterSpecification={
        'KeyConditionExpression': 'customer_id = :cid',
        'FilterExpression': '#tier = :premium',
        'ProjectionExpression': 'customer_id, #tier',
        'ExpressionAttributeNames': {'#tier': 'tier'},
        'ExpressionAttributeValues': {
            ':cid': {'S': 'cust-123'},
            ':premium': {'S': 'premium'}
        }
    }
)
```

#### JavaScript

```javascript
import { DynamoDBClient, ExportTableToPointInTimeCommand } from "@aws-sdk/client-dynamodb";

const client = new DynamoDBClient();

await client.send(new ExportTableToPointInTimeCommand({
    TableArn: "arn:aws:dynamodb:us-east-1:111122223333:table/TABLE",
    ExportTime: new Date("2023-09-20T12:00:00Z"),
    S3Bucket: "bucket",
    S3Prefix: "prefix",
    S3SseAlgorithm: "AES256",
    ExportFormat: "DYNAMODB_JSON",
    FilterSpecification: {
        KeyConditionExpression: "customer_id = :cid",
        FilterExpression: "#tier = :premium",
        ProjectionExpression: "customer_id, #tier",
        ExpressionAttributeNames: { "#tier": "tier" },
        ExpressionAttributeValues: {
            ":cid": { S: "cust-123" },
            ":premium": { S: "premium" }
        }
    }
}));
```

> [!NOTE]
> DynamoDB validates your expressions before a filtered export starts. If you provide a `FilterSpecification` without any expression, or if an expression is invalid, the request fails with a `ValidationException`. The `DescribeExport` operation returns the `FilterSpecification` that you applied to an export. The `ListExports` operation is unchanged, and filtering doesn't introduce a new export type. The export type (`FULL_EXPORT` or `INCREMENTAL_EXPORT`) still determines when data is exported. The filter determines what data is exported.

> [!NOTE]
> If you choose to encrypt your export using a key protected by AWS Key Management Service (AWS KMS), the key must be in the same Region as the destination S3 bucket.

### Getting details about past exports using the AWS CLI and AWS SDKs

You can find information about export requests you've run in the past by using the `list-exports` command. This command returns a list of all exports you've created in the past 90 days. Note that although export task metadata expires after 90 days and jobs older than that are no longer returned by the `list-exports` command, the objects in your S3 bucket remain as long as their bucket policies allow. DynamoDB never deletes any of the objects it creates in your S3 bucket during an export.

Exports have a status of `IN_PROGRESS` until they either succeed or fail. If they succeed, the status changes to `COMPLETED`. If they fail, the status changes to `FAILED` with a `FailureCode` and `FailureMessage`.

**List exports**

#### AWS CLI

```
aws dynamodb list-exports \
    --table-arn arn:aws:dynamodb:us-east-1:111122223333:table/ProductCatalog
```

#### Python

```python
import boto3

client = boto3.client('dynamodb')

print(
  client.list_exports(
     TableArn='arn:aws:dynamodb:us-east-1:111122223333:table/TABLE',
  )
)
```

#### JavaScript

```javascript
import { DynamoDBClient, ListExportsCommand } from "@aws-sdk/client-dynamodb";

const client = new DynamoDBClient();

const response = await client.send(new ListExportsCommand({
    TableArn: "arn:aws:dynamodb:us-east-1:111122223333:table/TABLE"
}));

console.log(response.ExportSummaries);
```

**Describe export**

#### AWS CLI

```
aws dynamodb describe-export \
    --export-arn arn:aws:dynamodb:us-east-1:111122223333:table/ProductCatalog/export/01695353076000-a1b2c3d4
```

#### Python

```python
import boto3

client = boto3.client('dynamodb')

print(
  client.describe_export(
     ExportArn='arn:aws:dynamodb:us-east-1:111122223333:table/TABLE/export/01695353076000-06e2188f',
  )['ExportDescription']
)
```

#### JavaScript

```javascript
import { DynamoDBClient, DescribeExportCommand } from "@aws-sdk/client-dynamodb";

const client = new DynamoDBClient();

const response = await client.send(new DescribeExportCommand({
    ExportArn: "arn:aws:dynamodb:us-east-1:111122223333:table/TABLE/export/01695353076000-06e2188f"
}));

console.log(response.ExportDescription);
```

### DynamoDB data export to Amazon S3: how it works

DynamoDB export to S3 is a fully managed solution for exporting your DynamoDB data to an Amazon S3 bucket at scale. Using DynamoDB export to S3, you can export data from an Amazon DynamoDB table from any time within your [point-in-time recovery (PITR)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html) window to an Amazon S3 bucket. You need to enable PITR on your table to use the export functionality. This feature enables you to perform analytics and complex queries on your data using other AWS services such as Athena, AWS Glue, Amazon SageMaker AI, Amazon EMR, and AWS Lake Formation.

DynamoDB export to S3 allows you to export both full and incremental data from your DynamoDB table. You can also run a filtered export with both full exports and incremental exports to get only a subset of your table data instead of the entire table. For more information, see [Filtering a table export](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Filtered.html). Exports are asynchronous, they don't consume [read capacity units (RCUs)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html) and have no impact on table performance and availability. The export file formats supported are DynamoDB JSON and Amazon Ion formats. You can also export data to an S3 bucket owned by another AWS account and to a different AWS region. Your data is always encrypted end-to-end.

> [!NOTE]
> No service-level agreement (SLA) guarantees export completion times, and these times can vary. An export's duration depends on factors such as the size of the table or data being exported, how the data is distributed across the table, and other exports that are in progress. For this reason, avoid building workflows that depend on an export completing within a fixed amount of time.

DynamoDB full exports are charged based on the size of the DynamoDB table (table data and local secondary indexes) at the point in time for which the export is done. DynamoDB incremental exports are charged based on the size of data processed from your continuous backups for the time period being exported. Incremental export has a minimum charge of 10MB. A filtered export is charged at the same rate, with no additional charge for filtering. When a filtered export uses a key condition to select a single partition key value, the export reads less data, and you are charged only for that matched data, subject to a 10 MB minimum per export. Additional charges apply for storing exported data in Amazon S3 and for `PUT` requests made against your Amazon S3 bucket. For more information about these charges, see [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/) and [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

For specifics on service quotas, see [Table export to Amazon S3](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html#limits-table-export).

### Filtering a table export

Instead of exporting an entire table, you can export only the items and attributes that you need. DynamoDB exports only the data that matches the expressions you provide. Filtered export works with both full exports and incremental exports.

For an incremental export, DynamoDB evaluates the filter against the latest image of each changed item. For a deleted item, DynamoDB evaluates the filter against the old image of the item, because the new image doesn't exist.

You control what a filtered export returns with three types of expressions. You can provide one of them or combine them in a single export request:
- A **key condition expression** selects items by their primary key, using the same syntax and rules as a DynamoDB `Query` key condition expression. A key condition expression specifies a single partition key value with an equality comparison, and an optional condition on the sort key. It can't reference non-key attributes, and it can't specify more than one partition key value. Because a key condition expression limits the export to a single partition key value, it reduces the amount of data that DynamoDB reads for the export. For more information, see [Key condition expressions for the Query operation in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.KeyConditionExpressions.html).
- A **filter expression** can apply conditions to both key and non-key attributes, using the same syntax and rules as a filter expression in a `Scan` operation. Filter expressions support comparisons such as equals, not equals, and `OR`, along with the `contains`, `IN`, `begins_with`, `BETWEEN`, `attribute_exists`, and `size` functions. DynamoDB applies a filter expression after it reads the data, so the filter doesn't reduce the amount of data that DynamoDB processes for the export. For more information about filter expressions and their syntax, see [Syntax for filter and condition expressions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html#Expressions.OperatorsAndFunctions.Syntax).
- A **projection expression** identifies the specific attributes that you want in the export output, using the same syntax and rules as a projection expression in other DynamoDB operations. For more information, see [Using projection expressions in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ProjectionExpressions.html).

> [!NOTE]
> Whether a key attribute can appear in the filter expression depends on whether you also provide a key condition expression. If you provide a key condition expression, the key attribute can't also appear in the filter expression. If you provide only a filter expression, key attributes can appear in the filter expression.

Each expression is subject to the following limits:
- An expression can be up to 4 KB in size.
- Attribute names can be up to 250 bytes.
- Attribute values can be up to 2 MB.
- An expression can contain at most 300 operators.

## Notes

- Corrected from the official docs: the source says "Exports have a status of `PENDING` until they either succeed or fail. If they succeed, the status changes to `COMPLETED`. If they fail, the status changes to `FAILED` with a `failure_message` and `failure_reason`"; the DynamoDB API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dynamodb/service/2012-08-10/dynamodb-2012-08-10.json, retrieved 2026-12-09) defines the `ExportStatus` values `IN_PROGRESS`, `COMPLETED` and `FAILED` (no `PENDING`) and the failure fields `FailureCode` and `FailureMessage` of `ExportDescription`.
- Adapted from the official docs: in the cross-account CLI example, the source's 10-digit `--s3-bucket-owner` value `9012345678` is replaced with the 12-digit placeholder account ID `111122223333`.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport_Requesting.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport_Requesting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: .NET, Go, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.HowItWorks.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.HowItWorks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "DynamoDB data export to Amazon S3: how it works" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Filtered.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/S3DataExport.Filtered.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Filtering a table export" (decision 2026-12-02).
- Omitted: the "Topics" link list of the source page (the category README and the Related list cover the pages).
- The bucket policy example uses `123456789012` (user `Dave`) as the page's own placeholder principal and `amzn-s3-demo-bucket` as the placeholder bucket; `{{...}}` values are placeholders of the source page and are kept as written.
- The sample ARNs in the SDK and AWS CLI examples use `111122223333` as the page's own placeholder account ID.
- Trailing whitespace at line ends in the source code blocks is removed.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "**incremental export **outputs"; the space just inside the closing emphasis marker was moved outside it (MD037).
<!-- markdownlint-enable MD037 -->

## Related

- [using-dynamodb-with-other-aws-services](./README.md)
- [s3dataexport-output](./s3dataexport-output.md)
- [s3dataimport-howitworks](./s3dataimport-howitworks.md)
- [pointintimerecovery-howitworks](../backup-and-restore/pointintimerecovery-howitworks.md)
- [servicequotasrevised](../overview/servicequotasrevised.md)
