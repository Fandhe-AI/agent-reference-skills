---
source: https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/wait/index.html
---

# aws opensearchmemory wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### space-active

Waits until the space is ACTIVE. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/opensearchmemory-2026-08-24/GetSpace)

#### Synopsis

```
  space-active
--space-id <value>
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

### space-deleted

Waits until the space is deleted. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/opensearchmemory-2026-08-24/GetSpace)

#### Synopsis

```
  space-deleted
--space-id <value>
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

### space-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--space-id` | string | yes | The ID of the space.<br>Constraints:<br>- min: `1`<br>- max: `64`<br>- pattern: `sp-[a-f0-9]{12}` |

### space-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--space-id` | string | yes | The ID of the space.<br>Constraints:<br>- min: `1`<br>- max: `64`<br>- pattern: `sp-[a-f0-9]{12}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/wait/space-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/wait/space-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/wait/space-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/opensearchmemory/wait/space-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/opensearchmemory/2026-08-24/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
