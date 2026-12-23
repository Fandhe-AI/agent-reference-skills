---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-view-logs.html
---

# View logs for the Lambda Hooks in your account

## Signature / Usage

When using a Lambda Hook, your validation output report log file can be found in the Lambda console.

### View Lambda Hook logs in the Lambda console

**To view the Lambda Hook output log file**

1. Sign-in to the Lambda console.

1. On the navigation bar at the top of the screen, choose your AWS Region.

1. Choose **Functions**.

1. Choose desired Lambda function.

1. Choose the **Test** tab.

1. Choose **CloudWatch Logs Live Trail**

1. Choose the drop-down menu and select the log groups you want to view.

1. Choose **Start**. The log will display in the **CloudWatch Logs Live Trail** window. Choose **View in columns** or **View in plain text** depending on your preference.
   - You can add more filters to the results by adding them in the **Add filter pattern** field. This field allows you filter results to only include events that match the specified pattern.

For more information on viewing logs for Lambda functions, see [Viewing CloudWatch Logs for Lambda functions](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-view.html).

Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-create-lambda-function.html

```
            if change.get('beforeContext'):
                before_context = json.loads(change['beforeContext'])

            if change.get('afterContext'):
                after_context = json.loads(change['afterContext'])

            print(before_context)
            print(after_context)
            # Evaluate Change here
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-view-logs.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-view-logs.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-create-lambda-function.html (retrieved 2026-12-02): an excerpt of the Python change set handler whose `print` output is what the Lambda log groups on this page display. The source page has no code of its own for viewing logs.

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
- [Delete Lambda Hooks in your account](./lambda-hooks-delete-hooks.md)
- [Developing custom Hooks using the CloudFormation CLI](./hooks-develop.md)
- [Prerequisites for developing custom CloudFormation Hooks](./hooks-prerequisites.md)
- [Initiating a custom CloudFormation Hooks project](./hooks-init.md)
