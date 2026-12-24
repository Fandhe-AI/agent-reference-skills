---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-callback.html
---

# sam local callback

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam local callback` command.

For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)

The `sam local callback` command allows you to send callbacks to local durable function executions during development and testing.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam local callback <subcommand> <options>
```

### Subcommands

`succeed`

Send a success callback to a durable function execution. For more information, see [sam local callback succeed](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-callback-succeed.html).

`fail`

Send a failure callback to a durable function execution. For more information, see [sam local callback fail](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-callback-fail.html).

`heartbeat`

Send a heartbeat callback to a durable function execution. For more information, see [sam local callback heartbeat](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-callback-heartbeat.html).

## Options / Props

| Name | Description |
| --- | --- |
| `--help, -h` | Show this message and exit. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-callback.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-callback.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; term labels are written as their own paragraphs; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [sam local callback succeed](./sam-cli-command-reference-sam-local-callback-succeed.md)
- [sam local callback fail](./sam-cli-command-reference-sam-local-callback-fail.md)
- [sam local callback heartbeat](./sam-cli-command-reference-sam-local-callback-heartbeat.md)
- [sam local execution](./sam-cli-command-reference-sam-local-execution.md)
