---
source: https://docs.aws.amazon.com/cdk/v2/guide/use-cfn-public-registry.html
---

# Use resources from the AWS CloudFormation Public Registry

## Signature / Usage

The AWS CloudFormation Public Registry lets you manage extensions, both public and private, such as resources, modules, and hooks that are available for use in your AWS account. You can use public resource extensions in your AWS Cloud Development Kit (AWS CDK) applications with the [`CfnResource`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.CfnResource.html) construct.

All public extensions published by AWS are available to all accounts in all Regions without any action on your part. However, you must activate each third-party extension you want to use, in each account and Region where you want to use it.

> [!NOTE]
> When you use AWS CloudFormation with third-party resource types, you will incur charges. Charges are based on the number of handler operations you run per month and handler operation duration. See [CloudFormation pricing](https://aws.amazon.com/cloudformation/pricing/) for complete details.

### Activate a third-party resource in your account and Region

Extensions published by AWS do not require activation. They are always available in every account and Region. You can activate a third-party extension through the AWS Management Console, via the AWS Command Line Interface, or by deploying a special AWS CloudFormation resource.

 **To activate a third-party extension through the AWS Management Console or see what resources are available**

1. Sign in to the AWS account in which you want to use the extension, then switch to the Region where you want to use it.

1. Navigate to the CloudFormation console via the **Services** menu.

1. Choose **Public extensions** on the navigation bar, then activate the **Third party** radio button under **Publisher**. A list of the available third-party public extensions appears. (You may also choose **AWS** to see a list of the public extensions published by AWS, though you don’t need to activate them.)

1. Browse the list and find the extension you want to activate. Alternatively, search for it, then activate the radio button in the upper right corner of the extension’s card.

1. Choose the **Activate** button at the top of the list to activate the selected extension. The extension’s **Activate** page appears.

1. In the **Activate** page, you can override the extension’s default name and specify an execution role and logging configuration. You can also choose whether to automatically update the extension when a new version is released. When you have set these options as you like, choose **Activate extension** at the bottom of the page.

 **To activate a third-party extension using the AWS CLI**
- Use the `activate-type` command. Substitute the ARN of the custom type you want to use where indicated.

  The following is an example:

  ```
  aws cloudformation activate-type --public-type-arn <public_extension_ARN> --auto-update-activated
  ```

 **To activate a third-party extension through CloudFormation or CDK**

1. Deploy a resource of type ` AWS::CloudFormation::TypeActivation` and specify the following properties:

   1. `TypeName` - The name of the type, such as `AWSQS::EKS::Cluster`.

   1. `MajorVersion` - The major version number of the extension that you want. Omit if you want the latest version.

   1. `AutoUpdate` - Whether to automatically update this extension when a new minor version is released by the publisher. (Major version updates require explicitly changing the `MajorVersion` property.)

   1. `ExecutionRoleArn` - The ARN of the IAM role under which this extension will run.

   1. `LoggingConfig` - The logging configuration for the extension.

   The `TypeActivation` resource can be deployed by the CDK using the [`CfnResource`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.CfnResource.html) construct. This is shown for the actual extensions in the following section.

### Add a resource from the AWS CloudFormation Public Registry to your CDK app

Use the [`CfnResource`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.CfnResource.html) construct to include a resource from the AWS CloudFormation Public Registry in your application. This construct is in the CDK’s `aws-cdk-lib` module.

For example, suppose that there is a public resource named `MY::S5::UltimateBucket` that you want to use in your AWS CDK application. This resource takes one property: the bucket name. The corresponding `CfnResource` instantiation looks like this.

**Example**

```javascript
const ubucket = new CfnResource(this, 'MyUltimateBucket', {
    type: 'MY::S5::UltimateBucket::MODULE',
    properties: {
           BucketName: 'UltimateBucket'
    }
});
```

```python
ubucket = CfnResource(self, "MyUltimateBucket",
            type="MY::S5::UltimateBucket::MODULE",
            properties=dict(
                BucketName="UltimateBucket"))
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/use-cfn-public-registry.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/use-cfn-public-registry.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the blocks of the dropped languages and their one-line labels or prose were omitted.
- Mechanical change (MD037): spaces just inside emphasis markers (`* text*`, `** text**`) were removed; the wording is unchanged.
- Two sentences that only point to the "AWS CloudFormation User Guide" ("To learn more about the AWS CloudFormation Public Registry, see ..." and "To learn more about public extensions, see ...") were omitted because their emphasis markers cannot be made valid without changing the wording; the links are given in the surrounding text.
- Caution: third-party resource types incur charges (the source note is kept); activating an extension affects every stack in the account and Region that uses it.
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac.

## Related

- [developing-cdk-applications](./README.md)
- [Configure environments to use with the AWS CDK](./configure-env.md)
- [Customize constructs from the AWS Construct Library](./cfn-layer.md)
- [Define permissions for L2 constructs with the AWS CDK](./define-iam-l2.md)
- [AWS CDK validation at synthesis time](./policy-validation-synthesis.md)
- [Configure constructs with CDK Blueprints](./blueprints.md)
- [Testing AWS CDK applications](./testing.md)
- [Get a value from an environment variable](./get-env-var.md)
- [Use CloudFormation parameters to get a CloudFormation value](./get-cfn-param.md)
- [Import an existing AWS CloudFormation template](./use-cfn-template.md)
- [Get a value from the Systems Manager Parameter Store](./get-ssm-value.md)
- [Get a value from AWS Secrets Manager](./get-secrets-manager-value.md)
- [Set a CloudWatch alarm](./how-to-set-cw-alarm.md)
- [Save and retrieve context variable values](./get-context-var.md)
- [Best practices for developing and deploying cloud infrastructure with the AWS CDK](./best-practices.md)
- [AWS CDK Constructs](../core-concepts/constructs.md)
- [Resources and the AWS CDK](../core-concepts/resources.md)
