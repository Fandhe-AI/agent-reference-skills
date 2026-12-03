---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/deploy.html
---

# deploy

## Signature / Usage

### Description

Deploys the specified AWS CloudFormation template by creating and then executing
a change set. The command terminates after AWS CloudFormation executes the
change set. If you want to view the change set before AWS CloudFormation
executes it, use the `--no-execute-changeset` flag.

To update a stack, specify the name of an existing stack. To create a new stack,
specify a new stack name.

### Synopsis

```
  deploy
--template-file <value>
--stack-name <value>
[--s3-bucket <value>]
[--force-upload]
[--s3-prefix <value>]
[--kms-key-id <value>]
[--parameter-overrides <value> [<value>...]]
[--capabilities <value> [<value>...]]
[--no-execute-changeset]
[--disable-rollback | --no-disable-rollback]
[--role-arn <value>]
[--notification-arns <value> [<value>...]]
[--fail-on-empty-changeset | --no-fail-on-empty-changeset]
[--tags <value> [<value>...]]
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

### Examples

**To deploy a template to a stack**

The following `deploy` example deploys a template named `template.json` to a stack named
`my-new-stack`.

```bash
aws cloudformation deploy \
    --template-file /path_to_template/template.json \
    --stack-name my-new-stack \
    --parameter-overrides Key1=Value1 Key2=Value2 \
    --tags Key1=Value1 Key2=Value2
```

The following command deploys the same template using parameters from the JSON file `parameters.json`.

```bash
aws cloudformation deploy \
    --template-file /path_to_template/template.json \
    --stack-name my-new-stack \
    --parameter-overrides file://path_to_parameters/parameters.json \
    --tags Key1=Value1 Key2=Value2
```

Contents of `parameters.json`:

```json
[
    "Key1=Value1",
    "Key2=Value2"
]
```

Output:

```
Waiting for changeset to be created..
Waiting for stack create/update to complete
Successfully created/updated stack - my-new-stack
```

#### Supported JSON syntax

Original format:

```json
[
    "Key1=Value1",
    "Key2=Value2"
]
```

CloudFormation like format:

```json
[
    {
        "ParameterKey": "Key1",
        "ParameterValue": "Value1"
    },
    {
        "ParameterKey": "Key2",
        "ParameterValue": "Value2"
    }
]
```

> [!NOTE]
> Only ParameterKey and ParameterValue are expected keys, command will throw an exception if receives unexpected keys (e.g. UsePreviousValue or ResolvedValue).

Adapted (not in the official docs): the source wraps the `"Parameters"` key in an array, which is not valid JSON; the outer array is replaced with an object.

CodePipeline like format:

```json
{
    "Parameters": {
        "Key1": "Value1",
        "Key2": "Value2"
    }
}
```

For more information, see [Examples of CloudFormation stack operation commands for the AWS CLI and PowerShell](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html#deploy-sdk) in the *AWS CloudFormation User Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--template-file` | string | yes | The path where your AWS CloudFormation template is located. |
| `--stack-name` | string | yes | The name of the AWS CloudFormation stack you’re deploying to. If you specify an existing stack, the command updates the stack. If you specify a new stack, the command creates it. |
| `--s3-bucket` | string | no | The name of the S3 bucket where this command uploads your CloudFormation template. This is required the deployments of templates sized greater than 51,200 bytes |
| `--force-upload` | boolean | no | Indicates whether to override existing files in the S3 bucket. Specify this flag to upload artifacts even if they match existing artifacts in the S3 bucket. |
| `--s3-prefix` | string | no | A prefix name that the command adds to the artifacts’ name when it uploads them to the S3 bucket. The prefix name is a path name (folder name) for the S3 bucket. |
| `--kms-key-id` | string | no | The ID of an AWS KMS key that the command uses to encrypt artifacts that are at rest in the S3 bucket. |
| `--parameter-overrides` | string | no | A list of parameter structures that specify input parameters for your stack template. If you’re updating a stack and you don’t specify a parameter, the command uses the stack’s existing value. For new stacks, you must specify parameters that don’t have a default value. Syntax: ParameterKey1=ParameterValue1 ParameterKey2=ParameterValue2 … or JSON file (see Examples) |
| `--capabilities` | list | no | A list of capabilities that you must specify before AWS Cloudformation can create certain stacks. Some stack templates might include resources that can affect permissions in your AWS account, for example, by creating new AWS Identity and Access Management (IAM) users. For those stacks, you must explicitly acknowledge their capabilities by specifying this parameter. The only valid values are CAPABILITY_IAM and CAPABILITY_NAMED_IAM. If you have IAM resources, you can specify either capability. If you have IAM resources with custom names, you must specify CAPABILITY_NAMED_IAM. If you don’t specify this parameter, this action returns an InsufficientCapabilities error.(string)<br>Possible values:<br>- `CAPABILITY_IAM`<br>- `CAPABILITY_NAMED_IAM` |
| `--no-execute-changeset` | boolean | no | Indicates whether to execute the change set. Specify this flag if you want to view your stack changes before executing the change set. The command creates an AWS CloudFormation change set and then exits without executing the change set. After you view the change set, execute it to implement your changes. |
| `--disable-rollback` \| `--no-disable-rollback` | boolean | no | Preserve the state of previously provisioned resources when the execute-change-set operation fails. |
| `--role-arn` | string | no | The Amazon Resource Name (ARN) of an AWS Identity and Access Management (IAM) role that AWS CloudFormation assumes when executing the change set. |
| `--notification-arns` | list | no | Amazon Simple Notification Service topic Amazon Resource Names (ARNs) that AWS CloudFormation associates with the stack.(string) |
| `--fail-on-empty-changeset` \| `--no-fail-on-empty-changeset` | boolean | no | Specify if the CLI should return a non-zero exit code when there are no changes to be made to the stack. By default, a zero exit code is returned, and this is the same behavior that occurs when –no-fail-on-empty-changeset is specified. If –fail-on-empty-changeset is specified, then the CLI will return a non-zero exit code. |
| `--tags` | list | no | A list of tags to associate with the stack that is created or updated. AWS CloudFormation also propagates these tags to resources in the stack if the resource supports it. Syntax: TagKey1=TagValue1 TagKey2=TagValue2 …(string) |

### Syntax of `--capabilities`

Syntax:

```
"string" "string" ...
```

### Syntax of `--notification-arns`

Syntax:

```
"string" "string" ...
```

### Syntax of `--tags`

Syntax:

```
"string" "string" ...
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/deploy.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/deploy.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- The CloudFormation API operations are covered by `aws-cloudformation`; Google Cloud infrastructure as code is covered by `gcp-iac`.
- Adapted from the official docs: the "CodePipeline like format" example is wrapped in an object instead of an array, because the source form (an array containing a key-value pair) is not valid JSON.

## Related

- [cli-service-customizations](./README.md)
- [cloudformation-package](./cloudformation-package.md)
