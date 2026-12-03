---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/terminate-clusters.html
---

# terminate-clusters

## Signature / Usage

### Description

Shuts down one or more clusters, each specified by cluster ID. Use this command only on clusters that do not have termination protection enabled. Clusters with termination protection enabled are not terminated. When a cluster is shut down, any step not yet completed is canceled and the Amazon EC2 instances in the cluster are terminated. Any log files not already saved are uploaded to Amazon S3 if a –log-uri was specified when the cluster was created. The maximum number of clusters allowed in the list is 10. The command is asynchronous. Depending on the configuration of the cluster, it may take from 5 to 20 minutes for the cluster to terminate completely and release allocated resources such as Amazon EC2 instances.

### Synopsis

```
  terminate-clusters
--cluster-ids <value> [<value>...]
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

`--cluster-ids` (list) [required]

> A list of clusters to terminate.

> (string)

Syntax:

```
"string" "string" ...
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/terminate-clusters.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/terminate-clusters.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: this command shuts down the clusters given by `--cluster-ids`; canceled steps and terminated Amazon EC2 instances are not recoverable; check the target before running it.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-get](./emr-get.md)
- [emr-install-applications](./emr-install-applications.md)
