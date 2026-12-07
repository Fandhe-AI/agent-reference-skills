---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-firehose.html
---

# Streaming data to tables with Amazon Data Firehose

## Signature / Usage

Amazon Data Firehose is a fully managed service for delivering real-time [streaming data](https://aws.amazon.com/streaming-data/) to destinations such as Amazon S3, Amazon Redshift, Amazon OpenSearch Service, Splunk, Apache Iceberg tables, and custom HTTP endpoints or HTTP endpoints owned by supported third-party service providers. With Amazon Data Firehose, you don't need to write applications or manage resources. You configure your data producers to send data to Firehose, and it automatically delivers the data to the destination that you specified. You can also configure Firehose to transform your data before delivering it. To learn more about Amazon Data Firehose, see [What is Amazon Data Firehose?](https://docs.aws.amazon.com/firehose/latest/dev/what-is-this-service.html)

Complete these steps to set up Firehose streaming to tables in S3 table buckets:

1. [Integrate your table buckets with AWS analytics services](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aws.html). 

1. Configure Firehose to deliver data into your S3 tables. To do so, you [create an AWS Identity and Access Management (IAM) service role that allows Firehose to access your tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-firehose.html#firehose-role-s3tables).

1. Grant the Firehose service role explicit permissions to your table or table's namespace. For more information, see [Grant necessary permissions](https://docs.aws.amazon.com/firehose/latest/dev/apache-iceberg-prereq.html#s3-tables-prerequisites).

1. [Create a Firehose stream that routes data to your table.](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-firehose.html#firehose-stream-tables)

### Creating a role for Firehose to use S3 tables as a destination

Firehose needs an IAM [service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html) with specific permissions to access AWS Glue tables and write data to S3 tables. You need this provide this IAM role when you create a Firehose stream.

1. Open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the left navigation pane, choose **Policies**

1. Choose **Create a policy**, and choose **JSON** in policy editor.

1. Add the following inline policy that grants permissions to all databases and tables in your data catalog. If you want, you can give permissions only to specific tables and databases. To use this policy, replace the `{{user input placeholders}}` with your own information.

   *JSON*

   Adapted (not in the official docs): the `kms:EncryptionContext:aws:s3:arn` condition uses the bucket ARN (not an object prefix), so it also matches when S3 Bucket Keys are enabled on the error delivery bucket.

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Sid": "S3TableAccessViaGlueFederation",
               "Effect": "Allow",
               "Action": [
                   "glue:GetTable",
                   "glue:GetDatabase",
                   "glue:UpdateTable"
               ],
               "Resource": [
                   "arn:aws:glue:{{us-east-1}}:{{111122223333}}:catalog/s3tablescatalog/*",
                   "arn:aws:glue:{{us-east-1}}:{{111122223333}}:catalog/s3tablescatalog",
                   "arn:aws:glue:{{us-east-1}}:{{111122223333}}:catalog",
                   "arn:aws:glue:{{us-east-1}}:{{111122223333}}:database/*",
                   "arn:aws:glue:{{us-east-1}}:{{111122223333}}:table/*/*"
               ]
           },
           {
               "Sid": "S3DeliveryErrorBucketPermission",
               "Effect": "Allow",
               "Action": [
                   "s3:AbortMultipartUpload",
                   "s3:GetBucketLocation",
                   "s3:GetObject",
                   "s3:ListBucket",
                   "s3:ListBucketMultipartUploads",
                   "s3:PutObject"
               ],
               "Resource": [
                   "arn:aws:s3:::{{error delivery bucket}}",
                   "arn:aws:s3:::{{error delivery bucket}}/*"
               ]
           },
           {
               "Sid": "RequiredWhenUsingKinesisDataStreamsAsSource",
               "Effect": "Allow",
               "Action": [
                   "kinesis:DescribeStream",
                   "kinesis:GetShardIterator",
                   "kinesis:GetRecords",
                   "kinesis:ListShards"
               ],
               "Resource": "arn:aws:kinesis:{{us-east-1}}:{{111122223333}}:stream/{{stream-name}}"
           },
           {
               "Sid": "RequiredWhenDoingMetadataReadsANDDataAndMetadataWriteViaLakeformation",
               "Effect": "Allow",
               "Action": [
                   "lakeformation:GetDataAccess"
               ],
               "Resource": "*"
           },
           {
               "Sid": "RequiredWhenUsingKMSEncryptionForS3ErrorBucketDelivery",
               "Effect": "Allow",
               "Action": [
                   "kms:Decrypt",
                   "kms:GenerateDataKey"
               ],
               "Resource": [
                   "arn:aws:kms:{{us-east-1}}:{{111122223333}}:key/{{KMS-key-id}}"
               ],
               "Condition": {
                   "StringEquals": {
                       "kms:ViaService": "s3.{{us-east-1}}.amazonaws.com"
                   },
                   "StringLike": {
                       "kms:EncryptionContext:aws:s3:arn": "arn:aws:s3:::{{error delivery bucket}}"
                   }
               }
           },
           {
               "Sid": "LoggingInCloudWatch",
               "Effect": "Allow",
               "Action": [
                   "logs:PutLogEvents"
               ],
               "Resource": [
                   "arn:aws:logs:{{us-east-1}}:{{111122223333}}:log-group:{{log-group-name}}:log-stream:{{log-stream-name}}"
               ]
           },
           {
               "Sid": "RequiredWhenAttachingLambdaToFirehose",
               "Effect": "Allow",
               "Action": [
                   "lambda:InvokeFunction",
                   "lambda:GetFunctionConfiguration"
               ],
               "Resource": [
                   "arn:aws:lambda:{{us-east-1}}:{{111122223333}}:function:{{function-name}}:{{function-version}}"
               ]
           }
       ]
   }
   ```

   This policy has a statements that allow access to Kinesis Data Streams, invoking Lambda functions and access to AWS KMS keys. If you don't use any of these resources, you can remove the respective statements.

   If error logging is enabled, Firehose also sends data delivery errors to your CloudWatch log group and streams. For this, you must configure log group and log stream names. For log group and log stream names, see [Monitor Amazon Data Firehose Using CloudWatch Logs](https://docs.aws.amazon.com/firehose/latest/dev/controlling-access.html#using-iam-iceberg).

1. After you create the policy, create an IAM role with **AWS service** as the **Trusted entity type**.

1. For **Service or use case**, choose **Kinesis**. For **Use case** choose **Kinesis Firehose**.

1. Choose **Next**, and then select the policy you created earlier.

1. Give your role a name. Review your role details, and choose **Create role**. The role will have the following trust policy.

   *JSON*

   ```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "sts:AssumeRole"
               ],
               "Principal": {
                   "Service": [
                       "firehose.amazonaws.com"
                   ]
               }
           }
       ]
   }
   ```

### Creating a Firehose stream to S3 tables

The following procedure shows how to create a Firehose stream to deliver data to S3 tables using the console. The following prerequisites are required to set up a Firehose stream to S3 tables.

**Prerequisites**
- [Integrate your table buckets with AWS analytics services](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-aws.html).
  - [Create a namespace](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-namespace-create.html).
  - [Create a table](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-create.html).
- Create the [Role for Firehose to access S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-firehose.html#firehose-role-s3tables).
- [Grant necessary permissions](https://docs.aws.amazon.com/firehose/latest/dev/apache-iceberg-prereq.html#s3-tables-prerequisites) to the Firehose service role you created to access tables.

To provide routing information to Firehose when you configure a stream, you use your namespace as the database name and the name of a table in that namespace. You can use these values in the Unique key section of a Firehose stream configuration to route data to a single table. You can also use this values to route to a table using JSON Query expressions. For more information, see [Route incoming records to a single Iceberg table](https://docs.aws.amazon.com/firehose/latest/dev/apache-iceberg-format-input-record.html). 

**To set up a Firehose stream to S3 tables (Console)**

1. Open the Firehose console at [https://console.aws.amazon.com/firehose/](https://console.aws.amazon.com/firehose/).

1. Choose **Create Firehose stream**.

1. For **Source**, choose one of the following sources:
   - Amazon Kinesis Data Streams
   - Amazon MSK
   - Direct PUT

1. For **Destination**, choose **Apache Iceberg Tables**.

1. Enter a **Firehose stream name**.

1. Configure your **Source settings**.

1. For **Destination settings**, choose **Current account** to stream to tables in your account or **Cross-account** for tables in another account.
   - For tables in the **Current account**, select your S3 Tables catalog from the **Catalog** dropdown.
   - For tables in a **Cross-account**, enter the **Catalog ARN** of the catalog you want to stream to in another account.

1. Configure database and table names using **Unique Key configuration**, JSONQuery expressions, or in a Lambda function. For more information, refer to [Route incoming records to a single Iceberg table](https://docs.aws.amazon.com/firehose/latest/dev/apache-iceberg-format-input-record.html) and [Route incoming records to different Iceberg tables](https://docs.aws.amazon.com/firehose/latest/dev/apache-iceberg-format-input-record-different.html) in the *Amazon Data Firehose Developer Guide*.

1. Under **Backup settings**, specify a **S3 backup bucket**.

1. For **Existing IAM roles** under **Advanced settings**, select the IAM role you created for Firehose.

1. Choose **Create Firehose stream**.

For more information about the other settings that you can configure for a stream, see [Set up the Firehose stream](https://docs.aws.amazon.com/firehose/latest/dev/apache-iceberg-stream.html) in the *Amazon Data Firehose Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-firehose.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-integrating-firehose.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The inline policy example allows `lakeformation:GetDataAccess` on `"Resource": "*"`; this is intentionally broad and must be narrowed for real use.
- Adapted from the official docs: the KMS encryption context condition uses the bucket ARN. With S3 Bucket Keys enabled the encryption context is the bucket ARN, so the official object-prefix condition (`arn:aws:s3:::<bucket>/prefix*`) is only valid when Bucket Keys are disabled. Restrict the delivery destination with S3 permissions instead.

## Related

- [accessing-tables](./README.md)
- [Accessing table data](./s3-tables-access.md)
- [Amazon S3 Tables integration with AWS analytics services overview](./s3-tables-integration-overview.md)
- [Integrating Amazon S3 Tables with AWS analytics services](./s3-tables-integrating-aws.md)
- [Accessing Amazon S3 tables using the AWS Glue Iceberg REST endpoint](./s3-tables-integrating-glue-endpoint.md)
- [Accessing tables using the Amazon S3 Tables Iceberg REST endpoint](./s3-tables-integrating-open-source.md)
- [Accessing Amazon S3 tables with the Amazon S3 Tables Catalog for Apache Iceberg](./s3-tables-client-catalog.md)
- [Querying Amazon S3 tables with Athena](./s3-tables-integrating-athena.md)
- [Accessing Amazon S3 tables with Amazon EMR](./s3-tables-integrating-emr.md)
- [Visualizing table data with Quick](./s3-tables-integrating-quicksight.md)
- [Running ETL jobs on Amazon S3 tables with AWS Glue](./s3-tables-integrating-glue.md)
- [Getting started querying S3 Tables with Amazon SageMaker Unified Studio](./s3-tables-integrating-sagemaker.md)
- [Streaming tables with Amazon MSK](./s3-tables-streaming-msk.md)
