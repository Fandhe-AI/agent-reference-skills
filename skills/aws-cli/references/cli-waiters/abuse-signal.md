---
source: https://docs.aws.amazon.com/cli/latest/reference/abuse-signal/wait/index.html
---

# aws abuse-signal wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### report-processing

Wait until an abuse report has at least reached PROCESSING. A report advances QUEUED -> PROCESSING -> COMPLETED. A report can go from QUEUED all the way to COMPLETED in well under a second, so a poller that only accepts PROCESSING can miss the transient PROCESSING window entirely and then poll forever. COMPLETED therefore also satisfies this waiter: it implies the report already passed through PROCESSING. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/abuse-signal-2026-01-12/GetAbuseReportStatus)

#### Synopsis

```
  report-processing
--report-id <value>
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

### report-processing

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--report-id` | string | yes | The unique identifier of the abuse report to retrieve status for. This is the `reportId` that is returned by  CreateAbuseReport .<br>Constraints:<br>- min: `20`<br>- max: `64`<br>- pattern: `[a-zA-Z0-9]{20,64}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/abuse-signal/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/abuse-signal/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/abuse-signal/wait/report-processing.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/abuse-signal/wait/report-processing.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/abuse-signal/2026-01-12/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
