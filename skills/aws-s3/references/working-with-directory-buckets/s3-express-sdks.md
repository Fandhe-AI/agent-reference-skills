---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-SDKs.html
---

# Working with directory buckets by using the S3 console, AWS CLI, and AWS SDKs

## Signature / Usage

You can work with the S3 Express One Zone storage class and directory buckets by using the AWS SDKs, Amazon S3 console, AWS Command Line Interface (AWS CLI), and Amazon S3 REST API.

### S3 Console

To get started using the S3 console, follow these steps:
- [Creating directory buckets in an Availability Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create.html)
- [Emptying a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.html)
- [Deleting a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html)

For a full tutorial, see [Tutorial: Getting started with S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-getting-started.html).

### AWS SDKs

S3 Express One Zone supports the following AWS SDKs:
- AWS SDK for C\+\+
- AWS SDK for Go v2
- AWS SDK for Java 2.x
- AWS SDK for JavaScript v3
- AWS SDK for .NET
- AWS SDK for PHP
- AWS SDK for Python (Boto3)
- AWS SDK for Ruby
- AWS SDK for Kotlin
- AWS SDK for Rust

When you're working with S3 Express One Zone, we recommend using the latest version of the AWS SDKs. The supported AWS SDKs for S3 Express One Zone handle session establishment, refreshment, and termination on your behalf. This means that you can immediately start using API operations after you download and install the AWS SDKs and configure the necessary IAM permissions. For more information, see [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html).

For information about the AWS SDKs, including how to download and install them, see [Tools to Build on AWS](https://aws.amazon.com/developer/tools/).

For AWS SDK examples, see the following:
- [Creating directory buckets in an Availability Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create.html)
- [Emptying a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.html)
- [Deleting a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html)

### AWS Command Line Interface (AWS CLI)

You can use the AWS Command Line Interface (AWS CLI) to create directory buckets and use supported Regional and Zonal endpoint API operations for S3 Express One Zone.

To get started with the AWS CLI, see [Get started with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html) in the *AWS CLI Command Reference*.

> [!NOTE]
> To use directory buckets with the [high-level `aws s3` commands](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html), update your AWS CLI to the latest version. For more information about how to install and configure the AWS CLI, see [Install or update the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS CLI Command Reference*.

For AWS CLI examples, see the following:
- [Creating directory buckets in an Availability Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create.html)
- [Emptying a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-empty.html)
- [Deleting a directory bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-delete.html)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.html

```bash
aws s3api list-objects-v2 \
    --bucket amzn-s3-demo-bucket--usw2-az1--x-s3 \
    --prefix '2024/' \
    --delimiter '/'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-SDKs.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-SDKs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it shows an AWS CLI command against a directory bucket.

## Related

- [working-with-directory-buckets](./README.md)
- [Creating directory buckets in an Availability Zone](./directory-bucket-create.md)
- [Emptying a directory bucket](./directory-bucket-empty.md)
- [Deleting a directory bucket](./directory-bucket-delete.md)
