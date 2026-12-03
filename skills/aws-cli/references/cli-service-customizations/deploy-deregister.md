---
source: https://docs.aws.amazon.com/cli/latest/reference/deploy/deregister.html
---

# deregister

## Signature / Usage

### Description

Removes any tags from the on-premises instance; deregisters the on-premises instance from AWS CodeDeploy; and, unless requested otherwise, deletes the IAM user for the on-premises instance.

### Synopsis

```
  deregister
--instance-name <instance-name>
[--no-delete-iam-user]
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

### Examples

**To deregister an on-premises instance**

The following `deregister` example deregisters an on-premises instance with AWS CodeDeploy. It does not delete the IAM user that is associated with the instance. It disassociates in AWS CodeDeploy the on-premises tags from the instance. It does not uninstall the AWS CodeDeploy Agent from the instance nor remove the on-premises configuration file from the instance.

```bash
aws deploy deregister \
    --instance-name AssetTag12010298EX \
    --no-delete-iam-user
```

Output:

```
Retrieving on-premises instance information... DONE
IamUserArn: arn:aws:iam::80398EXAMPLE:user/AWS/CodeDeploy/AssetTag12010298EX
Tags: Key=Name,Value=CodeDeployDemo-OnPrem
Removing tags from the on-premises instance... DONE
Deregistering the on-premises instance... DONE
Run the following command on the on-premises instance to uninstall the codedeploy-agent:
aws deploy uninstall
```

For more information, see [Automatically deregister an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/on-premises-instances-operations-deregister-automatically.html) in the *AWS CodeDeploy User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--instance-name` | string | yes | Required. The name of the on-premises instance. |
| `--no-delete-iam-user` | boolean | no | Optional. Do not delete the IAM user for the registered on-premises instance. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/deregister.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/deploy/deregister.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- By default this command deletes the IAM user of the on-premises instance (the source describes `--no-delete-iam-user` to keep it); check the target before running it.

## Related

- [cli-service-customizations](./README.md)
- [deploy-install](./deploy-install.md)
- [deploy-push](./deploy-push.md)
- [deploy-register](./deploy-register.md)
- [deploy-uninstall](./deploy-uninstall.md)
