---
source: https://docs.aws.amazon.com/cli/latest/reference/deploy/uninstall.html
---

# uninstall

## Signature / Usage

### Description

Uninstalls the AWS CodeDeploy Agent from the on-premises instance.

### Synopsis

```
  uninstall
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

*None*

### Examples

**To uninstall an on-premises instance**

The following `uninstall` example uninstalls the AWS CodeDeploy Agent from the on-premises instance and removes the on-premises configuration file from the instance. It doesn’t deregister the instance in AWS CodeDeploy, nor disassociate any on-premises instance tags in AWS CodeDeploy from the instance, nor delete the IAM user that is associated with the instance.

```bash
aws deploy uninstall
```

This command produces no output.

For more information, see [Automatically uninstall the CodeDeploy agent and remove the configuration file from an on-premises instance](https://docs.aws.amazon.com/codedeploy/latest/userguide/on-premises-instances-operations-uninstall-agent.html) in the *AWS CodeDeploy User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/uninstall.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/deploy/uninstall.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- This command removes the CodeDeploy Agent and its configuration files from the instance, as described in the source.

## Related

- [cli-service-customizations](./README.md)
- [deploy-deregister](./deploy-deregister.md)
- [deploy-install](./deploy-install.md)
- [deploy-push](./deploy-push.md)
- [deploy-register](./deploy-register.md)
