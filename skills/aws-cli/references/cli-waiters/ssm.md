---
source: https://docs.aws.amazon.com/cli/latest/reference/ssm/wait/index.html
---

# aws ssm wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### command-executed

Wait until JMESPath query Status returns Success when polling with `get-command-invocation`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ssm-2014-11-06/GetCommandInvocation)

#### Synopsis

```
  command-executed
--command-id <value>
--instance-id <value>
[--plugin-name <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Output

None

## Options / Props

### command-executed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--command-id` | string | yes | (Required) The parent command ID of the invocation plugin.<br>Constraints:<br>- min: `36`<br>- max: `36` |
| `--instance-id` | string | yes | (Required) The ID of the managed node targeted by the command. A *managed node* can be an Amazon Elastic Compute Cloud (Amazon EC2) instance, edge device, and on-premises server or VM in your hybrid environment that is configured for Amazon Web Services Systems Manager.<br>Constraints:<br>- pattern: `(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)` |
| `--plugin-name` | string | no | The name of the step for which you want detailed results. If the document contains only one step, you can omit the name and details for that step. If the document contains more than one step, you must specify the name of the step for which you want to view details. Be sure to specify the name of the step, not the name of a plugin like `aws:RunShellScript` .<br>To find the `PluginName` , check the document content and find the name of the step you want details for. Alternatively, use  ListCommandInvocations with the `CommandId` and `Details` parameters. The `PluginName` is the `Name` attribute of the `CommandPlugin` object in the `CommandPlugins` list.<br>Constraints:<br>- min: `4` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ssm/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ssm/wait/command-executed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ssm/wait/command-executed.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/ssm/2014-11-06/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
