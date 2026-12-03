---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-import.html
---

# `cdk import`

## Signature / Usage

Use [AWS CloudFormation resource imports](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import.html) to import existing AWS resources into a CDK stack.

With this command, you can take existing resources that were created using other methods and start managing them using the AWS CDK.

When considering moving resources into CDK management, sometimes creating new resources is acceptable, such as with IAM roles, Lambda functions, and event rules. For other resources, such as stateful resources like Amazon S3 buckets and DynamoDB tables, creating new resources can cause impacts to your service. You can use `cdk import` to import existing resources with minimal disruption to your services. For a list of supported AWS resources, see [Resource type support](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) in the *AWS CloudFormation User Guide*.

 **To import an existing resource to a CDK stack**   

1. Run a `cdk diff` to make sure your CDK stack has no pending changes. When performing a `cdk import`, the only changes allowed in an import operation are the addition of new resources being imported.

1. Add constructs for the resources you want to import to your stack. For example, add the following for an Amazon S3 bucket:

   ```javascript
   new s3.Bucket(this, 'ImportedS3Bucket', {});
   ```

   Do not add any other changes. You must also make sure to exactly model the state that the resource currently has. For the bucket example, be sure to include AWS KMS keys, lifecycle policies, and anything else that is relevant about the bucket. Otherwise, subsequent update operations may not do what you expect.

1. Run `cdk import`. If there are multiple stacks in the CDK app, pass a specific stack name as an argument.

1. The CDK CLI will prompt you to pass in the actual names of the resources you are importing. After you provide this information, import will begin.

1. When `cdk import` reports success, the resource will be managed by the CDK. Any subsequent changes in the construct configuration will be reflected on the resource.

This feature currently has the following limitations:
- Importing resources into nested stacks isn’t possible.
- There is no check on whether the properties you specify are correct and complete for the imported resource. Try starting a drift detection operation after importing.
- Resources that depend on other resources must all be imported together, or individually, in the right order. Otherwise, the CloudFormation deployment will fail with unresolved references.
- This command uses the deploy role credentials, which is necessary to read the encrypted staging bucket. This requires version 12 of the bootstrap template, which includes the necessary IAM permissions for the deploy role.

### Usage

```
$ cdk import <arguments> <options>
```

### Arguments

 **CDK stack ID**   
The construct ID of the CDK stack from your app to import resources to. This argument can be provided multiple times in a single command.  
 *Type*: String  
 *Required*: No

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--change-set-name` | STRING | — | The name of the CloudFormation change set to create. |
| `--execute` | BOOLEAN | `true` | Specify whether to execute change set. |
| `--force, -f` | BOOLEAN | — | By default, the CDK CLI exits the process if the template diff includes updates or deletions. Specify `true` to override this behavior and always continue with importing. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk import` command. |
| `--record-resource-mapping, -r` | STRING | — | Use this option to generate a mapping of existing physical resources to the CDK resources that will be imported. The mapping will be written to the file path that you provide. No actual import operations will be performed. |
| `--resource-mapping, -m` | STRING | — | Use this option to specify a file that defines your resource mapping. The CDK CLI will use this file to map physical resources to resources for import instead of interactively asking you.<br>This option can be run from scripts. |
| `--rollback` | BOOLEAN | `true` | Roll back the stack to stable state on failure.<br>To specify `false`, you can use `--no-rollback` or `-R`.<br>Specify `false` to iterate more rapidly. Deployments containing resource replacements will always fail. |
| `--toolkit-stack-name` | STRING | — | The name of the CDK Toolkit stack to create.<br>By default, `cdk bootstrap` deploys a stack named `CDKToolkit` into the specified AWS environment. Use this option to provide a different name for your bootstrap stack.<br>The CDK CLI uses this value to verify your bootstrap stack version. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-import.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-import.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "in the * AWS CloudFormation User Guide*"; the spaces just inside the emphasis markers were removed (MD037).
<!-- markdownlint-enable MD037 -->

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
