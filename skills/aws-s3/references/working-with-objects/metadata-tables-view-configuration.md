---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-view-configuration.html
---

# Viewing metadata table configurations

## Signature / Usage

If you've created a metadata table configuration for a general purpose bucket, you can view information about the configuration, such as whether an inventory table or annotation table has been enabled, or whether journal table record expiration has been enabled. You can also view the status of your journal, inventory, and annotation tables.

You can view your metadata table configuration for a general purpose bucket by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the AWS SDKs, or the Amazon S3 REST API.

### View a metadata table configuration

#### Using the S3 console

**To view a metadata table configuration**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. Choose the general purpose bucket that contains the metadata table configuration that you want to view.

1. On the bucket's details page, choose the **Metadata** tab.

1. On the **Metadata** tab, scroll down to the **Metadata configuration** section. In the **Journal table**, **Inventory table**, and **Annotation table** sections, you can view various information for these configurations, such as their Amazon Resource Names (ARNs), the status of your tables, and whether you've enabled journal table record expiration, an inventory table, or an annotation table.

#### Using the AWS CLI

To run the following commands, you must have the AWS CLI installed and configured. If you don't have the AWS CLI installed, see [Install or update to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

Alternatively, you can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) and [Getting started with AWS CloudShell](https://docs.aws.amazon.com/cloudshell/latest/userguide/getting-started.html) in the *AWS CloudShell User Guide*.

**To view a metadata table configuration by using the AWS CLI**

To use the following example command, replace the `{{user input placeholders}}` with your own information.

1. Use the following command to view the metadata table configuration for your general purpose bucket (for example, `{{amzn-s3-demo-bucket}}`):

   ```bash
   aws s3api get-bucket-metadata-configuration \
   --bucket {{amzn-s3-demo-bucket}} \
   --region {{us-east-2}}
   ```

1. View the output of this command to see the status of your metadata table configuration. For example:

Adapted (not in the official docs): the inventory `TableStatus` value `BACKFILL_COMPLETE` is replaced with `ACTIVE`, because the `InventoryTableConfigurationResult` definition lists only `CREATING`, `BACKFILLING`, `ACTIVE`, and `FAILED`; the table bucket name in `TableBucketArn` and the three `TableArn` values is `aws-s3`, the fixed name of the AWS managed table bucket.

   ```xml
   {
       "GetBucketMetadataConfigurationResult": {
           "MetadataConfigurationResult": {
               "DestinationResult": {
                   "TableBucketType": "aws",
                   "TableBucketArn": "arn:aws:s3tables:us-east-2:111122223333:bucket/aws-s3",
                   "TableNamespace": "b_general-purpose-bucket-name"
               },
               "JournalTableConfigurationResult": {
                   "TableStatus": "ACTIVE",
                   "TableName": "journal",
                   "TableArn": "arn:aws:s3tables:us-east-2:111122223333:bucket/aws-s3/table/0f01234c-fe7a-492f-a4c7-adec3864ea85",
                   "EncryptionConfiguration": {
                       "SseAlgorithm": "AES256"
                   },
                   "RecordExpiration": {
                       "Expiration": "ENABLED",
                       "Days": 10
                   }
               },
               "InventoryTableConfigurationResult": {
                   "ConfigurationState": "ENABLED",
                   "TableStatus": "ACTIVE",
                   "TableName": "inventory",
                   "TableArn": "arn:aws:s3tables:us-east-2:111122223333:bucket/aws-s3/table/e123456-b876-4e5e-af29-bb055922ee4d",
                   "EncryptionConfiguration": {
                       "SseAlgorithm": "AES256"
                   }
               },
               "AnnotationTableConfigurationResult": {
                   "ConfigurationState": "ENABLED",
                   "TableStatus": "ACTIVE",
                   "TableName": "annotation",
                   "TableArn": "arn:aws:s3tables:us-east-2:111122223333:bucket/aws-s3/table/f234567-a890-1b2c-d345-e678901f2345",
                   "EncryptionConfiguration": {
                       "SseAlgorithm": "AES256"
                   },
                   "Role": "arn:aws:iam::111122223333:role/annotation-table-role"
               }
           }
       }
   }
   ```

#### Using the REST API

You can send REST requests to view a metadata table configuration. For more information, see [GetBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketMetadataConfiguration.html).

> [!NOTE]
> You can use the V2 `GetBucketMetadataConfiguration` API operation with V1 or V2 metadata table configurations. However, if you try to use the V1 `GetBucketMetadataTableConfiguration` API operation with V2 configurations, you will receive an HTTP `405 Method Not Allowed` error.

#### Using the AWS SDKs

You can use the AWS SDKs to view a metadata table configuration in Amazon S3. For information, see the [list of supported SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketMetadataConfiguration.html#API_GetBucketMetadataConfiguration_SeeAlso).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-view-configuration.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-view-configuration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the inventory `TableStatus` in the example output is `ACTIVE` instead of `BACKFILL_COMPLETE`, per the `InventoryTableConfigurationResult` definition in `references/api/s3/shapes-1.md` and the inventory table guide (`BACKFILLING` changes to `ACTIVE` when backfilling finishes).
- Adapted (not in the official docs): the example output's `TableBucketArn` and the three `TableArn` values use the bucket name `aws-s3` instead of the source's `aws-managed-s3-111122223333-us-east-2` (source: `"TableBucketArn": "arn:aws:s3tables:us-east-2:111122223333:bucket/aws-managed-s3-111122223333-us-east-2"`), because https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-overview.html (retrieved 2026-12-02) states that "These AWS managed table buckets are named `aws-s3`" with the ARN format `arn:aws:s3tables:{{region}}:{{account_id}}:bucket/aws-s3`, and https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-aws-managed-buckets.html (retrieved 2026-12-02) states that AWS managed table buckets have fixed names "such as `aws-s3` for S3 Metadata tables".
- Corrected from the official docs: the source says "[GetBucketMetadataTableConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketMetadataTableConfiguration.html)"; the NOTE on the same page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-view-configuration.html, retrieved 2026-12-02) states that the V2 `GetBucketMetadataConfiguration` operation works with V1 or V2 configurations while the V1 `GetBucketMetadataTableConfiguration` operation returns HTTP `405 Method Not Allowed` for V2 configurations, so the REST API link points to `GetBucketMetadataConfiguration`.
- Corrected from the official docs: the source says "API_GetBucketMetadataTableConfiguration.html#API_GetBucketMetadataTableConfiguration_SeeAlso"; for the same reason (the NOTE on https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-view-configuration.html, retrieved 2026-12-02), the SDK link points to the See Also section of `GetBucketMetadataConfiguration`.

## Related

- [working-with-objects](./README.md)
- [metadata-tables-enable-disable-annotation-tables](./metadata-tables-enable-disable-annotation-tables.md)
- [metadata-tables-delete-configuration](./metadata-tables-delete-configuration.md)
- [metadata-tables-enable-disable-inventory-tables](./metadata-tables-enable-disable-inventory-tables.md)
