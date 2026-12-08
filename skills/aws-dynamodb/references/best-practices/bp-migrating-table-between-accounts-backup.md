---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts-backup.html
---

# Migrate a table using AWS Backup for cross-account backup and restore

## Signature / Usage

**Prerequisites**
- Source and target AWS accounts must belong to the same organization in the AWS Organizations service
- Valid AWS Identity and Access Management (IAM) permissions to create and use AWS Backup vaults

For more information about setting up cross-account backups, see [Creating backup copies across AWS accounts](https://docs.aws.amazon.com/aws-backup/latest/devguide/create-cross-account-backup.html).

**Pricing information**

AWS charges for the backup (based on the table size), any data copying between AWS Regions (based on the amount of data), for the restore (based on the amount of data), and for any ongoing storage charges. To avoid ongoing charges, you can delete the backup if you don't need it after the restore.

For more information about pricing, see [AWS Backup pricing](https://aws.amazon.com/backup/pricing/) .

### Step 1: Enable advanced features for DynamoDB and cross-account backup

1. In both the source and target AWS account, access the AWS Management Console and open the AWS Backup console.

1. Choose the **Settings** option.

1. Under **Advanced features for Amazon DynamoDB backups**, confirm that **Advanced features** is enabled. If it isn't, choose **Enable**.

1. Under **Cross-account management**, for **Cross-account backup**, choose **Turn On**.

### Step 2: Create a backup vault in the source account and target account

1. In the source AWS accounts, open the AWS Backup console.

1. Choose **Backup vaults**.

1. Choose **Create Backup vault**.

1. Copy and save the **Amazon Resource Name (ARN)** of the created backup vaults and the target AWS account.

1. You'll need the ARNs of both the source and target backup vaults when copying the DynamoDB table backup between accounts.

### Step 3: Create a DynamoDB table backup in the source account

1. On the **AWS Backup Dashboard page**, choose **Create on-demand backup**.

1. In the **Settings** section, select **DynamoDB** as the **Resource type**, and then select the table name. 

1. In the **Backup vault** dropdown list, select the backup vault you created in the source account.

1. Select the desired **Retention period**.

1. Choose **Create on-demand backup**.

1. Monitor the status of the backup job on the **Backup Jobs** tab of the **AWS Backup Jobs** page. 

### Step 4: Copy the DynamoDB table backup from the source account to the target account

1. After the backup job completes, open the AWS Backup console in the source account and choose **Backup vaults**. 

1. Under **Backups**, choose the DynamoDB table backup. Choose **Actions** and then **Copy**.

1. Enter the AWS Region of the target account.

1. For **External vault ARN**, enter the ARN of the backup vault you created in the target account.

1. In the target account backup vault, enable access from a source account to allow copying backups.

### Step 5: Restore the DynamoDB table backup in the target account

1. In the target AWS account, open the AWS Backup console and choose **Backup vaults**

1. Under **Backups**, select the backup you copied from the source account. Choose **Actions**, then **Restore**.

1. Enter the name for the new DynamoDB table, the encryption that this new table will have, the key you want the restore to be encrypted with, and any other options.

1. When the restore is completed, the table status will show as **Active**.

### Migrating a DynamoDB table from one account to another

You can migrate an Amazon DynamoDB table from one account to another to implement a multi-account strategy or a backup strategy. You can also do it for testing, debugging, or compliance reasons. A common use case is copying DynamoDB tables across production, staging, test, and development environments where each environment utilizes a different AWS account.

DynamoDB offers two options for migrating tables from one AWS account to another:
- **AWS Backup for Cross-Account Backup and Restore:** AWS Backup is a fully managed backup service that enables you to centrally manage backups across multiple AWS services. With its cross-account backup and restore functionality, you can back up a DynamoDB table in one account and restore the backup to another account in the same AWS Organization.
- **DynamoDB Export and Import to Amazon S3:** Using the DynamoDB Export and Import to Amazon S3 features allows you to do a full export to an Amazon S3 bucket and then import that data into a new table in another AWS account. This approach is suitable when you need to migrate between accounts that are not part of the same AWS Organization or if you do not want to use AWS Backup.

> [!NOTE]
> Import from Amazon S3 does not support tables with Local Secondary Indexes (LSIs), but it does support Global Secondary Indexes (GSIs). For more information on LSIs and GSIs, see [Improving data access with secondary indexes in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SecondaryIndexes.html).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_IAM.html

Adapted (not in the official docs): the account ID `{{111122223333}}` in the table ARN is written as `111122223333`.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "DescribeQueryScanBooksTable",
            "Effect": "Allow",
            "Action": [
                "dynamodb:StartAwsBackupJob",
                "dynamodb:DescribeTable",
                "dynamodb:Query",
                "dynamodb:Scan"
            ],
            "Resource": "arn:aws:dynamodb:us-west-2:111122223333:table/Books"
        },
        {
            "Sid": "AllowRestoreFromAwsBackup",
            "Effect": "Allow",
            "Action": [
                "dynamodb:RestoreTableFromAwsBackup"
            ],
            "Resource": "*"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts-backup.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts-backup.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-migrating-table-between-accounts.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Migrating a DynamoDB table from one account to another" (decision 2026-12-02).
- Omitted: the "Topics" link list (the category README lists the pages) of the merged page.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_IAM.html (retrieved 2026-12-02): Example 8 "Allow access to AWS Backup features", the IAM policy for backups and restores with AWS Backup, which this page uses to migrate a table.
- Corrected from the official docs: the source says "arn:aws:dynamodb:us-west-2:{{111122223333}}:table/Books"; Example 5 of the same page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/backuprestore_IAM.html, retrieved 2026-12-02) writes the account ID in a table ARN as a bare 12-digit number ("arn:aws:dynamodb:us-east-1:123456789012:table/Music/backup/01489173575360-b308cd7d").

## Related

- [bp-migrating-table-between-accounts-s3](./bp-migrating-table-between-accounts-s3.md)
- [best-practices](./README.md)
