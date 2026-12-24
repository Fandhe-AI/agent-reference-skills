---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-execution.html
---

# sam local execution

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam local execution` command.

For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)

The `sam local execution` command allows you to manage and inspect local durable function executions during development and testing.

> [!NOTE]
> These commands may not require access to AWS credentials.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam local execution <subcommand> <options>
```

### Subcommands

`get`

Get details of a durable function execution. For more information, see [sam local execution get](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-execution-get.html).

`history`

Get execution history of a durable function execution. For more information, see [sam local execution history](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-execution-history.html).

`stop`

Stop a durable function execution. For more information, see [sam local execution stop](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-execution-stop.html).

## Options / Props

| Name | Description |
| --- | --- |
| `--help, -h` | Show this message and exit. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-execution.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-execution.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; callouts are written as GitHub alerts; term labels are written as their own paragraphs; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [sam local execution get](./sam-cli-command-reference-sam-local-execution-get.md)
- [sam local execution history](./sam-cli-command-reference-sam-local-execution-history.md)
- [sam local execution stop](./sam-cli-command-reference-sam-local-execution-stop.md)
- [sam local callback](./sam-cli-command-reference-sam-local-callback.md)
