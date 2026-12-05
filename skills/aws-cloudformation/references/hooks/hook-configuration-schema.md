---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hook-configuration-schema.html
---

# Hook configuration schema syntax reference

## Signature / Usage

This section outlines the schema syntax used to configure Hooks. CloudFormation uses this configuration schema at runtime when invoking a Hook in an AWS account.

To enable your Hook to proactively inspect the configuration of your stack, set the `HookInvocationStatus` to `ENABLED` after the Hook has been registered and activated in your account.

> [!NOTE]
> The maximum amount of data that a Hook’s configuration can store is 300 KB. This is in addition to all the constraints imposed on `Configuration` request parameter of [SetTypeConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html) operation.

### Hook configuration schema properties

The following schema is the structure for a Hook configuration schema.

```json
{
    "CloudFormationConfiguration": {
        "HookConfiguration": {
            "HookInvocationStatus": "ENABLED",
            "TargetOperations": ["STACK"],
            "FailureMode": "FAIL",
            "EncryptionConfiguration": {
                "KmsKeyId": "arn:aws:kms:us-east-1:123456789012:key/abc-123"
            },
            "Properties": {
                ...
            }
        }
    }
}
```

`HookConfiguration`
Hook configuration supports activating or deactivating Hooks at stack level, failure modes, and Hook properties values.
The Hook configuration supports the following properties.
`HookInvocationStatus`
Specifies if the Hook is `ENABLED` or `DISABLED`.
*Valid values*: `ENABLED` \| `DISABLED`
`TargetOperations`
Specifies the list of operations the Hook is run against. For more information, see [Hook targets](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-concepts.html#hook-terms-hook-target).
*Valid values*: `STACK` \| `RESOURCE` \| `CHANGE_SET` \| `CLOUD_CONTROL`
`TargetStacks`
*Available for backward compatibility. Use `HookInvocationStatus` instead.*
If the mode is set to `ALL`, the Hook applies to all stacks in your account during a `CREATE`, `UPDATE`, or `DELETE` resource operation.
If the mode is set to `NONE`, the Hook won't apply to stacks in your account.
*Valid values*: `ALL` \| `NONE`
`FailureMode`
This field tells the service how to treat Hook failures.

- If the mode is set to `FAIL`, and the Hook fails, then the fail configuration stops provisioning resources and rolls back the stack.
- If the mode is set to `WARN` and the Hook fails, then the warn configuration allows provisioning to continue with a warning message.
*Valid values*: `FAIL` \| `WARN`
`EncryptionConfiguration`
Specifies encryption settings for Hook annotations data.
`KmsKeyId`
The alias, alias ARN, key ID, or key ARN of the symmetric encryption AWS KMS key used to encrypt Hook annotations data. For more information, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html#API_DescribeKey_RequestParameters) in the AWS KMS docs.
Before you can create Hooks with customer managed AWS KMS keys, your user or role must have AWS KMS permissions to `DescribeKey` and `GenerateDataKey`. For more information, see [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-kms-key-policy.html).
`Properties`
Specifies Hook runtime properties. These should match the shape of the properties supported by Hooks schema.

### Hook configuration examples

For examples of configuring Hooks from the AWS CLI, see the following sections:

- [Activate a proactive control-based Hook (AWS CLI)](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/proactive-controls-hooks-activate-hooks.html#proactive-controls-hooks-activate-hooks-cli)
- [Activate a Guard Hook (AWS CLI)](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/guard-hooks-activate-hooks.html#guard-hooks-activate-hooks-cli)
- [Activate a Lambda Hook (AWS CLI)](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-activate-hooks.html#lambda-hooks-activate-hooks-cli)

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hook-configuration-schema.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hook-configuration-schema.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation).

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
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
- [Modeling custom CloudFormation Hooks](./hooks-model.md)
- [Modeling custom CloudFormation Hooks using Python](./hooks-model-python.md)
- [Registering a custom Hook with CloudFormation](./registering-hooks.md)
- [Testing a custom Hook in your AWS account](./testing-hooks.md)
- [Updating a custom Hook](./updating-registered-hook.md)
- [Deregistering a custom Hook from the CloudFormation registry](./deregistering-hooks.md)
- [Specifying input data for use in contract tests](./hooks-input-data-contract-test.md)
- [Schema syntax reference for CloudFormation Hooks](./hooks-schema.md)
- [CloudFormation Hooks stack level filters](./hooks-stack-level-filtering.md)
- [CloudFormation Hooks target filters](./hooks-target-filtering.md)
- [Using wildcards with Hook target names](./wildcard-hook-targets.md)
- [Grant IAM permissions for CloudFormation Hooks](./grant-iam-permissions-for-hooks.md)
- [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](./hooks-kms-key-policy.md)
- [Modeling custom CloudFormation Hooks](./hooks-model.md)
- [Modeling custom CloudFormation Hooks using Python](./hooks-model-python.md)
- [Registering a custom Hook with CloudFormation](./registering-hooks.md)
- [Testing a custom Hook in your AWS account](./testing-hooks.md)
- [Updating a custom Hook](./updating-registered-hook.md)
- [Deregistering a custom Hook from the CloudFormation registry](./deregistering-hooks.md)
- [Specifying input data for use in contract tests](./hooks-input-data-contract-test.md)
- [Schema syntax reference for CloudFormation Hooks](./hooks-schema.md)
- [CloudFormation Hooks stack level filters](./hooks-stack-level-filtering.md)
- [CloudFormation Hooks target filters](./hooks-target-filtering.md)
- [Using wildcards with Hook target names](./wildcard-hook-targets.md)
- [Grant IAM permissions for CloudFormation Hooks](./grant-iam-permissions-for-hooks.md)
- [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](./hooks-kms-key-policy.md)
