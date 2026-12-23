---
source: https://docs.aws.amazon.com/cli/latest/reference/continuum/wait/index.html
---

# aws continuum wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### code-scan-succeeded

Waits until the scan reaches SUCCEEDED, at which point the scan has finished and its findings are available from ListCodeFindings (filter on scanRunId). Triage of those findings and creation of issues continue asynchronously after the scan succeeds. Fails if the scan reaches FAILED. Scans run a build followed by analysis and can take from minutes to several hours. SDKs that use exponential backoff wait at least 60 seconds between polls and back off to at most 8 hours between polls, until the caller’s maximum wait time elapses. SDKs and the AWS CLI that use a fixed delay poll every 60 seconds for up to 480 attempts (8 hours). It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 480 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/continuum-2022-07-26/GetCodeScan)

#### Synopsis

```
  code-scan-succeeded
--environment-id <value>
--scan-run-id <value>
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

### code-scan-succeeded

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--environment-id` | string | yes | The identifier of the environment.<br>Constraints:<br>- min: `1`<br>- max: `64`<br>- pattern: `[a-z0-9]+` |
| `--scan-run-id` | string | yes | The identifier of the scan Run.<br>Constraints:<br>- min: `1`<br>- max: `64`<br>- pattern: `[a-z0-9]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/continuum/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/continuum/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/continuum/wait/code-scan-succeeded.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/continuum/wait/code-scan-succeeded.md; retrieved 2026-12-23)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.45.7 (`botocore/data/continuum/2022-07-26/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
