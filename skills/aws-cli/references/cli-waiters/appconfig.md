---
source: https://docs.aws.amazon.com/cli/latest/reference/appconfig/wait/index.html
---

# aws appconfig wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### deployment-complete

Wait until JMESPath query State returns COMPLETE when polling with `get-deployment`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 999 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/appconfig-2019-10-09/GetDeployment)

#### Synopsis

```
  deployment-complete
--application-id <value>
--environment-id <value>
--deployment-number <value>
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

### environment-ready-for-deployment

Wait until JMESPath query State returns ReadyForDeployment when polling with `get-environment`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 999 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/appconfig-2019-10-09/GetEnvironment)

#### Synopsis

```
  environment-ready-for-deployment
--application-id <value>
--environment-id <value>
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

### deployment-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--application-id` | string | yes | The ID of the application that includes the deployment you want to get.<br>Constraints:<br>- min: `1`<br>- max: `64` |
| `--environment-id` | string | yes | The ID of the environment that includes the deployment you want to get.<br>Constraints:<br>- min: `1`<br>- max: `64` |
| `--deployment-number` | integer | yes | The sequence number of the deployment. |

### environment-ready-for-deployment

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--application-id` | string | yes | The ID of the application that includes the environment you want to get.<br>Constraints:<br>- min: `1`<br>- max: `64` |
| `--environment-id` | string | yes | The ID of the environment that you want to get.<br>Constraints:<br>- min: `1`<br>- max: `64` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/appconfig/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/appconfig/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/appconfig/wait/deployment-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/appconfig/wait/deployment-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/appconfig/wait/environment-ready-for-deployment.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/appconfig/wait/environment-ready-for-deployment.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/appconfig/2019-10-09/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
