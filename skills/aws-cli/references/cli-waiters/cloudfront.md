---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/index.html
---

# aws cloudfront wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### distribution-deployed

Wait until a distribution is deployed. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudfront-2020-05-31/GetDistribution)

#### Synopsis

```
  distribution-deployed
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

### invalidation-completed

Wait until an invalidation has completed. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudfront-2020-05-31/GetInvalidation)

#### Synopsis

```
  invalidation-completed
--distribution-id <value>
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

### invalidation-for-distribution-tenant-completed

Wait until an invalidation for distribution tenant has completed. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudfront-2020-05-31/GetInvalidationForDistributionTenant)

#### Synopsis

```
  invalidation-for-distribution-tenant-completed
--distribution-tenant-id <value>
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

### streaming-distribution-deployed

Wait until a streaming distribution is deployed. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 25 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudfront-2020-05-31/GetStreamingDistribution)

#### Synopsis

```
  streaming-distribution-deployed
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

### distribution-deployed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--id` | string | yes | The distribution’s ID. If the ID is empty, an empty distribution configuration is returned. |

### invalidation-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--distribution-id` | string | yes | The distribution’s ID. |
| `--id` | string | yes | The identifier for the invalidation request, for example, `IDFDVBD632BHDS5` . |

### invalidation-for-distribution-tenant-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--distribution-tenant-id` | string | yes | The ID of the distribution tenant. |
| `--id` | string | yes | The ID of the invalidation to retrieve. |

### streaming-distribution-deployed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--id` | string | yes | The streaming distribution’s ID. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/distribution-deployed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/distribution-deployed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/invalidation-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/invalidation-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/invalidation-for-distribution-tenant-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/invalidation-for-distribution-tenant-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/streaming-distribution-deployed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudfront/wait/streaming-distribution-deployed.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/cloudfront/2020-05-31/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
