---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html
---

# What are CloudFormation Hooks?

## Signature / Usage

CloudFormation Hooks is a feature that helps ensure that your CloudFormation resources, stacks, and change sets comply with your organization's security, operational, and cost optimization best practices. CloudFormation Hooks can also ensure this same level of compliance for your AWS Cloud Control API resources. With CloudFormation Hooks, you can provide code that proactively inspects the configuration of your AWS resources before provisioning. If non-compliant resources are found, CloudFormation either fails the operation and prevents the resources from being provisioned or emits a warning and allows the provisioning operation to continue.

You can use Hooks to enforce a variety of requirements and guidelines. For example, a security-related Hook can verify that security groups have appropriate inbound and outbound traffic rules for your [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). A cost-related Hook can restrict development environments to use only smaller [Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html) instance types. A Hook designed for data availability can enforce automatic backups for [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html).

### Hook implementation options

CloudFormation provides multiple options for implementing Hooks, giving you flexibility to choose the approach that best suits your needs.

#### AWS Control Tower proactive controls

The AWS Control Tower Control Catalog offers standardized proactive controls that you can implement as Hooks. This approach saves setup time and helps you validate resource configurations against AWS best practices across your organization without writing code.

#### Guard rules

AWS CloudFormation Guard is a policy-as-code evaluation tool that provides a domain-specific language for writing custom evaluation logic for Hooks. This approach allows you to define compliance checks using Guard's declarative syntax, making it easy to create and maintain your evaluation logic without extensive programming knowledge.

#### Lambda functions

You can also implement Hooks using Lambda functions, allowing you to leverage the full power and flexibility of Lambda for your evaluation logic. You can use any Lambda-supported runtime language and integrate with other AWS services as needed.

#### Custom Hooks

For advanced use cases, you can write your own evaluation logic using programming languages supported by the [CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html). This approach provides maximum flexibility for implementing organization-specific governance requirements. As a supported extension type in the [CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html), your custom Hooks can be distributed and activated both publicly and privately.

Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks-activate-hooks.html

```
aws cloudformation activate-type --type HOOK \
  --type-name AWS::ControlTower::Hook  \
  --publisher-id aws-hooks \
  --type-name-alias {{MyOrg::Security::ComplianceHook}} \
  --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/what-is-cloudformation-hooks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks-activate-hooks.html (retrieved 2026-12-02): activating an AWS-managed proactive control Hook is one way to start using Hooks.
- CloudFormation is AWS infrastructure as code. For Google Cloud infrastructure as code see the gcp-iac skill; for defining CloudFormation templates through programming-language constructs see the aws-cdk skill. CDK for Terraform is out of scope.
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [hooks](./README.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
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
