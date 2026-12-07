---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-security-iam-awsmanpol.html
---

# AWS managed policies for S3 Tables

## Signature / Usage

An AWS managed policy is a standalone policy that is created and administered by AWS. AWS managed policies are designed to provide permissions for many common use cases so that you can start assigning permissions to users, groups, and roles.

Keep in mind that AWS managed policies might not grant least-privilege permissions for your specific use cases because they're available for all AWS customers to use. We recommend that you reduce permissions further by defining [customer managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#customer-managed-policies) that are specific to your use cases.

You cannot change the permissions defined in AWS managed policies. If AWS updates the permissions defined in an AWS managed policy, the update affects all principal identities (users, groups, and roles) that the policy is attached to. AWS is most likely to update an AWS managed policy when a new AWS service is launched or new API operations become available for existing services.

For more information, see [AWS managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#aws-managed-policies) in the *IAM User Guide*.

### AWS managed policy: AmazonS3TablesFullAccess

You can attach the `AmazonS3TablesFullAccess` policy to your IAM identities. This policy grants permissions that allow full access to Amazon S3 Tables. For more information about this policy, see [AmazonS3TablesFullAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonS3TablesFullAccess.html).

### AWS managed policy: AmazonS3TablesReadOnlyAccess

You can attach the `AmazonS3TablesReadOnlyAccess` policy to your IAM identities. This policy grants permissions that allow read-only access to Amazon S3 Tables. For more information about this policy, see [AmazonS3TablesReadOnlyAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonS3TablesReadOnlyAccess.html).

### AWS managed policy: AmazonS3TablesLakeFormationServiceRole

You can attach the `AmazonS3TablesLakeFormationServiceRole` policy to your IAM identities. This policy grants permissions that allow the AWS Lake Formation service role access to S3 Tables. AWS KMS permissions are used to allow Lake Formation to access encrypted tables. For more information about this policy, see [AmazonS3TablesLakeFormationServiceRole](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonS3TablesLakeFormationServiceRole.html).

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-identity-based-policies.html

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

## Options / Props

### Amazon S3 Tables updates to AWS managed policies

View details about updates to AWS managed policies for Amazon S3 Tables since S3 Tables began tracking these changes.

| Change | Description | Date | 
| --- | --- | --- | 
| Amazon S3 Tables updated `AmazonS3TablesFullAccess`. | S3 Tables updated the AWS-managed policy called `AmazonS3TablesFullAccess`. This update grants permission to pass a role to the S3 Tables Replication service. | December 2, 2025 | 
| Amazon S3 Tables added `AmazonS3TablesLakeFormationServiceRole`. | S3 Tables added a new AWS-managed policy called `AmazonS3TablesLakeFormationServiceRole`. This policy grants permissions that allows the Lake Formation service role access to S3 Tables.  | May 19, 2025 | 
| Amazon S3 Tables added `AmazonS3TablesFullAccess`. | S3 Tables added a new AWS-managed policy called `AmazonS3TablesFullAccess`. This policy grants permissions that allow full access to Amazon S3 Tables.  | December 03, 2024 | 
| Amazon S3 Tables added `AmazonS3TablesReadOnlyAccess`. | S3 Tables added a new AWS-managed policy called `AmazonS3TablesReadOnlyAccess`. This policy grants permissions to allow read-only access to Amazon S3 Tables.  | December 03, 2024 | 
| Amazon S3 Tables started tracking changes. | Amazon S3 Tables started tracking changes for its AWS managed policies. | December 03, 2024 | 

## Notes

- Adapted (not in the official docs): `s3tables:ListTableBuckets` is split into its own statement with `"Resource": "*"`; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, retrieved 2026-12-01) lists no resource type for `s3tables:ListTableBuckets`, so a statement whose `Resource` is a table bucket ARN does not allow it.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-security-iam-awsmanpol.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-security-iam-awsmanpol.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-identity-based-policies.html (retrieved 2026-12-02): the source page has no code, so an identity-based policy is borrowed from the page "IAM identity-based policies" of this skill, because it shows the kind of S3 Tables policy that the AWS managed policies on this page provide.

## Related

- [security-for-s3-tables](./README.md)
- [Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-encryption.md)
- [Enforcing and scoping SSE-KMS use for tables and table buckets](./tables-require-kms.md)
- [Permission requirements for S3 Tables SSE-KMS encryption](./s3-tables-kms-permissions.md)
- [Specifying server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-specify.md)
- [Access management for S3 Tables](./s3-tables-setting-up.md)
- [IAM identity-based policies for S3 Tables](./s3-tables-identity-based-policies.md)
- [Resource-based policies for S3 Tables](./s3-tables-resource-based-policies.md)
- [Managing access to a table or database with Lake Formation](./grant-permissions-tables.md)
- [VPC connectivity for S3 Tables](./s3-tables-vpc.md)
