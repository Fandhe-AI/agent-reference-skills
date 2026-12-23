---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-prepare-to-create-hook.html
---

# Prepare to create a Lambda Hook

## Signature / Usage

Before you create a Lambda Hook, you must complete the following prerequisites:
- You must have already created a Lambda function. For more information, see the [Create Lambda functions for Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-create-lambda-function.html).
- The user or role that creates the Hook must have sufficient permissions to activate Hooks. For more information, see [Grant IAM permissions for CloudFormation Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/grant-iam-permissions-for-hooks.html).
- To use the AWS CLI or an SDK to create a Lambda Hook, you must manually create an execution role with IAM permissions and a trust policy to allow CloudFormation to invoke a Lambda Hook.

### Create an execution role for a Lambda Hook

A Hook uses an execution role for the permissions that it requires to invoke that Hook in your AWS account.

This role can be created automatically if you create a Lambda Hook from the AWS Management Console; otherwise, you must create this role yourself.

The following section shows you how to set up permissions to create your Lambda Hook.

#### Required permissions

Follow the guidance at [Create a role using custom trust policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-custom.html) in the *IAM User Guide* to create a role with a custom trust policy.

Then, complete the following steps to set up your permissions:

1. Attach the following minimum privilege policy to the IAM role you want to use to create the Lambda Hook.

   *JSON*

   ```json
   {
     "Version":"2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": "lambda:InvokeFunction",
         "Resource": "{{arn:aws:lambda:us-west-2:123456789012:function:MyFunction}}"
       }
     ]
   }
   ```

1. Give your Hook permission to assume the role by adding a trust policy to the role. The following shows an example trust policy you can use.

   *JSON*

   ```json
   {
     "Version":"2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Principal": {
           "Service": [
             "hooks.cloudformation.amazonaws.com"
           ]
         },
         "Action": "sts:AssumeRole"
       }
     ]
   }
   ```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-prepare-to-create-hook.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-prepare-to-create-hook.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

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
- [Activate a Lambda Hook in your account](./lambda-hooks-activate-hooks.md)
- [View logs for the Lambda Hooks in your account](./lambda-hooks-view-logs.md)
- [Delete Lambda Hooks in your account](./lambda-hooks-delete-hooks.md)
- [Developing custom Hooks using the CloudFormation CLI](./hooks-develop.md)
- [Prerequisites for developing custom CloudFormation Hooks](./hooks-prerequisites.md)
- [Initiating a custom CloudFormation Hooks project](./hooks-init.md)
