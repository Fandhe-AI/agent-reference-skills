---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/put.html
---

# put

## Signature / Usage

### Description

Put file onto the master node.

A value for the variable Key Pair File can be set in the AWS CLI config file using the “aws configure set emr.key_pair_file <value>” command.

### Synopsis

```
  put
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
Cluster Id of cluster you want to put file onto

`--key-pair-file` (string) [required]
Private key file to use for login

`--src` (string) [required]
Source file path on local machine

`--dest` (string)
Destination file path on remote host

`--ssh-options` (string)
Additional SSH options passed directly to the ssh/scp command. Multiple options can be specified space-separated. Example: –ssh-options StrictHostKeyChecking=no ConnectTimeout=30

### Examples

**To upload a file to the primary node of a cluster**

The following `put` example uploads a file named `healthcheck.sh` to the master instance in a cluster with the cluster ID `j-3SD91U2E1L2QX`. The command displays the `scp` command that it runs, followed by any output from `scp`.

Adapted (not in the official docs): `--ssh-options StrictHostKeyChecking=accept-new` is added to the command so the host key is verified after the first connection.

```bash
aws emr put \
    --cluster-id j-3SD91U2E1L2QX \
    --key-pair-file ~/.ssh/mykey.pem \
    --ssh-options StrictHostKeyChecking=accept-new \
    --src ~/scripts/healthcheck.sh \
    --dest /home/hadoop/bin/healthcheck.sh
```

Output:

Adapted (not in the official docs): `StrictHostKeyChecking=no` in the source output example is replaced with `accept-new`, and the command passes `--ssh-options StrictHostKeyChecking=accept-new`, so the host key is still verified after the first connection.

```
scp -r -o StrictHostKeyChecking=accept-new -i /home/local/user/.ssh/mykey.pem /home/local/user/scripts/healthcheck.sh hadoop@ec2-52-52-41-150.us-west-2.compute.amazonaws.com:/home/hadoop/bin/healthcheck.sh
```

For more information, see [Connect to an Amazon EMR cluster](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-connect-master-node.html) in the *Amazon EMR Management Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/put.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/put.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Adapted from the official docs: the source Output example uses `StrictHostKeyChecking=no`, which connects without verifying the host key; it is changed to `accept-new` for safety; the command above passes `--ssh-options StrictHostKeyChecking=accept-new` and the Output example shows `accept-new`. The `--ssh-options` description keeps the source's `StrictHostKeyChecking=no` text, which should not be used in production.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-get](./emr-get.md)
- [emr-install-applications](./emr-install-applications.md)
