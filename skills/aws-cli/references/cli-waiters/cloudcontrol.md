---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/wait/index.html
---

# aws cloudcontrol wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### resource-request-success

Wait until resource operation request is successful It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 24 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudcontrol-2021-09-30/GetResourceRequestStatus)

#### Synopsis

```
  resource-request-success
--request-token <value>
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

### resource-request-success

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--request-token` | string | yes | A unique token used to track the progress of the resource operation request.<br>Request tokens are included in the `ProgressEvent` type returned by a resource operation request.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[-A-Za-z0-9+/=]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/wait/resource-request-success.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/wait/resource-request-success.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/cloudcontrol/2021-09-30/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
