---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-rollback.html
---

# `cdk rollback`

## Signature / Usage

Use the AWS Cloud Development Kit (AWS CDK) Command Line Interface (CLI) `cdk rollback` command to rollback a failed or paused stack from an AWS CloudFormation deployment to its last stable state.

> [!NOTE]
> To use this command, you must have v23 of the bootstrap template deployed to your environment. For more information, see [Bootstrap template version history](https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-env.html#bootstrap-template-history).

When you deploy using `cdk deploy`, the CDK CLI will rollback a failed deployment by default. If you specify `--no-rollback` with `cdk deploy`, you can then use the `cdk rollback` command to manually rollback a failed deployment. This will initiate a rollback to the last stable state of your stack.

### Usage

```
$ cdk rollback <arguments> <options>
```

### Arguments

 **CDK stack ID**   
The construct ID of the CDK stack from your app to rollback.  
 *Type*: String  
 *Required*: No

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--all` | BOOLEAN | `false` | Rollback all stacks in your CDK app. |
| `--force, -f` | BOOLEAN | `false` | When you use `cdk rollback`, some resources may fail to rollback. Provide this option to force the rollback of all resources. This is the same behavior as providing the `--orphan` option for each resource in your stack. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk rollback` command. |
| `--orphan <LogicalId>` | — | — | When you use `cdk rollback`, some resources may fail to rollback. When this happens, you can try to force the rollback of a resource by using this option and providing the logical ID of the resource that failed to rollback.<br>This option can be provided multiple times in a single command The following is an example:<br>`$ cdk rollback MyStack --orphan MyLambdaFunction --orphan MyLambdaFunction2`<br>To force the rollback of all resources, use the `--force` option instead. |
| `--toolkit-stack-name` | STRING | — | The name of the existing CDK Toolkit stack that the environment is bootstrapped with.<br>By default, `cdk bootstrap` deploys a stack named `CDKToolkit` into the specified AWS environment. Use this option to provide a different name for your bootstrap stack.<br>The CDK CLI uses this value to verify your bootstrap stack version. |
| `--validate-bootstrap-version` | BOOLEAN | `true` | Specify whether to validate the bootstrap stack version. Provide `--validate-bootstrap-version=false` or `--no-validate-bootstrap-version` to turn off this behavior. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-rollback.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-rollback.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Caution: `--force` and `--orphan` force the rollback of resources that failed to roll back, which can leave those resources out of sync with the stack. Use them only after reading the failure reason.
- Corrected from the official docs: the source spells the option `--no-validate-bootsrap-version`; it was changed to `--no-validate-bootstrap-version`.

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
