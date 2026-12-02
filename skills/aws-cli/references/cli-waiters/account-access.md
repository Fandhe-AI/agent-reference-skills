---
source: https://docs.aws.amazon.com/cli/latest/reference/account-access/wait/index.html
---

# aws account-access wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### application-active

Wait until JMESPath query status returns ACTIVE when polling with `get-application`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 24 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/account-access-2018-05-10/GetApplication)

#### Synopsis

```
  application-active
--application-arn <value>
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

### application-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--application-arn` | string | yes | Specifies the ARN of the application to retrieve.<br>Constraints:<br>- min: `49`<br>- max: `2048`<br>- pattern: `arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/account-access/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/account-access/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/account-access/wait/application-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/account-access/wait/application-active.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/account-access/2018-05-10/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
