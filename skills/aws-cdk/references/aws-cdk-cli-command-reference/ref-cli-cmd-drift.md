---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-drift.html
---

# `cdk drift`

## Signature / Usage

Detect configuration drift for resources that you define, manage, and deploy using the AWS Cloud Development Kit (AWS CDK). Drift occurs when a stack’s actual configuration differs from its expected configuration, which happens when resources are modified outside of AWS CloudFormation.

This command identifies resources that have been modified (for example, through the AWS Console or AWS CLI) by comparing their current state against their expected configuration. These modifications can cause unexpected behavior in your infrastructure.

During drift detection, the CDK CLI will output progress indicators and results, showing:
- Resources that have drifted from their expected configuration.
- The total number of resources with drift.
- A summary indicating whether drift was detected in the stack.

> [!IMPORTANT]
> The `cdk drift` and `cdk diff` commands work differently:
> `cdk drift` calls CloudFormation’s drift detection operation to compare the actual state of resources in AWS ("reality") against their expected configuration in CloudFormation. Not all AWS resources support drift detection. For a list of supported resources, see [Resource type support](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) in the *AWS CloudFormation User Guide*.
> `cdk diff` compares the CloudFormation template synthesized from your local CDK code against the template of the deployed CloudFormation stack.
> Use `cdk drift` when you need to verify if resources have been modified outside of CloudFormation (for example, through the AWS Console or AWS CLI). Use `cdk diff` when you want to preview how your local code changes would affect your infrastructure before deployment.

### Usage

```
$ cdk drift <arguments> <options>
```

### Arguments

 **Stack name**   
The name of the stack that you want to check for drift. The stack must be previously deployed to CloudFormation to perform drift detection.  
 *Type*: String  
 *Required*: No  
If no stack is specified, drift detection will be performed on all stacks defined in your CDK app.

### Examples

#### Check drift for a specific stack

```
$ cdk drift MyStackName
```

The command will output results similar to:

```
Stack MyStackName
Modified Resources
[~] AWS::Lambda::Function MyFunction MyLambdaFunc1234ABCD
 └─ [~] /Description
     ├─ [-] My original hello world Lambda function
     └─ [+] My drifted hello world Lambda function

1 resource has drifted from their expected configuration

✨  Number of resources with drift: 1
```

#### Check drift when resources have been deleted

The following example shows what the output looks like when resources have been both modified and deleted:

```
Stack MyStackName
Modified Resources
[~] AWS::Lambda::Function MyFunction MyLambdaFunc1234ABCD
 └─ [~] /Description
     ├─ [-] My original hello world Lambda function
     └─ [+] My drifted hello world Lambda function
Deleted Resources
[-] AWS::CloudWatch::Alarm MyAlarm MyCWAlarmABCD1234

2 resources have drifted from their expected configuration

✨  Number of resources with drift: 2
```

#### Check drift with exit code

To have the command return a non-zero exit code if drift is detected:

```
$ cdk drift MyStackName --fail
```

This is useful in CI/CD pipelines to automatically detect and respond to infrastructure drift.

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--fail` | BOOLEAN | `false` | Return with exit code 1 if drift is detected. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk drift` command. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-drift.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-drift.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "in the * AWS CloudFormation User Guide*"; the spaces just inside the emphasis markers were removed (MD037).
<!-- markdownlint-enable MD037 -->

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
