---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/get.html
---

# get

## Signature / Usage

### Description

Get file from master node.

A value for the variable Key Pair File can be set in the AWS CLI config file using the “aws configure set emr.key_pair_file <value>” command.

### Synopsis

```
  get
--cluster-id <value>
--key-pair-file <value>
--src <value>
[--dest <value>]
[--ssh-options <value> [<value>...]]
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
Cluster Id of cluster you want to get file from

`--key-pair-file` (string) [required]
Private key file to use for login

`--src` (string) [required]
Source file path on remote host

`--dest` (string)
Destination file path on your machine

`--ssh-options` (string)
Additional SSH options passed directly to the ssh/scp command. Multiple options can be specified space-separated. Example: –ssh-options StrictHostKeyChecking=no ConnectTimeout=30

### Examples

**To download a file from the primary node of a cluster**

The following `get` example downloads the `hadoop-examples.jar` archive from the master instance in a cluster with the cluster ID `j-3SD91U2E1L2QX`. The command displays the `scp` command that it runs, followed by any output from `scp`.

Adapted (not in the official docs): `--ssh-options StrictHostKeyChecking=accept-new` is added to the command so the host key is verified after the first connection.

```bash
aws emr get \
    --cluster-id j-3SD91U2E1L2QX \
    --key-pair-file ~/.ssh/mykey.pem \
    --ssh-options StrictHostKeyChecking=accept-new \
    --src /home/hadoop-examples.jar \
    --dest ~
```

Output:

Adapted (not in the official docs): `StrictHostKeyChecking=no` in the source output example is replaced with `accept-new`, and the command passes `--ssh-options StrictHostKeyChecking=accept-new`, so the host key is still verified after the first connection.

```
scp -r -o StrictHostKeyChecking=accept-new -i /home/local/user/.ssh/mykey.pem hadoop@ec2-52-52-41-150.us-west-2.compute.amazonaws.com:/home/hadoop-examples.jar /home/local/user
```

For more information, see [Connect to the Amazon EMR cluster primary node using SSH](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-connect-master-node-ssh.html) in the *Amazon EMR Management Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/get.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Adapted from the official docs: the source Output example uses `StrictHostKeyChecking=no`, which connects without verifying the host key; it is changed to `accept-new` for safety; the command above passes `--ssh-options StrictHostKeyChecking=accept-new` and the Output example shows `accept-new`. The `--ssh-options` description keeps the source's `StrictHostKeyChecking=no` text, which should not be used in production.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-install-applications](./emr-install-applications.md)
- [emr-modify-cluster-attributes](./emr-modify-cluster-attributes.md)
