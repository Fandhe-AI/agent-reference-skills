---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables-permissions.html
---

# Permissions for S3 Storage Lens tables

## Signature / Usage

To work with S3 Storage Lens data exported to S3 Tables, you need appropriate AWS Identity and Access Management (IAM) permissions. This topic covers the permissions required for exporting metrics and managing encryption.

### Permissions for metrics export to S3 Tables

To create and work with S3 Storage Lens tables and table buckets, you must have certain `s3tables` permissions. At a minimum, to configure S3 Storage Lens to S3 Tables, you must have the following `s3tables` permissions:
- `s3tables:CreateTableBucket` – This permission allows you to create an AWS-managed table bucket. All S3 Storage Lens metrics in your account are stored in a single AWS-managed table bucket named `aws-s3`.
- `s3tables:PutTableBucketPolicy` – S3 Storage Lens uses this permission to set a table bucket policy that allows `systemtables.s3.amazonaws.com` access to the bucket so that logs can be delivered.

> [!IMPORTANT]
> If you remove permissions for the service principal `systemtables.s3.amazonaws.com`, S3 Storage Lens will not be able to update the S3 tables with data based on your configuration. We recommend adding other access control policies in addition to the policy already provided, instead of editing the canned policy that is added when your table bucket is set up.

> [!NOTE]
> A separate S3 table for each type of metric export is created for each Storage Lens configuration. If you have multiple Storage Lens configurations in the Region, separate tables are created for additional configurations. For example, there are three types of tables available for your S3 table bucket.

### Permissions for AWS KMS encrypted tables

All data in S3 tables including S3 Storage Lens metrics are encrypted with SSE-S3 encryption by default. You can choose to encrypt your Storage Lens metrics report with AWS KMS keys (SSE-KMS). If you choose to encrypt your S3 Storage Lens metric reports with KMS keys, you must have additional permissions.

1. The user or IAM role needs the following permissions. You can grant these permissions by using the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).
   - `kms:DescribeKey` on the AWS KMS key used

1. On the key policy for the AWS KMS key, you need the following permissions. You can grant these permissions by using the AWS KMS console at [https://console.aws.amazon.com/kms](https://console.aws.amazon.com/kms). To use this policy, replace the ` {{user input placeholders}} ` with your own information.

   ```json
   {
       "Version": "2012-10-17",
       "Statement": [
           {
               "Sid": "EnableSystemTablesKeyUsage",
               "Effect": "Allow",
               "Principal": {
                   "Service": "systemtables.s3.amazonaws.com"
               },
               "Action": [
                   "kms:DescribeKey",
                   "kms:GenerateDataKey",
                   "kms:Decrypt"
               ],
               "Resource": "arn:aws:kms:{{us-east-1}}:{{111122223333}}:key/{{key-id}}",
               "Condition": {
                   "StringEquals": {
                       "aws:SourceAccount": "{{111122223333}}"
                   }
               }
           },
           {
               "Sid": "EnableKeyUsage",
               "Effect": "Allow",
               "Principal": {
                   "Service": "maintenance.s3tables.amazonaws.com"
               },
               "Action": [
                   "kms:GenerateDataKey",
                   "kms:Decrypt"
               ],
               "Resource": "arn:aws:kms:{{us-east-1}}:{{111122223333}}:key/{{key-id}}",
               "Condition": {
                   "StringLike": {
                       "kms:EncryptionContext:aws:s3:arn": "{{<table-bucket-arn>}}/*"
                   }
               }
           }
       ]
   }
   ```

### Service-linked role for S3 Storage Lens

Corrected from the official docs: the S3 Storage Lens service-linked role AWSServiceRoleForS3StorageLens is used for AWS Organizations access only, not for writing to S3 Tables.

The S3 Storage Lens service-linked role AWSServiceRoleForS3StorageLens is created when you create a dashboard configuration and grants S3 Storage Lens access to AWS Organizations resources on your behalf. Its permissions are the following `organizations:*` actions only (see "Enabling trusted access for S3 Storage Lens" below):
- `organizations:DescribeOrganization`
- `organizations:ListAccounts`
- `organizations:ListAWSServiceAccessForOrganization`
- `organizations:ListDelegatedAdministrators`

The service-linked role does not grant `s3tables:*` permissions. Writing metrics to the `aws-s3` table bucket is permitted separately, by the table bucket resource policy that allows the `systemtables.s3.amazonaws.com` service principal (see the policy above and `s3tables:PutTableBucketPolicy`). For more information about service-linked roles, see [Using service-linked roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html) in the *IAM User Guide*.

### Best practices for permissions

Follow these best practices when configuring permissions for S3 Storage Lens tables:
- **Use least privilege** - Grant only the permissions required for specific tasks. For example, if users only need to query data, don't grant permissions to modify Storage Lens configurations.
- **Use IAM roles** - Use IAM roles instead of long-term access keys for applications and services that access S3 Storage Lens tables.
- **Enable AWS CloudTrail** - Enable CloudTrail logging to monitor access to S3 Storage Lens tables and track permission changes.
- **Use resource-based policies** - When possible, use resource-based policies to control access to specific tables or namespaces.
- **Regularly review permissions** - Periodically review and audit IAM policies and Lake Formation permissions to ensure they follow the principle of least privilege.

### Troubleshooting permissions

#### Access denied when enabling S3 Tables export

 **Problem:** You receive an "access denied" error when trying to enable S3 Tables export.

 **Solution:** Verify that your IAM user or role has the `s3:PutStorageLensConfiguration` permission and the necessary S3 Tables permissions.

#### Access denied when querying tables

 **Problem:** You receive an "access denied" error when querying S3 Storage Lens tables in Amazon Athena.

 **Solution:** Verify that:
- Analytics integration is enabled on the `aws-s3` table bucket
- Lake Formation permissions are correctly configured
- Your IAM user or role has the necessary Amazon Athena permissions

#### KMS encryption errors

 **Problem:** You receive KMS-related errors when accessing encrypted tables.

 **Solution:** Verify that:
- Your IAM policy includes the required KMS permissions
- The KMS key policy grants permissions to the S3 Storage Lens service principal
- The KMS key is in the same Region as your Storage Lens configuration

### Enabling trusted access for S3 Storage Lens

By enabling trusted access, you allow Amazon S3 Storage Lens to access your AWS Organizations hierarchy, membership, and structure through AWS Organizations API operations. S3 Storage Lens then becomes a trusted service for your entire organization's structure.

Whenever a dashboard configuration is created, S3 Storage Lens creates service-linked roles in your organization's management or delegated administrator accounts. The service-linked role grants S3 Storage Lens permission to perform the following actions:
- Describe organizations
- List accounts
- Verify a list of AWS service access for the organizations
- Get delegated administrators for the organizations

S3 Storage Lens can then ensure that it has access to collect the cross-account metrics for the accounts in your organization. For more information, see [Using service-linked roles for Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-service-linked-roles.html).

After enabling trusted access, you can assign delegated administrator access to accounts in your organization. When an account is marked as a delegated administrator for a service, the account receives authorization to access all read-only organization API operations. This access provides the delegated administrator visibility to the members and structures of your organization so that they too can create S3 Storage Lens dashboards.

> [!NOTE]
> Trusted access can only be enabled by the [management account](https://docs.aws.amazon.com/managedservices/latest/userguide/management-account.html).
> Only the management account and delegated administrators can create S3 Storage Lens dashboards or configurations for your organization.

### Disabling trusted access for S3 Storage Lens

Removing an account as a delegated administrator or disabling trusted access limits the account owner's S3 Storage Lens dashboard metrics to work only on an account level. Each account holder is then only be able to see the benefits of S3 Storage Lens through the limited scope of their account, and not their entire organization.

When you disable trusted access in S3 Storage Lens, any dashboards requiring trusted access are no longer updated. Any organizational dashboards that are created are also no longer updated. Instead, you're only able to query [historic data for the S3 Storage Lens dashboard](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_basics_metrics_recommendations.html#storage_lens_basics_data_queries), while the data is still available.

> [!NOTE]
> Disabling trusted access for S3 Storage Lens also automatically stops all organization-level dashboards from collecting and aggregating storage metrics. This is because S3 Storage Lens no longer has trusted access to the organization accounts.
> Your management and delegate administrator accounts can still see the historic data for any disabled dashboards. They can also query this historic data while it is still available.

### Registering a delegated administrator for S3 Storage Lens

You can create organization-level dashboards by using your organization’s management account or delegated administrator accounts. Delegated administrator accounts allow other accounts besides your management account to create organization-level dashboards. Only the management account of an organization can register and deregister other accounts as delegated administrators for the organization.

After enabling trusted access, you can register delegate administrator access to accounts in your organization by using the AWS Organizations REST API, AWS CLI, or SDKs from the [management account](https://docs.aws.amazon.com/managedservices/latest/userguide/management-account.html). (For more information, see [RegisterDelegatedAdministrator](https://docs.aws.amazon.com/organizations/latest/APIReference/API_RegisterDelegatedAdministrator.html) in the *AWS Organizations API Reference*.) When an account is registered as a delegated administrator, the account receives authorization to access all read-only AWS Organizations API operations. This provides visibility to the members and structures of your organization so that they can create S3 Storage Lens dashboards on your behalf.

> [!NOTE]
> Before you can designate a delegated administrator by using the AWS Organizations REST API, AWS CLI, or SDKs, you must call the [EnableAWSServiceAccess](https://docs.aws.amazon.com/organizations/latest/APIReference/API_EnableAWSServiceAccess.html) operation.

### Deregistering a delegated administrator for S3 Storage Lens

After enabling trusted access, you can also deregister delegate administrator access to accounts in your organization. Delegated administrator accounts allow other accounts besides your [management account](https://docs.aws.amazon.com/managedservices/latest/userguide/management-account.html) to create organization-level dashboards. Only the management account of an organization can deregister accounts as delegated administrators for the organization.

You can deregister a delegated administrator by using the AWS Organizations AWS Management Console, REST API, AWS CLI, or AWS SDKS from the management account. For more information, see [DeregisterDelegatedAdministrator](https://docs.aws.amazon.com/organizations/latest/APIReference/API_DeregisterDelegatedAdministrator.html) in the *AWS Organizations API Reference*.

When an account is deregistered as a delegated administrator, the account loses access to the following:
- All read-only AWS Organizations API operations that provide visibility to the members and structures of your organization.
- All organization-level dashboards created by the delegated administrator. Deregistering a delegated administrator also automatically stops all organization-level dashboards created by that delegated administrator from aggregating new storage metrics.
  > [!NOTE]
  > The deregistered delegated administrator will still be able to see the historic data for the disabled dashboards that they created if data is still available for querying.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables-permissions.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-s3-tables-permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_enabling_trusted_access.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_enabling_trusted_access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Enabling trusted access for S3 Storage Lens" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_disabling_trusted_access.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_disabling_trusted_access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Disabling trusted access for S3 Storage Lens" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_registering_delegated_admins.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_registering_delegated_admins.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Registering a delegated administrator for S3 Storage Lens" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_deregistering_delegated_admins.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_with_organizations_deregistering_delegated_admins.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Deregistering a delegated administrator for S3 Storage Lens" (decision 2026-12-02).
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- The source's "Next steps" link list is omitted.
- Corrected from the official docs: the source's "Service-linked role for S3 Storage Lens" section says the role writes metrics to S3 Tables with `s3tables:CreateTable` / `s3tables:PutTableData` / `s3tables:GetTable`. The service-linked role page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-service-linked-roles.html, retrieved 2026-12-02) states that AWSServiceRoleForS3StorageLens only allows AWS Organizations access (`organizations:DescribeOrganization`, `ListAccounts`, `ListAWSServiceAccessForOrganization`, `ListDelegatedAdministrators`), so the section was rewritten to match.

## Related

- [README](./README.md)
- [Monitoring your storage activity and usage with Amazon S3 Storage Lens](./storage-lens.md)
- [Exporting S3 Storage Lens metrics to S3 Tables](./storage-lens-s3-tables-export.md)
- [Table naming for S3 Storage Lens export to S3 Tables](./storage-lens-s3-tables-naming.md)
- [Understanding S3 Storage Lens table schemas](./storage-lens-s3-tables-schemas.md)
- [Querying S3 Storage Lens data with analytics tools](./storage-lens-s3-tables-querying.md)
- [Using AI assistants with S3 Storage Lens tables](./storage-lens-s3-tables-ai-tools.md)
