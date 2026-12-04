---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-direct.html
---

# Update stacks directly

## Signature / Usage

When you want to quickly deploy updates to your stack, perform a direct update. With a direct update, you submit a template or input parameters that specify updates to the resources in the stack, and CloudFormation immediately deploys them. If you want to use a template to make your updates, you can modify the current template and store it locally or in an Amazon S3 bucket.

For resource properties that don't support updates, you must keep the current values. To preview the changes that CloudFormation will make to your stack before you update it, use change sets. For more information, see [Update CloudFormation stacks using change sets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html).

When updating a stack, CloudFormation might interrupt resources or replace updated resources, depending on which properties you update. For more information about resource update behaviors, see [Understand update behaviors of stack resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html).

**Pre-deployment validation**  
When you perform a direct stack update, CloudFormation automatically validates your template against common failure scenarios before modifying any resources. If validation detects errors, the update stops and no resources are changed.

To view validation results in the console, open the stack's **Events** tab and choose the operation ID. Then choose the **Validation results** tab. To view results with the AWS CLI, use the [describe-events](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-events.html) command. To skip validation, use the `--disable-validation` flag in the AWS CLI or set `DisableValidation` to `true` in the API call. Findings from data protection and business continuity controls appear with validation results, and `--disable-validation` also skips the data protection and business continuity controls.

**To update a stack (console)**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose your AWS Region.

1. On the **Stacks** page, select the running stack that you want to update.

1. In the stack details pane, choose **Update**.

1. If you *haven't* modified the stack template, select **Use existing template**, and then choose **Next**.

   If you have modified the template, select **Replace existing template** and specify the location of the updated template in the **Specify template** section:
   - For a template stored locally on your computer, select **Upload a template file**. Choose **Choose file** to navigate to the file and select it, and then choose **Next**.

   > [!NOTE]
   > If you upload a local template file, CloudFormation uploads it to an Amazon Simple Storage Service (Amazon S3) bucket in your AWS account. If you don't already have an S3 bucket that was created by CloudFormation, it creates a unique bucket for each Region in which you upload a template file. If you already have an S3 bucket that was created by CloudFormation in your AWS account, CloudFormation adds the template to that bucket.
   > Considerations to keep in mind about S3 buckets created by CloudFormation
   > The buckets are accessible to anyone with Amazon S3 permissions in your AWS account.
   > CloudFormation creates the buckets with server-side encryption enabled by default, thereby encrypting all objects stored in the bucket.
   > You can directly manage encryption options for buckets that CloudFormation has created; for example, using the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/), or the AWS CLI. For more information, see [Setting default server-side encryption behavior for Amazon S3 buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html) in the *Amazon Simple Storage Service User Guide*.
   > You can use your own bucket and manage its permissions by manually uploading templates to Amazon S3. When you create or update a stack, specify the Amazon S3 URL of a template file.

   - For a template stored in an Amazon S3 bucket, choose **Amazon S3 URL**. Enter or paste the URL for the template, and then choose **Next**.

     If you have a template in a versioning-enabled bucket, you can specify a specific version of the template by appending `?versionId={{version-id}}` to the URL. For more information, see [Working with objects in a versioning-enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-objects-versioned-bucket.html) in the *Amazon Simple Storage Service User Guide*.

   If any syntax issues are detected, the console provides error messages that help you correct the template.

1. If your template contains parameters, on the **Specify stack details** page you can enter or modify the parameter values, and then choose **Next**.

   CloudFormation populates each parameter with the value that's currently set in the stack with the exception of parameters declared with the `NoEcho` attribute; however, you can still use current values by checking **Use existing value**.

   For more information about using `NoEcho` to mask sensitive information, in addition to using dynamic parameters to manage secrets, see the [Do not embed credentials in your templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-best-practices.html#creds) best practice.

1. On the **Configure stack options** page, you can update the tags and permissions applied to the stack, and modify advanced options such as stack policy, rollback configuration, or update the Amazon SNS notification topic. For more information about these options, see [Configure stack options](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-create-stack.html#configure-stack-options).

1. If your template contains IAM resources, for **Capabilities**, choose **I acknowledge that this template may create IAM resources** to specify that you want to use IAM resources in the template. For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities).

1. Choose **Next** to continue.

1. Review the stack information and the changes that you submitted.

   Check that you submitted the correct information, such as the correct parameter values or template URL.

   In the **Change set preview** section, check that CloudFormation will make all the changes that you expect. For example, you can check that CloudFormation adds, removes, and modifies the resources that you intended to add, remove, or modify. CloudFormation generates this preview by creating a change set for the stack. For more information, see [Update CloudFormation stacks using change sets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets.html).

1. When you are satisfied with your changes, choose **Update stack**.

> [!NOTE]
> At this point, you also have the option to view the change set to review your proposed updates more thoroughly. To do so, choose **View change set** instead of **Update stack**. CloudFormation displays the change set generated based on your updates. When you are ready to perform the stack update, choose **Execute**.

   CloudFormation displays the stack details page for your stack, with the **Events** pane selected. Your stack now has a status of `UPDATE_IN_PROGRESS`. After CloudFormation has successfully finished updating the stack, it sets the stack status to `UPDATE_COMPLETE`.

   If the stack update fails, CloudFormation; automatically rolls back changes, and sets the stack status to `UPDATE_ROLLBACK_COMPLETE`.

> [!NOTE]
> You can cancel an update while it's in the `UPDATE_IN_PROGRESS` state. For more information, see [Cancel a stack update](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-update-cancel.html).

**To update a stack using the command line**  
You can use one of the following commands:
- [update-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/update-stack.html) (AWS CLI)
- [Update-CFNStack](https://docs.aws.amazon.com/powershell/latest/reference/items/Update-CFNStack.html) (AWS Tools for Windows PowerShell)

For examples of using the command line to update a stack, see [Examples of CloudFormation stack operation commands for the AWS CLI and PowerShell](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html).

**Express mode**  
To update a stack using express mode, add the `--deployment-config` parameter. Express mode completes the stack operation as soon as resource configuration is applied. For more information, see [Express mode](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-express-mode.html).

```
aws cloudformation update-stack --stack-name {{myteststack}} \
    --template-body {{file://sampletemplate.json}} \
    --deployment-config '{"Mode": "EXPRESS"}'
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-direct.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-direct.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source writes the `--deployment-config` JSON members as lowercase `mode` / `disableRollback`; the `DeploymentConfig` structure in the CloudFormation API reference (`references/api/cloudformation/shapes-1.md`) defines `Mode` and `DisableRollback`, so this page uses those member names.

## Related

- [Creating and managing stacks](./README.md)
- [Update CloudFormation stacks using change sets](./using-cfn-updating-stacks-changesets.md)
- [Monitor the progress of a stack update](./using-cfn-updating-stacks-monitor-stack.md)
- [Cancel a stack update](./using-cfn-stack-update-cancel.md)
