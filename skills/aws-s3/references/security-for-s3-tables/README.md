# security-for-s3-tables

| Name | Description | Path |
| --- | --- | --- |
| Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets | Table buckets have a default encryption configuration that automatically encrypts tables by using server-side encryption with Amazon S3 managed keys (SSE-S3). | [s3-tables-kms-encryption.md](./s3-tables-kms-encryption.md) |
| Enforcing and scoping SSE-KMS use for tables and table buckets | You can use S3 Tables resource-based policies, KMS key policies, IAM identity-based policies, or any combination of these, to enforce the use of SSE-KMS for S3 tables and table buckets. | [tables-require-kms.md](./tables-require-kms.md) |
| Permission requirements for S3 Tables SSE-KMS encryption | Learn how to create permissions policies for using SSE-KMS with S3 tables and table buckets. | [s3-tables-kms-permissions.md](./s3-tables-kms-permissions.md) |
| Specifying server-side encryption with AWS KMS keys (SSE-KMS) in table buckets | Learn how to encrypt your tables and table buckets with AWS KMS. | [s3-tables-kms-specify.md](./s3-tables-kms-specify.md) |
| Access management for S3 Tables | In S3 Tables resources include table buckets and the tables that they contain. | [s3-tables-setting-up.md](./s3-tables-setting-up.md) |
| IAM identity-based policies for S3 Tables | Learn about using IAM identity-based permissions policies to control access to your S3 Tables tables and table buckets. | [s3-tables-identity-based-policies.md](./s3-tables-identity-based-policies.md) |
| Resource-based policies for S3 Tables | Learn about using resource-based permissions policies to control access to your S3 Tables tables and table buckets. | [s3-tables-resource-based-policies.md](./s3-tables-resource-based-policies.md) |
| AWS managed policies for S3 Tables | Learn about AWS managed policies for S3 Tables and recent changes to those policies. | [s3-tables-security-iam-awsmanpol.md](./s3-tables-security-iam-awsmanpol.md) |
| Managing access to a table or database with Lake Formation | If your table buckets are integrated with the AWS analytics service using Lake Formation, then Lake Formation manages access to your tables and requires that each IAM principal (user or role) be authorized to perform actions them. | [grant-permissions-tables.md](./grant-permissions-tables.md) |
| VPC connectivity for S3 Tables | Learn how to use VPC endpoints for Amazon S3 Tables. | [s3-tables-vpc.md](./s3-tables-vpc.md) |
