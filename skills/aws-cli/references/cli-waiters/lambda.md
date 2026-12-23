---
source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/index.html
---

# aws lambda wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### function-active

Waits for the function’s State to be Active. This waiter uses GetFunctionConfiguration API. This should be used after new function creation. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetFunctionConfiguration)

#### Synopsis

```
  function-active
--function-name <value>
[--qualifier <value>]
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

### function-active-v2

Waits for the function’s State to be Active. This waiter uses GetFunction API. This should be used after new function creation. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetFunction)

#### Synopsis

```
  function-active-v2
--function-name <value>
[--qualifier <value>]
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

### function-exists

Wait until False is thrown when polling with `get-function`. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetFunction)

#### Synopsis

```
  function-exists
--function-name <value>
[--qualifier <value>]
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

### function-updated

Waits for the function’s LastUpdateStatus to be Successful. This waiter uses GetFunctionConfiguration API. This should be used after function updates. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetFunctionConfiguration)

#### Synopsis

```
  function-updated
--function-name <value>
[--qualifier <value>]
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

### function-updated-v2

Waits for the function’s LastUpdateStatus to be Successful. This waiter uses GetFunction API. This should be used after function updates. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetFunction)

#### Synopsis

```
  function-updated-v2
--function-name <value>
[--qualifier <value>]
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

### published-version-active

Waits for the published version’s State to be Active. This waiter uses GetFunctionConfiguration API. This should be used after new version is published. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 312 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetFunctionConfiguration)

#### Synopsis

```
  published-version-active
--function-name <value>
[--qualifier <value>]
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

### layer-active

Waits for the layer’s State to be Active. This waiter uses GetLayer API. This should be used after new layer creation. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetLayer)

#### Synopsis

```
  layer-active
--layer-name <value>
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

### layer-updated

Waits for the layer’s LastUpdateStatus to be Successful. This waiter uses GetLayer API. This should be used after layer updates. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 300 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/lambda-2015-03-31/GetLayer)

#### Synopsis

```
  layer-updated
--layer-name <value>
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

### function-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The name or ARN of the Lambda function, version, or alias.<br>**Name formats**<br>- **Function name** – `my-function` (name-only), `my-function:v1` (with alias).<br>- **Function ARN** – `arn:aws:lambda:us-west-2:123456789012:function:my-function` .<br>- **Partial ARN** – `123456789012:function:my-function` .<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?` |
| `--qualifier` | string | no | Specify a version or alias to get details about a published version of the function.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+` |

### function-active-v2

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The name or ARN of the Lambda function, version, or alias.<br>**Name formats**<br>- **Function name** – `my-function` (name-only), `my-function:v1` (with alias).<br>- **Function ARN** – `arn:aws:lambda:us-west-2:123456789012:function:my-function` .<br>- **Partial ARN** – `123456789012:function:my-function` .<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?` |
| `--qualifier` | string | no | Specify a version or alias to get details about a published version of the function.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+` |

### function-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The name or ARN of the Lambda function, version, or alias.<br>**Name formats**<br>- **Function name** – `my-function` (name-only), `my-function:v1` (with alias).<br>- **Function ARN** – `arn:aws:lambda:us-west-2:123456789012:function:my-function` .<br>- **Partial ARN** – `123456789012:function:my-function` .<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?` |
| `--qualifier` | string | no | Specify a version or alias to get details about a published version of the function.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+` |

### function-updated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The name or ARN of the Lambda function, version, or alias.<br>**Name formats**<br>- **Function name** – `my-function` (name-only), `my-function:v1` (with alias).<br>- **Function ARN** – `arn:aws:lambda:us-west-2:123456789012:function:my-function` .<br>- **Partial ARN** – `123456789012:function:my-function` .<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?` |
| `--qualifier` | string | no | Specify a version or alias to get details about a published version of the function.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+` |

### function-updated-v2

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The name or ARN of the Lambda function, version, or alias.<br>**Name formats**<br>- **Function name** – `my-function` (name-only), `my-function:v1` (with alias).<br>- **Function ARN** – `arn:aws:lambda:us-west-2:123456789012:function:my-function` .<br>- **Partial ARN** – `123456789012:function:my-function` .<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?` |
| `--qualifier` | string | no | Specify a version or alias to get details about a published version of the function.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+` |

### published-version-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--function-name` | string | yes | The name or ARN of the Lambda function, version, or alias.<br>**Name formats**<br>- **Function name** – `my-function` (name-only), `my-function:v1` (with alias).<br>- **Function ARN** – `arn:aws:lambda:us-west-2:123456789012:function:my-function` .<br>- **Partial ARN** – `123456789012:function:my-function` .<br>You can append a version number or alias to any of the formats. The length constraint applies only to the full ARN. If you specify only the function name, it is limited to 64 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:)?((eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:)?(\d{12}:)?(function:)?([a-zA-Z0-9-_\.]+)(:(\$LATEST(\.PUBLISHED)?\|[a-zA-Z0-9-_]+))?` |
| `--qualifier` | string | no | Specify a version or alias to get details about a published version of the function.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `\$(LATEST(\.PUBLISHED)?)\|[a-zA-Z0-9-_$]+` |

### layer-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--layer-name` | string | yes | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})` |

### layer-updated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--layer-name` | string | yes | The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `(arn:(aws[a-zA-Z-]*)?:lambda:(eusc-)?[a-z]{2}((-gov)\|(-iso([a-z]?)))?-[a-z]+-\d{1}:\d{12}:layer:[a-zA-Z0-9-_]{1,140}\|[a-zA-Z0-9-_]{1,140})` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-active.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-active-v2.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-active-v2.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-exists.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-updated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-updated.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-updated-v2.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/function-updated-v2.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/published-version-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/published-version-active.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/layer-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/layer-active.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/layer-updated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lambda/wait/layer-updated.md; retrieved 2026-12-23)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.45.7 (`botocore/data/lambda/2015-03-31/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
