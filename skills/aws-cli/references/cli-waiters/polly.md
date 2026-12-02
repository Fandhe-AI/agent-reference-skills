---
source: https://docs.aws.amazon.com/cli/latest/reference/polly/wait/index.html
---

# aws polly wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### voice-active

Wait until a custom voice is active and can be used for speech synthesis. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 480 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/polly-2016-06-10/GetVoice)

#### Synopsis

```
  voice-active
--voice-id <value>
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

### voice-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--voice-id` | string | yes | The ID of the custom voice that `CreateVoice` returned, for example, `vc-9a8fa85dd3` . You can’t specify the ARN of the voice.<br>Constraints:<br>- max: `32`<br>- pattern: `^vc-[0-9a-f]+$` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/polly/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/polly/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/polly/wait/voice-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/polly/wait/voice-active.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/polly/2016-06-10/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
