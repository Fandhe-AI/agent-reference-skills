---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-exports.html
---

# Get exported outputs from a deployed CloudFormation stack

## Signature / Usage

When you have multiple stacks in the same AWS account and Region, you might want to share information between them. This is useful when one stack needs to use resources created by another stack.

For example, you might have one stack that creates network resources, such as subnets and security groups, for your web servers. Other stacks that create the actual web servers can then use the network resources created by the first stack. You don't need to hard code resource IDs in the stack's template or pass IDs as input parameters.

To share information between stacks, you *export* output values from one stack and *import* them into another stack. Here's how it works:

1. In the first stack's template (for example, the networking stack), you define certain values for export by using the `Export` field in the `Outputs` section. For more information, see [CloudFormation template Outputs syntax](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/outputs-section-structure.html).

1. When you create or update that stack, CloudFormation exports the output values, making them available to other stacks in the same AWS account and Region.

1. In the other stack's template, you use the [Fn::ImportValue](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-importvalue.html) function to import the exported values from the first stack.

1. When you create or update the second stack (for example, the web server stack), CloudFormation automatically retrieves the exported values from the first stack and uses them.

For a walkthrough and sample templates, see [Refer to resource outputs in another CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/walkthrough-crossstackref.html).

### Exporting stack output values versus using nested stacks

A nested stack is a stack that you create within another stack by using the `AWS::CloudFormation::Stack` resource. With nested stacks, you deploy and manage all resources from a single stack. You can use outputs from one stack in the nested stack group as inputs to another stack in the group. This differs from exporting values.

If you want to isolate information sharing to within a nested stack group, we suggest that you use nested stacks. To share information with other stacks (not just within the group of nested stacks), export values. For example, you can create a single stack with a subnet and then export its ID. Other stacks can use that subnet by importing its ID. Each stack doesn't need to create its own subnet. As long as stacks are importing the subnet ID, you can't change or delete it.

For more information about nested stacks, see [Split a template into reusable pieces using nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html).

### Listing exported output values

If you need to view the exported output values from your stacks, use one of the following methods:

**To list exported output values (console)**

1. Open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose your AWS Region.

1. From the left navigation pane, choose **Exports**.

**To list exported output values (AWS CLI)**  
Use the following [list-exports](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-exports.html) command. Replace {{us-east-1}} with your AWS Region.

```
aws cloudformation list-exports --region {{us-east-1}}
```

The following is example output.

```json
{
    "Exports": [
        {
            "ExportingStackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/private-vpc/99764070-b56c-xmpl-bee8-062a88d1d800",
            "Name": "private-vpc-subnet-a",
            "Value": "subnet-07b410xmplddcfa03"
        },
        {
            "ExportingStackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/private-vpc/99764070-b56c-xmpl-bee8-062a88d1d800",
            "Name": "private-vpc-subnet-b",
            "Value": "subnet-075ed3xmplebd2fb1"
        },
        {
            "ExportingStackId": "arn:aws:cloudformation:us-west-2:123456789012:stack/private-vpc/99764070-b56c-xmpl-bee8-062a88d1d800",
            "Name": "private-vpc-vpcid",
            "Value": "vpc-011d7xmpl100e9841"
        }
    ]
}
```

CloudFormation shows the names and values of the exported outputs for the current region and the stack they were exported from. To use an exported output value in another stack's template, you can reference it using the export name and the `Fn::ImportValue` function.

### Listing stacks that import an exported output value

To delete or change exported output values, you must first find out which stacks are importing them.

To view the stacks that import an exported output value, use one of the following methods:

**To list stacks that import an exported output value (console)**

1. Open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. From the left navigation pane, choose **Exports**.

1. To see which stacks import a given export value, choose the **Export Name** for that export value. CloudFormation displays the export details page, which lists all the stacks that are importing the value.

**To list stacks that import an exported output value (AWS CLI)**  
Use the [list-imports](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-imports.html) command. Replace {{us-east-1}} with your AWS Region and `{{private-vpc-vpcid}}` with the name of the exported output value.

```
aws cloudformation list-imports --region {{us-east-1}} \
    --export-name {{private-vpc-vpcid}}
```

CloudFormation returns a list of stacks that are importing the value.

```json
{
    "Imports": [
        "my-app-stack"
    ]
}
```

Once you know which stacks are importing a particular exported value, you need to modify those stacks to remove the `Fn::ImportValue` functions that reference the output values. You must remove all the imports that reference exported output values before you can delete or modify the exported output values.

## Options / Props

### Considerations

The following restrictions apply to cross-stack references:
- For each AWS account, `Export` names must be unique within a Region.
- When using `Export` and `Fn::ImportValue`, cross-stack references are limited to the same account and Region. To reference stack outputs across accounts or Regions, use `Fn::GetStackOutput`.
- For outputs, the value of the `Name` property of an `Export` can't use `Ref` or `GetAtt` functions that depend on a resource.

  Similarly, the `ImportValue` function can't include `Ref` or `GetAtt` functions that depend on a resource.
- After another stack imports an output value, you can't delete the stack that is exporting the output value or modify the exported output value. All the imports must be removed before you can delete the exporting stack or modify the output value.

### Referencing outputs without exports

In addition to using `Export` and `Fn::ImportValue` for cross-stack references, you can use `Fn::GetStackOutput` to reference stack outputs directly. This approach does not require the referenced stack to declare an export and supports cross-account and cross-Region references.

The following table compares the two approaches:

**Comparison of Export with Fn::ImportValue and Fn::GetStackOutput**  

| Capability | Export \+ `Fn::ImportValue` | `Fn::GetStackOutput` |
| --- | --- | --- |
| Same account, same Region | Supported | Supported |
| Cross-account | Not supported | Supported |
| Cross-Region | Not supported | Supported |
| Requires explicit Export | Yes | No |
| Reference type | Strong (blocks deletion of exporting stack) | Weak (resolved at deploy time) |
| Referential integrity | Enforced | Not enforced |

When to use each approach:
- Use `Export` and `Fn::ImportValue` when you need strong referential integrity. With this approach, CloudFormation prevents you from deleting a stack that exports values consumed by other stacks, protecting you from accidentally breaking dependencies.
- Use `Fn::GetStackOutput` when you need to reference outputs across accounts or Regions, or when you prefer not to manage explicit exports. Be aware that `Fn::GetStackOutput` creates a weak reference. If the referenced stack or output is deleted, the consuming stack is not notified, and subsequent operations that re-resolve the reference will fail.

For more information, see [Fn::GetStackOutput](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getstackoutput.html) in the *CloudFormation Template Reference Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-exports.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-exports.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Cross-check: export names must be unique per account and Region, as in `overview/best-practices.md`; referencing outputs without exports through `Fn::GetStackOutput` is also described in `template-sections/outputs-section-structure.md`.

## Related

- [get-aws-values](./README.md)
- [Get AWS values using pseudo parameters](./pseudo-parameter-reference.md)
- [Specify existing resources at runtime with CloudFormation-supplied parameter types](./cloudformation-supplied-parameter-types.md)
