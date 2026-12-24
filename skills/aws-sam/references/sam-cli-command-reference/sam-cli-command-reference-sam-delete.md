---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-delete.html
---

# sam delete

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam delete` command.

For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)

The `sam delete` command deletes an AWS SAM application by deleting the CloudFormation stack, the artifacts that were packaged and deployed to Amazon S3 and Amazon ECR, and the AWS SAM template file.

This command also checks whether there is an Amazon ECR companion stack deployed, and if so prompts the user about deleting that stack and Amazon ECR repositories. If `--no-prompts` is specified, then companion stacks and Amazon ECR repositories are deleted by default.

If the application has an `AWS::Serverless::WebFunction` with local code, this command also deletes the stack's Web Function code bucket after it deletes the application stack. If a Web Function is retained, the command keeps the code bucket and turns on its termination protection. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions).

> [!WARNING]
> Don't run `sam delete` with an untrusted configuration file. The command can read the stack name and other options, such as `no_prompts`, from the project's configuration file, and you can't undo a stack deletion. Before you run `sam delete` in a project that you didn't author, review its configuration file or specify `--stack-name`.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam delete <options>
```

### Examples

The following command deletes the stack `MY-STACK`.

```
$ sam delete --stack-name MY-STACK
```

The following command deletes the stack `MY-STACK` and the S3 bucket `sam-s3-demo-bucket`:

```
$ sam delete \
    --stack-name MyStack \
    --s3-bucket MySAMBucket
```

## Options / Props

| Name | Description |
| --- | --- |
| `--config-env TEXT` | The environment name specifying the default parameter values in the configuration file to use. The default value is `default`. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--config-file PATH` | The path and file name of the configuration file containing default parameter values to use. The default value is `samconfig.toml` in the root of the project directory. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--debug` | Turns on debug logging to print the debug message that the AWS SAM CLI generates and to display timestamps. |
| `--help` | Shows this message and exits. |
| `--no-prompts` | Specify this option to have AWS SAM operate in non-interactive mode. The stack name must be provided, either with the `--stack-name` option, or in the configuration `toml` file. |
| `--profile TEXT` | The specific profile from your credential file that gets AWS credentials. |
| `--region TEXT` | The AWS Region to deploy to. For example, us-east-1. |
| `--s3-bucket` | The path of the Amazon S3 bucket you want to delete. |
| `--s3-prefix` | The prefix of the Amazon S3 bucket you want to delete. |
| `--save-params` | Save the parameters that you provide at the command line to the AWS SAM configuration file. |
| `--stack-name TEXT` | The name of the CloudFormation stack that you want to delete. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-delete.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-delete.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; callouts are written as GitHub alerts; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 6 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Source inconsistency: the description of the second example names the stack `MY-STACK` and the bucket `sam-s3-demo-bucket`; the code under it uses `MyStack` and `MySAMBucket`.

## Related

- [README](./README.md)
- [sam deploy](./sam-cli-command-reference-sam-deploy.md)
- [sam list stack-outputs](./sam-cli-command-reference-sam-list-stack-outputs.md)
- [AWS SAM CLI configuration file](../reference/serverless-sam-cli-config.md)
