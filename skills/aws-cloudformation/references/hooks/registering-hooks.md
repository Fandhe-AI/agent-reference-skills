---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/registering-hooks.html
---

# Registering a custom Hook with CloudFormation

## Signature / Usage

Once you have created a custom Hook, you need to register it with CloudFormation so you can use it. In this section, you'll learn to package and register your Hook for use in your AWS account.

### Package a Hook (Java)

If you've developed your Hook with Java, use Maven to package it.

In the directory of your Hook project, run the following command to build your Hook, run unit tests, and package your project as a `JAR` file that you can use to submit your Hook to the CloudFormation registry.

```bash
mvn clean package
```

### Register a custom Hook

**To register a Hook**

1. (Optional) Configure your default AWS Region name to `us-west-2`, by submitting the [configure](https://docs.aws.amazon.com/cli/latest/reference/configure/) operation.

   ```sh
   $ aws configure
   AWS Access Key ID [None]: {{<Your Access Key ID>}}
   AWS Secret Access Key [None]: {{<Your Secret Key>}}
   Default region name [None]: {{us-west-2}}
   Default output format [None]: {{json}}
   ```

1. (Optional) The following command builds and packages your Hook project without registering it.

   ```sh
   $ cfn submit --dry-run
   ```

1. Register your Hook by using the CloudFormation CLI [submit](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-submit.html) operation.

   ```sh
   $ cfn submit --set-default
   ```

   The command returns the following command.

   ```
   {‘ProgressStatus’: ‘COMPLETE’}
   ```

   *Results*: You've successfully registered your Hook.

### Verifying Hooks are accessible in your account

Verify that your Hook is available in your AWS account and in the Regions to which you have submitted it.

1. To verify your Hook, use the [list-types](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-types.html) command to list your newly registered Hook and return a summary description of it.

   ```sh
   $ aws cloudformation list-types --visibility PRIVATE
   ```

   To see the publicly available Hooks you can activate, specify the public visibility explicitly.

   ```sh
   $ aws cloudformation list-types --visibility PUBLIC --type HOOK
   ```

   The command returns the following output and returns the Hooks registered in your account (the default visibility is `PRIVATE`).

   Adapted (not in the official docs): the missing `:` after the account ID in `TypeArn` is added (`...:{{ACCOUNT_ID}}:type/hook/...`).

   ```json
   {
       "TypeSummaries": [
           {
               "Type": "HOOK",
               "TypeName": "MyCompany::Testing::MyTestHook",
               "DefaultVersionId": "00000001",
               "TypeArn": "arn:aws:cloudformation:us-west-2:{{ACCOUNT_ID}}:type/hook/MyCompany-Testing-MyTestHook",
               "LastUpdated": "2021-08-04T23:00:03.058000+00:00",
               "Description": "Verifies S3 bucket and SQS queues properties before creating or updating"
           }
       ]
   }
   ```

1. Retrieve the `TypeArn` from the `list-type` output for your Hook and save it.

   Adapted (not in the official docs): the missing `:` after the account ID in the ARN is added (`...:{{ACCOUNT_ID}}:type/hook/...`).

   ```sh
   export HOOK_TYPE_ARN=arn:aws:cloudformation:us-west-2:{{ACCOUNT_ID}}:type/hook/MyCompany-Testing-MyTestHook
   ```

To learn how to publish Hooks for public use, see [Publishing Hooks for public use](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-publishing.html).

#### Configure Hooks

After you've developed and registered your Hook, you can configure your Hook in your AWS account by publishing it to the registry.

- To configure a Hook in your account, use the [SetTypeConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_SetTypeConfiguration.html) operation. This operation enables the Hook’s properties that are defined in the Hook’s schema `properties` section. In the following example, the `minBuckets` property is set to `1` in the configuration.

> [!NOTE]
> By enabling Hooks in your account, you are authorizing a Hook to use defined permissions from your AWS account. CloudFormation removes non-required permissions before passing your permissions to the Hook. CloudFormation recommends customers or Hook users to review the Hook permissions and be aware of what permissions the Hooks are allowed to before enabling Hooks in your account.

  Specify the configuration data for your registered Hook extension in the same account and AWS Region.

  Adapted (not in the official docs): `\` line continuations are added so that the multi-line command runs as a single command in a shell, and `${{HOOK_TYPE_ARN}}` is corrected to the quoted shell expansion `"${HOOK_TYPE_ARN}"`.

  ```sh
  $ aws cloudformation set-type-configuration --region us-west-2 \
    --configuration '{"CloudFormationConfiguration":{"HookConfiguration":{"HookInvocationStatus":"ENABLED","FailureMode":"FAIL","Properties":{"minBuckets": "1","minQueues": "1", "encryptionAlgorithm": "aws:kms"}}}}' \
    --type-arn "${HOOK_TYPE_ARN}"
  ```

> [!IMPORTANT]
> To enable your Hook to proactively inspect the configuration of your stack, you must set the `HookInvocationStatus` to `ENABLED` in the `HookConfiguration` section, after the Hook has been registered and activated in your account.

### Accessing AWS APIs in handlers

If your Hooks uses an AWS API in any of its handlers, the CFN-CLI automatically creates an IAM execution role template, `hook-role.yaml`. The `hook-role.yaml` template is based on the permissions specified for each handler in the handler's section of the Hook schema. If the `--role-arn` flag is not used during the [submit](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-submit.html) operation, the role in this stack will be provisioned and used as the execution role of the Hook.

For more information, see [Accessing AWS APIs from a resource type.](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-develop.html#resource-type-develop-executionrole)

#### hook-role.yaml template

> [!NOTE]
> If you choose to create your own execution role, we highly recommend practicing the principle of least privilege by allow listing only `hooks.cloudformation.amazonaws.com` and `resources.cloudformation.amazonaws.com`.

The following template uses the IAM, Amazon S3, and Amazon SQS permissions.

```yaml
AWSTemplateFormatVersion: 2010-09-09
Description: >
  This CloudFormation template creates a role assumed by CloudFormation during
  Hook operations on behalf of the customer.
Resources:
  ExecutionRole:
    Type: 'AWS::IAM::Role'
    Properties:
      MaxSessionDuration: 8400
      AssumeRolePolicyDocument:
        Version: 2012-10-17
        Statement:
          - Effect: Allow
            Principal:
              Service:
                - resources.cloudformation.amazonaws.com
                - hooks.cloudformation.amazonaws.com
            Action: 'sts:AssumeRole'
            Condition:
              StringEquals:
                aws:SourceAccount: !Ref AWS::AccountId
              StringLike:
                aws:SourceArn: !Sub arn:${AWS::Partition}:cloudformation:${AWS::Region}:${AWS::AccountId}:type/hook/MyCompany-Testing-MyTestHook/*
      Path: /
      Policies:
        - PolicyName: HookTypePolicy
          PolicyDocument:
            Version: 2012-10-17
            Statement:
              - Effect: Allow
                Action:
                  - 's3:GetEncryptionConfiguration'
                  - 's3:ListBucket'
                  - 's3:ListAllMyBuckets'
                  - 'sqs:GetQueueAttributes'
                  - 'sqs:GetQueueUrl'
                  - 'sqs:ListQueues'
                Resource: '*'
Outputs:
  ExecutionRoleArn:
    Value: !GetAtt 
      - ExecutionRole
      - Arn
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/registering-hooks.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/registering-hooks.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: in the `TypeArn` examples the source writes `...:{{ACCOUNT_ID}}/type/hook/...`, which omits the `:` after the account ID. The `CloudFormation` API model (`TypeArn` pattern `...:[0-9]{12}:type/.+`) and the `grant-iam-permissions-for-hooks` page (`...:123456789012:type/hook/...`) use `:type/hook/`, so the separator is restored in both examples.
- Adapted from the official docs: the `set-type-configuration` example is a multi-line command without `\` line continuations in the source (the `updating-registered-hook` and `deregistering-hooks` examples use them); they are added.
- Corrected from the official docs: the source writes `--type-arn ${{HOOK_TYPE_ARN}}` in the `set-type-configuration` example; the doubled braces are not valid shell, so it is written as `--type-arn "${HOOK_TYPE_ARN}"` (quoted to prevent word splitting and pathname expansion).
- Corrected from the official docs: the source says `--role-arn` is used during the `generate` operation; `--role-arn` is an option of `cfn submit` (not `cfn generate`), so the operation name and link are changed to `submit`.
- Corrected from the official docs: the source runs `aws cloudformation list-types` without `--visibility` and says it also shows public Hooks; the `ListTypes` API defaults `Visibility` to `PRIVATE`, so `--visibility PRIVATE` is shown and a separate `--visibility PUBLIC --type HOOK` command is added for public Hooks.
- Caution: the source prose says "the `list-type` output"; the command shown is `list-types`.
- The `hook-role.yaml` example uses `Resource: '*'` as in the source; it is an intentionally broad illustration, so scope the permissions down to the resources your handlers use before real use (the page itself recommends least privilege).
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
- [Prepare to create a Lambda Hook](./lambda-hooks-prepare-to-create-hook.md)
- [Activate a Lambda Hook in your account](./lambda-hooks-activate-hooks.md)
- [View logs for the Lambda Hooks in your account](./lambda-hooks-view-logs.md)
- [Delete Lambda Hooks in your account](./lambda-hooks-delete-hooks.md)
- [Developing custom Hooks using the CloudFormation CLI](./hooks-develop.md)
- [Prerequisites for developing custom CloudFormation Hooks](./hooks-prerequisites.md)
- [Initiating a custom CloudFormation Hooks project](./hooks-init.md)
- [Modeling custom CloudFormation Hooks](./hooks-model.md)
- [Modeling custom CloudFormation Hooks using Python](./hooks-model-python.md)
- [Testing a custom Hook in your AWS account](./testing-hooks.md)
- [Updating a custom Hook](./updating-registered-hook.md)
- [Deregistering a custom Hook from the CloudFormation registry](./deregistering-hooks.md)
- [Specifying input data for use in contract tests](./hooks-input-data-contract-test.md)
- [Schema syntax reference for CloudFormation Hooks](./hooks-schema.md)
- [Hook configuration schema syntax reference](./hook-configuration-schema.md)
- [CloudFormation Hooks stack level filters](./hooks-stack-level-filtering.md)
- [CloudFormation Hooks target filters](./hooks-target-filtering.md)
- [Using wildcards with Hook target names](./wildcard-hook-targets.md)
- [Grant IAM permissions for CloudFormation Hooks](./grant-iam-permissions-for-hooks.md)
- [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](./hooks-kms-key-policy.md)
