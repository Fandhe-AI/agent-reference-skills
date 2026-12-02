---
source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/wait/index.html
---

# aws imagebuilder wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### image-available

Wait until an image build version reaches the AVAILABLE state, meaning the build completed, including distribution and integration of output resources. The waiter fails if the image reaches the FAILED or CANCELLED state. Specify the full image build version ARN; wildcard version ARNs only resolve to images that are already available. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 360 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/imagebuilder-2019-12-02/GetImage)

#### Synopsis

```
  image-available
--image-build-version-arn <value>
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

### image-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--image-build-version-arn` | string | yes | The Amazon Resource Name (ARN) of the image that you want to get. You can specify a full build version ARN, or a version ARN with or without wildcards (`x.x.x` , `1.x.x` , or `1.0.x` ). A version or wildcard ARN resolves to the latest matching build version that has reached `AVAILABLE` status. Builds that were later deprecated, disabled, or deleted don’t resolve. To get an image in any other state, such as a failed or in-progress build, specify the full build version ARN.<br>Constraints:<br>- pattern: `^arn:aws[^:]*:imagebuilder:[^:]+:(?:[0-9]{12}\|aws(?:-[a-z-]+)?):image/[a-z0-9-_]+/(?:(?:([0-9]+\|x)\.([0-9]+\|x)\.([0-9]+\|x))\|(?:[0-9]+\.[0-9]+\.[0-9]+/[0-9]+))$` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/wait/image-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/wait/image-available.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/imagebuilder/2019-12-02/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
