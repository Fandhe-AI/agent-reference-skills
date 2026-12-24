---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-callback.html
---

# sam remote callback

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam remote callback` command.

For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)

The `sam remote callback` command allows you to send callbacks to remote durable function executions running in AWS Lambda.

> [!NOTE]
> These commands require access to AWS credentials.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam remote callback <subcommand> <options>
```

### Subcommands

`succeed`

Send a callback success to a remote durable function execution. For more information, see [sam remote callback succeed](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-callback-succeed.html).

`fail`

Send a callback failure to a remote durable function execution. For more information, see [sam remote callback fail](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-callback-fail.html).

`heartbeat`

Send a callback heartbeat to a remote durable function execution. For more information, see [sam remote callback heartbeat](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-callback-heartbeat.html).

## Options / Props

| Name | Description |
| --- | --- |
| `--help, -h` | Show this message and exit. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-callback.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-remote-callback.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table; callouts are written as GitHub alerts; term labels are written as their own paragraphs; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [sam remote callback succeed](./sam-cli-command-reference-sam-remote-callback-succeed.md)
- [sam remote callback fail](./sam-cli-command-reference-sam-remote-callback-fail.md)
- [sam remote callback heartbeat](./sam-cli-command-reference-sam-remote-callback-heartbeat.md)
- [sam remote execution](./sam-cli-command-reference-sam-remote-execution.md)
