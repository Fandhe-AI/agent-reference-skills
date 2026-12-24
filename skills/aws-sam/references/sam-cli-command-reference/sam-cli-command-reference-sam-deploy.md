---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.html
---

# sam deploy

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam deploy` command.

- For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)
- For documentation on using the AWS SAM CLI `sam deploy` command, see [Introduction to deploying with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html).

The `sam deploy` command deploys an application to the AWS Cloud using AWS CloudFormation.

> [!IMPORTANT]
> Don't run `sam deploy` on untrusted code. The command uses your AWS credentials to create the resources that the template defines, including IAM roles and policies, and uploads the local files that the template references. It also applies the options in the project's configuration file as written. Review the template and the configuration file before you deploy a project that you didn't author.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ <environment variables> sam deploy <options>
```

### Environment variables

`SAM_CLI_POLL_DELAY`

Set the `SAM_CLI_POLL_DELAY` environment variable with a value of seconds in your shell to configure how often the AWS SAM CLI checks the CloudFormation stack state, which is useful when seeing throttling from CloudFormation. This env variable is used for polling `describe_stack` API calls, which are made while running `sam deploy`.

The following is an example of this variable:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ SAM_CLI_POLL_DELAY=5 sam deploy
```

### Example

For a detailed example and in-depth walkthrough on using the `sam deploy` subcommand, refer to [Introduction to deploying with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html).

### Option examples

`--image-repositories TEXT`

The following is an example:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam deploy --image-repositories Function1=123456789012.dkr.ecr.us-east-1.amazonaws.com/my-repo
```

`--parameter-overrides LIST`

Here are two examples:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam deploy --parameter-overrides ParameterKey=value1,ParameterValue=value2
```

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam deploy --parameter-overrides ParameterKey=value1,ParameterValue=value2 ParameterKey=hello,ParameterValue=world ParameterKey=apple,ParameterValue=banana
```

## Options / Props

| Name | Description |
| --- | --- |
| `--capabilities LIST` | A list of capabilities that you must specify to allow CloudFormation to create certain stacks. Some stack templates might include resources that affect permissions in your AWS account, for example, by creating new AWS Identity and Access Management (IAM) users. For those stacks, you must explicitly acknowledge their capabilities by specifying this option. The only valid values are `CAPABILITY_IAM` and `CAPABILITY_NAMED_IAM`. If you have IAM resources, then you can specify either capability. If you have IAM resources with custom names, then you must specify `CAPABILITY_NAMED_IAM`. If you don't specify this option, then the operation returns an `InsufficientCapabilities` error.<br>When you deploy an application that contains nested applications, you must use `CAPABILITY_AUTO_EXPAND` to acknowledge the application contains nested applications. For more information, see [Deploying nested applications](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-template-nested-applications.html#serverless-sam-templates-nested-applications-deploying). |
| `--config-env TEXT` | The environment name specifying the default parameter values in the configuration file to use. The default value is `default`. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--config-file PATH` | The path and file name of the configuration file containing default parameter values to use. The default value is `samconfig.toml` in the root of the project directory. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--confirm-changeset \| --no-confirm-changeset` | Prompt to confirm whether the AWS SAM CLI deploys the computed changeset. |
| `--debug` | Turn on debug logging to print the debug message that the AWS SAM CLI generates and to display timestamps. |
| `--disable-rollback \| --no-disable-rollback` | Specify whether to roll back your CloudFormation stack if an error occurs during a deployment. By default, if there's an error during a deployment, your CloudFormation stack rolls back to the last stable state. If you specify `--disable-rollback` and an error occurs during a deployment, then resources that were created or updated before the error occurred aren't rolled back. |
| `--express \| --no-express` | Specifies whether to use CloudFormation Express mode. When active, stack operations complete once resource configuration is applied. Resources continue becoming ready in the background. Deployment time can be reduced by up to 4x.<br>The AWS SAM CLI passes the rollback behavior to the CloudFormation `DeploymentConfig` parameter when you also specify `--disable-rollback`.<br>The default value is `--no-express`. |
| `--fail-on-empty-changeset \| --no-fail-on-empty-changeset` | Specify whether to return a non-zero exit code if there are no changes to make to the stack. The default behavior is to return a non-zero exit code. |
| `--force-upload` | Specify this option to upload artifacts even if they match existing artifacts in the Amazon S3 bucket. Matching artifacts are overwritten. |
| `--guided, -g` | Specify this option to have the AWS SAM CLI use prompts to guide you through the deployment. |
| `--help` | Show this message and exit. |
| `--image-repositories TEXT` | A mapping of functions to their Amazon ECR repository URI. Reference functions by their logical ID. The following is an example:<br>(Added, not in the official docs: see "Option examples" under Signature / Usage.)<br>You can specify this option multiple times in a single command. |
| `--image-repository TEXT` | The name of the Amazon ECR repository where this command uploads your function's image. This option is required for functions declared with the `Image` package type. |
| `--kms-key-id TEXT` | The ID of an AWS Key Management Service (AWS KMS) key used to encrypt artifacts that are at rest in the Amazon S3 bucket. If you don't specify this option, then AWS SAM uses Amazon S3-managed encryption keys.<br>For an `AWS::Serverless::WebFunction` uploaded to the bucket that you specify with `--s3-bucket`, the key must be a customer managed key whose key policy allows `lambda.amazonaws.com` to call `kms:Decrypt`. |
| `--metadata` | A map of metadata to attach to all artifacts that are referenced in your template. |
| `--no-execute-changeset` | Indicates whether to apply the changeset. Specify this option if you want to view your stack changes before applying the changeset. This command creates an CloudFormation changeset and then exits without applying the changeset. To apply the changeset, run the same command without this option. |
| `--no-progressbar` | Do not display a progress bar when uploading artifacts to Amazon S3. |
| `--notification-arns LIST` | A list of Amazon Simple Notification Service (Amazon SNS) topic ARNs that CloudFormation associates with the stack. |
| `--on-failure [ROLLBACK \| DELETE \| DO_NOTHING]` | Specify the action to take when a stack fails to create.<br>The following options are available:<br>- `ROLLBACK` – Rolls back the stack to a previous known good state.<br>- `DELETE` – Rolls back the stack to a previous known good state, if one exists. Otherwise, deletes the stack.<br>- `DO_NOTHING` – Neither rolls back nor deletes the stack. The effect is the same as that of `--disable-rollback`.<br>The default behavior is `ROLLBACK`.<br>You can specify either the `--disable-rollback` option or the `--on-failure` option, but not both. |
| `--output [ text \| json ]` | The format of the command output:<br>- `text` – Prints regular, human-readable output. This is the default value.<br>- `json` – Prints structured, machine-readable output. Use this format when you want to consume the output programmatically, such as in CI/CD pipelines, IDE extensions, and AI-assisted tools.<br>A deployment runs over a period of time. When you specify `--output json`, the AWS SAM CLI prints a stream of JSON objects, one per line, as the deployment progresses. Each object includes a `type` field that identifies the kind of information it contains, such as the changeset, deployment events, stack outputs, and the final result. On failure, the final object includes an `error` object that describes what went wrong.<br>The `--output json` option isn't compatible with options that require interactive prompts, such as `--guided` and `--confirm-changeset`. |
| `--parameter-overrides LIST` | A string that contains CloudFormation parameter overrides encoded as key-value pairs. Each override uses the format `ParameterKey=name,ParameterValue=value`. Multiple overrides are separated by spaces. Here are two examples:<br>(Added, not in the official docs: see "Option examples" under Signature / Usage.) |
| `--profile TEXT` | The specific profile from your credential file that gets AWS credentials. |
| `--region TEXT` | The AWS Region to deploy to. For example, us-east-1. |
| `--resolve-image-repos` | Automatically create Amazon ECR repositories to use for packaging and deploying for non-guided deployments. This option applies only to functions and layers with `PackageType: Image` specified. If you specify the `--guided` option, then the AWS SAM CLI ignores `--resolve-image-repos`.<br>If AWS SAM automatically creates any Amazon ECR repositories for functions or layers with this option, and you later delete those functions or layers from your AWS SAM template, then the corresponding Amazon ECR repositories are automatically deleted. |
| `--resolve-s3` | Automatically create an Amazon S3 bucket to use for packaging and deploying for non-guided deployments. If you specify the `--guided` option, then the AWS SAM CLI ignores `--resolve-s3`. If you specify both the `--s3-bucket` and `--resolve-s3` options, then an error occurs.<br>With this option or `--guided`, the code of an `AWS::Serverless::WebFunction` is uploaded to a code bucket that belongs to the stack, not to the managed bucket. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions). |
| `--role-arn TEXT` | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes when applying the changeset. |
| `--s3-bucket TEXT` | The name of the Amazon S3 bucket where this command uploads your CloudFormation template. If your template is larger than 51,200 bytes, then either the `--s3-bucket` option or the `--resolve-s3` option is required. If you specify both the `--s3-bucket` and `--resolve-s3` options, then an error occurs.<br>The code of an `AWS::Serverless::WebFunction` is also uploaded to this bucket, which must have versioning enabled and allow Lambda to read the code. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions). |
| `--s3-prefix TEXT` | The prefix added to the names of the artifacts that are uploaded to the Amazon S3 bucket. The prefix name is a path name (folder name) for the Amazon S3 bucket. |
| `--save-params` | Save the parameters that you provide at the command line to the AWS SAM configuration file. |
| `--signing-profiles LIST` | The list of signing profiles to sign your deployment packages with. This option takes a list of key-value pairs, where the key is the name of the function or layer to sign, and the value is the signing profile, with an optional profile owner delimited with `:`. For example, `FunctionNameToSign=SigningProfileName1 LayerNameToSign=SigningProfileName2:SigningProfileOwner`. |
| `--stack-name TEXT` | (Required) The name of the CloudFormation stack that you're deploying to. If you specify an existing stack, then the command updates the stack. If you specify a new stack, then the command creates it. |
| `--tags LIST` | A list of tags to associate with the stack that is created or updated. CloudFormation also propagates these tags to resources in the stack that support it. |
| `--template-file, --template, -t PATH` | The path and file name where your AWS SAM template is located.<br>If you specify this option, then AWS SAM deploys only the template and the local resources that it points to. |
| `--use-json` | Output JSON for the CloudFormation template. The default output is YAML. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; the code blocks in the option descriptions are moved to "Option examples" under Signature / Usage, each group with the option name and the sentence that introduces it, and a pointer to that section, marked "Added, not in the official docs", is added to those option descriptions; line breaks in the text outside the table are written as paragraph breaks; term labels are written as their own paragraphs; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 24 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Source inconsistency: the description of `--capabilities` says that the only valid values are `CAPABILITY_IAM` and `CAPABILITY_NAMED_IAM`, and also that you must use `CAPABILITY_AUTO_EXPAND` for an application that contains nested applications.

## Related

- [README](./README.md)
- [Introduction to deploying with AWS SAM](../deploy/using-sam-cli-deploy.md)
- [sam build](./sam-cli-command-reference-sam-build.md)
- [sam delete](./sam-cli-command-reference-sam-delete.md)
- [AWS SAM CLI configuration file](../reference/serverless-sam-cli-config.md)
