---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html
---

# Access management for S3 Tables

## Signature / Usage

In S3 Tables resources include table buckets and the tables that they contain. The root user of the AWS account that created the resource (the resource owner) and AWS Identity and Access Management (IAM) users within that account that have the necessary permissions can access a resource that they created. The resource owner specifies who else can access the resource and the actions that they are allowed to perform on the resource. Amazon S3 has various access management tools that you can use to grant others access to your S3 resources. If you've integrated your tables with AWS Lake Formation, then you can also manage fine-grained access to your tables and namespaces. The following topics provide you with an overview of resources, IAM actions, and condition keys for S3 Tables. They also provide examples for both resource-based and identity-based policies for S3 Tables.

### Resources

S3 Tables resources include table buckets and the tables that they contain.
- Table buckets – Table buckets are specifically designed for tables and provider higher transactions per seconds (TPS) and better query throughput compared to self-managed tables in general purpose S3 buckets. Table buckets deliver the same durability, availability, scalability, and performance characteristics as Amazon S3 general purpose buckets. 
- Tables – Tables in your table buckets are stored in Apache Iceberg format. You can query these tables using standard SQL in query engines that support Iceberg.

Amazon Resource Names (ARNs) for tables and table buckets contain the `s3tables` namespace, the AWS Region, the AWS account ID, and the bucket name. To access and perform actions on your tables and table buckets, you must use the following ARN formats:
- Table ARN format:

  `arn:aws:s3tables:{{us-west-2}}:{{111122223333}}:bucket/{{amzn-s3-demo-bucket}}/table/{{demo-tableID}}`

### Security for S3 Tables

 Amazon S3 provides a variety of security features and tools. The following is a list of these features and tools supported by S3 Tables. Proper application of these tools can help ensure that your resources are protected and accessible only to the intended users. 

**Identity-based policies**  
[Identity-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html) are attached to an IAM user, group, or role. You can use identity-based policies to grant an IAM identity access to your table buckets or tables. By default, users and roles don't have permission to create and modify tables and table buckets. They also can't perform tasks by using S3 console, AWS CLI, or Amazon S3 REST APIs. You can create IAM users, groups, and roles in your account and attach access policies to them. You can then grant access to your resources. To create and access table buckets and tables, an IAM administrator must grant the necessary permissions to the AWS Identity and Access Management (IAM) role or users. For more information, see [Access management for S3 Tables](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html). 

**Resource-based policies**  
[Resource-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_identity-vs-resource.html) are attached to a resource. You can create resource-based policies for table buckets and tables. You can use a table bucket policy to control table bucket and namespace-level API access permissions. You can also use a table bucket policy to control table-level API permissions on multiple tables in a bucket. Depending on the policy definition, the permissions attached to the bucket can apply to all or specific tables in the bucket. You can also use a table policy to grant table-level API access permissions to individual tables in the bucket.

When S3 Tables receives a request to perform a table bucket operation or a table operation, it first verifies that the requester has the necessary permissions. It evaluates all the relevant access policies, user policies, and resource-based policies in deciding whether to authorize the request (IAM user policy, IAM role policy, table bucket policy, and table policy). With table bucket policies and table policies, you can personalize access to your resources to ensure that only the identities you have approved can access your resources and perform actions on them. For more information, see [Access management for S3 Tables.](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html) 

**AWS Organizations service control policies (SCPs) for S3 Tables.**  
You can use Amazon S3 Tables in Service Control Policies (SCPs) to manage permissions to users in your organization. Similar to IAM and resource policies, all table and bucket level actions are referenced as part of `s3tables` namespace in the policies. For more information, see [Service control policies (SCPs)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) in the *AWS Organizations User Guide.*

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

### Actions for S3 Tables

In an identity-based policy or resource-based policy, you define which S3 Tables actions are allowed or denied for specific IAM principals. Tables actions correspond to bucket and table-level API operations. All actions are part of a unique IAM namespace: `s3tables`.

The following are supported actions for table buckets. You can specify the following actions in the `Action` element of an IAM policy or resource policy.

| Action | Description | Access level | Cross-account access | 
| --- | --- | --- | --- | 
| s3tables:CreateTableBucket | Grants permissions to create a table bucket | Write | No | 
| s3tables:GetTableBucket | Grants permission to retrieve a table bucket ARN, table bucket name, and create date. | Write | Yes | 
| s3tables:ListTableBuckets | Grants permission to list all table buckets in this account. | Read | No | 
| s3tables:CreateNamespace | Grants permission to create a name space in a table bucket | Write | Yes | 
| s3tables:GetNamespace | Grants permission to retrieve namespace details | Read | Yes | 
| s3tables:ListNamespaces | Grants permission to list all namespaces on the table bucket. | Read | Yes | 
| s3tables:DeleteNamespace | Grants permission to delete a namespace in a table bucket | Write | Yes | 
| s3tables:DeleteTableBucket | Grants permission to delete the bucket  | Write | Yes  | 
| s3tables:PutTableBucketPolicy | Grants permission to add or replace a bucket policy | Permissions Management | No | 
| s3tables:GetTableBucketPolicy | Grants permission to retrieve the bucket policy | Read | No | 
| s3tables:DeleteTableBucketPolicy | Grants permission to delete the bucket policy | Permissions Management | No | 
| s3tables:GetTableBucketMaintenanceConfiguration | Grants permission to retrieve the maintenance configuration for a table bucket | Read | Yes  | 
| s3tables:PutTableBucketMaintenanceConfiguration | Grants permission to add or replace the maintenance configuration for a table bucket | Write | Yes | 
| s3tables:PutTableBucketEncryption | Grants permission to add or replace the encryption configuration for a table bucket | Write | No | 
| s3tables:GetTableBucketEncryption | Grants permission to retrieve the encryption configuration for a table bucket | Read | No | 
| s3tables:DeleteTableBucketEncryption | Grants permission to delete the encryption configuration for a table bucket | Write | No | 

The following actions are supported for tables:

| Action | Description | Access level | Cross-account access | 
| --- | --- | --- | --- | 
| s3tables:GetTableMaintenanceConfiguration | Grants permission to retrieve the maintenance configuration for a table | Read | Yes | 
| s3tables:PutTableMaintenanceConfiguration |  Grants permission to add or replace the maintenance configuration for a table | Write | Yes | 
| s3tables:PutTablePolicy | Grants permission to add or replace a table policy | Permissions Management | No | 
| s3tables:GetTablePolicy | Grants permission to retrieve the table policy | Read | No | 
| s3tables:DeleteTablePolicy | Grants permission to delete the table policy | Permissions management | No | 
| s3tables:CreateTable | Grants permission to create a table in a table bucket | Write | Yes | 
| s3tables:GetTable | Grants permission to retrieve a table information | Read | Yes | 
| s3tables:GetTableMetadataLocation | Grants permission to retrieve the table root pointer (metadata file) | Read | Yes  | 
| s3tables:ListTables | Grants permission to list all tables in a table bucket | Read | Yes  | 
| s3tables:RenameTable | Grant permissions to change the name of a table. | Write | Yes  | 
| s3tables:UpdateTableMetadataLocation | Grants permission to update table root pointer (metadata file) | Write | Yes  | 
| s3tables:GetTableData | Grants permission to read the table metadata and data objects stored in the table bucket | Read | Yes | 
| s3tables:PutTableData | Grants permission to write the table metadata and data objects stored in the table bucket | Write | Yes | 
| s3tables:GetTableEncryption  | Grants permission to retrieve the encryption settings for a table | Write | No | 
| s3tables:PutTableEncryption  | Grants permission to add encryption to a table | Write | No | 
| s3tables:DeleteTable | Grants permission to delete a table from a table bucket | Write | Yes | 

To perform table-level read and write actions, S3 Tables supports Amazon S3 API operations such as `GetObject` and `PutObject`. The following table provides a list of object-level actions. When granting read and write permissions to your tables, you use the following actions.

| Action | S3 object APIs | 
| --- | --- | 
| s3tables:GetTableData | GetObject, ListParts, HeadObject | 
| s3tables:PutTableData | PutObject, CreateMultipartUpload, CompleteMultipartUpload,  UploadPart, AbortMultipartUpload | 

For example, if a user has `GetTableData` permissions, then they can read all the files associated with the table, such as its metadata file, manifest, manifest list files, and parquet data files.

### Condition keys for S3 Tables

S3 Tables supports [AWS global condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html).

Additionally, S3 Tables defines the following condition keys that you can use in an access policy.

| Condition key | Description | Type | 
| --- | --- | --- | 
|  s3tables:tableName |  Filters access by the name of the tables in the table bucket. You can use the `s3tables:tableName` condition key to write IAM, or table bucket policies that restrict user or application access to only the tables that meet this name condition. <br /> It's important to note that if you use the `s3tables:tableName` condition key to control access then changes in tables’ name could impact these policies.Example value:"s3tables:tableName":"department\*" | String | 
|  s3tables:namespace | Filters access by the namespaces created in the table bucket. <br />You can use the `s3tables:namespace` condition key to write IAM, table, or table bucket policies that restrict user or application access to tables that are part of a specific namespace. *Example value:* `"s3tables:namespace":"hr" ` <br />It's important to note that if you use the `s3tables:namespace` condition key to control access, then changes in namespaces could impact these policies. | String | 
|  s3tables:SSEAlgorithm | Filters access by the server-side encryption algorithm used to encrypt a table. <br />You can use the `s3tables:SSEAlgorithm` condition key to write IAM, table, or table bucket policies that restrict user or application access to tables that are encrypted with a certain encryption type. *Example value:* `"s3tables:SSEAlgorithm":"aws:kms" ` <br />It's important to note that if you use the `s3tables:SSEAlgorithm` condition key to control access, then changes in encryption could impact these policies. | String | 
|  s3tables:KMSKeyArn | Filters access by the AWS KMS key ARN for the key used to encrypt a table<br />You can use the `s3tables:KMSKeyArn` condition key to write IAM, table, or table bucket policies that restrict user or application access to tables that are encrypted with a specific KMS key. <br />It's important to note that if you use the `s3tables:KMSKeyArn` condition key to control access, then changing your KMS key could impact these policies. | ARN | 

## Notes

- Omitted: the paragraph "When you use an action in a policy, you usually allow or deny access to the API operation with the same name. ..." under "Actions for S3 Tables". Its example says `s3tables:GetTableData` covers a `ListMultiparts` API operation, which does not exist in the Amazon S3 API, and the action table on the same page maps `s3tables:GetTableData` to `GetObject, ListParts, HeadObject`; the intended operation cannot be confirmed from a primary source.
- Adapted (not in the official docs): `s3tables:ListTableBuckets` is split into its own statement with `"Resource": "*"`; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3tables.html, retrieved 2026-12-01) lists no resource type for `s3tables:ListTableBuckets`, so a statement whose `Resource` is a table bucket ARN does not allow it.
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-setting-up.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-security-overview.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-security-overview.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Security for S3 Tables" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-identity-based-policies.html (retrieved 2026-12-02): the source page has no code, so an identity-based policy is borrowed from the page "IAM identity-based policies" of this skill, because it shows how the resources and actions listed on this page are used in a policy.

## Related

- [security-for-s3-tables](./README.md)
- [Using server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-encryption.md)
- [Enforcing and scoping SSE-KMS use for tables and table buckets](./tables-require-kms.md)
- [Permission requirements for S3 Tables SSE-KMS encryption](./s3-tables-kms-permissions.md)
- [Specifying server-side encryption with AWS KMS keys (SSE-KMS) in table buckets](./s3-tables-kms-specify.md)
- [IAM identity-based policies for S3 Tables](./s3-tables-identity-based-policies.md)
- [Resource-based policies for S3 Tables](./s3-tables-resource-based-policies.md)
- [AWS managed policies for S3 Tables](./s3-tables-security-iam-awsmanpol.md)
- [Managing access to a table or database with Lake Formation](./grant-permissions-tables.md)
- [VPC connectivity for S3 Tables](./s3-tables-vpc.md)
