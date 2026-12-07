---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html
---

# Helper files for using Amazon S3 Storage Lens for Tables

## Signature / Usage

Use the following JSON files and their key inputs for your examples.

### Amazon S3 Storage Lens for Tables example configuration in JSON

**Example `config.json`**  
The `config.json` file contains the details of an Amazon S3 Storage Lens for Tables configuration. To use the following example, replace the `{{user input placeholders}}` with your own information.  

```json
{
  "id": "{{SampleS3StorageLensForTablesConfiguration}}",
  "isEnabled": {{true}},
  "advancedMetricsCategories": [
    "{{StorageMetrics}}",
    "{{ActivityMetrics}}",
    "{{MaintenanceMetrics}}"
  ],
  "include": {
    "tableBuckets": [
      "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{example-table-bucket}}"
    ],
    "regions": [
      "{{us-east-1}}"
    ]
  },
  "dataExport": {
    "s3BucketDestination": {
      "format": "{{CSV}}",
      "outputSchemaVersion": "{{V_1}}",
      "accountId": "{{111122223333}}",
      "arn": "arn:aws:s3:::{{{{amzn-s3-demo-destination-bucket}}}}",
      "prefix": "{{prefix-for-your-export-destination}}",
      "encryption": {
        "sseAlgorithm": "{{AES256}}"
      }
    },
    "storageLensTableDestination": {
      "isEnabled": {{true}}
    },
    "cloudWatchMetrics": {
      "isEnabled": {{true}}
    }
  }
}
```

### Amazon S3 Storage Lens for Tables example tags configuration in JSON

**Example `tags.json`**  
The `tags.json` file contains the tags that you want to apply to your Amazon S3 Storage Lens for Tables configuration. To use this example, replace the `{{user input placeholders}}` with your own information. For Amazon S3 Storage Lens for Tables, you apply tags inline through the `tags` parameter of `PutStorageLensConfiguration`. See [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-manage-tags.html).  

```json
{
    "{{key1}}": "{{value1}}",
    "{{key2}}": "{{value2}}"
}
```

### Amazon S3 Storage Lens for Tables example configuration IAM permissions

**Example `permissions.json`**  
This example policy shows an Amazon S3 Storage Lens for Tables IAM `permissions.json` file that grants full management of configurations. Replace `{{us-east-1}}` and `{{your-account-id}}` with your own values. For the full permissions reference, see [Setting Amazon S3 Storage Lens for Tables permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html).  

Adapted (not in the official docs): `s3tables:ListStorageLensConfigurations` is moved to its own statement with `"Resource": "*"`, because it has no resource-level permission support and would be denied under the configuration ARN.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ManageStorageLensForTablesConfigurations",
      "Effect": "Allow",
      "Action": [
        "s3tables:PutStorageLensConfiguration",
        "s3tables:GetStorageLensConfiguration",
        "s3tables:DeleteStorageLensConfiguration",
        "s3tables:TagResource",
        "s3tables:UntagResource",
        "s3tables:ListTagsForResource"
      ],
      "Resource": "arn:aws:s3tables:{{us-east-1}}:{{your-account-id}}:storage-lens/*"
    },
    {
      "Sid": "ListStorageLensForTablesConfigurations",
      "Effect": "Allow",
      "Action": "s3tables:ListStorageLensConfigurations",
      "Resource": "*"
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Adapted from the official docs: `s3tables:ListStorageLensConfigurations` is split into a separate statement with `"Resource": "*"` because the Service Authorization Reference lists no resource type for it (account/Region-level list action).

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Logging requests for S3 Tables using server access logging](./s3-tables-server-logs.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
- [Metrics and dimensions](./s3-tables-metrics-dimensions.md)
- [Accessing CloudWatch metrics](./s3-tables-accessing-cloudwatch-metrics.md)
- [Managing CloudWatch metrics](./s3-tables-managing-cloudwatch-metrics.md)
- [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens.md)
- [Understanding Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-understanding.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
- [Setting Amazon S3 Storage Lens for Tables permissions](./s3-tables-storage-lens-permissions.md)
- [Create an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-creating.md)
- [Update an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-editing.md)
- [Disable an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-disabling.md)
- [Delete an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-deleting.md)
- [List Amazon S3 Storage Lens for Tables dashboards](./s3-tables-storage-lens-listing.md)
- [View an Amazon S3 Storage Lens for Tables dashboard configuration details](./s3-tables-storage-lens-viewing.md)
- [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-manage-tags.md)
- [Add AWS resource tags to a configuration](./s3-tables-storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a configuration](./s3-tables-storage-lens-get-tags.md)
- [Update AWS resource tags for a configuration](./s3-tables-storage-lens-update-tags.md)
- [Delete AWS resource tags from a configuration](./s3-tables-storage-lens-delete-tags.md)
- [Viewing S3 Storage Lens for Tables metrics on the dashboards](./s3-tables-storage-lens-view-metrics-dashboard.md)
- [Using an AWS KMS key to encrypt your metrics exports](./s3-tables-storage-lens-encrypt-permissions.md)
- [Destination bucket policy for your metrics exports](./s3-tables-storage-lens-export-bucket-policy.md)
- [What is an Amazon S3 Storage Lens for Tables export manifest?](./s3-tables-storage-lens-whatis-metrics-export-manifest.md)
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
