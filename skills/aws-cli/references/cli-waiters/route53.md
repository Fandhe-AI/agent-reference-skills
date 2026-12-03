---
source: https://docs.aws.amazon.com/cli/latest/reference/route53/wait/index.html
---

# aws route53 wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### health-check-source-created

Wait until JMESPath query HealthCheckSource.HealthCheckSourceStatus returns CREATE_COMPLETED when polling with `get-health-check-source`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 100 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-2013-04-01/GetHealthCheckSource)

#### Synopsis

```
  health-check-source-created
--health-check-source-id <value>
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

### health-check-source-deleted

Wait until NoSuchHealthCheckSource is thrown when polling with `get-health-check-source`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-2013-04-01/GetHealthCheckSource)

#### Synopsis

```
  health-check-source-deleted
--health-check-source-id <value>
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

### resource-record-sets-changed

Wait until JMESPath query ChangeInfo.Status returns INSYNC when polling with `get-change`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/route53-2013-04-01/GetChange)

#### Synopsis

```
  resource-record-sets-changed
--id <value>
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

### health-check-source-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--health-check-source-id` | string | yes | The ID of the health check source that you want to get information about.<br>Constraints:<br>- min: `1`<br>- max: `64` |

### health-check-source-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--health-check-source-id` | string | yes | The ID of the health check source that you want to get information about.<br>Constraints:<br>- min: `1`<br>- max: `64` |

### resource-record-sets-changed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--id` | string | yes | The ID of the change batch request. The value that you specify here is the value that `ChangeResourceRecordSets` returned in the `Id` element when you submitted the request.<br>Constraints:<br>- min: `1`<br>- max: `6500` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/route53/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53/wait/health-check-source-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53/wait/health-check-source-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53/wait/health-check-source-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53/wait/health-check-source-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53/wait/resource-record-sets-changed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/route53/wait/resource-record-sets-changed.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/route53/2013-04-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
