---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-sectting-encryption.html
---

# Setting encryption in S3 Vectors

## Signature / Usage

This topic explains how to set the encryption configuration for your S3 vector buckets and indexes.

Before you begin, make sure you have the following:
- Appropriate permissions to view bucket and index properties.

### Using the S3 console

**To configure encryption for a vector bucket**

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Vector buckets**.

1. Choose **Create vector bucket**.

1. For **Bucket name**, enter a name for your bucket.

   The bucket name must:
   - Be unique within your account for this AWS Region
   - Be between 3 and 63 characters long
   - Consist only of lowercase letters, numbers, and hyphens (-)

1. For **Encryption**, choose
   - **Specify encryption type** – Choose a specific encryption method:
     - **Server-side encryption with Amazon S3 managed keys (SSE-S3)** – With SSE-S3, Amazon S3 handles the generation, rotation, and management of encryption keys automatically.
     - **Server-side encryption with AWS Key Management Service keys (SSE-KMS)** – Similar to SSE-S3, but uses customer managed keys (CMKs) in AWS KMS, giving you more control over your keys. For more information about customer managed keys, see [Customer managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) in the *AWS Key Management Service Developer Guide*.

       If you select this option, under **AWS KMS key**, choose one of the following options:
       - **Choose from your AWS KMS keys** – Select an existing KMS key from the dropdown list
       - **Enter AWS KMS key ARN** – Enter the Amazon Resource Name (ARN) of a KMS key
       - **Create a KMS key** – Create a new customer managed key in the AWS KMS console. For more information, see [Creating symmetric customer managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html#create-symmetric-cmk) in the *AWS Key Management Service Developer Guide*.

> [!NOTE]
> The following requirements apply to the KMS key:
> AWS KMS key ID must not be empty
> Your KMS key must be in the same Region where this bucket is being created
> AWS KMS key ARN must start with "arn:aws:kms:"

> [!IMPORTANT]
> Encryption settings can't be changed after the vector bucket is created.

1. If you chose **Enter AWS KMS key ARN**, enter the ARN in the text field provided.

1. If you chose **Create a KMS key**, the console opens the AWS KMS console in a new tab. For instructions on creating a KMS key, see [Creating symmetric customer managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html#create-symmetric-cmk) in the *AWS Key Management Service Developer Guide*.

1. Choose **Create vector bucket**.

> [!IMPORTANT]
> When using KMS encryption, ensure that the IAM principals that need to access objects in the bucket have the necessary KMS permission (kms:Decrypt) for the selected KMS key.

**To configure encryption for a vector index**

1. Open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Vector buckets**.

1. In the list of vector buckets, choose the name of the bucket where you want to create a vector index.

1. Choose **Create vector index**.

1. For **Vector index name**, enter a name for your vector index.

   Vector index names must be unique within the vector bucket. Index name must be between 3 and 63 characters. Valid characters are lowercase letters (a-z), numbers (0-9), hyphens (-), and dots (.). For more information about the vector index naming requirements, see [Vector bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets-naming.html).

1. For **Dimension**, enter the number of values in each vector.

> [!NOTE]
> The value for **Dimension** determines how many numerical values each vector will contain.
> All vectors added to this index must have exactly this number of values.
> Dimension must be between 1 and 4096.
> A larger dimension requires more storage space.
> Choose based on your embedding model's output dimensions.
> For more information about the dimension requirements, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).

1. For **Distance metric**, choose one of the following options:
   - **Cosine** – Measures the cosine of the angle between vectors. Best for normalized vectors and when direction matters more than magnitude
   - **Euclidean** – Measures the straight-line distance between vectors. Best when both direction and magnitude are important.

1. (Optional) Under **Non-filterable metadata**, configure metadata keys that will be stored but not used for filtering:

   To add non-filterable metadata keys:

   1. Choose **Add key**.

   1. Enter a key name (1-63 characters and unique within this vector index).

   1. Repeat to add additional keys (maximum 10 keys).

> [!NOTE]
> You can attach filterable metadata as key-value pairs to each vector when you insert vector data after you create a vector index. By default, all metadata keys that are attached to vectors are filterable and can be used as filters in a similarity query. Only metadata keys that are specified as non-filterable during vector index creation are excluded from filtering. For more information about metadata size limits per vector, including both total and filterable metadata constraints, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).

1. For **Encryption**, choose **Specify encryption type** and then choose one of the following options:
   - **Use bucket settings for encryption** – Amazon S3 applies the vector bucket encryption settings to encrypt vector data in the vector index.
   - **Override bucket settings for encryption** – Specify a specific encryption type for the vector index:
     - **Server-side encryption with Amazon S3 managed keys (SSE-S3)** – With SSE-S3, Amazon S3 handles the generation, rotation, and management of encryption keys automatically.
     - **Server-side encryption with AWS Key Management Service keys (SSE-KMS)** – Similar to SSE-S3, but uses customer managed keys (CMKs) in AWS KMS, giving you more control over your keys. For more information about customer managed keys, see [Customer managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) in the *AWS Key Management Service Developer Guide*.

       If you select this option, under **AWS KMS key**, choose one of the following options:
       - **Choose from your AWS KMS keys** – Select an existing KMS key from the dropdown list
       - **Enter AWS KMS key ARN** – Enter the Amazon Resource Name (ARN) of a KMS key
       - **Create a KMS key** – Create a new customer managed key in the AWS KMS console. For more information, see [Creating symmetric customer managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html#create-symmetric-cmk) in the *AWS Key Management Service Developer Guide*.

> [!NOTE]
> The following requirements apply to the KMS key:
> AWS KMS key ID must not be empty.
> Your KMS key must be in the same Region where this bucket is being created.
> AWS KMS key ARN must start with "arn:aws:kms:"

> [!IMPORTANT]
> Encryption settings can't be changed after the vector index is created.
> If you chose **Enter AWS KMS key ARN**, enter the ARN in the text field provided.
> If you chose **Create a KMS key**, the console opens the AWS KMS console in a new tab. For instructions on creating a KMS key, see *Creating symmetric customer managed keys* in the *AWS Key Management Service Developer Guide*.

> [!IMPORTANT]
> When using KMS encryption, ensure that the IAM principals that need to access objects in the bucket have the necessary KMS permission (kms:Decrypt) for the selected KMS key.

1. Under **Tags (Optional)**, you can add tags as key-value pairs to help track and organize vector index costs using AWS Billing and Cost Management. Enter a **Key** and a **Value**. To add another tag, choose **Add Tag**. You can enter up to 50 tags for a vector index. For more information, see [Using tags with S3 vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-tags.html).

1. Review your configuration carefully.

> [!NOTE]
> These settings can't be changed after creation.

1. Choose **Create vector index**.

### Using the AWS CLI

The following example shows how to create a vector bucket with the SSE-S3 encryption configuration by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

```
aws s3vectors create-vector-bucket \
        --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
        --encryption-configuration '{"sseType": "AES256"}'
```

The following examples shows how to create a vector bucket that uses the SSE-KMS encryption configuration with a customer managed key. To use this example, replace the {{user input placeholders}} with your own information.

```
aws s3vectors create-vector-bucket \
        --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
        --encryption-configuration '{"sseType": "aws:kms", "kmsKeyArn": "arn:aws:kms:{{us-east-1}}:{{111122223333}}:key/{{1234abcd-12ab-34cd-56ef-1234567890ab}}"}'
```

The following example shows how to create a vector index with the SSE-S3 encryption configuration by using the AWS CLI. To use this example, replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): added the required `--data-type`, `--dimension` and `--distance-metric` arguments (required per `api/s3vectors/operations-1.md`).

```
aws s3vectors create-index \
        --vector-bucket-name {{"amzn-s3-demo-vector-bucket"}} \
        --index-name {{"amzn-s3-demo-vector-index"}} \
        --data-type "float32" \
        --dimension {{1024}} \
        --distance-metric "{{cosine}}" \
        --encryption-configuration '{"sseType": "AES256"}'
```

The following examples shows how to create a vector index that uses the SSE-KMS encryption configuration with a customer managed key. To use this example, replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): added the required `--data-type`, `--dimension` and `--distance-metric` arguments (required per `api/s3vectors/operations-1.md`).

```
aws s3vectors create-index \
        --vector-bucket-name {{"amzn-s3-demo-vector-bucket"}} \
        --index-name {{"amzn-s3-demo-vector-index"}} \
        --data-type "float32" \
        --dimension {{1024}} \
        --distance-metric "{{cosine}}" \
        --encryption-configuration '{"sseType": "aws:kms", "kmsKeyArn": {{"arn:aws:kms:us-east-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890abc"}}}'
```

The following examples shows will create a vector index using the encryption settings of the vector bucket. To use this example, replace the {{user input placeholders}} with your own information.

Adapted (not in the official docs): added the required `--data-type`, `--dimension` and `--distance-metric` arguments (required per `api/s3vectors/operations-1.md`).

```
aws s3vectors create-index \
        --vector-bucket-name {{"amzn-s3-demo-vector-bucket"}} \
        --index-name {{"amzn-s3-demo-vector-index"}} \
        --data-type "float32" \
        --dimension {{1024}} \
        --distance-metric "{{cosine}}"
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-sectting-encryption.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-sectting-encryption.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the three `create-index` examples omit the required `--data-type`, `--dimension` and `--distance-metric`; they were added (`float32` / `1024` / `cosine` are placeholder values).

## Related

- [working-with-s3-vectors-and-vector](./README.md)
- [Tutorial: Getting started with S3 Vectors](./s3-vectors-getting-started.md)
- [Vector buckets](./s3-vectors-buckets.md)
- [Creating a vector bucket](./s3-vectors-buckets-create.md)
- [Listing vector buckets](./s3-vectors-buckets-list.md)
- [Viewing vector bucket attributes](./s3-vectors-buckets-details.md)
- [Deleting an empty vector bucket](./s3-vectors-buckets-delete.md)
- [Managing vector bucket policies](./s3-vectors-bucket-policy.md)
- [Using tags with S3 vector buckets](./s3-vectors-tags.md)
- [Creating vector buckets with tags](./creating-vector-buckets-with-tags.md)
- [Adding a tag to a vector bucket](./adding-tag-vector-bucket.md)
- [Viewing vector bucket tags](./viewing-vector-bucket-tags.md)
- [Deleting a tag from a vector bucket](./deleting-tag-vector-bucket.md)
- [Vector indexes](./s3-vectors-indexes.md)
- [Creating a vector index in a vector bucket](./s3-vectors-create-index.md)
- [Changing a vector index's mode](./s3-vectors-index-mode.md)
- [Listing vector indexes](./s3-vectors-index-list.md)
- [Deleting a vector index](./s3-vectors-index-delete.md)
- [Using tags with S3 vector indexes](./vector-index-tagging.md)
- [Creating vector indexes with tags](./creating-vector-indexes-with-tags.md)
- [Adding a tag to a vector index](./adding-tag-vector-index.md)
- [Viewing vector index tags](./viewing-vector-index-tags.md)
- [Deleting a tag from a vector index](./deleting-tag-vector-index.md)
- [Vectors](./s3-vectors-vectors.md)
- [Inserting vectors into a vector index](./s3-vectors-index-create.md)
- [Listing vectors](./s3-vectors-list.md)
- [Querying vectors](./s3-vectors-query.md)
- [Deleting vectors from a vector index](./s3-vectors-delete.md)
- [Metadata filtering](./s3-vectors-metadata-filtering.md)
- [Hybrid search with Amazon S3 Vectors](./s3-vectors-hybrid-search.md)
- [Configuring full-text search](./s3-vectors-configuring-full-text-search.md)
- [Adding full-text searchable content to your vectors](./s3-vectors-ingesting-full-text-data.md)
- [Querying with full-text and vector search](./s3-vectors-querying-full-text-and-vector-search.md)
- [Limitations and restrictions](./s3-vectors-limitations.md)
- [S3 Vectors best practices](./s3-vectors-best-practices.md)
- [Using S3 Vectors with other AWS services](./s3-vectors-integration.md)
- [Using S3 Vectors with OpenSearch Service](./s3-vectors-opensearch.md)
- [Using S3 Vectors with Amazon Bedrock Knowledge Bases](./s3-vectors-bedrock-kb.md)
- [AWS Regions, endpoints, and quotas for S3 Vectors](./s3-vectors-regions-quotas.md)
- [Identity and Access management in S3 Vectors](./s3-vectors-access-management.md)
- [S3 Vectors identity-based policy examples](./s3-vectors-iam-policies.md)
- [S3 Vectors resource-based policy examples](./s3-vectors-resource-based-policies.md)
- [Data protection and encryption in S3 Vectors](./s3-vectors-data-encryption.md)
- [Viewing encryption configuration in S3 Vectors](./s3-vectors-viewing-encryption.md)
- [VPC endpoints for S3 Vectors](./s3-vectors-privatelink.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
