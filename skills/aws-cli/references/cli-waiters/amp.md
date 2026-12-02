---
source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/index.html
---

# aws amp wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### anomaly-detector-active

Wait until the anomaly detector reaches ACTIVE status It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/amp-2020-08-01/DescribeAnomalyDetector)

#### Synopsis

```
  anomaly-detector-active
--workspace-id <value>
--anomaly-detector-id <value>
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

### anomaly-detector-deleted

Wait until the anomaly detector reaches DELETED status It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/amp-2020-08-01/DescribeAnomalyDetector)

#### Synopsis

```
  anomaly-detector-deleted
--workspace-id <value>
--anomaly-detector-id <value>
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

### scraper-active

Wait until a scraper reaches ACTIVE status It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/amp-2020-08-01/DescribeScraper)

#### Synopsis

```
  scraper-active
--scraper-id <value>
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

### scraper-deleted

Wait until a scraper reaches DELETED status It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/amp-2020-08-01/DescribeScraper)

#### Synopsis

```
  scraper-deleted
--scraper-id <value>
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

### workspace-active

Wait until a workspace reaches ACTIVE status It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/amp-2020-08-01/DescribeWorkspace)

#### Synopsis

```
  workspace-active
--workspace-id <value>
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

### workspace-deleted

Wait until a workspace reaches DELETED status It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/amp-2020-08-01/DescribeWorkspace)

#### Synopsis

```
  workspace-deleted
--workspace-id <value>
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

### anomaly-detector-active

`--workspace-id` (string) [required]

> The identifier of the workspace containing the anomaly detector.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `.*[0-9A-Za-z][-.0-9A-Z_a-z]*.*`

`--anomaly-detector-id` (string) [required]

> The identifier of the anomaly detector to describe.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `ad-[0-9A-Za-z][-.0-9A-Z_a-z]*`

### anomaly-detector-deleted

`--workspace-id` (string) [required]

> The identifier of the workspace containing the anomaly detector.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `.*[0-9A-Za-z][-.0-9A-Z_a-z]*.*`

`--anomaly-detector-id` (string) [required]

> The identifier of the anomaly detector to describe.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `ad-[0-9A-Za-z][-.0-9A-Z_a-z]*`

### scraper-active

`--scraper-id` (string) [required]

> The ID of the scraper to describe.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `[0-9A-Za-z][-.0-9A-Z_a-z]*`

### scraper-deleted

`--scraper-id` (string) [required]

> The ID of the scraper to describe.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `[0-9A-Za-z][-.0-9A-Z_a-z]*`

### workspace-active

`--workspace-id` (string) [required]

> The ID of the workspace to describe.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `.*[0-9A-Za-z][-.0-9A-Z_a-z]*.*`

### workspace-deleted

`--workspace-id` (string) [required]

> The ID of the workspace to describe.

> Constraints:

> - min: `1`
> - max: `64`
> - pattern: `.*[0-9A-Za-z][-.0-9A-Z_a-z]*.*`

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amp/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/anomaly-detector-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amp/wait/anomaly-detector-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/anomaly-detector-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amp/wait/anomaly-detector-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/scraper-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amp/wait/scraper-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/scraper-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amp/wait/scraper-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/workspace-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amp/wait/workspace-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/amp/wait/workspace-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amp/wait/workspace-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/amp/2020-08-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
