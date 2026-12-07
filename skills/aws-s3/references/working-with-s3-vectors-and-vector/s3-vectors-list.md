---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-list.html
---

# Listing vectors

## Signature / Usage

You can list vectors in a vector index with the [ListVectors](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListVectors.html) API operation. For more information about the maximum number of vectors that can be returned per page, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html). The response includes a pagination token when results are truncated. For more information about the response elements of `ListVectors`, see [ListVectors](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListVectors) in the *Amazon S3 API Reference*. You can also use `ListVectors` to export vector data from a specified vector index. `ListVectors` is strongly consistent. After a WRITE operation, you can immediately list vectors with all changes reflected.

### Using the AWS CLI

To list vectors, use the following example commands. Replace the {{user input placeholders}} with your own information.

The `segment-count` and `segment-index` parameters allow you to partition your listing operations across multiple parallel requests. When you specify a `segment-count` value (such as `2`), you divide the index into that many segments. The `segment-index` parameter (starting from 0) determines which segment to list. This approach helps improve performance when listing large vector indexes by enabling parallel processing. For more information about `segment-count` and `segment-index`, see [ListVectors](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_ListVectors) in the *Amazon S3 API Reference*.

**To list all vectors in an index**

Example request:

Adapted (not in the official docs): the source passes `--segment-count 2 --segment-index 0`, which lists only segment 0 of 2; the example omits the segment options so that a single sequential request covers the whole index (follow `nextToken` while it is returned).

```bash
aws s3vectors list-vectors \
  --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
  --index-name "{{idx}}" \
  --return-data \
  --return-metadata
```

Example response:

```json
{
    "vectors": [
        {
            "key": "vec3",
            "data": {
                "float32": [0.4000000059604645]
            },
            "metadata": {
                "nonFilterableKey": "val4",
                "filterableKey": "val2"
            }
        }
    ]
}
```

**To list vectors with pagination**

Example request:

Adapted (not in the official docs): the source repeats `--segment-count 2 --segment-index 0` here; the example omits them so that the request continues the sequential listing with the `nextToken` returned by the previous response.

```bash
aws s3vectors list-vectors \
  --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
  --index-name "{{idx}}" \
  --return-data \
  --return-metadata \
  --next-token "zWfh7e57H2jBfBtRRmC7OfMwl209G9dg3j2qM6kM4t0rps6ClYzJykgMOil9eGqU5nhf_gTq53IfoUdTnsg"
```

Example response:

```json
{
    "vectors": [
        {
            "key": "vec1",
            "data": {
                "float32": [0.5]
            },
            "metadata": {
                "nonFilterableKey": "val2",
                "filterableKey": "val1"
            }
        }
    ]
}
```

### Using the AWS SDKs

#### SDK for Python (Boto3)

Example: List vectors in a vector index

```python
import boto3

# Create a S3 Vectors client in the AWS Region of your choice.
s3vectors = boto3.client("s3vectors", region_name="us-west-2")

#List vectors in your vector index

response = s3vectors.list_vectors(
    vectorBucketName="media-embeddings",
    indexName="movies",
    maxResults = 600,
    returnData = True,
    returnMetadata = True
)

vectors = response["vectors"]

print(vectors)
```

## Notes

- Adapted (not in the official docs): the "list all vectors" and pagination CLI examples omit `--segment-count` / `--segment-index` (the source passes `--segment-count 2 --segment-index 0`, which lists only segment 0 of 2). The ListVectors operation in the S3 Vectors API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3vectors/service/2025-07-15/s3vectors-2025-07-15.json, also in `references/api/s3vectors/operations-1.md` of this skill) states that "`ListVectors` operations proceed sequentially; however, for faster performance on a large number of vectors in a vector index, applications can request a parallel `ListVectors` operation by providing the `segmentCount` and `segmentIndex` parameters", with `segmentCount` default `1` (sequential).
- Omitted: the source's "Example: List all vectors in a vector index in parallel" SDK for Python (Boto3) example; it calls `list_vectors` with `segmentCount=2` and `segmentIndex=1` in both calls (so segment 0 is never listed), overwrites `vectors` with the second response, and ignores `nextToken`, so it does not list all vectors. Fixing it would need code that is not in the source.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-list.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-list.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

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
