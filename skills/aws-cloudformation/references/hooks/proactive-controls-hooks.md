---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks.html
---

# AWS-managed proactive controls

## Signature / Usage

AWS-managed proactive controls check CloudFormation stack operations before any resource changes. They help you meet security and compliance requirements and prevent common deployment mistakes. AWS provides them in two groups:
- **Data protection and business continuity controls** check whether a stack operation deletes or replaces a resource that stores data your applications use or that your applications depend on. You enable or disable each control and set its mode in CloudFormation. For more information, see [Data protection and business continuity controls](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls.html).
- **Security and compliance controls from the Control Catalog** check resource settings against security and compliance requirements. You select the controls and enable them in AWS Control Tower or in CloudFormation. For more information, see [Security and compliance controls from the Control Catalog](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-control-catalog.html).

### Compare the two groups of AWS-managed proactive controls

The following table compares the two groups of AWS-managed proactive controls.

| Feature | Data protection and business continuity controls | Security and compliance controls from the Control Catalog |
| --- | --- | --- |
| How you enable them | Enable or disable each control. | Select the controls and enable them together, in AWS Control Tower or in CloudFormation. |
| Mode | Set for each control. | One mode for the controls that you enable together. |
| Enabled by default | Data protection controls that check for resources still in use. | None. |
| Where you manage them | The proactive controls table on the Hooks page of the CloudFormation console, or the AWS CLI. | AWS Control Tower or CloudFormation. |

Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks-activate-hooks.html

```
aws cloudformation activate-type --type HOOK \
  --type-name AWS::ControlTower::Hook  \
  --publisher-id aws-hooks \
  --type-name-alias {{MyOrg::Security::ComplianceHook}} \
  --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks-activate-hooks.html (retrieved 2026-12-02): activating a proactive control-based Hook.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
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
