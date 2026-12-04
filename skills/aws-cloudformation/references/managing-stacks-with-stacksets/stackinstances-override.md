---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-override.html
---

# Override parameter values on stacks within your CloudFormation StackSet

## Signature / Usage

In certain cases, you might want stacks in certain Regions or accounts to have different property values than those specified in the StackSet itself. For example, you might want to specify a different value for a given parameter based on whether an account is used for development or production. For these situations, CloudFormation allows you to override parameter values in stacks by account and Region. You can override template parameter values when you first create the stacks, and you can override parameter values for existing stacks. You can only set parameters you've previously overridden in stacks back to the values specified in the StackSet.

Parameter value overrides apply to stacks in the accounts and Regions you select. During StackSet updates, any parameter values overridden for a stack aren't updated, but retain their overridden value.

You can only override parameter *values* that are specified in the StackSet; to add or delete a parameter itself, you need to update the StackSet template. If you add a parameter to a StackSet template, then before you can override that parameter value in a stack you must first update all stacks with the new parameter and value specified in the StackSet. Once all stacks have been updated with the new parameter, you can then override the parameter value in individual stacks as desired.

To learn how to override StackSet parameter values when you create stacks, see [Add stacks to StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-create.html).

### Override parameters on stacks (console)

**To override parameters for specific stacks**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose the AWS Region you created the StackSet in.

1. From the navigation pane, choose **StackSets**. On the StackSets page, select your StackSet.

1. With the StackSet selected, choose **Override StackSet parameters** from the **Actions** menu.

1. On the **Set deployment options** page, provide the accounts and Regions for the stacks that you'll create overrides for.

   By default, CloudFormation will deploy stacks in the specified accounts within the first Region, then moves on to the next, and so on, provided that a Region's deployment failures don't exceed a specified failure tolerance.

   1. [Self-managed permissions] For **Deployment locations**, choose **Deploy stacks in accounts**. Paste some or all the target account IDs that you used to create your StackSet.

      [Service-managed permissions] Do one of the following:
      - Choose **Deploy to organizational units (OUs)**. Enter one or more of the target OUs that you used to create your StackSet. The overridden parameter values only apply to the accounts that are currently in the target OUs and their child OUs. Accounts added to the target OUs and their child OUs in the future will use the StackSet default values and not the overridden values.
      - Choose **Deploy to accounts**. Paste some or all the target OU IDs or account IDs that you used to create your StackSet.

   1. For **Specify regions**, add one or more of the Regions into which you have deployed stacks for this StackSet.

      If you add multiple Regions, the order of the Regions under **Specify regions** determines their deployment order.

   1. For **Deployment options**, do the following:
      - For **Maximum concurrent accounts**, specify how many accounts are processed concurrently.
      - For **Failure tolerance**, specify the maximum number of account failures allowed per Region. The operation will stop and won't proceed to other Regions once this limit is exceeded.
      - For **Region concurrency**, choose how to process Regions: **Sequential** (one Region at a time) or **Parallel** (multiple Regions concurrently).
      - For **Concurrency mode**, choose how concurrency behaves during operation execution.
        - **Strict failure tolerance** – Reduces account concurrency level when failures occur, staying within **Failure tolerance** \+1.
        - **Soft failure tolerance** – Maintains your specified concurrency level (the value of **Maximum concurrent accounts**) regardless of failures.

   1. Choose **Next**.

1. On the **Specify Overrides** page, select the checkboxes for the parameters to override, and then choose **Override StackSet value** from the **Edit override value** menu.

1. On the **Override StackSet parameter values** page, make your changes and then choose **Save changes**.

   > [!NOTE]
   > To set any overridden parameters back to using the value specified in the StackSet, check all parameters and choose **Set to StackSet value** from the **Edit override value** menu. Doing so removes all overridden values once you update the stacks.

1. On the **Review** page, review your choices. To make changes, choose **Edit** on the related section.

1. When you're ready to proceed, choose **Submit**.

   CloudFormation starts updating your stacks. View the progress and status of the stacks in the StackSet details page that opens when you choose **Submit**.

### Override parameters on stacks (AWS CLI)

> [!NOTE]
> When acting as a delegated administrator, you must include `--call-as DELEGATED_ADMIN` in the command.

**To override parameters for specific stacks**

1. Use the [update-stack-instances](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/update-stack-instances.html) AWS CLI command and specify the `--parameter-overrides` option.

   [Self-managed permissions] For the `--accounts` option, provide the account IDs for which you want to override parameter values on stacks.

   ```
   aws cloudformation update-stack-instances --stack-set-name {{my-stackset}} \
     --parameter-overrides {{ParameterKey=Subnets,ParameterValue=subnet-1baa3351\\,subnet-27b86940}} \
     --accounts {{account_id}} --regions {{us-east-1}}
   ```

   [Service-managed permissions] For the `--deployment-targets` option, provide the organization root ID, OU IDs, or AWS Organizations account IDs for which you want to override parameters on stacks. In this example, we override parameter values for stacks in all accounts in the OU with the `{{ou-rcuk-1x5j1lwo}}` ID.

   The overridden parameter values only apply to the accounts that are currently in the target OU and its child OUs. Accounts added to the target OU and its child OUs in the future will use the StackSet default values and not the overridden values.

   ```
   aws cloudformation update-stack-instances --stack-set-name {{my-stackset}} \
     --parameter-overrides {{ParameterKey=Subnets,ParameterValue=subnet-1baa3351\\,subnet-27b86940}} \
     --deployment-targets OrganizationalUnitIds={{ou-rcuk-1x5j1lwo}} \
     --regions {{us-east-1}}
   ```

1. Verify that your parameter values were successfully overridden on stacks by running the **describe-stack-set-operation** command to show the status and results of your update operation. For `--operation-id`, use the operation ID that was returned by your **update-stack-instances** command.

   Adapted (not in the official docs): `--stack-set-name` is added because `DescribeStackSetOperation` requires `StackSetName`.

   ```
   aws cloudformation describe-stack-set-operation --stack-set-name {{my-stackset}} --operation-id {{operation_ID}}
   ```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-override.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-override.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the `describe-stack-set-operation` example adds `--stack-set-name`, because `DescribeStackSetOperation` requires `StackSetName` ("Required: Yes" in the AWS CloudFormation API Reference, https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeStackSetOperation.html, retrieved 2026-12-04).
- Corrected from the official docs: the source says "once this limit is reached."; the AWS CloudFormation API Reference for StackSetOperationPreferences (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_StackSetOperationPreferences.html, retrieved 2026-12-04) defines `FailureToleranceCount` as "The number of accounts per Region this operation can fail in before CloudFormation stops the operation in that Region", so the operation stops when the failures exceed the limit, not when they reach it.

## Related

- [managing-stacks-with-stacksets](./README.md)
- [Add stacks to CloudFormation StackSets](./stackinstances-create.md)
- [Delete stacks from CloudFormation StackSets](./stackinstances-delete.md)
