---
source: https://docs.aws.amazon.com/cli/latest/reference/schemas/wait/index.html
---

# aws schemas wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### code-binding-exists

Wait until code binding is generated It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/schemas-2019-12-02/DescribeCodeBinding)

#### Synopsis

```
  code-binding-exists
--language <value>
--registry-name <value>
--schema-name <value>
[--schema-version <value>]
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

### code-binding-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--language` | string | yes | The language of the code binding. |
| `--registry-name` | string | yes | The name of the registry. |
| `--schema-name` | string | yes | The name of the schema. |
| `--schema-version` | string | no | Specifying this limits the results to only this schema version. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/schemas/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/schemas/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/schemas/wait/code-binding-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/schemas/wait/code-binding-exists.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/schemas/2019-12-02/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
