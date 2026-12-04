---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service-managed-import.html
---

# Service-managed stack import for CloudFormation StackSets

## Signature / Usage

The CloudFormation stack import operation can import existing stacks into new or existing StackSets, so that you can migrate existing stacks to a StackSet in one operation. StackSets extends the functionality of stacks, so you can create, update, or delete stacks across multiple accounts and Regions with a single operation.

**Considerations for service-managed stack imports**
- The stack import operation requires a management account or delegated admin account in which you can manage the associated AWS Organizations such as enabling trust access with StackSets.
- The target accounts must be members of the AWS Organizations managed by the management account or delegated admin account.
- Target stack exists in one of the target OUs.
- The target account should be a member of AWS Organizations.
- AWS Organizations access should be in the `ACTIVATED` state for the Organizations.
- Stacks being imported should be present in any of the member accounts, and not the management account.

### Import a service-managed stack into a new StackSet (console)

Import a stack into a new StackSet using the AWS Management Console

To import a new stack into a StackSet, identify a stack that contains the resource you want to import.

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. From the navigation pane, choose **StackSets**.

1. At the top of the **StackSets** page, choose **Create StackSet**.

1. On the **Choose a template** page, do the following:

   1. For **StackSet permission model** choose **Service-managed permissions**.

   1. For **Prerequisite - Prepare template**, choose **Template is ready**, and choose your template by using one of the following options:
      - For **Amazon S3 URL**, enter your Amazon S3 URL in the **Amazon S3 URL** field.
      - For **Upload a template file**, choose a CloudFormation template on your local computer.

   Accept your settings and choose **Next**.

1. On the **Specify StackSet details** page, do the following:

   1. Enter a StackSet name in the **StackSet name** box.

   1. (Optional) Enter a description in the **StackSet description** section.

   On the **Configure StackSet options** page, review your choices and choose **Next**.

1. On the **Set deployment options** page, do the following:

   1. For **Add stacks to stack set**, choose **Import stacks to stack set**.

   1. For **Stacks to import**, choose your stack import method.

      1. For **Stack ID** enter your stack ID.

      1. For **Stack URL** enter the Amazon S3 URL.

1. Under **Associate organizational units**, do the following:

   1. Choose **Associate with organization** to use root OU.

   1. Choose **Associate with organizational units (OUs)** to enter parent OU IDs for the stacks to import. For example, if `Stack 1` and `Stack 2` are under `OU1`, and `Stack 3` is under `OU2`, enter `OU1` and `OU2`.

   Accept your settings and choose **Next**.

1. Review your settings on the **Review** page and choose **Submit**.

### Create a service-managed StackSet and deploy new stacks (console)

This procedure creates a new StackSet and deploys new stacks from the template (**Deploy new stacks**). It does not import an existing stack; to import an existing stack, use "Import a service-managed stack into a new StackSet (console)" or "Import a service-managed stack into an existing StackSet (console)" in this page.

**To create a StackSet and deploy new stacks**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. From the navigation pane, choose **StackSets**.

1. At the top of the **StackSets** page, choose **Create StackSet**.

1. On the **Choose a template** page, do the following:

   1. For **StackSet permission model** choose **Service-managed permissions**.

   1. For **Prerequisite - Prepare template**, choose **Template is ready**, and choose your template by using one of the following options:
      - For **Amazon S3 URL**, enter your Amazon S3 URL in the **Amazon S3 URL** field.
      - For **Upload a template file**, choose a CloudFormation template on your local computer.

   Accept your settings and choose **Next**.

1. On the **Specify StackSet details** page, do the following:

   1. Enter a StackSet name in the **StackSet name** box.

   1. (Optional) Enter a description in the **StackSet description** section.

   On the **Configure StackSet options** page, review your choices and choose **Next**.

1. On the **Set deployment options** page, do the following:

   1. For **Add stacks to stack set**, choose **Deploy new stacks**.

1. For the **Associate organizational units** section, do the following:

   1. Choose **Associate with organization** to use root OU.

   1. Choose **Associate with organizational units (OUs)** to enter parent OU IDs for the stacks to import. For example, if `Stack 1` and `Stack 2` are under `OU1`, and `Stack 3` is under `OU2`, enter `OU1` and `OU2`.

1. For **Specify regions** and **Deployment options**, review your choices.

   Accept your settings and choose **Next**.

1. Review your settings on the **Review** page and choose **Submit**.

### Import a service-managed stack into an existing StackSet (console)

Choose your StackSet and identify the stack you want to import.

**To import a stack to an existing StackSet**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. From the navigation pane, choose **StackSets**.

1. Choose the StackSet you want to import a stack to, and then choose **Add stacks to StackSet** from the **Actions** drop-down.

1. On the **Set deployment options** page, do the following:

   1. For **Add stacks to stack set**, choose **Import stacks to stack set**.

   1. Under **Stacks to import**, do the following

      1. For **Stack ID**, enter your stack ID.

      1. For **Stack URL**, enter the Amazon S3 URL.

   1. Under **Associate organizational units**, do the following:

      1. Choose **Associate with organization** to use root OU.

      1. Choose **Associate with organizational units (OUs)** to enter parent OU IDs for the stacks to import. For example, if `Stack 1` and `Stack 2` are under `OU1`, and `Stack 3` is under `OU2`, enter `OU1` and `OU2`.

      Accept your settings and choose **Next**.

1. Review the **Specify overrides** page and choose **Next**.

1. Confirm and review the **Review** page and choose **Submit**.

### Importing a service-managed stack into a StackSet (AWS CLI)

Once a StackSet is created, you can import your stacks by passing the stack ID's of the stacks being imported. You may also pass the OU ID list to which you want to map it to.

CloudFormation will import user provided stacks within those OUs and use those OUs as deployment targets for the StackSet. Stack IDs presented in the input will map to the nearest OU in OU ID list input internally. If a stack doesn't belong to an existing OU ID in the input list, then the AWS CLI will return the `StackNotFoundException` error.

The `import-stacks-to-stack-set` operation creates stack instances for the stacks in the OU ID input. The following AWS CLI examples use the `import-stacks-to-stack-set` operation to import a stack into a StackSet.
- To use the `import-stacks-to-stack-sets` operation, specify `stack-ids` or `stack-ids-url` you want to import to your stack set.

  ```
  aws cloudformation import-stacks-to-stack-set \
    --stack-set-name {{ServiceMangedStackSet}} \
    --stack-ids "{{arn:123456789012:us-east-1:Stack1}}" \
    --organizational-unit-ids {{ou-examplerootid111-exampleouid111}}
  ```

  ```
  aws cloudformation import-stacks-to-stack-set \
    --stack-set-name {{ServiceMangedStackSet}} \
    --stack-ids-url {{https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/file-name.json}} \
    --organizational-unit-ids {{ou-examplerootid111-exampleouid111}}
  ```

> [!NOTE]
> The `import-stacks-to-stack-sets` operation, requires you to specify at least one organizational unit ID (OU ID) so that it can associate the stack being imported to that particular OU. This operation doesn't create stack instances for other member accounts in the associated OUs. To update member accounts for the associated OUs, use `create-stack-instances` or `update-stack-instances`.

`create-stack-set` creates the StackSet container with a user provided template, either from direct upload or Amazon S3. It doesn't create stack instances and doesn't import a stack. The following AWS CLI example uses the `create-stack-set` operation to create the new StackSet that you then import stacks into.
- To use the `create-stack-set` operation, specify your StackSet name (`--stack-set-name` is required). `create-stack-set` only creates the StackSet container; it does not import an existing stack. To import existing stacks, run `import-stacks-to-stack-set` (above) against the created StackSet, specifying `--stack-ids` or `--stack-ids-url` and `--organizational-unit-ids`.

  Adapted (not in the official docs): `--stack-set-name` is added because `CreateStackSet` requires `StackSetName`.

  ```
  aws cloudformation create-stack-set \
    --stack-set-name {{ServiceMangedStackSet}} \
    --template-url {{https://amzn-s3-demo-bucket.s3.us-west-2.amazonaws.com/file-name.json}} \
    --permission-model SERVICE_MANAGED \
    --auto-deployment Enabled=true
  ```

### Revert stack imports into CloudFormation StackSets

If you have unwanted changes in your stack instance, you can revert the stack instance import.

When you revert a stack instance import, CloudFormation deletes the stack instance from the StackSet but retains the stack's resources.

To revert a stack import operation, complete the following procedure.

1. Specify a `DeletionPolicy` attribute of `Retain` for each resource that you want to keep after the stack instance is deleted. For more information, see [Reverting an import operation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-revert.html).

1. Delete stack instances from your StackSet. For more information, see [Delete stacks from CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-delete.html). You must retain the stacks: choose **Retain stacks** in the console, or specify `--retain-stacks` in the AWS CLI. `DeletionPolicy: Retain` alone does not keep the stack itself, and `--no-retain-stacks` deletes the stacks.

   Adapted (not in the official docs): the following example keeps the stacks while removing them from the StackSet.

   ```
   aws cloudformation delete-stack-instances \
     --stack-set-name {{ServiceMangedStackSet}} \
     --deployment-targets OrganizationalUnitIds={{ou-examplerootid111-exampleouid111}} \
     --regions {{us-east-1}} \
     --retain-stacks
   ```

1. Delete your StackSet. For more information, see [Delete CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-delete.html).

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service-managed-import.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service-managed-import.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/revert-stackset-import.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/revert-stackset-import.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Revert stack imports into CloudFormation StackSets" (decision 2026-12-02).
- Adapted (not in the official docs): the `create-stack-set` example adds `--stack-set-name`, because `StackSetName` is "Required: Yes" in the AWS CloudFormation API Reference for CreateStackSet (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateStackSet.html, retrieved 2026-12-04).
- Adapted (not in the official docs): the revert procedure adds a `delete-stack-instances --retain-stacks` example; the AWS CloudFormation API Reference for DeleteStackInstances (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeleteStackInstances.html, retrieved 2026-12-04) documents `RetainStacks` ("Removes the stack instances from the specified StackSet, but doesn't delete the stacks").
- Corrected from the official docs: the source says "To import an existing stack into a new StackSet, identify a stack that contains the resource you want to import."; the procedure below it chooses **Deploy new stacks**, which deploys new stacks from the template and does not import an existing stack, so the section heading and this sentence are changed. Importing uses `ImportStacksToStackSet` (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ImportStacksToStackSet.html, retrieved 2026-12-04).
- Corrected from the official docs: the source says "`create-stack-set` creates stack instances for all the accounts under the OUs with a user provided template, either from direct upload or Amazon S3. The following AWS CLI examples use the `create-stack-set` operation to import a stack into a new StackSet."; the AWS CloudFormation API Reference for CreateStackSet (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateStackSet.html, retrieved 2026-12-04) describes the operation as "Creates a StackSet.", and stack instances are created with `CreateStackInstances` or imported with `ImportStacksToStackSet` (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ImportStacksToStackSet.html).
- Corrected from the official docs: the source says "To use the `create-stack-set` operation, specify your StackSet name and import a stack to a newly created StackSet."; `StackSetName` is required by CreateStackSet (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_CreateStackSet.html, retrieved 2026-12-04), and existing stacks are imported with `ImportStacksToStackSet` (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ImportStacksToStackSet.html).
- Corrected from the official docs: the source says "Delete stack instances from your StackSet. For more information, see [Delete stacks from CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-delete.html)."; to revert an import without deleting the stacks, the stack instances must be deleted with `RetainStacks` (DeleteStackInstances, https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeleteStackInstances.html, retrieved 2026-12-04); `--no-retain-stacks` deletes the stacks.

## Related

- [managing-stacks-with-stacksets](./README.md)
- [Self-managed stack import for CloudFormation StackSets](./self-managed-import.md)
- [Best practices for using CloudFormation StackSets](./stacksets-bestpractices.md)
