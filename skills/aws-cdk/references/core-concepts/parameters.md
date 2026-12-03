---
source: https://docs.aws.amazon.com/cdk/v2/guide/parameters.html
---

# Parameters and the AWS CDK

## Signature / Usage

 *Parameters* are custom values that are supplied at deployment time. [Parameters](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/parameters-section-structure.html) are a feature of AWS CloudFormation. Since the AWS Cloud Development Kit (AWS CDK) synthesizes AWS CloudFormation templates, it also offers support for deployment-time parameters.

### About parameters

Using the AWS CDK, you can define parameters, which can then be used in the properties of constructs you create. You can also deploy stacks that contain parameters.

When deploying the AWS CloudFormation template using the AWS CDK CLI, you provide the parameter values on the command line. If you deploy the template through the AWS CloudFormation console, you are prompted for the parameter values.

In general, we recommend against using AWS CloudFormation parameters with the AWS CDK. The usual ways to pass values into AWS CDK apps are [context values](https://docs.aws.amazon.com/cdk/v2/guide/context.html) and environment variables. Because they are not available at synthesis time, parameter values cannot be easily used for flow control and other purposes in your CDK app.

> [!NOTE]
> To do control flow with parameters, you can use [`CfnCondition`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.CfnCondition.html) constructs, although this is awkward compared to native `if` statements.

Using parameters requires you to be mindful of how the code you’re writing behaves at deployment time, and also at synthesis time. This makes it harder to understand and reason about your AWS CDK application, in many cases for little benefit.

Generally, it’s better to have your CDK app accept necessary information in a well-defined way and use it directly to declare constructs in your CDK app. An ideal AWS CDK–generated AWS CloudFormation template is concrete, with no values remaining to be specified at deployment time.

There are, however, use cases to which AWS CloudFormation parameters are uniquely suited. If you have separate teams defining and deploying infrastructure, for example, you can use parameters to make the generated templates more widely useful. Also, because the AWS CDK supports AWS CloudFormation parameters, you can use the AWS CDK with AWS services that use AWS CloudFormation templates (such as Service Catalog). These AWS services use parameters to configure the template that’s being deployed.

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/get-cfn-param.html

```javascript
const uploadBucketName = new CfnParameter(this, "uploadBucketName", {
  type: "String",
  description: "The name of the Amazon S3 bucket where uploaded files will be stored."});
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/parameters.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/parameters.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/get-cfn-param.html (retrieved 2026-12-02): the page has no code, so the `CfnParameter` example of the detailed deployment-time parameters guide is shown here. The closing "Learn more" link sentence was omitted.
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac.

## Related

- [core-concepts](./README.md)
- [Supported programming languages for the AWS CDK](./languages.md)
- [The AWS CDK libraries](./libraries.md)
- [AWS CDK projects](./projects.md)
- [AWS CDK apps](./apps.md)
- [Introduction to AWS CDK stacks](./stacks.md)
- [Introduction to AWS CDK stages](./stages.md)
- [AWS CDK Constructs](./constructs.md)
- [Mixins](./mixins.md)
- [Facades](./facades.md)
- [Environments for the AWS CDK](./environments.md)
- [AWS CDK bootstrapping](./bootstrapping.md)
- [Resources and the AWS CDK](./resources.md)
- [Identifiers and the AWS CDK](./identifiers.md)
- [Tokens and the AWS CDK](./tokens.md)
- [Tags and the AWS CDK](./tagging.md)
- [Assets and the AWS CDK](./assets.md)
- [Permissions and the AWS CDK](./permissions.md)
- [Context values and the AWS CDK](./context.md)
- [AWS CDK feature flags](./featureflags.md)
- [Aspects and the AWS CDK](./aspects.md)
