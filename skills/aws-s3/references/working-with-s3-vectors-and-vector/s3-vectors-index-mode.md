---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-mode.html
---

# Changing a vector index's mode

## Signature / Usage

A vector index whose index mode is `ENHANCED` applies your metadata filter before the vector search, ensuring high recall even when filters match a small fraction of vectors, supports the `$startsWith` filter operator, and allows up to 40 KB of filterable metadata per vector. Indexes in vector buckets created before September 30, 2026 use `CLASSIC` by default, including indexes you create in those buckets later. We recommend moving these indexes to `ENHANCED`.

Changing an index to `ENHANCED` takes effect in place, with no re-ingestion, no changes to your queries or your application, and no additional charge. To change an index's mode, call [UpdateIndexMode](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_UpdateIndexMode.html). To see an index's current mode, call [GetIndex](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetIndex.html) or view the index's detail page in the Amazon S3 console.

**To change an index's mode (console)**

1. Sign in to the console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation pane, choose **Vector buckets**.

1. Choose the vector bucket that contains the index, then choose the index.

1. Choose **Enable enhanced index mode**.

1. Review the information in the confirmation dialog, select the acknowledgement, and then choose **Enable**.

```bash
aws s3vectors update-index-mode --vector-bucket-name "amzn-s3-demo-vector-bucket" --index-name "idx" --index-mode "ENHANCED"
```

Before you change an index, confirm that your queries use 100 or fewer filter constraints. On an `ENHANCED` index, a query that exceeds the limit returns a validation error. For how constraints are counted, and for how to consolidate or split a query that exceeds the limit, see [Filter constraints per query](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html#s3-vectors-metadata-filtering-constraints). For how a filter affects query latency, see [Query performance with filters](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-metadata-filtering.html#s3-vectors-metadata-filtering-performance).

### Test an index before you change it

On a `CLASSIC` index, you can set the `queryMode` parameter to `ENHANCED` on a [QueryVectors](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_QueryVectors.html) request to run that query with pre-filtering while the index stays as it is. You can also set `queryMode` to `ENHANCED` on an index whose index mode is already `ENHANCED`, where it has no additional effect.

If a query uses `$startsWith` under `queryMode=ENHANCED` and you later remove `queryMode`, the request returns a validation error, because `$startsWith` requires `ENHANCED` query behavior. Update the index mode to use `$startsWith` without setting `queryMode` on every request.

### Set the index mode for new indexes in a vector bucket

Each vector bucket has a default index mode, inherited by new vector indexes. Setting the default applies to indexes you create afterward, and does not change any index that already exists in the bucket. To read a bucket's default, call [GetVectorBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectorBucket.html), or view the bucket's **Properties** tab in the Amazon S3 console.

To move a vector bucket and its indexes to `ENHANCED`, complete the following steps.

1. Set the bucket's default index mode to `ENHANCED` with [PutVectorBucketDefaultIndexMode](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PutVectorBucketDefaultIndexMode.html), so that vector indexes you create afterward use `ENHANCED`.

1. List the vector indexes in the bucket with [ListIndexes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListIndexes.html), and call [GetIndex](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetIndex.html) on each one to find those whose index mode is `CLASSIC`.

1. Call [UpdateIndexMode](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_UpdateIndexMode.html) with `indexMode` set to `ENHANCED` on each of those indexes.

```bash
aws s3vectors put-vector-bucket-default-index-mode --vector-bucket-name "amzn-s3-demo-vector-bucket" --default-index-mode "ENHANCED"
```

### Turn off the enhanced index mode

Changing an index to `ENHANCED` is reversible if your vector bucket was created before September 30, 2026 and the index has not accepted filterable metadata larger than 2 KB per vector. You can change the index back to `CLASSIC` with the AWS CLI, the AWS SDKs, or the Amazon S3 REST API. You cannot do this from the Amazon S3 console.

```bash
aws s3vectors update-index-mode --vector-bucket-name "amzn-s3-demo-vector-bucket" --index-name "idx" --index-mode "CLASSIC"
```

On a `CLASSIC` index, a query with a selective filter can return fewer than top K results, and `$startsWith` is available only when the request sets `queryMode` to `ENHANCED`. For which indexes accept `CLASSIC`, see [UpdateIndexMode](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_UpdateIndexMode.html) in the *Amazon S3 API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-mode.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-index-mode.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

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
- [Setting encryption in S3 Vectors](./s3-vectors-sectting-encryption.md)
- [Viewing encryption configuration in S3 Vectors](./s3-vectors-viewing-encryption.md)
- [VPC endpoints for S3 Vectors](./s3-vectors-privatelink.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
