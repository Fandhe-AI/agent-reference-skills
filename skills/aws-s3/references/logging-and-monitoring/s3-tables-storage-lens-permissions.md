---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html
---

# Setting Amazon S3 Storage Lens for Tables permissions

## Signature / Usage

Amazon S3 Storage Lens for Tables requires permissions in AWS Identity and Access Management (IAM) to authorize access to Amazon S3 Storage Lens for Tables actions. To grant these permissions, you use an identity-based IAM policy that you attach to IAM users, groups, or roles.

The IAM user or role must belong to the account that created or owns the configuration, unless both of the following conditions are true:
- Your account is a member of AWS Organizations.
- You were given access to create organization-level configurations by your management account as a delegated administrator.

  > [!NOTE]
  > You can't use your account's root user credentials to view Amazon S3 Storage Lens for Tables dashboards. To access the dashboards, you must grant the required IAM permissions to a new or existing IAM user. Then, sign in with those user credentials. For more information, see [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) in the *IAM User Guide*.
  > Using Amazon S3 Storage Lens for Tables on the Amazon S3 console can require multiple permissions. For example, to create or edit a configuration on the console, you need the following permissions:  
  > `s3tables:ListStorageLensConfigurations`
  > `s3tables:GetStorageLensConfiguration`
  > `s3tables:PutStorageLensConfiguration`

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html

Adapted (not in the official docs): `s3tables:ListStorageLensConfigurations` is moved to its own statement with `"Resource": "*"`, because it has no resource-level permission support and would be denied under the configuration ARN.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ManageStorageLensForTablesConfigurations",
      "Effect": "Allow",
      "Action": [
        "s3tables:PutStorageLensConfiguration",
        "s3tables:GetStorageLensConfiguration",
        "s3tables:DeleteStorageLensConfiguration",
        "s3tables:TagResource",
        "s3tables:UntagResource",
        "s3tables:ListTagsForResource"
      ],
      "Resource": "arn:aws:s3tables:{{us-east-1}}:{{your-account-id}}:storage-lens/*"
    },
    {
      "Sid": "ListStorageLensForTablesConfigurations",
      "Effect": "Allow",
      "Action": "s3tables:ListStorageLensConfigurations",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Setting account permissions to use Amazon S3 Storage Lens for Tables

To create and manage Amazon S3 Storage Lens for Tables configurations, you must have the following permissions, depending on which actions you want to perform:

The following table shows Amazon S3 Storage Lens for Tables related IAM permissions.

| Action | IAM permissions | 
| --- | --- | 
| Create or update a configuration in the Amazon S3 console. | `s3tables:ListStorageLensConfigurations`<br />`s3tables:GetStorageLensConfiguration`<br />`s3tables:PutStorageLensConfiguration` | 
| View a configuration in the Amazon S3 console. | `s3tables:ListStorageLensConfigurations`<br />`s3tables:GetStorageLensConfiguration`<br />`s3tables:GetStorageLensDashboard` | 
| Delete a configuration in the Amazon S3 console. | `s3tables:ListStorageLensConfigurations`<br />`s3tables:GetStorageLensConfiguration`<br />`s3tables:DeleteStorageLensConfiguration` | 
| Create or update a configuration by using the AWS CLI or an AWS SDK. | `s3tables:PutStorageLensConfiguration`<br />`s3tables:TagResource` (required if you specify `tags`)<br />`s3tables:UntagResource` (required if the request removes tags from an existing configuration)<br />`s3tables:CreateTableBucket` and `s3tables:PutTableBucketPolicy` (required if you enable `storageLensTableDestination`) | 
| View a configuration by using the AWS CLI or an AWS SDK. | `s3tables:GetStorageLensConfiguration` | 
| List configurations by using the AWS CLI or an AWS SDK. | `s3tables:ListStorageLensConfigurations` | 
| Delete a configuration by using the AWS CLI or an AWS SDK. | `s3tables:DeleteStorageLensConfiguration` | 
| Add or update resource tags on a configuration by using the AWS CLI or an AWS SDK. | `s3tables:TagResource` | 
| Remove resource tags from a configuration by using the AWS CLI or an AWS SDK. | `s3tables:UntagResource` | 
| List the resource tags on a configuration by using the AWS CLI or an AWS SDK. | `s3tables:ListTagsForResource` | 

> [!NOTE]
> You can use resource tags in an IAM policy to manage permissions. Amazon S3 Storage Lens for Tables configurations are taggable resources, so the standard `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, and `aws:TagKeys` condition keys are supported.
> An IAM user or role with these permissions can see metrics from table buckets, namespaces, and tables that they might not have direct permission to read or list objects from.
> For metrics exports, which are stored in a bucket in your account, read access to the exported files is granted by using the existing `s3:GetObject` permission in the IAM policy. For the destination bucket policy and the AWS KMS key policy that let Amazon S3 deliver your exports, see [Viewing Amazon S3 Storage Lens for Tables metrics using a data export](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-view-metrics-export.html).

### Setting permissions to use Amazon S3 Storage Lens for Tables with AWS Organizations

You can use Amazon S3 Storage Lens for Tables to collect metrics for all accounts that are part of your AWS Organizations hierarchy. The following table shows the actions and permissions related to using Amazon S3 Storage Lens for Tables with Organizations.

| Action | IAM permissions | 
| --- | --- | 
| Enable trusted access for Amazon S3 Storage Lens for Tables for your organization. | `organizations:EnableAWSServiceAccess` | 
| Disable trusted access for Amazon S3 Storage Lens for Tables for your organization. | `organizations:DisableAWSServiceAccess` | 
| Register a delegated administrator to create organization-level configurations. | `organizations:RegisterDelegatedAdministrator` | 
| Deregister a delegated administrator. | `organizations:DeregisterDelegatedAdministrator` | 
| Additional permissions to create organization-level configurations. | `organizations:DescribeOrganization`<br />`organizations:ListAccounts`<br />`organizations:ListAWSServiceAccessForOrganization`<br />`organizations:ListDelegatedAdministrators`<br />`iam:CreateServiceLinkedRole` | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-tables-storage-lens-helper-files.html (retrieved 2026-12-02): it is an IAM policy for the Amazon S3 Storage Lens for Tables actions that this page lists.
- Source inconsistency: the source says "`s3tables:GetStorageLensDashboard`" and lists `s3tables:` actions for the Storage Lens configuration operations; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/, retrieved 2026-12-01) as recorded in this skill's `references/iam-actions/` lists `s3:GetStorageLensDashboard` and no `s3tables:` Storage Lens actions, and `references/api/s3tables/operations-1.md` marks these operations "IAM actions: not listed in the Service Authorization Reference".
- Corrected from the official docs: the source says "| Create or update a configuration by using the AWS CLI or an AWS SDK. | `s3tables:PutStorageLensConfiguration` |"; the S3 Tables API model https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3tables/service/2018-05-10/s3tables-2018-05-10.json (commit of 2026-11-30, retrieved 2026-12-06; bundled in this skill's `references/api/s3tables/operations-1.md`) states for `PutStorageLensConfiguration` that you must also have `s3tables:TagResource` ("Required if you specify `tags`"), `s3tables:UntagResource` ("Required if the request removes tags from an existing configuration"), and `s3tables:CreateTableBucket` and `s3tables:PutTableBucketPolicy` ("Required if you enable `storageLensTableDestination`"), so the AWS CLI / AWS SDK row lists them.
- Source inconsistency: the console row "Create or update a configuration in the Amazon S3 console." is kept as in the source and lists only `s3tables:ListStorageLensConfigurations`, `s3tables:GetStorageLensConfiguration` and `s3tables:PutStorageLensConfiguration`. The API model above states the permissions for using the `PutStorageLensConfiguration` operation without limiting them to a client, so the conditional permissions in the AWS CLI / AWS SDK row (`s3tables:TagResource` if you specify `tags`, `s3tables:UntagResource` if the request removes tags from an existing configuration, `s3tables:CreateTableBucket` and `s3tables:PutTableBucketPolicy` if you enable `storageLensTableDestination`) also apply to both "Create or update a configuration" rows.
- Adapted from the official docs: `s3tables:ListStorageLensConfigurations` is split into a separate statement with `"Resource": "*"` because the Service Authorization Reference lists no resource type for it (account/Region-level list action).

## Related

- [logging-and-monitoring](./README.md)
- [Logging with AWS CloudTrail for S3 Tables](./s3-tables-logging.md)
- [AWS CloudTrail data event log file examples for S3 Tables](./s3-tables-log-files.md)
- [Logging requests for S3 Tables using server access logging](./s3-tables-server-logs.md)
- [Monitoring metrics with Amazon CloudWatch](./s3-tables-cloudwatch-metrics.md)
- [Metrics and dimensions](./s3-tables-metrics-dimensions.md)
- [Accessing CloudWatch metrics](./s3-tables-accessing-cloudwatch-metrics.md)
- [Managing CloudWatch metrics](./s3-tables-managing-cloudwatch-metrics.md)
- [Gaining visibility into your S3 Tables storage activity and usage with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens.md)
- [Understanding Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-understanding.md)
- [Amazon S3 Storage Lens for Tables metrics glossary](./s3-tables-storage-lens-metrics-glossary.md)
- [Create an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-creating.md)
- [Update an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-editing.md)
- [Disable an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-disabling.md)
- [Delete an Amazon S3 Storage Lens for Tables dashboard](./s3-tables-storage-lens-deleting.md)
- [List Amazon S3 Storage Lens for Tables dashboards](./s3-tables-storage-lens-listing.md)
- [View an Amazon S3 Storage Lens for Tables dashboard configuration details](./s3-tables-storage-lens-viewing.md)
- [Managing AWS resource tags with Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-manage-tags.md)
- [Add AWS resource tags to a configuration](./s3-tables-storage-lens-add-tags.md)
- [Retrieve AWS resource tags for a configuration](./s3-tables-storage-lens-get-tags.md)
- [Update AWS resource tags for a configuration](./s3-tables-storage-lens-update-tags.md)
- [Delete AWS resource tags from a configuration](./s3-tables-storage-lens-delete-tags.md)
- [Helper files for using Amazon S3 Storage Lens for Tables](./s3-tables-storage-lens-helper-files.md)
- [Viewing S3 Storage Lens for Tables metrics on the dashboards](./s3-tables-storage-lens-view-metrics-dashboard.md)
- [Using an AWS KMS key to encrypt your metrics exports](./s3-tables-storage-lens-encrypt-permissions.md)
- [Destination bucket policy for your metrics exports](./s3-tables-storage-lens-export-bucket-policy.md)
- [What is an Amazon S3 Storage Lens for Tables export manifest?](./s3-tables-storage-lens-whatis-metrics-export-manifest.md)
- [Understanding the Amazon S3 Storage Lens for Tables export schemas](./s3-tables-storage-lens-understanding-metrics-export-schema.md)
