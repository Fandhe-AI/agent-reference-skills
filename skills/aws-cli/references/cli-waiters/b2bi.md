---
source: https://docs.aws.amazon.com/cli/latest/reference/b2bi/wait/index.html
---

# aws b2bi wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### transformer-job-succeeded

Wait until JMESPath query status returns succeeded when polling with `get-transformer-job`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 12 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/b2bi-2022-06-23/GetTransformerJob)

#### Synopsis

```
  transformer-job-succeeded
--transformer-job-id <value>
--transformer-id <value>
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

### transformer-job-succeeded

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--transformer-job-id` | string | yes | Specifies the unique, system-generated identifier for a transformer run.<br>Constraints:<br>- min: `25`<br>- max: `25`<br>- pattern: `[a-zA-Z0-9_-]+` |
| `--transformer-id` | string | yes | Specifies the system-assigned unique identifier for the transformer.<br>Constraints:<br>- min: `1`<br>- max: `64`<br>- pattern: `[a-zA-Z0-9_-]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/b2bi/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/b2bi/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/b2bi/wait/transformer-job-succeeded.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/b2bi/wait/transformer-job-succeeded.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/b2bi/2022-06-23/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
