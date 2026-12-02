---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-waiters-signers.html
---

# Waiters and signers

## Signature / Usage

This page describes the usage of waiters and signers in the AWS SDK for JavaScript v3.

### Waiters

In v2, all waiters are bound to the service client class, and you need to specify in waiter's input which designed state the client will be waiting for. For example, you need to call [`waitFor("bucketExists")`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/S3.html#bucketExists-waiter) to wait for a newly created bucket to be ready.

In v3, you don't need to import waiters if your application doesn't need one. Moreover, you can import only the waiter you need to wait for the particular desired state you want. Thus, you can reduce your bundle size and improve performance. Here is an example of waiting for bucket to be ready after creation:

```javascript
import { S3Client, CreateBucketCommand, waitUntilBucketExists } from "@aws-sdk/client-s3"; // ES6 import
// const { S3Client, CreateBucketCommand, waitUntilBucketExists } = require("@aws-sdk/client-s3"); // CommonJS import

const Bucket = "{{BUCKET_NAME}}";
const client = new S3Client({ region: "{{REGION}}" });
const command = new CreateBucketCommand({ Bucket });

await client.send(command);
await waitUntilBucketExists({ client, maxWaitTime: 60 }, { Bucket });
```

You can find everything of how to configure the waiters in the [blog post of waiters in the AWS SDK for JavaScript v3](https://aws.amazon.com/blogs/developer/waiters-in-modular-aws-sdk-for-javascript/).

### Amazon CloudFront Signer

In v2, you can sign the request to access restricted Amazon CloudFront distributions with [`AWS.CloudFront.Signer`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/CloudFront/Signer.html).

In v3, you have the same utilities provided in the [`@aws-sdk/cloudfront-signer`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/modules/_aws_sdk_cloudfront_signer.html) package.

### Amazon RDS Signer

In v2, you can generate the auth token to an Amazon RDS database using [`AWS.RDS.Signer`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/RDS/Signer.html).

In v3, the similar utility class is available in [` @aws-sdk/rds-signer`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/modules/_aws_sdk_rds_signer.html) package.

### Amazon Polly Signer

In v2, you can generate a signed URL to the speech synthesized by Amazon Polly service with [` AWS.Polly.Presigner`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/Polly/Presigner.html).

In v3, the similar utility function is available in [` @aws-sdk/polly-request-presigner`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/modules/_aws_sdk_polly_request_presigner.html) package.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-waiters-signers.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-waiters-signers.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD030, MD037, MD039): extra spaces after list markers, inside link text and inside bold markers (`**Save **`) were removed; the wording is unchanged.
- Boundary: the signers here are the AWS CloudFront, Amazon RDS and Amazon Polly ones. Cloudflare and Google Cloud storage access is covered by the `cloudflare-storage` and `gcp-storage` skills.

## Related

- [migrate-to-v3](./README.md)
- [Client constructors](./migrate-client-constructors.md)
- [Credential providers](./migrate-credential-providers.md)
- [Amazon S3 considerations](./migrate-s3.md)
- [DynamoDB document client](./migrate-dynamodb-doc-client.md)
- [Notes on specific service clients](./migrate-service-client-notes.md)
