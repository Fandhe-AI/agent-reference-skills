---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-destroy.html
---

# `cdk destroy`

## Signature / Usage

Delete one or more AWS CDK stacks from your AWS environment.

When you delete a stack, resources in the stack will be destroyed, unless they were configured with a `DeletionPolicy` of `Retain`.

During stack deletion, this command will output progress information similar to `cdk deploy` behavior.

### Usage

```
$ cdk destroy <arguments> <options>
```

### Arguments

 **CDK stack ID**   
The construct ID of the CDK stack from your app to delete.  
 *Type*: String  
 *Required*: No

### Examples

#### Delete a stack named MyStackName

```
$ cdk destroy --app='node bin/main.js' MyStackName
```

#### Delete multiple stacks in parallel

Use the `--concurrency` option with `--all` to delete all stacks in parallel:

```
$ cdk destroy --all --concurrency 5
```

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--all` | BOOLEAN | `false` | Destroy all available stacks. |
| `--concurrency` | NUMBER | `1` | Destroy multiple stacks in parallel while accounting for inter-stack dependencies. Use this option to speed up destroy operations. You must still factor in AWS CloudFormation and other AWS account rate limiting.<br>Provide a number to specify the maximum number of simultaneous destroy operations (dependency permitting) to perform. |
| `--exclusively, -e` | BOOLEAN | — | Only destroy requested stacks and don’t include dependencies. |
| `--express` | BOOLEAN | `false` | Destroy stacks using CloudFormation express mode. Express mode allows for faster deletions through CloudFormation by reporting stack operations as completed as soon as CloudFormation applies the resource configuration. However, CloudFormation reports success without waiting for resources to stabilize. Additionally, express mode does not perform rollback automatically and will leave stacks in a failed state if something goes wrong.<br>For more information, see [express mode](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-express-mode.html) in the *AWS CloudFormation User Guide*.<br>Express mode does not wait for stabilization before reporting success and does not perform automatic rollback upon failure. We do not recommend express mode for production stack teardown. Express mode is targeted towards iterative deployments you would perform while developing your application. |
| `--force, -f` | BOOLEAN | — | Do not ask for confirmation before destroying the stacks. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk destroy` command. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-destroy.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-destroy.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "in the * AWS CloudFormation User Guide*"; the spaces just inside the emphasis markers were removed (MD037).
<!-- markdownlint-enable MD037 -->
- Caution: `cdk destroy` deletes the selected stacks and the resources in them (except resources with a `DeletionPolicy` of `Retain`); the `--force` option skips the confirmation prompt. Name the stacks explicitly.
- Adapted (not in the official docs): the example wrote the stack name as `<MyStackName>`; the angle brackets were removed because a shell would read them as redirection.

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
