---
source: https://docs.aws.amazon.com/cli/latest/reference/deploy/install.html
---

# install

## Signature / Usage

### Description

Configures and installs the AWS CodeDeploy Agent on the on-premises instance.

### Synopsis

```
  install
--config-file <path>
[--override-config]
[--agent-installer <s3-location>]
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

`--config-file` (string) [required]
Required. The path to the on-premises instance configuration file.

`--override-config` (boolean)
Optional. Overrides the on-premises instance configuration file.

`--agent-installer` (string)
Optional. The AWS CodeDeploy Agent installer file.

### Examples

**To install an on-premises instance**

The following `install` example copies the on-premises configuration file from the specified location on the instance to the location on the instance that the AWS CodeDeploy Agent expects to find it. It also installs the AWS CodeDeploy Agent on the instance. It does not create any IAM user, nor register the on-premises instance with AWS CodeDeploy, nor associate any on-premises instance tags in AWS CodeDeploy for the instance.

```bash
aws deploy install \
    --override-config \
    --config-file C:\temp\codedeploy.onpremises.yml \
    --agent-installer s3://aws-codedeploy-us-west-2/latest/codedeploy-agent.msi
```

Output:

```
Creating the on-premises instance configuration file... DONE
Installing the AWS CodeDeploy Agent... DONE
```

For more information, see [Use the register command (IAM user ARN) to register an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/instances-on-premises-register-instance.html) in the *AWS CodeDeploy User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/install.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/deploy/install.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-service-customizations](./README.md)
- [deploy-deregister](./deploy-deregister.md)
- [deploy-push](./deploy-push.md)
- [deploy-register](./deploy-register.md)
- [deploy-uninstall](./deploy-uninstall.md)
