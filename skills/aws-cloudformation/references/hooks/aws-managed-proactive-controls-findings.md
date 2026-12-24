---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-findings.html
---

# View findings from controls

## Signature / Usage

Findings appear in the following places:
- The **Validation results** tab on the CloudFormation console.
- The output of `DescribeEvents`.
- The output of `cdk deploy`.

### Change set status

When a change set has findings, its status reason reports them. With `WARN` findings, CloudFormation creates the change set, and you review the findings before you execute it. With `FAIL` findings, the change set fails.

### View findings (console)

For a stack operation, open the stack's **Events** tab and choose the operation ID. The Operation view page opens on the **Validation results** tab.

**To view findings for a change set**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose the AWS Region where your stack is located.

1. On the **Stacks** page, choose the stack.

1. Choose the **Change sets** tab, and then choose the change set.

1. Choose the **Validation results** tab to view the findings.

### View findings (AWS CLI)

Use the [describe-events](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-events.html) command with the change set name or ARN.

```
aws cloudformation describe-events \
  --change-set-name "{{arn:aws:cloudformation:us-east-1:123456789012:changeSet/MyChangeSet/94498df5-1afb-43b1-9869-9f82b2d877ac}}"
```

Each finding includes the following fields:
- `ValidationName`: The type name of the control.
- `ValidationStatus`: `FAILED` when the control finds an issue.
- `ValidationFailureMode`: `WARN` or `FAIL`.
- `ValidationStatusReason`: The resource and the issue.

The following example output shows a finding.

```json
{
   "OperationEvents":[
      {
         "ValidationName":"AWS::Controls::DynamoDBTableInUseRemoved",
         "ValidationFailureMode":"WARN",
         "ValidationStatus":"FAILED",
         "ValidationStatusReason":"Removing DynamoDB table OrdersTable deletes the table and its data. The table consumed read or write capacity in the last 24 hours."
      }
   ]
}
```

### View findings (AWS CDK)

Findings appear in the output of `cdk deploy`.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-findings.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-findings.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.
- As of 2026-12-24, https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-findings.md returns 404 and https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-findings.html redirects (302) to the start page of the Hooks User Guide; the page is not listed in that guide's llms.txt, sitemap.xml or table of contents. No removal notice was found in those files or in the guide's doc-history.md. The content above is as retrieved on the date in the Source line.

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
- [AWS Control Tower proactive controls as Hooks](./proactive-controls-hooks.md)
- [Data protection and business continuity controls](./aws-managed-proactive-controls.md)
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
