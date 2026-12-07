---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-iam-policies.html
---

# S3 Vectors identity-based policy examples

## Signature / Usage

IAM identity-based policies are JSON documents that you attach to IAM users, groups, or roles to define what actions they can perform on S3 Vectors resources. These policies are evaluated in the context of the identity making the request and provide a centralized way to manage permissions across your AWS environment. Identity-based policies provide a clear audit trail of who has what permissions and can be easily modified as your access requirements evolve.

When designing identity-based policies for S3 Vectors, consider the different types of users and applications that will interact with your vector data. Common patterns include data scientists who need to query vectors, data engineers who need to load and manage vector data, administrators who need full control over bucket configuration, and applications that need specific read or write access to particular vector indexes.

### Example policies

#### Administrative access policy

This policy provides access to the 16 actions listed below on S3 Vectors resources, suitable for platform administrators or DevOps teams:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowAdministrativeAccess",
            "Effect": "Allow",
            "Action": [
                "s3vectors:CreateVectorBucket",
                "s3vectors:PutVectorBucketPolicy",
                "s3vectors:DeleteVectorBucket",
                "s3vectors:DeleteVectorBucketPolicy",
                "s3vectors:GetVectorBucket",
                "s3vectors:GetVectorBucketPolicy",
                "s3vectors:ListVectorBuckets",
                "s3vectors:CreateIndex",
                "s3vectors:DeleteIndex",
                "s3vectors:GetIndex",
                "s3vectors:ListIndexes",
                "s3vectors:DeleteVectors",
                "s3vectors:GetVectors",
                "s3vectors:ListVectors",
                "s3vectors:PutVectors",
                "s3vectors:QueryVectors"
            ],
            "Resource": "*"
        }
    ]
}
```

#### Application-specific access policy

This policy is designed for applications that need to perform specific operations on designated vector indexes:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowApplicationVectorAccess",
            "Effect": "Allow",
            "Action": [
                "s3vectors:QueryVectors",
                "s3vectors:GetVectors",
                "s3vectors:PutVectors",
                "s3vectors:ListVectors"
            ],
            "Resource": [
                "arn:aws:s3vectors:{{{{aws-region}}}}:{{123456789012}}:bucket/{{amzn-s3-demo-vector-bucket}}/index/product-recommendations",
                "arn:aws:s3vectors:{{{{aws-region}}}}:{{123456789012}}:bucket/{{amzn-s3-demo-vector-bucket}}/index/content-similarity"
            ]
        },
        {
            "Sid": "AllowGetIndex",
            "Effect": "Allow",
            "Action": "s3vectors:GetIndex",
            "Resource": "arn:aws:s3vectors:{{{{aws-region}}}}:{{123456789012}}:bucket/{{amzn-s3-demo-vector-bucket}}/index/*"
        },
        {
            "Sid": "AllowIndexInspection",
            "Effect": "Allow",
            "Action": "s3vectors:ListIndexes",
            "Resource": "arn:aws:s3vectors:{{{{aws-region}}}}:{{123456789012}}:bucket/{{amzn-s3-demo-vector-bucket}}"
        }  
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-iam-policies.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-iam-policies.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The Administrative access policy grants only the 16 `s3vectors:` actions listed in it (bucket, bucket-policy, index and vector actions) on `"Resource": "*"`; it does not include actions such as `UpdateIndexMode`, `PutVectorBucketDefaultIndexMode`, `UpdateMetadataConfiguration` or the tagging actions. It is intentionally broad as in the source and must be narrowed for real use.
- Corrected from the official docs: the source says "full administrative access to"; the same guide's https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-access-management.html, https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-configuring-full-text-search.html and https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-tags.html (retrieved 2026-12-02) show administrative actions that this policy does not list, such as `s3vectors:UpdateIndexMode`, `s3vectors:PutVectorBucketDefaultIndexMode` and `s3vectors:TagResource`, and the `UpdateMetadataConfiguration` operation.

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
- [S3 Vectors resource-based policy examples](./s3-vectors-resource-based-policies.md)
- [Data protection and encryption in S3 Vectors](./s3-vectors-data-encryption.md)
- [Setting encryption in S3 Vectors](./s3-vectors-sectting-encryption.md)
- [Viewing encryption configuration in S3 Vectors](./s3-vectors-viewing-encryption.md)
- [VPC endpoints for S3 Vectors](./s3-vectors-privatelink.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
