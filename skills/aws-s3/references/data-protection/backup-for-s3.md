---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/backup-for-s3.html
---

# Backing up your Amazon S3 data

## Signature / Usage

Amazon S3 is natively integrated with AWS Backup, a fully managed, policy-based service that you can use to centrally define backup policies to protect your data in Amazon S3. After you define your backup policies and assign Amazon S3 resources to the policies, AWS Backup automates the creation of Amazon S3 backups and securely stores the backups in an encrypted backup vault that you designate in your backup plan. 

When using AWS Backup for Amazon S3, you can perform the following actions:
- Create continuous backups and periodic backups. Continuous backups are useful for point-in-time restore, and periodic backups are useful to meet your long-term data-retention needs.
- Automate backup scheduling and retention by centrally configuring backup policies.
- Restore backups of Amazon S3 data to a point in time that you specify.
- Access backup data directly through S3 access points without initiating a restore, enabling targeted file recovery, data validation, and compliance auditing.

Along with AWS Backup, you can use S3 Versioning and S3 Replication to help recover from accidental deletions and perform your own self-recovery operations. 

**Accessing backup data**  
AWS Backup lets you read Amazon S3 backup data directly through S3 access points without initiating a full restore. You create a backup access point for a specific S3 recovery point, and AWS Backup provisions an S3 access point that you can use with standard S3 read operations such as `GetObject`, `HeadObject`, and `ListObjectsV2`.

For more information, see [Backup access points](https://docs.aws.amazon.com/aws-backup/latest/devguide/backup-access-points.html) in the *AWS Backup Developer Guide*.

**Prerequisites**  
You must activate [S3 Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) on your bucket before AWS Backup can back it up. 

> [!NOTE]
> We recommend that you [set a lifecycle expiration rule for versioning-enabled buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-configuration-examples.html#lifecycle-config-conceptual-ex6) that are being backed up. If you do not set a lifecycle expiration period, your Amazon S3 storage costs might increase because AWS Backup retains all versions of your Amazon S3 data.

**Getting started**  
To get started with AWS Backup for Amazon S3, see [Creating Amazon S3 backups](https://docs.aws.amazon.com/aws-backup/latest/devguide/s3-backups.html) in the *AWS Backup Developer Guide*.

**Restrictions and limitations**  
To learn about the limitations, see [Creating Amazon S3 backups](https://docs.aws.amazon.com/aws-backup/latest/devguide/s3-backups.html) in the *AWS Backup Developer Guide*. 

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html

```bash
aws s3api put-bucket-versioning --bucket {{amzn-s3-demo-bucket1}} --versioning-configuration Status=Enabled
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/backup-for-s3.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/backup-for-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html (retrieved 2026-12-02): the source page has no code, so the `put-bucket-versioning` command is borrowed from the page "Enabling versioning on buckets" of this skill, because the page's prerequisite is that S3 Versioning is activated on the bucket before AWS Backup can back it up.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Distance: this page is about backing up Amazon S3 data with AWS Backup; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [Enabling versioning on buckets](./manage-versioning-examples.md)
- [Locking objects with Object Lock](./object-lock.md)
