---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-getting-started.html
---

# Getting started with Amazon S3 Transfer Acceleration

## Signature / Usage

You can use Amazon S3 Transfer Acceleration for fast, easy, and secure transfers of files over long distances between your client and an S3 bucket. Transfer Acceleration uses the globally distributed edge locations in Amazon CloudFront. As the data arrives at an edge location, data is routed to Amazon S3 over an optimized network path.

To get started using Amazon S3 Transfer Acceleration, perform the following steps:

1. **Enable Transfer Acceleration on a bucket**

   You can enable Transfer Acceleration on a bucket any of the following ways:

   - Use the Amazon S3 console.
   - Use the REST API [PutBucketAccelerateConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTaccelerate.html) operation.
   - Use the AWS CLI and AWS SDKs. For more information, see [Developing with Amazon S3 using the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/API/sdk-general-information-section.html) in the *Amazon S3 API Reference*.

   For more information, see [Enabling and using S3 Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-examples.html).

> [!NOTE]
> For your bucket to work with transfer acceleration, the bucket name must conform to DNS naming requirements and must not contain periods (`.`).

1. **Transfer data to and from the acceleration-enabled bucket**

   Use one of the following `s3-accelerate` endpoint domain names:

   - To access an acceleration-enabled bucket, use `{{bucket-name}}.s3-accelerate.amazonaws.com`.
   - To access an acceleration-enabled bucket over IPv6, use `{{bucket-name}}.s3-accelerate.dualstack.amazonaws.com`.

     Amazon S3 dual-stack endpoints support requests to S3 buckets over IPv6 and IPv4. The Transfer Acceleration dual-stack endpoint only uses the virtual hosted-style type of endpoint name. For more information, see [Making requests to Amazon S3 over IPv6](https://docs.aws.amazon.com/AmazonS3/latest/API/ipv6-access.html) in the *Amazon S3 API Reference* and [Using Amazon S3 dual-stack endpoints](https://docs.aws.amazon.com/AmazonS3/latest/API/dual-stack-endpoints.html) in the *Amazon S3 API Reference*.

> [!NOTE]
> Your data transfer application must use one of the following two types of endpoints to access the bucket for faster data transfer: `.s3-accelerate.amazonaws.com` or `.s3-accelerate.dualstack.amazonaws.com` for the dual-stack endpoint. If you want to use standard data transfer, you can continue to use the regular endpoints.

You can point your Amazon S3 `PUT` object and `GET` object requests to the `s3-accelerate` endpoint domain name after you enable Transfer Acceleration. For example, suppose that you currently have a REST API application using [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPUT.html) that uses the hostname `{{amzn-s3-demo-bucket}}.s3.us-east-1.amazonaws.com` in the `PUT` request. To accelerate the `PUT`, you change the hostname in your request to `{{amzn-s3-demo-bucket}}.s3-accelerate.amazonaws.com`. To go back to using the standard upload speed, change the name back to `{{amzn-s3-demo-bucket}}.s3.us-east-1.amazonaws.com`.

After Transfer Acceleration is enabled, it can take up to 20 minutes for you to realize the performance benefit. However, the accelerate endpoint is available as soon as you enable Transfer Acceleration.

You can use the accelerate endpoint in the AWS CLI, AWS SDKs, and other tools that transfer data to and from Amazon S3. If you are using the AWS SDKs, some of the supported languages use an accelerate endpoint client configuration flag so you don't need to explicitly set the endpoint for Transfer Acceleration to `{{bucket-name}}.s3-accelerate.amazonaws.com`. For examples of how to use an accelerate endpoint client configuration flag, see [Enabling and using S3 Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-examples.html).

You can use all Amazon S3 operations through the transfer acceleration endpoints *except* for the following:

- [ListBuckets](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTServiceGET.html)
- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUT.html)
- [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketDELETE.html)

Also, Amazon S3 Transfer Acceleration does not support cross-Region copies using [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectCOPY.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-examples.html

```
$ aws configure set default.s3.use_accelerate_endpoint true
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-getting-started.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-getting-started.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because this page explains how to get started with Transfer Acceleration, and the borrowed command sets the AWS CLI to use the accelerate endpoint..

## Related

- [working-with-general-purpose-buckets](./README.md)
- [transfer-acceleration](./transfer-acceleration.md)
- [transfer-acceleration-examples](./transfer-acceleration-examples.md)
- [requesterpaysbuckets](./requesterpaysbuckets.md)
