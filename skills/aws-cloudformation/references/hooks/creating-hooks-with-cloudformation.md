---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/creating-hooks-with-cloudformation.html
---

# Create Hooks using CloudFormation templates

## Signature / Usage

This page provides links to sample CloudFormation templates and technical reference topics for Hooks.

By using CloudFormation templates to create Hooks, you can reuse your template to set up your Hooks consistently and repeatedly. This approach allows you to define your Hooks once, and then provision the same Hooks over and over in multiple AWS accounts and Regions.

CloudFormation offers the following specialized resource types for Guard and Lambda Hook creation.

| Task | Solution | Links |
| --- | --- | --- |
| Create a Guard Hook | Use the `AWS::CloudFormation::GuardHook` resource type to create and activate a Guard Hook. | [Sample template](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-guardhook.html#aws-resource-cloudformation-guardhook--examples)<br />[Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-guardhook.html) |
| Create a Lambda Hook | Use the `AWS::CloudFormation::LambdaHook` resource type to create and activate a Lambda Hook. | [Sample template](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-lambdahook.html#aws-resource-cloudformation-lambdahook--examples)<br />[Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-lambdahook.html) |

CloudFormation also offers the following resource types that you can use in your stack templates for custom Hook creation.

| Task | Solution | Links |
| --- | --- | --- |
| Register a Hook  | Use the `AWS::CloudFormation::HookVersion` resource type to publish a new or first version of a custom Hook to the CloudFormation registry. | [Sample templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-hookversion.html#aws-resource-cloudformation-hookversion--examples)<br />[Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-hookversion.html) |
| Set the Hook's configuration | Use the `AWS::CloudFormation::HookTypeConfig` resource type to specify the configuration of a custom Hook. | [Sample templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-hooktypeconfig.html#aws-resource-cloudformation-hooktypeconfig--examples)<br />[Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-hooktypeconfig.html) |
| Set the Hook's default version | Use the `AWS::CloudFormation::HookDefaultVersion` resource type to specify the default version of a custom Hook. | [Sample templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-hookdefaultversion.html#aws-resource-cloudformation-hookdefaultversion--examples)<br />[Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-hookdefaultversion.html) |
| Register your account as a publisher | Use the `AWS::CloudFormation::Publisher` resource type to register your account as a publisher of public extensions (Hooks, modules, and resource types) in the CloudFormation registry. | [Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-publisher.html) |
| Publish a Hook publicly | Use the `AWS::CloudFormation::PublicTypeVersion` resource type to test and publish a registered custom Hook as a public, third-party Hook. | [Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-publictypeversion.html) |
| Activate public, third-party Hooks | The `AWS::CloudFormation::TypeActivation` resource type works together with the `AWS::CloudFormation::HookTypeConfig` resource type to activate a public, third-party custom Hook in your account. | [Technical reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-cloudformation-typeactivation.html) |

Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-organization.html

```yaml
AWSTemplateFormatVersion: 2010-09-09
Parameters:
  FailureMode:
    Type: String
    AllowedValues:
      - FAIL
      - WARN
Resources:
  IAMRoleInUseRemovedConfig:
    Type: AWS::CloudFormation::HookTypeConfig
    Properties:
      TypeName: AWS::Controls::IAMRoleInUseRemoved
      Configuration: !Sub '{"CloudFormationConfiguration":{"HookConfiguration":{"HookInvocationStatus":"ENABLED","FailureMode":"${FailureMode}"}}}'
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/creating-hooks-with-cloudformation.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/creating-hooks-with-cloudformation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-organization.html (retrieved 2026-12-02): a stack template that uses the `AWS::CloudFormation::HookTypeConfig` resource type listed on this page. The source page has no code of its own.

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
- [AWS Control Tower proactive controls as Hooks](./proactive-controls-hooks.md)
- [Data protection and business continuity controls](./aws-managed-proactive-controls.md)
- [View findings from controls](./aws-managed-proactive-controls-findings.md)
- [Override controls for an operation](./aws-managed-proactive-controls-proceed.md)
- [Use controls with AI agents](./aws-managed-proactive-controls-ai-agents.md)
- [Enable controls across an organization](./aws-managed-proactive-controls-organization.md)
- [Security and compliance controls from the Control Catalog](./proactive-controls-control-catalog.md)
- [Activate a proactive control-based Hook in your account](./proactive-controls-hooks-activate-hooks.md)
- [Delete proactive control-based Hooks in your account](./proactive-controls-hooks-delete-hooks.md)
- [Guard Hooks](./guard-hooks.md)
- [Write Guard rules to evaluate resources for Guard Hooks](./guard-hooks-write-rules.md)
- [Prepare to create a Guard Hook](./guard-hooks-prepare-to-create-hook.md)
- [Activate a Guard Hook in your account](./guard-hooks-activate-hooks.md)
- [Delete Guard Hooks in your account](./guard-hooks-delete-hooks.md)
- [Lambda Hooks](./lambda-hooks.md)
- [Create Lambda functions to evaluate resources for Lambda Hooks](./lambda-hooks-create-lambda-function.md)
- [Prepare to create a Lambda Hook](./lambda-hooks-prepare-to-create-hook.md)
- [Activate a Lambda Hook in your account](./lambda-hooks-activate-hooks.md)
- [View logs for the Lambda Hooks in your account](./lambda-hooks-view-logs.md)
- [Delete Lambda Hooks in your account](./lambda-hooks-delete-hooks.md)
- [Developing custom Hooks using the CloudFormation CLI](./hooks-develop.md)
- [Prerequisites for developing custom CloudFormation Hooks](./hooks-prerequisites.md)
- [Initiating a custom CloudFormation Hooks project](./hooks-init.md)
