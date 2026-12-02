---
source: https://docs.aws.amazon.com/cli/latest/reference/lambda-core/wait/index.html
---

# aws lambda-core wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### runtime-alias-active

Wait until a runtime alias has finished provisioning/updating and reached the ACTIVE state. It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-core-2026-04-30/GetRuntimeAlias)

#### Synopsis

```
  runtime-alias-active
--runtime-name <value>
--name <value>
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

### runtime-version-active

Wait until a runtime version has finished provisioning and reached the ACTIVE state. It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-core-2026-04-30/GetRuntimeVersion)

#### Synopsis

```
  runtime-version-active
--runtime-name <value>
--name <value>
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

### runtime-alias-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--runtime-name` | string | yes | The name or ARN of the runtime.<br>Constraints:<br>- min: `2`<br>- max: `2048`<br>- pattern: `(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]` |
| `--name` | string | yes | The name of the runtime alias to retrieve.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?` |

### runtime-version-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--runtime-name` | string | yes | The name or ARN of the runtime.<br>Constraints:<br>- min: `2`<br>- max: `2048`<br>- pattern: `(arn:(aws[a-zA-Z-]*):lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:runtime/)?[a-z0-9]([a-z0-9_.-]{0,126})?[a-z0-9]` |
| `--name` | string | yes | The name of the runtime version to retrieve.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[A-Za-z0-9_]([A-Za-z0-9_.-]{0,126}[A-Za-z0-9_])?` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-core/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-core/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-core/wait/runtime-alias-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-core/wait/runtime-alias-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-core/wait/runtime-version-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-core/wait/runtime-version-active.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/lambda-core/2026-04-30/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
