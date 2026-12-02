---
source: https://docs.aws.amazon.com/cli/latest/reference/deploy/wait/index.html
---

# aws deploy wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### deployment-successful

Wait until JMESPath query deploymentInfo.status returns Succeeded when polling with `get-deployment`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/codedeploy-2014-10-06/GetDeployment)

#### Synopsis

```
  deployment-successful
--deployment-id <value>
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

#### Examples

**To pause script operations until a deployment is flagged as successful**

The following `wait deployment-successful` example pauses until the specified deployment completes successfully.

```bash
aws deploy wait deployment-successful \
    --deployment-id d-A1B2C3111
```

This command produces no output. It pauses operation until the condition is met. It generates an error if the condition is not met after 120 checks that are 15 seconds apart.

For more information, see [View CodeDeploy deployment details](https://docs.aws.amazon.com/codedeploy/latest/userguide/deployments-view-details.html) in the *AWS CodeDeploy User Guide*.

#### Output

None

## Options / Props

### deployment-successful

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--deployment-id` | string | yes | The unique ID of a deployment associated with the user or Amazon Web Services account. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/deploy/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/deploy/wait/deployment-successful.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/deploy/wait/deployment-successful.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/codedeploy/2014-10-06/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
