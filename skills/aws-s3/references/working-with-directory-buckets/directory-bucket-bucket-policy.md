---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-bucket-policy.html
---

# Managing directory bucket policies

## Signature / Usage

You can add, delete, update, and view bucket policies for Amazon S3 directory buckets by using the Amazon S3 console, the AWS SDKs and the AWS CLI. For more information, see the following topics. For more information about supported AWS Identity and Access Management (IAM) actions, see [Authorizing Regional endpoint API operations with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html). For example bucket policies for directory buckets, see [Example bucket policies for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html).

### Adding a bucket policy

To add a bucket policy to a directory bucket, you can use the Amazon S3 console, the AWS SDKs, or the AWS CLI.

#### Using the S3 console

**To create or edit a bucket policy**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Directory buckets**.

1. In the **Directory buckets** list, choose the name of the bucket that you want to add a policy to.

1. Choose the **Permissions** tab.

1. Under **Bucket policy**, choose **Edit**. The **Edit bucket policy** page appears.

1. To generate a policy automatically, choose **Policy generator**.

   If you choose **Policy generator**, the AWS Policy Generator opens in a new window.

   If you don't want to use the AWS Policy Generator, you can add or edit JSON statements in the **Policy** section.

   1. On the **AWS Policy Generator** page, for **Select Type of Policy**, choose **S3 Bucket Policy**.

   1. Add a statement by entering the information in the provided fields, and then choose **Add Statement**. Repeat this step for as many statements as you want to add. For more information about these fields, see the [IAM JSON policy elements reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html) in the *IAM User Guide*.

      > [!NOTE]
      > For your convenience, the **Edit bucket policy** page displays the **Bucket ARN** (Amazon Resource Name) of the current bucket above the **Policy** text field. You can copy this ARN for use in the statements on the **AWS Policy Generator** page.

   1. After you finish adding statements, choose **Generate Policy**.

   1. Copy the generated policy text, choose **Close**, and return to the **Edit bucket policy** page in the Amazon S3 console.

1. In the **Policy** box, edit the existing policy or paste the bucket policy from the AWS Policy Generator. Make sure to resolve security warnings, errors, general warnings, and suggestions before you save your policy.

> [!NOTE]
> Bucket policies are limited to 20 KB in size.

1. Choose **Save changes**, which returns you to the **Permissions** tab.

#### Using the AWS CLI

This example shows how to add a bucket policy to a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api put-bucket-policy --bucket {{bucket-base-name}}--{{zone-id}}--x-s3 --policy file://bucket_policy.json
```

bucket\_policy.json:

*JSON*

Adapted (not in the official docs): `"Action": "s3express*"` is written as `"Action": "s3express:CreateSession"`, because a directory bucket policy supports only the `s3express:CreateSession` action (see PutBucketPolicy in the API reference); administrative permissions are granted by IAM identity-based policies.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AdminPolicy",
            "Effect": "Allow",
            "Principal": {
                "AWS": "{{111122223333}}"
            },
            "Action": "s3express:CreateSession",
            "Resource": "arn:aws:s3express:us-west-2:{{111122223333}}:bucket/amzn-s3-demo-bucket--usw2-az1--x-s3"
        }
    ]
}
```

For more information, see [put-bucket-policy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/put-bucket-policy.html) in the AWS Command Line Interface.

### Viewing a bucket policy

To view a bucket policy for a directory bucket, use the following examples.

#### Using the AWS CLI

This example shows how to view the bucket policy attached to a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api get-bucket-policy --bucket {{bucket-base-name}}--{{zone-id}}--x-s3
```

For more information, see [get-bucket-policy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-bucket-policy.html) in the AWS Command Line Interface.

### Deleting a bucket policy

To delete a bucket policy for a directory bucket, use the following examples.

#### Using the AWS CLI

This example shows how to delete a bucket policy for a directory bucket by using the AWS CLI. To use the command replace the {{user input placeholders}} with your own information.

```bash
aws s3api delete-bucket-policy --bucket {{bucket-base-name}}--{{zone-id}}--x-s3
```

For more information, see [delete-bucket-policy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/delete-bucket-policy.html) in the AWS Command Line Interface.

### Viewing directory bucket properties

You can view and configure the properties for an Amazon S3 directory bucket by using the Amazon S3 console. For more information, see [Working with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

#### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Directory buckets**.

1. In the **Directory buckets** list, choose the name of the bucket that you want to view the properties for.

1. Choose the **Properties** tab.

1. On the **Properties** tab, you can view the following properties for the bucket:
   - **Directory bucket overview** – You can see the AWS Region, Zone (Availability Zone or Local Zone), Amazon Resource Name (ARN), and creation date for the bucket.
   - **Server-side encryption settings** – Amazon S3 applies server-side encryption with Amazon S3 managed keys (SSE-S3) as the base level of encryption for all S3 buckets. Amazon S3 encrypts an object before saving it to a disk and decrypts the object when you download it. For more information, see [Setting and monitoring default encryption for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-bucket-encryption.html).

     For more information about supported features for directory buckets, see [Creating and using directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-working).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-bucket-policy.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-bucket-policy.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-view.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-view.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Viewing directory bucket properties" (decision 2026-12-02).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "**Bucket ARN **"; written as "**Bucket ARN**" so that the emphasis markers enclose the text (MD037).
<!-- markdownlint-enable MD037 -->
- Adapted (not in the official docs): the source writes `"Action": "s3express*"` without a colon; the example uses `"Action": "s3express:CreateSession"`, the only action a directory bucket policy supports. The example allows the account principal to create sessions for the bucket; grant administrative permissions through IAM identity-based policies, not the bucket policy.
- Destructive: `aws s3api delete-bucket-policy` removes the bucket policy of the target bucket; the command is kept verbatim with its `--bucket` target.

## Related

- [Authenticating and authorizing for directory buckets in Local Zones](./iam-directory-bucket-lz.md)
- [Creating directory buckets in an Availability Zone](./directory-bucket-create.md)
- [Deleting a directory bucket](./directory-bucket-delete.md)
- [working-with-directory-buckets](./README.md)
