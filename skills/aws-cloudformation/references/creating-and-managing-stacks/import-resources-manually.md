---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.html
---

# Import AWS resources into a CloudFormation stack manually

## Signature / Usage

### Import AWS resources into a CloudFormation stack

You can import existing resources into a CloudFormation stack. This is useful if you want to start using CloudFormation to manage resources that were created outside of CloudFormation, without having to delete and recreate them.

CloudFormation offers the following options for importing existing resources into a stack:
- [IaC generator](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC.html) is a tool that automatically scans your existing resources and generates a CloudFormation template based on their current state. This template can then be used to import those resources into a stack.
- [Resource import](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.html) is a manual process where you describe the existing resources in your CloudFormation template and then import them into a stack. This approach requires you to manually specify the resource properties and configurations in the template.
- [Auto-import](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-automatically.html) is an automatic process where you describe existing resources in your CloudFormation template and CloudFormation imports the ones with matching custom names into a stack.
- [Stack refactoring](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-refactoring.html) is a feature that simplifies reorganizing the resources in your CloudFormation stacks while still preserving the existing resource properties and data. With stack refactoring, you can move resources between stacks, split monolithic stacks into smaller components, or consolidate multiple stacks into one.

In addition to bringing existing resources under CloudFormation management, the resource import feature can be useful in the following scenarios:
- **Moving resources between stacks** – You can import resources from one stack into another, allowing you to reorganize your infrastructure as needed.
- **Nesting existing stacks** – You can import an existing stack as a nested stack within another stack, enabling modular and reusable infrastructure designs.

CloudFormation supports importing a wide range of resources. For more information, see [Resource type support](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html).

### Import AWS resources into a CloudFormation stack manually

With resource import, you can import existing AWS resources into a new or existing CloudFormation stack. During an import operation, you create a change set that imports your existing resources into a stack or creates a new stack from your existing resources. You provide the following during import.
- A template that describes the entire stack, including both the original stack resources and the resources you're importing. Each resource to import must have a [DeletionPolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html).
- Identifiers for the resources you're importing that CloudFormation can use to map the logical IDs in the template with the existing resources.

> [!NOTE]
> CloudFormation only supports one level of nesting using resource import. This means that you can't import a stack into a child stack or import a stack that has children.

### Resource identifiers

You provide two values to identify each resource you're importing.
- An identifier property. This is a resource property that can be used to identify each resource type. For example, an `AWS::S3::Bucket` resource can be identified using its `BucketName`.

  The resource property that you use to identify the resource you're importing varies with the resource type. You can find the resource property in the CloudFormation console. After you create a template that includes the resource to import, you can initiate the import process, where you'll find the identifier properties for the resources you're importing. For some resource types, there might be multiple ways to identify them, and you can select which property to use in the drop-down lists.

  Alternatively, you can get the identifier properties for the resources you're importing by calling the [get-template-summary](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/get-template-summary.html) CLI command and specifying the S3 URL of the stack template as the value for the `--template-url` option.
- An identifier value. This is the resource's actual property value. For example, the actual value for the `BucketName` property might be `MyS3Bucket`.

  You can get the value of the identifier property from the service console for the resource.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-existing-stack.html

```
aws cloudformation get-template-summary \
    --template-url {{https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/TemplateToImport.json}}
```

### Resource import validation

During an import operation, CloudFormation performs the following validations.
- The resource to import exists.
- The properties and configuration values for each resource to import adhere to the resource type schema, which defines its accepted properties, required properties, and supported property values.
- The required properties are specified in the template. Required properties for each resource type are described in the [AWS resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-template-resource-type-ref.html).
- The resource to import doesn't belong to another stack in the same Region. This check applies per Region, but some resource types aren't Region-specific, such as IAM roles, Route 53 hosted zones, or CloudFront distributions. For these types, make sure that the resource isn't already managed by a stack in another Region before importing it.

CloudFormation doesn't check that the template configuration matches the actual configuration of resource properties.

> [!IMPORTANT]
> Verify that resources and their properties defined in the template match the intended configuration of the resource import to avoid unexpected changes.

### Considerations during an import operation
- After the import is complete and before performing subsequent stack operations, we recommend running drift detection on imported resources. Drift detection ensures that the template configuration matches the actual configuration. For more information, see [Detect drift on an entire CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/detect-drift-stack.html).
- Import operations don't allow new resource creations, resource deletions, or changes to property configurations.
- Each resource to import must have a `DeletionPolicy` attribute for the import operation to succeed. The `DeletionPolicy` can be set to any possible value. Only the resources you're importing need a `DeletionPolicy`. Resources that are already part of the stack don't need a `DeletionPolicy`.
- You can't import the same resource into multiple stacks in the same Region.
- You can use the `cloudformation:ImportResourceTypes` IAM policy condition to control which resource types users can work with during an import operation. For more information, see [Policy condition keys for CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-conditions).
- The CloudFormation stack limits apply when importing resources. For more information on limits, see [Understand CloudFormation quotas](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-limits.html).

### Additional resources

To resolve stack drift with a resource import, see [Resolve drift with an import operation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-resolve-drift.html).

## Options / Props

### Resource import status codes

This table describes the various status types used with the resource import feature.

| Import operation status | Description |
| --- | --- |
| `IMPORT_IN_PROGRESS` | The import operation is in progress. |
| `IMPORT_COMPLETE` | The import operation completed for all resources in the stack. |
| `IMPORT_ROLLBACK_IN_PROGRESS` | The rollback import operation is rolling back the previous template configuration. |
| `IMPORT_ROLLBACK_FAILED` | The import rollback operation failed. |
| `IMPORT_ROLLBACK_COMPLETE` | The import rolled back to the previous template configuration. |

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources-manually.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Import AWS resources into a CloudFormation stack" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-existing-stack.html (retrieved 2026-12-02): the `get-template-summary` command is how the identifier properties of the resources to import are found, as described in the "Resource identifiers" section of this page.

## Related

- [Creating and managing stacks](./README.md)
- [Creating a stack from existing resources](./resource-import-new-stack.md)
- [Importing existing resources into a stack](./resource-import-existing-stack.md)
- [Moving resources between stacks](./refactor-stacks.md)
- [Nesting an existing stack](./resource-import-nested-stacks.md)
- [Import AWS resources into a CloudFormation stack automatically](./import-resources-automatically.md)
- [Reverting an import operation](./resource-import-revert.md)
- [Resolve drift with an import operation](./resource-import-resolve-drift.md)
