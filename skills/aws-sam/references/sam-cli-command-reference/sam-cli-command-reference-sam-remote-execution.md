---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-execution.html
---

# sam remote execution

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam remote execution` command.

For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)

The `sam remote execution` command allows you to manage and inspect remote durable function executions running in AWS Lambda.

> [!NOTE]
> These commands require access to AWS credentials.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam remote execution <subcommand> <options>
```

### Subcommands

`get`

Get details of a durable execution. For more information, see [sam remote execution get](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-execution-get.html).

`history`

Get execution history of a durable function execution. For more information, see [sam remote execution history](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-execution-history.html).

`stop`

Stop a durable function execution. For more information, see [sam remote execution stop](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-execution-stop.html).

## Options / Props

| Name | Description |
| --- | --- |
| `--help, -h` | Show this message and exit. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-execution.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-execution.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table; callouts are written as GitHub alerts; term labels are written as their own paragraphs; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [sam remote execution get](./sam-cli-command-reference-sam-remote-execution-get.md)
- [sam remote execution history](./sam-cli-command-reference-sam-remote-execution-history.md)
- [sam remote execution stop](./sam-cli-command-reference-sam-remote-execution-stop.md)
- [sam remote callback](./sam-cli-command-reference-sam-remote-callback.md)
- [Testing and debugging durable functions](../test-and-debug/test-and-debug-durable-functions.md)
