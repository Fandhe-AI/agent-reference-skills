---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-failure-options.html
---

# Choose how to handle failures when provisioning resources

## Signature / Usage

If your stack operation fails, you don't have to roll back resources that were already successfully provisioned and start over from the beginning every time. Instead, you can troubleshoot resources in a `CREATE_FAILED` or `UPDATE_FAILED` status, and then resume provisioning from the point where the problem occurred.

To do this, you must enable the preserve successfully provisioned resources option. This option is available for all stack deployments and change set operations.
- For stack creation, if you choose the **Preserve successfully provisioned resources** option, CloudFormation preserves the state of resources that were successfully created and leaves the failed ones in a failed state until the next update operation is performed.
- During update and change set operations, choosing **Preserve successfully provisioned resources** preserves the state of successful resources while rolling back failed resources to their last known stable state. Failed resources will be in an `UPDATE_FAILED` state. Resources without a last known stable state will be deleted upon the next stack operation.

### Overview of stack failure options

Before issuing an operation from the CloudFormation console, API, or AWS CLI, specify the behavior for provisioned resource failure. Then, proceed with the deployment process of your resources without any other modifications. In the event of an operational failure, CloudFormation stops at the first failure in each independent provisioning path. CloudFormation identifies dependencies between resources to parallelize independent provisioning actions. Then it proceeds to provision resources on each independent provisioning path until it encounters a failure. A failure in one path doesn’t affect other provisioning paths. CloudFormation will continue to provision the resources until completion or stop on a different failure.

Remediate any issues to continue the deployment process. CloudFormation performs the necessary updates before retrying provisioning actions on resources that couldn’t be successfully provisioned earlier. You remediate issues by submitting a **Retry**, **Update**, or **Roll back** operations. For example, if you're provisioning an Amazon EC2 instance and the EC2 instance fails during a create operation, you might want to investigate the error, rather than rolling back the failed resource right away. You can review system status checks and instances status checks, and then select the **Retry** operation once the issues is resolved.

When a stack operation fails, and you've specified **Preserve successfully provisioned resources** from the **Stack failure options** menu, you can select the following options.
- **Retry** – Retries provisioning operation on failed resources and continues provisioning the template until the successful completion of the stack operation or the next failure. Select this option if the resource failed to provision due to an issue that doesn't require template modifications, such as an AWS Identity and Access Management (IAM) permission.
- **Update** – Resources that have been provisioned are updated on template updates. Resources that failed to create or update will be retried. Select this option if the resource failed to provision due to template errors, and you've modified the template. When you update a stack that's in a `FAILED` state, you must select **Preserve successfully provisioned resources** for the **Stack failure options** to continue updating your stack.
- **Roll back** – CloudFormation rolls back the stack to the last known stable state.

### Required conditions for pausing stack rollback

To prevent CloudFormation from automatically rolling back and deleting the resources that were successfully created, the following conditions must be met.

1. When you create or update the stack, you must choose the option to **Preserve successfully provisioned resources**. This tells CloudFormation not to delete the resources that were created successfully, even if the overall stack operation fails.

1. The stack operation must have failed, meaning the stack status is either `CREATE_FAILED` or `UPDATE_FAILED`.

> [!NOTE]
> Immutable update types aren't supported.

### Preserve successfully provisioned resources (console)

#### Create stack

**To preserve successfully provisioned resources during a create stack operation**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. From the **Stacks** page, choose **Create stack** at top right, and then choose **With new resources (standard)**.

1. For **Prerequisite - Prepare template**, choose **Choose an existing template**.

1. Under **Specify template**, choose to either specify the URL for the S3 bucket that contains your stack template or upload a stack template file. Then, choose **Next**.

1. On the **Specify stack details** page, enter a stack name in the **Stack name** box.

1. In the **Parameters** section, specify parameters that are defined in your stack template.

   You can use or change any parameters with default values.

1. When you're satisfied with the parameter values, choose **Next**.

1. On the **Configure stack options** page, you can set additional options for your stack.

1. For **Stack failure options**, select **Preserve successfully provisioned resources**.

1. When you're satisfied with the stack options, choose **Next**.

1. Review your stack on the **Review** page and select **Create stack**.

*Results*: Resources that failed to create transition the stack status to `CREATE_FAILED` to prevent the stack from rolling back when the stack operation encounters a failure. Resources that are successfully provisioned are in a `CREATE_COMPLETE` state. You can monitor the stack in the **Stack events** tab.

#### Update stack

**To preserve successfully provisioned resources during an update stack operation**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. Select the stack you want to update and then choose **Update**.

1. On the **Update stack** page, choose a stack template by using one of the following options:
   - **Use existing template**
   - **Replace current template**
   - **Open in template studio**

   Accept your settings and select **Next**.

1. On the **Specify stack details** page, specify parameters that are defined in your stack template.

   You can use or change any parameters with default values.

1. When you're satisfied with the parameter values, choose **Next**.

1. On the **Configure stack options** page, you can set additional options for your stack.

1. For the **Behavior on provisioning failure**, select **Preserve successfully provisioned resources**.

1. When you're satisfied with the stack options, choose **Next**.

1. Review your stack on the **Review** page and select **Update stack**.

*Results*: Resources that failed to update transition the stack status to `UPDATE_FAILED` and roll back to the last known stable state. Resources without a last known stable state will be deleted by CloudFormation upon the next stack operation. Resources that are successfully provisioned are in a `CREATE_COMPLETE` or `UPDATE_COMPLETE` state. You can monitor the stack in the **Stack events** tab.

#### Change set

> [!NOTE]
> You can initiate a change set for a stack with a status of `CREATE_FAILED` or `UPDATE_FAILED`, but not for a status of `UPDATE_ROLLBACK_FAILED`.

**To Preserve successfully provisioned resources during a change set operation**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. Select the stack that contains the change set you want to initiate, and then choose the **Change sets** tab.

1. Select the change set and then choose **Execute**.

1. For **Execute change set**, select the **Preserve successfully provisioned resources** option.

1. Select **Execute change set**.

*Results*: Resources that failed to update transition the stack status to `UPDATE_FAILED` and roll back to the last known stable state. Resources without a last known stable state will be deleted by CloudFormation upon the next stack operation. Resources that are successfully provisioned are in a `CREATE_COMPLETE` or `UPDATE_COMPLETE` state. You can monitor the stack in the **Stack events** tab.

### Preserve successfully provisioned resources (AWS CLI)

#### Create stack

**To preserve successfully provisioned resources during a stack create operation**

Specify the `--disable-rollback` option or `on-failure DO_NOTHING` enumeration during a [create-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack.html) operation.

1. Provide a stack name and template to the **create-stack** command with the `--disable-rollback` option.

   ```
   aws cloudformation create-stack --stack-name {{myteststack}} \
       --template-body {{file://template.yaml}} \
       --disable-rollback
   ```

   The command returns the following output.

   ```json
   {
       "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896"
   }
   ```

1. Describe the state of the stack using the **describe-stacks** command.

   ```
   aws cloudformation describe-stacks --stack-name {{myteststack}}
   ```

   The command returns the following output.

   ```json
   {
       "Stacks":  [
           {
               "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896",
               "Description": "AWS CloudFormation Sample Template",
               "Tags": [],
               "Outputs": [],
               "StackStatusReason": “The following resource(s) failed to create: [MyBucket]”,
               "CreationTime": "2013-08-23T01:02:15.422Z",
               "Capabilities": [],
               "StackName": "myteststack",
               "StackStatus": "CREATE_FAILED",
               "DisableRollback": true
           }
       ]
   }
   ```

#### Update stack

**To preserve successfully provisioned resources during a stack update operation**

1. Provide an existing stack name and template to the **update-stack** command with the `--disable-rollback` option.

   ```
   aws cloudformation update-stack --stack-name {{myteststack}} \
       --template-url {{https://s3.amazonaws.com/{{amzn-s3-demo-bucket}}/updated.template}} --disable-rollback
   ```

   The command returns the following output.

   ```json
   {
       "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896"
   }
   ```

1. Describe the state of the stack using either the **describe-stacks** or **describe-stack-events** command.

   ```
   aws cloudformation describe-stacks --stack-name {{myteststack}}
   ```

   The command returns the following output.

   ```json
   {
       "Stacks":  [
           {
               "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896",
               "Description": "AWS CloudFormation Sample Template",
               "Tags": [],
               "Outputs": [],
               "CreationTime": "2013-08-23T01:02:15.422Z",
               "Capabilities": [],
               "StackName": "myteststack",
               "StackStatus": "UPDATE_COMPLETE",
               "DisableRollback": true
           }
       ]
   }
   ```

#### Change set

> [!NOTE]
> You can initiate a change set for a stack with a status of `CREATE_FAILED` or `UPDATE_FAILED` but not for a status of `UPDATE_ROLLBACK_FAILED`.

**To preserve successfully provisioned resources during a change set operation**

Specify the `--disable-rollback` option during an [execute-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/execute-change-set.html) operation.

1. Provide a stack name and template to the **create-change-set** command.

   Adapted (not in the official docs): the source passes `--template-body` to **execute-change-set**, which does not accept it; the template is supplied when you create the change set.

   ```
   aws cloudformation create-change-set --stack-name {{myteststack}} \
       --change-set-name {{my-change-set}} --template-body {{file://template.yaml}}
   ```

   The command returns the following output.

   ```json
   {
    "Id": "arn:aws:cloudformation:us-east-1:123456789012:changeSet/my-change-set/bc9555ba-a949-xmpl-bfb8-f41d04ec5784",
    "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896"
   }
   ```

1. Wait for the change set to be created, and review its changes.

   Adapted (not in the official docs): `execute-change-set` is rejected until the change set reaches `CREATE_COMPLETE`, so wait for creation and review the changes first.

   ```
   aws cloudformation wait change-set-create-complete --stack-name {{myteststack}} \
       --change-set-name {{my-change-set}}
   aws cloudformation describe-change-set --stack-name {{myteststack}} \
       --change-set-name {{my-change-set}}
   ```

1. Initiate the change set with `--disable-rollback` option.

   ```
   aws cloudformation execute-change-set --stack-name {{myteststack}} \
       --change-set-name {{my-change-set}} --disable-rollback
   ```

1. Determine the status of the stack using either the **describe-stacks** or **describe-stack-events** command.

   ```
   aws cloudformation describe-stack-events --stack-name {{myteststack}}
   ```

   The command returns the following output.

   ```json
   {
      "StackEvents": [
        {
           "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896",
           "EventId": "49c966a0-7b74-11ea-8071-024244bb0672",
           "StackName": "myteststack",
           "LogicalResourceId": " MyBucket",
           "PhysicalResourceId": "myteststack-MyBucket-abcdefghijk1",
           "ResourceType": "AWS::S3::Bucket",
           "Timestamp": "2020-04-10T21:43:17.015Z",
           "ResourceStatus": "UPDATE_FAILED"
           "ResourceStatusReason": "User XYZ is not allowed to perform S3::UpdateBucket on MyBucket"
        }
   }
   ```

1. Fix permissions errors and retry the operation.

   ```
   aws cloudformation update-stack --stack-name {{myteststack}} \
       --use-previous-template --disable-rollback
   ```

   The command returns the following output.

   ```json
   {
       "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896"
   }
   ```

1. Describe the state of the stack using either the **describe-stacks** or **describe-stack-events** command.

   ```
   aws cloudformation describe-stacks --stack-name {{myteststack}}
   ```

   The command returns the following output.

   ```json
   {
       "Stacks":  [
           {
               "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896",
               "Description": "AWS CloudFormation Sample Template",
               "Tags": [],
               "Outputs": [],
               "CreationTime": "2013-08-23T01:02:15.422Z",
               "Capabilities": [],
               "StackName": "myteststack",
               "StackStatus": "UPDATE_COMPLETE",
               "DisableRollback": true
           }
       ]
   }
   ```

#### Rolling back a stack

You can use the [rollback-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/rollback-stack.html) command to roll back a stack with a `CREATE_FAILED` or `UPDATE_FAILED` stack status to its last stable state.

The following **rollback-stack** command rolls back the specified stack.

```
aws cloudformation rollback-stack --stack-name {{myteststack}}
```

The command returns the following output.

```json
{
    "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/myteststack/466df9e0-0dff-08e3-8e2f-5088487c4896"
}
```

> [!NOTE]
> The **rollback-stack** operation will delete a stack if it doesn't contain a last known stable state.

#### Express mode and rollback

When you use express mode, CloudFormation disables rollback by default. If a resource operation fails, CloudFormation does not automatically roll back previously completed changes. Instead, the stack enters a failed state and you can troubleshoot the issue before retrying.

To re-enable rollback with express mode, set `DisableRollback` to `false` in the `--deployment-config` parameter when issuing the stack operation:

```
aws cloudformation create-stack --stack-name {{myteststack}} \
    --template-body {{file://sampletemplate.json}} \
    --deployment-config '{"Mode": "EXPRESS", "DisableRollback": false}'
```

> [!NOTE]
> Disabling rollback isn't supported for immutable update operations. If an update requires replacing a resource and the operation fails, the failed state can't be preserved for retry.

For more information about express mode, see [Express mode](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-express-mode.html).

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-failure-options.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-failure-options.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source passes `--template-body` to `execute-change-set` and writes `-–disable-rollback` with an en dash; `execute-change-set` has no `--template-body` option (the template goes to `create-change-set`), and the option is `--disable-rollback`.
- Adapted from the official docs: a `wait change-set-create-complete` and `describe-change-set` step was added between `create-change-set` and `execute-change-set`.
- `rollback-stack` and `--disable-rollback` change what happens to provisioned resources after a failure; read the Note callouts before you use them.
- Corrected from the official docs: the source writes the `--deployment-config` JSON members as lowercase `mode` / `disableRollback`; the `DeploymentConfig` structure in the CloudFormation API reference (`references/api/cloudformation/shapes-1.md`) defines `Mode` and `DisableRollback`, so this page uses those member names.

## Related

- [Creating and managing stacks](./README.md)
- [Continue rolling back an update](./using-cfn-updating-stacks-continueupdaterollback.md)
- [Determine the cause of a stack failure](./determine-root-cause-for-stack-failures.md)
