---
source: https://docs.aws.amazon.com/cli/latest/reference/deploy/register.html
---

# register

## Signature / Usage

### Description

Creates an IAM user for the on-premises instance, if not provided, and saves the user’s credentials to an on-premises instance configuration file; registers the on-premises instance with AWS CodeDeploy; and optionally adds tags to the on-premises instance.

### Synopsis

```
  register
--instance-name <instance-name>
[--tags <value>]
[--iam-user-arn <iam-user-arn>]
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

**To register an on-premises instance**

The following `register` example registers an on-premises instance with AWS CodeDeploy, associates in AWS CodeDeploy the specified on-premises instance tag with the registered instance, and creates an on-premises configuration file that can be copied to the instance. It does not create the IAM user, nor does it install the AWS CodeDeploy Agent on the instance.

```bash
aws deploy register \
    --instance-name AssetTag12010298EX \
    --iam-user-arn arn:aws:iam::80398EXAMPLE:user/CodeDeployUser-OnPrem \
    --tags Key=Name,Value=CodeDeployDemo-OnPrem
```

Output:

```
Registering the on-premises instance... DONE
Adding tags to the on-premises instance... DONE
Copy the on-premises configuration file named codedeploy.onpremises.yml to the on-premises instance, and run the following command on the on-premises instance to install and configure the AWS CodeDeploy Agent:
aws deploy install --config-file codedeploy.onpremises.yml
```

For more information, see [Use the register command (IAM user ARN) to register an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-on-premises-register-instance.html) in the *AWS CodeDeploy User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--instance-name` | string | yes | Required. The name of the on-premises instance. |
| `--tags` | list | no | Optional. The list of key/value pairs to tag the on-premises instance.(structure)<br>Key -> (string) [required]<br>The tag key.<br>Value -> (string) [required]<br>The tag value. |
| `--iam-user-arn` | string | no | Optional. The IAM user associated with the on-premises instance. |

### Syntax of `--tags`

Shorthand Syntax:

```
Key=string,Value=string ...
```

JSON Syntax:

```json
[
  {
    "Key": "string",
    "Value": "string"
  }
  ...
]
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/register.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/deploy/register.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)
- [deploy-deregister](./deploy-deregister.md)
- [deploy-install](./deploy-install.md)
- [deploy-push](./deploy-push.md)
- [deploy-uninstall](./deploy-uninstall.md)
