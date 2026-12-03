---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/modify-cluster-attributes.html
---

# modify-cluster-attributes

## Signature / Usage

### Description

Modifies the cluster attributes ‘visible-to-all-users’,  ‘termination-protected’ and ‘unhealthy-node-replacement’.

### Synopsis

```
  modify-cluster-attributes
--cluster-id <value>
[--visible-to-all-users | --no-visible-to-all-users]
[--termination-protected | --no-termination-protected]
[--auto-terminate | --no-auto-terminate]
[--unhealthy-node-replacement | --no-unhealthy-node-replacement]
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

`--visible-to-all-users` | `--no-visible-to-all-users` (boolean)

> Specifies whether the cluster is visible to all IAM users of the AWS account associated with the cluster. If a user has the proper policy permissions set, they can also manage the cluster.

> Visibility is on by default. The `--no-visible-to-all-users` option is no longer supported. To restrict cluster visibility, use an IAM policy.

`--termination-protected` | `--no-termination-protected` (boolean)
Set termination protection on or off

`--auto-terminate` | `--no-auto-terminate` (boolean)
Set cluster auto terminate after completing all the steps on or off

`--unhealthy-node-replacement` | `--no-unhealthy-node-replacement` (boolean)
Set Unhealthy Node Replacement on or off

### Examples

**To make a cluster visible to all users**

The following `modify-cluster-attributes` example sets the visibility of an EMR cluster with the ID `j-301CDNY0J5XM4` to all users.

```bash
aws emr modify-cluster-attributes \
    --cluster-id j-301CDNY0J5XM4 \
    --visible-to-all-users
```

This command produces no output.

For more information, see [AWS Identity and Access Management for Amazon EMR](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-plan-access-iam.html) in the *Amazon EMR Management Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/modify-cluster-attributes.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/modify-cluster-attributes.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: `--no-termination-protected` turns termination protection off, so the cluster can then be terminated; check the target before running it.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-get](./emr-get.md)
- [emr-install-applications](./emr-install-applications.md)
