---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-get-template.html
---

# Update your stack template

## Signature / Usage

To modify the resources or properties in a CloudFormation stack, you must update the stack's template. Start with the existing template for that stack and make your changes to it. If you have the template stored in a source control system, use a copy of that as your starting point. Otherwise, you can get a copy of the template from CloudFormation.

If you only want to change the parameters or settings of the stack (like a stack's Amazon SNS topic), you can reuse the existing template without getting a copy.

You can update a CloudFormation stack template by using a text editor or [Template studio](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-studio.html).

**To update an existing stack template by using template studio**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the **Stacks** page, choose the name of the stack to update.

1. Start an update, and then choose **Open in template studio**.

1. Edit the template, and then choose **Save and continue**. Template studio attempts to validate the draft before saving. If validation fails, you can confirm that you want to save anyway. After saving, you return to the stack update.

**To update an existing stack template by using the AWS CLI**

1. To get the template for the stack you want to update, use the [get-template](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/get-template.html) CLI command.

1. Copy the template, paste it into a text file, modify it, and save it. Copy *only* the template. The command encloses the template in quotation marks, but don't copy the quotation marks surrounding the template. The template itself starts with an open brace and ends with the final close brace. Specify changes to the stack's resources in this file.

Keep in mind the following points as you make changes to your template:
- You can't add, modify, or delete a parameter that's used by a resource that doesn't support updates.
- For most resources, changing the logical name of a resource is equivalent to deleting that resource and replacing it with a new one. Any other resources that depend on the renamed resource also need to be updated and might cause them to be replaced. Other resources require you to update a property (not just the logical name) in order to initiate an update.
- Some resources may have constraints about what values you can set for certain properties. For example, changes to the `AllocatedStorage` property for an RDS database instance must be greater than the current value. If your update violates these rules, that part will fail.
- Updating one resource can also affect others that reference it. If you use functions like [The `Ref` function](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html#resource-properties-ref) or [The `Fn::GetAtt` function](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html#resource-properties-getatt) to set a property based on another resource, CloudFormation will update the referencing resource too when the referenced one changes.
- For information about the effects of updating particular resource properties, see the [AWS resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-template-resource-type-ref.html). For each property, the effects of an update will be one of the following:
  - *Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
  - *Update requires*: [Some interruptions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-some-interrupt)
  - *Update requires*: [Replacement](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-replacement)
- You can verify the JSON or YAML syntax of your template by using the [validate-template](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html#validate-template-sdk) CLI command or by specifying your template on the console. The console performs validation automatically. However, these methods only verify the syntax of your template and don't validate the property values that you specified for a resource are valid for that resource. For more complex validations and best-practice checks, see [Validating templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.html#template-validation).

> [!NOTE]
> Sometimes CloudFormation won't allow certain changes you try to make, and it will tell you the change isn't permitted. This message might occur asynchronously, however, because resources are created and updated by CloudFormation in a non-deterministic order by default.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-direct.html

```
aws cloudformation update-stack --stack-name {{myteststack}} \
    --template-body {{file://sampletemplate.json}} \
    --deployment-config '{"Mode": "EXPRESS"}'
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-get-template.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-get-template.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-direct.html (retrieved 2026-12-02): Updating the stack with the modified template.
- Corrected from the official docs: the source writes the `--deployment-config` JSON members as lowercase `mode` / `disableRollback`; the `DeploymentConfig` structure in the CloudFormation API reference (`references/api/cloudformation/shapes-1.md`) defines `Mode` and `DisableRollback`, so this page uses those member names.

## Related

- [Creating and managing stacks](./README.md)
- [Understand update behaviors of stack resources](./using-cfn-updating-stacks-update-behaviors.md)
- [Update CloudFormation stacks using change sets](./using-cfn-updating-stacks-changesets.md)
- [Update stacks directly](./using-cfn-updating-stacks-direct.md)
