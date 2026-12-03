---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/create-hbase-backup.html
---

# create-hbase-backup

## Signature / Usage

### Description

Creates a HBase backup in S3. This command is only available when using Amazon EMR versionsearlier than 4.0.

### Synopsis

```
  create-hbase-backup
--cluster-id <value>
--dir <value>
[--consistent]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

`--cluster-id` (string) [required]

> A unique string that identifies a cluster. The `create-cluster` command returns this identifier. You can use the `list-clusters` command to get cluster IDs.

`--dir` (string) [required]

> The Amazon S3 location of the Hbase backup. Example: `s3://mybucket/mybackup` , where `mybucket` is the specified Amazon S3 bucket and mybackup is the specified backup location. The path argument must begin with s3://, which refers to an Amazon S3 bucket.

`--consistent` (boolean)

> Performs a consistent backup. Pauses all write operations to the HBase cluster during the backup process.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/create-hbase-backup.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/create-hbase-backup.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-get](./emr-get.md)
- [emr-install-applications](./emr-install-applications.md)
- [emr-modify-cluster-attributes](./emr-modify-cluster-attributes.md)
