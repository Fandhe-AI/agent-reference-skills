---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-delete-configuration.html
---

# Deleting metadata table configurations

## Signature / Usage

If you want to stop updating the metadata table configuration for an Amazon S3 general purpose bucket, you can delete the metadata table configuration that's attached to your bucket. Deleting a metadata table configuration deletes only the configuration. The AWS managed table bucket and your metadata tables still exist, even if you delete the metadata table configuration. However, the metadata tables will no longer be updated.

> [!NOTE]
> If you delete your metadata table configuration and want to re-create a configuration for the same general purpose bucket, you must first manually delete the old journal, inventory, and annotation tables from your AWS managed table bucket. Otherwise, creating the new metadata table configuration fails because those tables already exist. To delete your metadata tables, see [Deleting metadata tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-delete-table.html).

To delete your metadata tables, see [Delete a metadata table](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-delete-table.html#delete-metadata-table-procedure). To delete your table bucket, see [Deleting table buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-buckets-delete.html) and [DeleteTableBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_s3TableBuckets_DeleteTableBucket.html) in the *Amazon S3 API Reference*.

You can delete a metadata table configuration by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the AWS SDKs, or the Amazon S3 REST API.

### Delete a metadata table configuration

#### Using the S3 console

**To delete a metadata table configuration**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. Choose the general purpose bucket that you want to remove a metadata table configuration from.

1. On the bucket's details page, choose the **Metadata** tab.

1. On the **Metadata** tab, choose **Delete**.

1. In the **Delete metadata configuration** dialog box, enter **confirm** to confirm that you want to delete the configuration. Then choose **Delete**.

#### Using the AWS CLI

To run the following commands, you must have the AWS CLI installed and configured. If you don't have the AWS CLI installed, see [Install or update to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

Alternatively, you can run AWS CLI commands from the console by using AWS CloudShell. AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. For more information, see [What is CloudShell?](https://docs.aws.amazon.com/cloudshell/latest/userguide/welcome.html) and [Getting started with AWS CloudShell](https://docs.aws.amazon.com/cloudshell/latest/userguide/getting-started.html) in the *AWS CloudShell User Guide*.

**To delete a metadata table configuration by using the AWS CLI**

To use the following example commands, replace the `{{user input placeholders}}` with your own information.

1. Use the following command to delete the metadata table configuration from your general purpose bucket (for example, `{{amzn-s3-demo-bucket}}`):

   ```bash
   aws s3api delete-bucket-metadata-configuration \
   --bucket {{amzn-s3-demo-bucket}} \
   --region {{us-east-2}}
   ```

1. To verify that the configuration was deleted, use the following command:

   ```bash
   aws s3api get-bucket-metadata-configuration \
   --bucket {{amzn-s3-demo-bucket}} \
   --region {{us-east-2}}
   ```

#### Using the REST API

You can send REST requests to delete a metadata table configuration. For more information, see [DeleteBucketMetadataConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetadataConfiguration.html).

> [!NOTE]
> You can use the V2 `DeleteBucketMetadataConfiguration` API operation with V1 or V2 metadata table configurations. However, if you try to use the V1 `DeleteBucketMetadataTableConfiguration` API operation with V2 configurations, you will receive an HTTP `405 Method Not Allowed` error.

#### Using the AWS SDKs

You can use the AWS SDKs to delete a metadata table configuration in Amazon S3. For information, see the [list of supported SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetadataConfiguration.html#API_DeleteBucketMetadataConfiguration_SeeAlso).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-delete-configuration.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/metadata-tables-delete-configuration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Caution: `aws s3api delete-bucket-metadata-configuration` removes the metadata table configuration from the bucket; keep `--bucket` and `--region` set to the intended bucket. The metadata tables remain in the AWS managed table bucket and are deleted separately (see [metadata-tables-delete-table](./metadata-tables-delete-table.md)).

## Related

- [working-with-objects](./README.md)
- [metadata-tables-view-configuration](./metadata-tables-view-configuration.md)
- [metadata-tables-delete-table](./metadata-tables-delete-table.md)
- [metadata-tables-enable-disable-annotation-tables](./metadata-tables-enable-disable-annotation-tables.md)
