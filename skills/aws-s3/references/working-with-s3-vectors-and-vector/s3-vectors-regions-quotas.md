---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.html
---

# AWS Regions, endpoints, and quotas for S3 Vectors

## Signature / Usage

The following sections include the supported AWS Regions and service quotas for Amazon S3 Vectors.

### S3 Vectors AWS Regions and endpoints

Amazon S3 Vectors is currently available in the following AWS Regions. To connect programmatically to an AWS service, you use an endpoint. For more information about AWS service endpoints, see [AWS service endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the AWS General Reference. For more Amazon S3 endpoint information, see [Amazon S3 endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/s3.html) in the AWS General Reference.

S3 Vectors endpoints are dual-stack endpoints that support requests over IPv6 and IPv4.

S3 Vectors supports private connectivity with AWS PrivateLink interface endpoints. For more information, see [VPC endpoints for S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-privatelink.html).

**S3 Vectors AWS Regions and endpoints**

### S3 Vectors service quotas

Quotas, also referred to as limits, are the maximum number of service resources or operations for your AWS account. The limits are the service quotas for S3 Vectors resources.

For detailed limits that apply to S3 Vectors, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).

Unless otherwise noted, each quota is per AWS Region. You can request increases for some quotas, and other quotas can't be increased. For more information about requesting a quota increase, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*. For more Amazon S3 quota information, see [Amazon S3 endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/s3.html) in the *AWS General Reference*.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-privatelink.html

```Python
import boto3

# Using service DNS name (requires private DNS feature enabled on VPC endpoint)
s3vectors_client = boto3.client(
    's3vectors',
    region_name='us-west-2',
    endpoint_url='https://s3vectors.us-west-2.api.aws'
)

# Using VPC endpoint DNS name
s3vectors_client = boto3.client(
    's3vectors',
    region_name='us-west-2',
    endpoint_url='https://vpce-12345678.s3vectors.us-west-2.vpce.amazonaws.com'
)
```

## Options / Props

### S3 Vectors AWS Regions and endpoints

| Region Name | Region | Endpoint | Protocol | Signature Version(s) Support |
| --- | --- | --- | --- | --- |
| Africa (Cape Town) | af-south-1 | s3vectors.af-south-1.api.aws | HTTPS | 4 |
| Asia Pacific (Hong Kong) | ap-east-1 | s3vectors.ap-east-1.api.aws | HTTPS | 4 |
| Asia Pacific (Hyderabad) | ap-south-2 | s3vectors.ap-south-2.api.aws | HTTPS | 4 |
| Asia Pacific (Jakarta) | ap-southeast-3 | s3vectors.ap-southeast-3.api.aws | HTTPS | 4 |
| Asia Pacific (Malaysia) | ap-southeast-5 | s3vectors.ap-southeast-5.api.aws | HTTPS | 4 |
| Asia Pacific (Melbourne) | ap-southeast-4 | s3vectors.ap-southeast-4.api.aws | HTTPS | 4 |
| Asia Pacific (Mumbai) | ap-south-1 | s3vectors.ap-south-1.api.aws | HTTPS | 4 |
| Asia Pacific (New Zealand) | ap-southeast-6 | s3vectors.ap-southeast-6.api.aws | HTTPS | 4 |
| Asia Pacific (Osaka) | ap-northeast-3 | s3vectors.ap-northeast-3.api.aws | HTTPS | 4 |
| Asia Pacific (Seoul) | ap-northeast-2 | s3vectors.ap-northeast-2.api.aws | HTTPS | 4 |
| Asia Pacific (Singapore) | ap-southeast-1 | s3vectors.ap-southeast-1.api.aws | HTTPS | 4 |
| Asia Pacific (Sydney) | ap-southeast-2 | s3vectors.ap-southeast-2.api.aws | HTTPS | 4 |
| Asia Pacific (Taipei) | ap-east-2 | s3vectors.ap-east-2.api.aws | HTTPS | 4 |
| Asia Pacific (Thailand) | ap-southeast-7 | s3vectors.ap-southeast-7.api.aws | HTTPS | 4 |
| Asia Pacific (Tokyo) | ap-northeast-1 | s3vectors.ap-northeast-1.api.aws | HTTPS | 4 |
| AWS European Sovereign Cloud (Germany) | eusc-de-east-1 | s3vectors.eusc-de-east-1.api.amazonwebservices.eu | HTTPS | 4 |
| AWS GovCloud (US-East) | us-gov-east-1 | s3vectors.us-gov-east-1.api.aws | HTTPS | 4 |
| AWS GovCloud (US-West) | us-gov-west-1 | s3vectors.us-gov-west-1.api.aws | HTTPS | 4 |
| Canada (Central) | ca-central-1 | s3vectors.ca-central-1.api.aws | HTTPS | 4 |
| Canada West (Calgary) | ca-west-1 | s3vectors.ca-west-1.api.aws | HTTPS | 4 |
| Europe (Frankfurt) | eu-central-1 | s3vectors.eu-central-1.api.aws | HTTPS | 4 |
| Europe (Ireland) | eu-west-1 | s3vectors.eu-west-1.api.aws | HTTPS | 4 |
| Europe (London) | eu-west-2 | s3vectors.eu-west-2.api.aws | HTTPS | 4 |
| Europe (Milan) | eu-south-1 | s3vectors.eu-south-1.api.aws | HTTPS | 4 |
| Europe (Paris) | eu-west-3 | s3vectors.eu-west-3.api.aws | HTTPS | 4 |
| Europe (Spain) | eu-south-2 | s3vectors.eu-south-2.api.aws | HTTPS | 4 |
| Europe (Stockholm) | eu-north-1 | s3vectors.eu-north-1.api.aws | HTTPS | 4 |
| Europe (Zurich) | eu-central-2 | s3vectors.eu-central-2.api.aws | HTTPS | 4 |
| Mexico (Central) | mx-central-1 | s3vectors.mx-central-1.api.aws | HTTPS | 4 |
| South America (Sao Paulo) | sa-east-1 | s3vectors.sa-east-1.api.aws | HTTPS | 4 |
| US East (N. Virginia) | us-east-1 | s3vectors.us-east-1.api.aws | HTTPS | 4 |
| US East (Ohio) | us-east-2 | s3vectors.us-east-2.api.aws | HTTPS | 4 |
| US West (N. California) | us-west-1 | s3vectors.us-west-1.api.aws | HTTPS | 4 |
| US West (Oregon) | us-west-2 | s3vectors.us-west-2.api.aws | HTTPS | 4 |

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-regions-quotas.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-privatelink.html (retrieved 2026-12-02): a client configured with the Regional endpoint format from the table.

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
- [Identity and Access management in S3 Vectors](./s3-vectors-access-management.md)
- [S3 Vectors identity-based policy examples](./s3-vectors-iam-policies.md)
- [S3 Vectors resource-based policy examples](./s3-vectors-resource-based-policies.md)
- [Data protection and encryption in S3 Vectors](./s3-vectors-data-encryption.md)
- [Setting encryption in S3 Vectors](./s3-vectors-sectting-encryption.md)
- [Viewing encryption configuration in S3 Vectors](./s3-vectors-viewing-encryption.md)
- [VPC endpoints for S3 Vectors](./s3-vectors-privatelink.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
