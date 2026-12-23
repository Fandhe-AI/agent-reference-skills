---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls.html
---

# Data protection and business continuity controls

## Signature / Usage

Data protection and business continuity controls help developers and AI agents prevent common deployment mistakes. They check whether a stack operation deletes or replaces a resource that stores data your applications use or that your applications depend on. AWS builds the controls from the checks that AWS runs on its own infrastructure. For security and compliance requirements, AWS provides proactive controls from the Control Catalog. For more information, see [Security and compliance controls from the Control Catalog](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-control-catalog.html).

Each control has a type name that starts with `AWS::Controls::`, which you use with the AWS CLI. The controls are available at no additional charge in all AWS Regions where CloudFormation is supported, except the AWS China Regions.

For a comparison of the two groups of AWS-managed proactive controls, see [AWS-managed proactive controls](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks.html).

### What the controls check

The controls check stack operations that run through CloudFormation, before any resource changes. This includes AWS Cloud Development Kit (AWS CDK) and AWS Serverless Application Model deployments, change sets, and create, update, and delete operations. When you enable a control, it evaluates the stack operations that run after you enable it.

Controls that check whether a resource is still in use read the activity of the resource over a fixed window:
- The last 24 hours for most resource types.
- The last 7 days for IAM roles and Amazon S3 bucket policies.

When a resource has `DeletionPolicy` or `UpdateReplacePolicy` set to `Retain`, CloudFormation keeps the resource, and the control reports no finding.

### Controls enabled by default

Data protection controls that check whether a resource is still in use are enabled by default in `WARN` mode in every account. You enable the other controls.

### Control modes

Each control has one of the following modes:
- `WARN`: The control reports the finding and lets the operation continue.
- `FAIL`: The control stops the operation before any resource changes.
- Disabled: The control is inactive.

If a control can't finish a check, a `FAIL` control stops the operation, and a `WARN` control lets the operation continue.

### Permissions to read resource activity

The controls read activity with the credentials of the caller, for example Amazon CloudWatch metrics and IAM role last-used data. The permissions are the same whether a control is enabled by default or enabled by you.
- Controls that check whether a resource is still in use read CloudWatch metrics with `cloudwatch:GetMetricData`.
- The IAM role in-use control reads IAM role last-used data with `iam:GetRole`.

If the caller can't read the activity of a resource, a `FAIL` control stops the operation and names the missing permission, and a `WARN` control lets the operation continue.

The following example policy statement allows the actions that the controls use.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "cloudwatch:GetMetricData",
        "iam:GetRole"
      ],
      "Resource": "*"
    }
  ]
}
```

You aren't charged for the CloudWatch calls that the controls make.

### Enable, disable, or change the mode of a control

You can enable or disable a control and change its mode on the CloudFormation console or with the AWS CLI.

#### Enable, disable, or change the mode of a control (console)

**To enable, disable, or change the mode of a control**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose the AWS Region where you want to manage the control.

1. In the navigation pane on the left, choose **Hooks**.

1. On the **Hooks** page, find the control in the proactive controls table.

1. Enable or disable the control, and set its mode to `WARN` or `FAIL`.

#### Enable, disable, or change the mode of a control (AWS CLI)

**To enable, disable, or change the mode of a control (AWS CLI)**

1. To list the controls, use the following [list-types](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-types.html) command.

   ```
   aws cloudformation list-types \
     --type HOOK \
     --visibility PUBLIC \
     --filters Category=AWS_MANAGED,TypeNamePrefix=AWS::Controls
   ```

1. To enable a control and set its mode, use the following [set-type-configuration](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-type-configuration.html) command. This example enables the `AWS::Controls::IAMRoleInUseRemoved` control in `FAIL` mode.

   ```
   aws cloudformation set-type-configuration \
     --type HOOK \
     --type-name AWS::Controls::IAMRoleInUseRemoved \
     --configuration '{"CloudFormationConfiguration":{"HookConfiguration":{"HookInvocationStatus":"ENABLED","FailureMode":"FAIL"}}}'
   ```

   To disable a control, set `HookInvocationStatus` to `DISABLED`. For more information about the configuration schema, see [Hook configuration schema syntax reference](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hook-configuration-schema.html).

#### Apply a control to specific stacks

To apply a control to specific stacks, add `StackFilters` to the configuration. A control evaluates only the stacks that match its stack filter. The following example applies a control to the stack named `OrdersStack`.

```json
"StackFilters": {
  "FilteringCriteria": "ALL",
  "StackNames": {
    "Include": ["OrdersStack"]
  }
}
```

For more information about stack level filters, see [CloudFormation Hooks stack level filters](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-stack-level-filtering.html).

The following topics describe how to use the controls.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation).
- The example policy is intentionally broad (`"Resource": "*"`); narrow it for real use.
- As of 2026-12-24, https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls.md returns 404 and https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls.html redirects (302) to the start page of the Hooks User Guide; the page is not listed in that guide's llms.txt, sitemap.xml or table of contents. No removal notice was found in those files or in the guide's doc-history.md. The content above is as retrieved on the date in the Source line.
- Two links in the text above are out of date (checked 2026-12-24): https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-control-catalog.html redirects (302) to the start page of the guide, and https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks.html no longer contains a comparison of the two groups. For the Control Catalog controls, see [AWS Control Tower proactive controls as Hooks](./proactive-controls-hooks.md).

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
- [AWS Control Tower proactive controls as Hooks](./proactive-controls-hooks.md)
- [View findings from controls](./aws-managed-proactive-controls-findings.md)
- [Override controls for an operation](./aws-managed-proactive-controls-proceed.md)
- [Use controls with AI agents](./aws-managed-proactive-controls-ai-agents.md)
- [Enable controls across an organization](./aws-managed-proactive-controls-organization.md)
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
