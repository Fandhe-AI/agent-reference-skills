---
source: https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/wait/index.html
---

# aws wellarchitected wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### agent-organizational-report-completed

Wait until JMESPath query state returns COMPLETED when polling with `get-agent-organizational-report`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/wellarchitected-2020-03-31/GetAgentOrganizationalReport)

#### Synopsis

```
  agent-organizational-report-completed
--report-id <value>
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

### agent-organizational-report-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--report-id` | string | yes | Identifier of the report to retrieve.<br>Constraints:<br>- pattern: `[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/wait/agent-organizational-report-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/wellarchitected/wait/agent-organizational-report-completed.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/wellarchitected/2020-03-31/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
