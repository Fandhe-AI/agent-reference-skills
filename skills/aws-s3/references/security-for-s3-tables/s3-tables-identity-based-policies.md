---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-identity-based-policies.html
---

# IAM identity-based policies for S3 Tables

## Signature / Usage

By default, users and roles don't have permission to create or modify tables and table buckets. They also can't perform tasks by using the s3 console, AWS Command Line Interface (AWS CLI), or Amazon S3 REST APIs. To create and access table buckets and tables, an AWS Identity and Access Management (IAM) administrator must grant the necessary permissions to the IAM role or users. To learn how to create an IAM identity-based policy by using these example JSON policy documents, see [Creating IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html) in the *IAM User Guide*. 

The following topic includes examples of IAM identity-based policies. To use the following example policies, replace the {{user input placeholders}} with your own information.

### Example 1: Allow access to create and use table buckets

**.**

#### JSON

Adapted (not in the official docs): `s3tables:ListTableBuckets` does not support resource-level permissions, so it is moved to a separate statement with `"Resource": "*"`.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowBucketActions",
            "Effect": "Allow",
            "Action": [
                "s3tables:CreateTableBucket",
                "s3tables:PutTableBucketPolicy",
                "s3tables:GetTableBucketPolicy",
                "s3tables:GetTableBucket"
            ],
            "Resource": "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/*"
        },
        {
            "Sid": "AllowListTableBuckets",
            "Effect": "Allow",
            "Action": "s3tables:ListTableBuckets",
            "Resource": "*"
        }
    ]
}
```

### Example 2: Allow access to create and use tables in a table bucket

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowBucketActions",
            "Effect": "Allow",
            "Action": [
                "s3tables:GetTableBucket",
                "s3tables:ListTables",
                "s3tables:CreateTable",
                "s3tables:PutTableData",
                "s3tables:GetTableData",
                "s3tables:GetTable",
                "s3tables:GetTableMetadataLocation",
                "s3tables:UpdateTableMetadataLocation",
                "s3tables:GetNamespace",
                "s3tables:CreateNamespace",
                "s3tables:ListNamespaces"
            ],
            "Resource": [
                "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket}}",
                "arn:aws:s3tables:{{us-east-1}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket}}/table/*"
            ]
        }
    ]
}
```

## Notes

- Adapted (not in the official docs): `s3tables:ListTableBuckets` is split into its own statement with `"Resource": "*"`; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, retrieved 2026-12-01) lists no resource type for `s3tables:ListTableBuckets`, so a statement whose `Resource` is a table bucket ARN does not allow it.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-identity-based-policies.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-identity-based-policies.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [security-for-s3-tables](./README.md)
- [Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-encryption.md)
- [Enforcing and scoping SSE-KMS use for tables and table buckets](./tables-require-kms.md)
- [Permission requirements for S3 Tables SSE-KMS encryption](./s3-tables-kms-permissions.md)
- [Specifying server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-specify.md)
- [Access management for S3 Tables](./s3-tables-setting-up.md)
- [Resource-based policies for S3 Tables](./s3-tables-resource-based-policies.md)
- [AWS managed policies for S3 Tables](./s3-tables-security-iam-awsmanpol.md)
- [Managing access to a table or database with Lake Formation](./grant-permissions-tables.md)
- [VPC connectivity for S3 Tables](./s3-tables-vpc.md)
