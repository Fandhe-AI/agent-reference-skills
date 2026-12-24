---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event.html
---

# sam remote test-event

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam remote test-event` command.

- For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)
- For documentation on using the AWS SAM CLI `sam remote test-event` command, see [Introduction to cloud testing with sam remote test-event](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-remote-test-event.html).

The `sam remote test-event` command interacts with shareable test events in the Amazon EventBridge schema registry.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam remote test-event <options> <subcommand>
```

### Subcommands

`delete`

Delete a shareable test event from the EventBridge schema registry. For more reference information, see [sam remote test-event delete](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event-delete.html).

`get`

Get a shareable test event from the EventBridge schema registry. For more reference information, see [sam remote test-event get](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event-get.html).

`list`

List existing shareable test events for an AWS Lambda Event Function. For more reference information, see [sam remote test-event list](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event-list.html).

`put`

Save an event from a local file to the EventBridge schema registry. For more reference information, see [sam remote test-event put](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event-put.html).

## Options / Props

| Name | Description |
| --- | --- |
| `--help, -h` | Show the help message and exit. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; list markers `+` are written as `-` followed by one space; line breaks in the text outside the table are written as paragraph breaks; term labels are written as their own paragraphs; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 1 placeholder value in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [Introduction to cloud testing with sam remote test-event](../test-and-debug/using-sam-cli-remote-test-event.md)
- [sam remote test-event put](./sam-cli-command-reference-remote-test-event-put.md)
- [sam remote test-event list](./sam-cli-command-reference-remote-test-event-list.md)
- [sam remote invoke](./sam-cli-command-reference-remote-invoke.md)
