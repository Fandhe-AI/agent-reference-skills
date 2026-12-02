---
source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/index.html
---

# aws lambda-web wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### web-function-active

Waits for the web function’s state to be Active. This should be used after new function creation. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-web-2025-03-07/GetWebFunction)

#### Synopsis

```
  web-function-active
--function-name <value>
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

### web-function-deleted

Waits for the web function to be deleted. This should be used after function deletion. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-web-2025-03-07/GetWebFunction)

#### Synopsis

```
  web-function-deleted
--function-name <value>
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

### web-function-endpoint-active

Waits for the web function endpoint’s state to be Active. This should be used after new endpoint creation. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-web-2025-03-07/GetWebFunctionEndpoint)

#### Synopsis

```
  web-function-endpoint-active
--function-name <value>
--endpoint-name <value>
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

### web-function-endpoint-deleted

Waits for the web function endpoint to be deleted. This should be used after endpoint deletion. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-web-2025-03-07/GetWebFunctionEndpoint)

#### Synopsis

```
  web-function-endpoint-deleted
--function-name <value>
--endpoint-name <value>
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

### web-function-endpoint-updated

Waits for the web function endpoint’s update status to be Successful. This should be used after endpoint updates. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-web-2025-03-07/GetWebFunctionEndpoint)

#### Synopsis

```
  web-function-endpoint-updated
--function-name <value>
--endpoint-name <value>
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

### web-function-revision-active

Waits for the web function revision’s state to be Active. This should be used after new revision creation. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-web-2025-03-07/GetWebFunctionRevision)

#### Synopsis

```
  web-function-revision-active
--function-name <value>
--revision-id <value>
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

### web-function-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The web function to retrieve.<br>You can specify either of the following:<br>- The function name, for example `my-function` .<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |

### web-function-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The web function to retrieve.<br>You can specify either of the following:<br>- The function name, for example `my-function` .<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |

### web-function-endpoint-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function` .<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |
| `--endpoint-name` | string | yes | The endpoint to retrieve.<br>You can specify either of the following:<br>- The endpoint name, for example `my-endpoint` .<br>- The endpoint ARN.<br>The length constraint applies only to the full ARN. If you specify only the endpoint name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |

### web-function-endpoint-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function` .<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |
| `--endpoint-name` | string | yes | The endpoint to retrieve.<br>You can specify either of the following:<br>- The endpoint name, for example `my-endpoint` .<br>- The endpoint ARN.<br>The length constraint applies only to the full ARN. If you specify only the endpoint name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |

### web-function-endpoint-updated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function` .<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |
| `--endpoint-name` | string | yes | The endpoint to retrieve.<br>You can specify either of the following:<br>- The endpoint name, for example `my-endpoint` .<br>- The endpoint ARN.<br>The length constraint applies only to the full ARN. If you specify only the endpoint name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |

### web-function-revision-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The web function.<br>You can specify either of the following:<br>- The function name, for example `my-function` .<br>- The function ARN.<br>The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256` |
| `--revision-id` | string | yes | The revision to retrieve.<br>You can specify either of the following:<br>- The revision identifier.<br>- The revision ARN.<br>The length constraint applies only to the full ARN.<br>Constraints:<br>- min: `1`<br>- max: `256` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-endpoint-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-endpoint-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-endpoint-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-endpoint-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-endpoint-updated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-endpoint-updated.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-revision-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda-web/wait/web-function-revision-active.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/lambda-web/2025-03-07/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
