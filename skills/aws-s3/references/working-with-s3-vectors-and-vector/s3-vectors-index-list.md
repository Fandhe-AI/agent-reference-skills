---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-list.html
---

# Listing vector indexes

## Signature / Usage

You can view all vector indexes within a vector bucket. The listing operation supports prefix-based filtering to help you find specific indexes when you have many indexes in a bucket. For more information about `ListIndexes`, prefix limits, and response limits, see [ListIndexes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListIndexes.html) in the Amazon Simple Storage Service API Reference.

### Prefix search capability

Prefix search allows you to list indexes that start with a specific prefix, making it easier to organize and find related vector indexes. This is particularly useful when you use naming conventions that group related indexes together:
- **By data type:** `text-embeddings-`, `image-features-`, `audio-vectors-`
- **By model:** `model1-embeddings-`, `model2-vectors-`, `custom-model-`
- **By use case:** `search-index-`, `recommendation-`, `similarity-`
- **By environment:** `prod-vectors-`, `staging-vectors-`, `dev-vectors-`

#### Using the S3 console

**To list vector indexes**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Vector buckets**.

1. In the list of vector buckets, choose the name of the bucket containing the indexes you want to view.

1. The console displays a comprehensive list of all vector indexes in the bucket, including:
   - **Name** – The name for each index.
   - **Create date** – When the index was created.
   - **Amazon Resource Name (ARN)** – Full ARN for each index.

**To filter the list**

1. Enter an index name or prefix in the search box above the index list. Use prefixes to find groups of related indexes.

1. The list updates in real-time as you type.

#### Using the AWS CLI

Use the following example commands and replace the {{user input placeholders}} with your own information.

**To list indexes with a specific prefix in a vector bucket**

Example request:

```bash
aws s3vectors list-indexes \
  --vector-bucket-name "{{{{amzn-s3-demo-bucket}}}}" \
  --prefix "{{idx}}" \
  --max-results {{1}}
```

Example response:

```json
{
    "nextToken": "lObb29ZkzxMGtBXs97Rkbs26xdtKemu4brsnq2jX8DCocADkILv5cRphemXS3PXXFnQBihQBmESgEeKaGA",
    "indexes": [
        {
            "vectorBucketName": "{{{{amzn-s3-demo-bucket}}}}",
            "indexName": "idx",
            "indexArn": "arn:aws:s3vectors:{{{{aws-region}}}}:{{111122223333}}:bucket/{{amzn-s3-demo-vector-bucket}}/index/{{idx}}",
            "creationTime": "2025-06-12T15:50:23+00:00"
        }
    ]
}
```

**To list indexes with pagination**

Example request:

```bash
aws s3vectors list-indexes \
  --vector-bucket-name "{{{{amzn-s3-demo-bucket}}}}" \
  --prefix "{{idx}}" \
  --next-token "{{lObb29ZkzxMGtBXs97Rkbs26xdtKemu4brsnq2jX8DCocADkILv5cRphemXS3PXXFnQBihQBmESgEeKaGA}}"
```

Example response:

```json
{
    "indexes": [
        {
            "vectorBucketName": "{{{{amzn-s3-demo-bucket}}}}",
            "indexName": "idx2",
            "indexArn": "arn:aws:s3vectors:{{{{aws-region}}}}:{{111122223333}}:bucket/{{amzn-s3-demo-vector-bucket}}/index/{{idx2}}",
            "creationTime": "2025-06-12T15:45:37+00:00"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-list.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-list.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the source's "Using the AWS SDKs" section has a SDK for Python (Boto3) example that calls `list_indexes(vectorBucketName="media-embeddings")` once and prints `response["indexes"]`; it ignores `nextToken`, so it returns only the first page when the vector bucket has more indexes than fit in one response. Fixing it would need pagination code that is not in the source.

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
- [Setting encryption in S3 Vectors](./s3-vectors-sectting-encryption.md)
- [Viewing encryption configuration in S3 Vectors](./s3-vectors-viewing-encryption.md)
- [VPC endpoints for S3 Vectors](./s3-vectors-privatelink.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
