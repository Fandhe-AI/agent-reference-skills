---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/creating-and-managing-hooks.html
---

# Creating and managing CloudFormation Hooks

## Signature / Usage

CloudFormation Hooks provide a mechanism to evaluate your CloudFormation resources before allowing stack creation, modification, or deletion. This feature helps you ensure that your CloudFormation resources comply with your organization's security, operational, and cost optimization best practices.

To evaluate resources with Hooks, you have five options.
- **Security and compliance controls from the Control Catalog** – Evaluates resources using proactive controls from the AWS Control Tower Control Catalog.
- **Data protection and business continuity controls** – Evaluates stack operations that delete or replace resources that your applications use or depend on.
- **Guard Hook** – Evaluates resources using an AWS CloudFormation Guard rule.
- **Lambda Hook** – Forwards requests for resource evaluation to an AWS Lambda function.
- **Custom Hook** – Uses a custom Hook handler that you manually develop.

### Security and compliance controls from the Control Catalog

To create a Hook from proactive controls, follow these steps:

1. Navigate to the CloudFormation console and begin creating a Hook.

1. Choose specific controls from the Control Catalog that you want your Hook to evaluate resources against.

   These controls will automatically apply whenever specified resources are created or updated. Your selection determines which resource types the Hook will evaluate.

1. Set the Hook mode to either warn users about non-compliance or prevent non-compliant operations.

1. Configure optional filters to include or exclude stacks by stack name or stack role.

1. After completing the configuration, activate the Hook to begin enforcement.

### Data protection and business continuity controls

These controls are available in every account. You enable or disable each control and set its mode on the CloudFormation console or with the AWS CLI. For more information, see [Data protection and business continuity controls](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls.html).

### Guard Hook

To create a Guard Hook, follow these steps:

1. Write your resource evaluation logic as a Guard policy rule using the Guard domain-specific language (DSL).

1. Store the Guard policy rule in an Amazon S3 bucket.

1. Navigate to the CloudFormation console and begin creating a Guard Hook.

1. Provide the Amazon S3 path to your Guard rule.

1. Choose the specific target types that the Hook will evaluate.
   - CloudFormation resources (`RESOURCE`)
   - Entire stack templates (`STACK`)
   - Change sets (`CHANGE_SET`)
   - Cloud Control API resources (`CLOUD_CONTROL`)

1. Choose the deployment actions (create, update, delete) that will invoke your Hook.

1. Choose how the Hook responds when it fails evaluation.

1. Configure optional filters to specify which resource types the Hook should evaluate

1. Configure optional filters to include or exclude stacks by stack name or stack role.

1. After completing the configuration, activate the Hook to begin enforcement.

### Lambda Hook

To create a Lambda Hook, follow these steps:

1. Write your resource evaluation logic as a Lambda function.

1. Navigate to the CloudFormation console and begin creating a Lambda Hook.

1. Provide the Amazon Resource Name (ARN) for your Lambda function.

1. Choose the specific target types that the Hook will evaluate.
   - CloudFormation resources (`RESOURCE`)
   - Entire stack templates (`STACK`)
   - Change sets (`CHANGE_SET`)
   - Cloud Control API resources (`CLOUD_CONTROL`)

1. Choose the deployment actions (create, update, delete) that will invoke your Hook.

1. Choose how the Hook responds when it fails evaluation.

1. Configure optional filters to specify which resource types the Hook should evaluate

1. Configure optional filters to include or exclude stacks by stack name or stack role.

1. After completing the configuration, activate the Hook to begin enforcement.

### Custom Hook

Custom Hooks are extensions that you register in the CloudFormation registry using the CloudFormation Command Line Interface (CFN-CLI).

To create a custom Hook, follow these main steps:

1. **Initiate the project** – Generate the files needed to develop a custom Hook.

1. **Model the Hook** – Write a schema that defines the Hook and the handlers that specify the operations that can invoke the Hook.

1. **Register and activate the Hook** – After you have created a Hook, you need to register it in the account and Region where you want to use it and this activates it.

The following topics provide more information for creating and managing Hooks.

Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-activate-hooks.html

```
aws cloudformation activate-type --type HOOK \
  --type-name AWS::Hooks::LambdaHook \
  --publisher-id aws-hooks \
  --execution-role-arn {{arn:aws:iam::123456789012:role/my-execution-role}} \
  --type-name-alias {{Private::Lambda::MyTestHook}} \
  --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/creating-and-managing-hooks.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/creating-and-managing-hooks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-activate-hooks.html (retrieved 2026-12-02): the activate-type call that creates a Lambda Hook in an account.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
- [AWS-managed proactive controls](./proactive-controls-hooks.md)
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
