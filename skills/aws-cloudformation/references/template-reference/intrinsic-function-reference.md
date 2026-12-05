---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference.html
---

# Intrinsic function reference

CloudFormation provides several built-in functions that help you manage your stacks. Use intrinsic functions in your templates to assign values to properties that are not available until runtime.

> [!NOTE]
> You can use intrinsic functions only in specific parts of a template. Currently, you can use intrinsic functions in resource properties, outputs, metadata attributes, and update policy attributes. You can also use intrinsic functions to conditionally create stack resources.

## Signature / Usage

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-base64.html

```json
{ "Fn::Base64" : {{valueToEncode}} }
```

### Introduction: CloudFormation Template Reference Guide

The *CloudFormation Template Reference Guide* is a companion to the [CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html). It provides detailed information about the different components that you can use when creating CloudFormation templates.

**Reference summary**  
The *CloudFormation Template Reference Guide* contains reference information for the following topics: 

- **Resource types and properties** – These are the different types of AWS resources that you can create and manage using CloudFormation. Each resource type has its own set of properties that you can specify to customize its configuration. For more information, see the [AWS resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-template-resource-type-ref.html).
- **Resource attributes** – Special settings that determine how a resource behaves and interacts with other resources. For example, the `UpdatePolicy` attribute lets you specify how a resource should be updated when you make changes to it. For more information, see the [Resource attribute reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-product-attribute-reference.html).
- **Intrinsic functions** – Built-in functions you can use to perform certain tasks like joining strings or referencing other resources. For more information, see the [Intrinsic function reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference.html).
- **Transforms** – Macros that CloudFormation provides to simplify certain tasks or operations within your templates. For more information, see the [Transform reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-reference.html).
- **Helper scripts** – Python helper scripts that you can use to install software and start services on an EC2 instance created as part of your stack. For more information, see the [CloudFormation helper scripts reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/cfn-helper-scripts-reference.html).
- **Resource spec and schemas** – Files that contain detailed specifications and schemas for each resource type. For more information, see the [Resource spec and schemas reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/resource-spec-and-schemas-reference.html).

If you're new to CloudFormation templates, we recommend that you first review the information in the [Working with CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.html) section of the *AWS CloudFormation User Guide*.

If you're new to CloudFormation, see [Getting started with CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/GettingStarted.html), which guides you through creating your first stack with an example template.

### Subscribe to CloudFormation Template Reference notifications

For automatic alerts about changes to this guide, subscribe to the RSS feed on the CloudFormation Template Reference [Document history](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/doc-history.html) page. To subscribe to RSS updates, you must have an RSS plug-in enabled for the browser you are using.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/introduction.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/introduction.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25): merged as "Introduction: CloudFormation Template Reference Guide" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/subscribe-notifications.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/subscribe-notifications.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25): merged as "Subscribe to CloudFormation Template Reference notifications" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-base64.html (retrieved 2026-12-02): an example of the intrinsic function declaration syntax this index page introduces.
- Omitted: the Topics link list (page navigation).
- The reference pages for resource types and properties are not part of this skill; they are mentioned here in prose only.
- Google Cloud IaC is covered by the gcp-iac skill; CDK by aws-cdk.

## Related

- [template-reference](./README.md)
- [Fn::Base64](./intrinsic-function-reference-base64.md)
- [Condition functions](./intrinsic-function-reference-conditions.md)
- [Fn::GetAtt](./intrinsic-function-reference-getatt.md)
