---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/ssh.html
---

# ssh

## Signature / Usage

### Description

SSH into master node of the cluster.

A value for the variable Key Pair File can be set in the AWS CLI config file using the “aws configure set emr.key_pair_file <value>” command.

### Synopsis

```
  ssh
--cluster-id <value>
--key-pair-file <value>
[--command <value>]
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
Cluster Id of cluster you want to ssh into

`--key-pair-file` (string) [required]
Private key file to use for login

`--command` (string)
Command to execute on Master Node

`--ssh-options` (string)
Additional SSH options passed directly to the ssh/scp command. Multiple options can be specified space-separated. Example: –ssh-options StrictHostKeyChecking=no ConnectTimeout=30

### Examples

**To open an SSH connection to the primary node of a cluster**

The following `ssh` example opens an ssh connection with the master instance in a cluster with the cluster ID `j-3SD91U2E1L2QX`.

Adapted (not in the official docs): `--ssh-options StrictHostKeyChecking=accept-new` is added to the command so the host key is verified after the first connection.

```bash
aws emr ssh \
    --cluster-id j-3SD91U2E1L2QX \
    --key-pair-file ~/.ssh/mykey.pem \
    --ssh-options StrictHostKeyChecking=accept-new
```

The key pair file option takes a local path to a private key file.

Output:

Adapted (not in the official docs): `StrictHostKeyChecking=no` in the source output example is replaced with `accept-new`, and the command passes `--ssh-options StrictHostKeyChecking=accept-new`, so the host key is still verified after the first connection.

```
ssh -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=10 -i /home/local/user/.ssh/mykey.pem hadoop@ec2-52-52-41-150.us-west-2.compute.amazonaws.com
Warning: Permanently added 'ec2-52-52-41-150.us-west-2.compute.amazonaws.com,52.52.41.150' (ECDSA) to the list of known hosts.
Last login: Mon Jun  1 23:15:38 2015

      __|  __|_  )
       _|  (     /   Amazon Linux AMI
      ___|\___|___|

https://aws.amazon.com/amazon-linux-ami/2015.03-release-notes/
26 package(s) needed for security, out of 39 available
Run "sudo yum update" to apply all updates.

--------------------------------------------------------------------------------

Welcome to Amazon Elastic MapReduce running Hadoop and Amazon Linux.

Hadoop is installed in /home/hadoop. Log files are in /mnt/var/log/hadoop. Check
/mnt/var/log/hadoop/steps for diagnosing step failures.

The Hadoop UI can be accessed via the following commands:

  ResourceManager    lynx http://ip-172-21-11-216:9026/
  NameNode           lynx http://ip-172-21-11-216:9101/

--------------------------------------------------------------------------------

[hadoop@ip-172-31-16-216 ~]$
```

For more information, see [Connect to the Amazon EMR cluster primary node using SSH](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-connect-master-node-ssh.html) in the *Amazon EMR Management Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/ssh.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/ssh.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Adapted from the official docs: the source Output example uses `StrictHostKeyChecking=no`, which connects without verifying the host key; the command here passes `--ssh-options StrictHostKeyChecking=accept-new` and the Output example shows `accept-new`. The `--ssh-options` description keeps the source's `StrictHostKeyChecking=no` text, which should not be used in production.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-hbase-backup](./emr-create-hbase-backup.md)
- [emr-disable-hbase-backups](./emr-disable-hbase-backups.md)
- [emr-get](./emr-get.md)
- [emr-install-applications](./emr-install-applications.md)
