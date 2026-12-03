---
source: https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/index.html
---

# aws elb-proxy wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### proxy-active

Wait until JMESPath query status.code returns active when polling with `get-proxy`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elb-proxy-2026-11-20/GetProxy)

#### Synopsis

```
  proxy-active
--proxy-identifier <value>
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

### proxy-deleted

Wait until ResourceNotFoundException is thrown when polling with `get-proxy`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elb-proxy-2026-11-20/GetProxy)

#### Synopsis

```
  proxy-deleted
--proxy-identifier <value>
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

### proxy-update-complete

Wait until JMESPath query state.propagationStatus returns complete when polling with `get-proxy-update`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 24 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/elb-proxy-2026-11-20/GetProxyUpdate)

#### Synopsis

```
  proxy-update-complete
--proxy-identifier <value>
--update-identifier <value>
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

### proxy-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--proxy-identifier` | string | yes | The Amazon Resource Name (ARN) of the proxy.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+` |

### proxy-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--proxy-identifier` | string | yes | The Amazon Resource Name (ARN) of the proxy.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+` |

### proxy-update-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--proxy-identifier` | string | yes | The Amazon Resource Name (ARN) of the proxy.<br>Constraints:<br>- min: `1`<br>- max: `2048`<br>- pattern: `arn:[a-z-]+:elasticloadbalancing:[a-z0-9-]+:[0-9]{12}:proxy/[a-zA-Z0-9-]+:[a-zA-Z0-9]+` |
| `--update-identifier` | string | yes | The ID of the update.<br>Constraints:<br>- min: `1`<br>- max: `64`<br>- pattern: `[a-zA-Z0-9-]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/proxy-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/proxy-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/proxy-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/proxy-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/proxy-update-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/wait/proxy-update-complete.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/elb-proxy/2026-11-20/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
