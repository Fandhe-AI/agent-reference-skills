---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event-put.html
---

# sam remote test-event put

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam remote test-event put` subcommand.

- For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)
- For documentation on using the AWS SAM CLI `sam remote test-event` command, see [Introduction to cloud testing with sam remote test-event](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-remote-test-event.html).

The `sam remote test-event put` subcommand saves a shareable test event from your local machine to the Amazon EventBridge schema registry.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam remote test-event put <arguments> <options>
```

### Arguments

**Resource ID**

The ID of the AWS Lambda Event Function associated with the shareable test event.

If you provide a logical ID, you must also provide a value for the AWS CloudFormation stack associated with the Lambda function using the `--stack-name` option.

*Valid values*: The resource's logical ID or resource ARN.

### Example

For an example on using this command, refer to [Saving shareable test events](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-remote-test-event.html#using-sam-cli-remote-test-event-use-put).

## Options / Props

| Name | Description |
| --- | --- |
| `--config-env TEXT` | The environment name specifying the default parameter values in the configuration file to use. The default value is "default". For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--config-file PATH` | The path and file name of the configuration file containing default parameter values to use. The default value is "`samconfig.toml`" in the root of the project directory. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--file FILENAME` | The file path and name to the event to on your local machine.<br>Provide `-` as the file name value to read from `stdin`.<br>This option is required. |
| `--force`, `-f` | Overwrite a shareable test event with the same name. |
| `--help, -h` | Show the help message and exit. |
| `--name TEXT` | The name to save the shareable test event as.<br>If a shareable test event with the same name exists in the EventBridge schema registry, the AWS SAM CLI will not overwrite it. To overwrite, add the `--force` option. |
| `--output-file FILENAME` | The file path and name to save the event to on your local machine.<br>If you don’t provide this option, the AWS SAM CLI will output the contents of the shareable test event to your console. |
| `--stack-name TEXT` | The name of the CloudFormation stack associated with the Lambda function.<br>This option is required if you are providing the Lambda function logical ID as an argument. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event-put.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-remote-test-event-put.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; list markers `+` are written as `-` followed by one space; line breaks in the text outside the table are written as paragraph breaks; term labels are written as their own paragraphs; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 7 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [sam remote test-event](./sam-cli-command-reference-remote-test-event.md)
- [sam remote test-event get](./sam-cli-command-reference-remote-test-event-get.md)
- [Introduction to cloud testing with sam remote test-event](../test-and-debug/using-sam-cli-remote-test-event.md)
