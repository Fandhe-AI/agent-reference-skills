---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-sync.html
---

# sam sync

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam sync` command.

- For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)
- For documentation on using the AWS SAM CLI, see [AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli.html).

The `sam sync` command syncs local application changes to the AWS Cloud.

> [!IMPORTANT]
> Don't run `sam sync` on untrusted code. The command builds the project in your local environment, which runs build tools and scripts that the project defines. It then deploys the resources in the template to your AWS account with your credentials.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam sync <options>
```

### Examples

For examples on using this command, refer to [Options for the sam sync command](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-sync.html#using-sam-cli-sync-options).

### Option examples

`--build-image TEXT`

**String** – Specify the URI of the container image that all resources in your application will use. The following is an example:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam sync --build-image amazon/aws-sam-cli-build-image-python3.8
```

**Key-value pair** – Specify the resource name as the key and the container image URI to be used with that resource as the value. Use this format to specify a different container image URI for each resource in your application. The following is an example:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam sync --build-image Function1=amazon/aws-sam-cli-build-image-python3.8
```

`--image-repositories TEXT`

A mapping of functions to their Amazon ECR repository URI. Reference functions by their logical ID. The following is an example:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam sync --image-repositories Function1=123456789012.dkr.ecr.us-east-1.amazonaws.com/my-repo
```

## Options / Props

| Name | Description |
| --- | --- |
| `--base-dir, -s DIRECTORY` | Resolves relative paths to the function's or layer's source code with respect to this directory. Use this option to change how relative paths to source code folders are resolved. By default, relative paths are resolved with respect to the AWS SAM template's location.<br>In addition to the resources in the root application or stack that you're building, this option also applies to nested applications or stacks. Additionally, this option applies to the following resource types and properties:<br>- Resource type: `AWS::Serverless::Function` Property: `CodeUri`<br>- Resource type: `AWS::Serverless::Function` Resource attribute: `Metadata` Entry: `DockerContext`<br>- Resource type: `AWS::Serverless::LayerVersion` Property: `ContentUri`<br>- Resource type: `AWS::Lambda::Function` Property: `Code`<br>- Resource type: `AWS::Lambda::LayerVersion` Property: `Content` |
| `--build-image TEXT` | The URI for the [container image](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html#serverless-image-repository-uris) that you want to use when building your application. By default, AWS SAM uses the container image repository URI from [Amazon Elastic Container Registry (Amazon ECR) Public](https://docs.aws.amazon.com/AmazonECR/latest/public/what-is-ecr.html). Specify this option to use a different image.<br>You can use this option multiple times in a single command. Each option accepts a string or a key-value pair.<br>- **String** – Specify the URI of the container image that all resources in your application will use. The following is an example:<br>(Added, not in the official docs: see "Option examples" under Signature / Usage.)<br>- **Key-value pair** – Specify the resource name as the key and the container image URI to be used with that resource as the value. Use this format to specify a different container image URI for each resource in your application. The following is an example:<br>(Added, not in the official docs: see "Option examples" under Signature / Usage.)<br>This option only applies if the `--use-container` option is specified, otherwise an error will result. |
| `--build-in-source \| --no-build-in-source` | Provides `--build-in-source` to build your project directly in the source folder.<br>The `--build-in-source` option supports the following runtimes and build methods:<br>- **Runtimes** – Any Node.js runtime supported by the `sam init --runtime` option.<br>- **Build methods** – `Makefile`, `esbuild`.<br>The `--build-in-source` option is not compatible with the following options:<br>- `--use-container`<br>*Default*: `--no-build-in-source` |
| `--capabilities LIST` | A list of capabilities that you specify to allow CloudFormation to create certain stacks. Some stack templates might include resources that can affect permissions in your AWS account. For example, by creating new AWS Identity and Access Management (IAM) users. Specify this option to override the default values. Valid values include the following:<br>- CAPABILITY\_IAM<br>- CAPABILITY\_NAMED\_IAM<br>- CAPABILITY\_RESOURCE\_POLICY<br>- CAPABILITY\_AUTO\_EXPAND<br>*Default*: `CAPABILITY_NAMED_IAM` and `CAPABILITY_AUTO_EXPAND` |
| `--code` | By default, AWS SAM syncs all resources in your application. Specify this option to sync only code resources, which include the following:<br>- `AWS::Serverless::Function`<br>- `AWS::Lambda::Function`<br>- `AWS::Serverless::LayerVersion`<br>- `AWS::Lambda::LayerVersion`<br>- `AWS::Serverless::Api`<br>- `AWS::ApiGateway::RestApi`<br>- `AWS::Serverless::HttpApi`<br>- `AWS::ApiGatewayV2::Api`<br>- `AWS::Serverless::StateMachine`<br>- `AWS::StepFunctions::StateMachine`<br>To sync code resources, AWS SAM uses AWS service APIs directly, instead of deploying through AWS CloudFormation. To update your CloudFormation stack, run **sam sync --watch** or **sam deploy**. |
| `--config-env TEXT` | The environment name specifying the default parameter values in the configuration file to use. The default value is "default". For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--config-file PATH` | The path and file name of the configuration file containing default parameter values to use. The default value is "`samconfig.toml`" in the root of the project directory. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--dependency-layer \| --no-dependency-layer` | Specifies whether to separate dependencies of individual functions into another layer to speed up the sync process.<br>An `AWS::Serverless::WebFunction` can't use layers, so its dependencies always stay in its deployment package.<br>*Default*: `--dependency-layer` |
| `--express \| --no-express` | Specifies whether to use CloudFormation Express mode for infrastructure deployments. When active, stack operations complete once resource configuration is applied. Resources continue becoming ready in the background.<br>Express mode applies only to the infrastructure sync path. Code-only syncs (Lambda Event Function updates, deployments) bypass CloudFormation and are unaffected by this option.<br>The default value is `--no-express`.<br>**Upcoming default change**<br>The default changes to `--express` on September 1, 2026. (Added, not in the official docs: see "Source inconsistency" under Notes.) |
| `--image-repository TEXT` | The name of the Amazon Elastic Container Registry (Amazon ECR) repository where this command uploads your function's image. Required for functions declared with the `Image` package type. |
| `--image-repositories TEXT` | A mapping of functions to their Amazon ECR repository URI. Reference functions by their logical ID. The following is an example:<br>(Added, not in the official docs: see "Option examples" under Signature / Usage.)<br>You can specify this option multiple times in a single command. |
| `--kms-key-id TEXT` | The ID of an AWS Key Management Service (AWS KMS) key used to encrypt artifacts that are at rest in the Amazon S3 bucket. If you don't specify this option, then AWS SAM uses Amazon S3-managed encryption keys. |
| `--metadata` | A map of metadata to attach to all artifacts that you reference in your template. |
| `--notification-arns LIST` | A list of Amazon Simple Notification Service (Amazon SNS) topic ARNs that CloudFormation associates with the stack. |
| `--no-use-container` | An option that allows you to use the IDE toolkit to set default behavior. |
| `--parameter-overrides` | A string that contains CloudFormation parameter overrides encoded as key-value pairs. Use the same format as the AWS Command Line Interface (AWS CLI). The AWS SAM CLI format is explicit key and value keywords, each override is separated by a space. Here are two examples:<br>- `--parameter-overrides ParameterKey=hello,ParameterValue=world`<br>- `--parameter-overrides ParameterKey=hello,ParameterValue=world ParameterKey=example1,ParameterValue=example2 ParameterKey=apple,ParameterValue=banana` |
| `--resource TEXT` | Specifies the resource type to sync. To sync multiple resources, you can specify this option multiple times. This option is supported with the `--code` option. The value must be one of the listed resources under `--code`. For example, `--resource AWS::Serverless::Function --resource AWS::Serverless::LayerVersion`. |
| `--resource-id TEXT` | Specifies the resource ID to sync. To sync multiple resources, you can specify this option multiple times. This option is supported with the `--code` option. For example, `--resource-id Function1 --resource-id Function2`. |
| `--role-arn TEXT` | The Amazon Resource Name (ARN) of an IAM role that CloudFormation assumes when applying the changeset. |
| `--s3-bucket TEXT` | The name of the Amazon Simple Storage Service (Amazon S3) bucket where this command uploads your CloudFormation template. If your template is larger than 51,200 bytes, then either the `--s3-bucket` or the `--resolve-s3` option is required. If you specify both the `--s3-bucket` and `--resolve-s3` options, then an error occurs.<br>If you specify this option, the code of an `AWS::Serverless::WebFunction` is also uploaded to this bucket. Otherwise, it's uploaded to a code bucket that belongs to the stack. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions). |
| `--s3-prefix TEXT` | The prefix added to the names of the artifacts that you upload to the Amazon S3 bucket. The prefix name is a path name (folder name) for the Amazon S3 bucket. This applies only to functions declared with the `Zip` package type. |
| `--save-params` | Saves the parameters that you provide at the command line to the AWS SAM configuration file. |
| `--skip-deploy-sync \| --no-skip-deploy-sync` | Specifies `--skip-deploy-sync` to skip the initial infrastructure sync if it isn't required. The AWS SAM CLI will compare your local AWS SAM template with the deployed CloudFormation template and perform a deployment only if a change is detected.<br>Specifies `--no-skip-deploy-sync` to perform an CloudFormation deployment every time `sam sync` is run.<br>To learn more, see [Skip the initial CloudFormation deployment](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-sync.html#using-sam-cli-sync-options-skip-deploy-sync).<br>*Default*: `--skip-deploy-sync` |
| `--stack-name TEXT` | The name of the CloudFormation stack for your application.<br>This option is required. |
| `--tags LIST` | A list of tags to associate with the stack that is created or updated. CloudFormation also propagates these tags to resources in the stack that support it. |
| `--template-file, --template, -t PATH` | The path and file name where your AWS SAM template is located.<br>If you specify this option, then AWS SAM deploys only the template and the local resources that it points to. |
| `--use-container, -u` | If your functions depend on packages that have natively compiled dependencies, use this option to build your function inside an AWS Lambda-like Docker container.<br>Currently, this option is not compatible with `--dependency-layer`. If you use `--use-container` with `--dependency-layer`, the AWS SAM CLI informs you and continues with `--no-dependency-layer`. |
| `--watch` | Starts a process that watches your local application for changes and automatically syncs them to the AWS Cloud. By default, when you specify this option, AWS SAM syncs all resources in your application as you update them. With this option, AWS SAM performs an initial CloudFormation deployment. Then, AWS SAM uses AWS service APIs to update code resources. AWS SAM uses CloudFormation to update infrastructure resources when you update your AWS SAM template.<br>The code of an `AWS::Serverless::WebFunction` isn't watched, because each code change creates a new revision. Code changes are deployed with the next infrastructure sync. |
| `--watch-exclude TEXT` | Excludes a file or folder from being observed for file changes. To use this option, `--watch` must also be provided.<br>This option receives a key-value pair:<br>- **Key** – The logical ID of a Lambda function in your application.<br>- **Value** – The associated file name or folder to exclude.<br>When you update any files or folders specified with the `--watch-exclude` option, the AWS SAM CLI will not initiate a sync. However, when an update to other files or folders initiates a sync, these files or folders will be included in that sync.<br>You can provide this option multiple times in a single command. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-sync.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-sync.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; the code blocks in the option descriptions are moved to "Option examples" under Signature / Usage, each group with the option name and the sentence that introduces it, and a pointer to that section, marked "Added, not in the official docs", is added to those option descriptions; a pointer to "Source inconsistency" under Notes, marked "Added, not in the official docs", is added to the `--express | --no-express` description; spaces at the start or end of code spans are removed; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 22 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Source inconsistency: the description of `--express | --no-express` says "The default value is `--no-express`." and "The default changes to `--express` on September 1, 2026.", a date that has passed. In the AWS SAM CLI source (retrieved 2026-12-24), the option is declared with `default=False` in v1.166.2 (https://github.com/aws/aws-sam-cli/blob/v1.166.2/samcli/commands/sync/command.py) and with `default=True` in v1.167.0 (https://github.com/aws/aws-sam-cli/blob/v1.167.0/samcli/commands/sync/command.py).
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.8 |  python3.8  | Amazon Linux 2 |  Oct 14, 2024  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `python3.8` is used in the `--build-image` examples on this page.

## Related

- [README](./README.md)
- [Introduction to using sam sync to sync to AWS Cloud](../deploy/using-sam-cli-sync.md)
- [sam build](./sam-cli-command-reference-sam-build.md)
- [sam deploy](./sam-cli-command-reference-sam-deploy.md)
- [AWS SAM CLI configuration file](../reference/serverless-sam-cli-config.md)
