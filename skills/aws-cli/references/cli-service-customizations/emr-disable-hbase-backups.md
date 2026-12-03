---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/disable-hbase-backups.html
---

# disable-hbase-backups

## Signature / Usage

### Description

Add a step to disable automated HBase backups. This command is only available when using Amazon EMR versionsearlier than 4.0.

### Synopsis

```
  disable-hbase-backups
--cluster-id <value>
[--full]
[--incremental]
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

`--full` (boolean)
Disables full backup.

`--incremental` (boolean)
Disables incremental backup.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/disable-hbase-backups.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/disable-hbase-backups.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: this command adds a step that disables the automated HBase backups of the cluster given by `--cluster-id`; check the target before running it.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-get](./emr-get.md)
- [emr-install-applications](./emr-install-applications.md)
- [emr-modify-cluster-attributes](./emr-modify-cluster-attributes.md)
