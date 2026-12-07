---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/tables-require-kms.html
---

# Enforcing and scoping SSE-KMS use for tables and table buckets

## Signature / Usage

You can use S3 Tables resource-based policies, KMS key policies, IAM identity-based policies, or any combination of these, to enforce the use of SSE-KMS for S3 tables and table buckets. For more information on identity and resource polices for tables, see [Access management for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html). For information on writing key policies, see [Key policies](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the *AWS Key Management Service Developer Guide*. The following examples show how you can use policies to enforce SSE-KMS.

### Enforcing the use of SSE-KMS for all tables with a table bucket policy

This is an example of table bucket policy that prevents users from creating tables in a specific table bucket unless they encrypt tables with a specific AWS KMS key. To use this policy, replace the {{user input placeholders}} with your own information: 

#### JSON

Adapted (not in the official docs): the `Resource` of the two `CreateTable` Deny statements is the table bucket ARN itself (the official example appends `/*`, which does not match the `CreateTable` authorization target).

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "EnforceKMSEncryptionAlgorithm",
      "Effect": "Deny",
      "Principal": "*",
      "Action": [
        "s3tables:CreateTable"
      ],
      "Resource": [
        "{{arn:aws:s3tables:us-west-2:111122223333:bucket/example-table-bucket}}"
      ],
      "Condition": {
        "StringNotEquals": {
          "s3tables:sseAlgorithm": "aws:kms"
        }
      }
    },
    {
      "Sid": "EnforceKMSEncryptionKey",
      "Effect": "Deny",
      "Principal": "*",
      "Action": [
        "s3tables:CreateTable"
      ],
      "Resource": [
        "{{arn:aws:s3tables:us-west-2:111122223333:bucket/example-table-bucket}}"
      ],
      "Condition": {
        "StringNotEquals": {
          "s3tables:kmsKeyArn": "{{arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab}}"
        }
      }
    }
  ]
}
```

### Requiring users to use SSE-KMS encryption with an IAM policy

This IAM identity policy requires users to use a specific AWS KMS key for encryption when creating or configuring S3 Tables resources. To use this policy, replace the {{user input placeholders}} with your own information:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "RequireSSEKMSOnTables",
      "Action": [
          "s3tables:CreateTableBucket",
          "s3tables:PutTableBucketEncryption",
          "s3tables:CreateTable"
      ],
      "Effect": "Deny",
      "Resource": "*",
      "Condition": {
        "StringNotEquals": {
            "s3tables:sseAlgorithm": "aws:kms"
        }
      }
    },
    {
      "Sid": "RequireKMSKeyOnTables",
      "Action": [
          "s3tables:CreateTableBucket",
          "s3tables:PutTableBucketEncryption",
          "s3tables:CreateTable"
      ],
      "Effect": "Deny",
      "Resource": "*",
      "Condition": {
        "StringNotEquals": {
            "s3tables:kmsKeyArn": "{{<key_arn>}}"
        }
      }
    }
  ]
}
```

### Restricting the use of a key to a specific table bucket with a KMS key policy

This example KMS key policy allows the key to be used by a specific user only for encryption operations in a specific table bucket. This type of policy is useful for limiting access to a key in cross-account scenarios. To use this policy, replace the {{user input placeholders}} with your own information: 

#### JSON

```json
{
  "Version":"2012-10-17",
  "Id": "Id",
  "Statement": [
    {
      "Sid": "AllowPermissionsToKMS",
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::{{111122223333}}:root"
      },
      "Action": [
        "kms:GenerateDataKey",
        "kms:Decrypt"
      ],
      "Resource": "*",
      "Condition": {
        "StringLike": {
          "kms:EncryptionContext:aws:s3:arn": "{{<table-bucket-arn>}}/*"
        }
      }
    }
  ]
}
```

## Notes

- Adapted (not in the official docs): the source sets the `Resource` of both `s3tables:CreateTable` Deny statements to the table bucket ARN followed by `/*`; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, retrieved 2026-12-01) lists `TableBucket` as the resource type of `s3tables:CreateTable`, so the example uses the table bucket ARN without `/*`.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/tables-require-kms.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/tables-require-kms.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The key policy example that uses `"Resource": "*"` is verbatim from the source and is intentionally broad; the example restricts it with a `Condition` on `kms:EncryptionContext:aws:s3:arn`, and you should narrow it for real use. The examples with `"Principal": "*"` use `"Effect": "Deny"`.

## Related

- [security-for-s3-tables](./README.md)
- [Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-encryption.md)
- [Permission requirements for S3 Tables SSE-KMS encryption](./s3-tables-kms-permissions.md)
- [Specifying server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-specify.md)
- [Access management for S3 Tables](./s3-tables-setting-up.md)
- [IAM identity-based policies for S3 Tables](./s3-tables-identity-based-policies.md)
- [Resource-based policies for S3 Tables](./s3-tables-resource-based-policies.md)
- [AWS managed policies for S3 Tables](./s3-tables-security-iam-awsmanpol.md)
- [Managing access to a table or database with Lake Formation](./grant-permissions-tables.md)
- [VPC connectivity for S3 Tables](./s3-tables-vpc.md)
