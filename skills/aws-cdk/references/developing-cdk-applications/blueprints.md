---
source: https://docs.aws.amazon.com/cdk/v2/guide/blueprints.html
---

# Configure constructs with CDK Blueprints

## Signature / Usage

Use AWS CDK Blueprints to standardize and distribute L2 construct configurations across your organization. With Blueprints, you can ensure that AWS resources are configured consistently according to your organizational standards and best practices. For example, you can automatically enable encryption for all Amazon S3 buckets, apply specific logging configurations to all AWS Lambda functions, or enforce standard security rules for all security groups.

Blueprints are powered by *property injection*, a mechanism introduced in AWS CDK [v2.196.0](https://github.com/aws/aws-cdk/releases/tag/v2.196.0) that allows you to modify construct properties at instantiation time. A Blueprint is a collection of property injectors, where each property injector specifies optimal configuration for a specific L2 construct. The Blueprint represents the overall best practices for your organization.

Blueprints are not a compliance enforcement mechanism. Developers can still override the defaults if needed. For strict compliance enforcement, consider using AWS CloudFormation Guard, Service Control Policies, or CDK Aspects in addition to Blueprints.

For detailed implementation information, see the [Property Injection RFC](https://github.com/aws/aws-cdk-rfcs/blob/main/text/0693-property-injection.md).

### Key components of Blueprints

Blueprints are collections of property injectors that apply default properties to constructs when they’re instantiated. A property injector is a component that implements the `IPropertyInjector` interface, which intercepts construct creation and modifies or adds properties before the construct is created.
- **IPropertyInjector** - An [`IPropertyInjector`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.IPropertyInjector.html) defines a way to inject additional properties that are not specified in the props. It is specific to one L2 construct and operates on that construct’s properties.
- **PropertyInjectors** - [`PropertyInjectors`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.PropertyInjectors.html) are a collection of injectors attached to the construct tree. Injectors can be attached to any construct, but in practice we expect most of them will be attached to `App`, `Stage` or `Stack`.

### Common use cases for Blueprints

You can use CDK Blueprints to standardize many aspects of your AWS resources. Here are some common use cases:

 **Security standards**
- Ensure all Amazon S3 buckets have server-side encryption enabled.
- Configure all security groups to block public access by default.
- Apply least-privilege AWS Identity and Access Management (IAM) permissions to AWS Lambda functions.
- Enforce SSL for all network communications.

 **Operational excellence**
- Configure standardized logging for all AWS Lambda functions.
- Apply consistent tagging strategies across resources.
- Set up default monitoring and alerting thresholds.
- Implement standard retention policies for logs and backups.

 **Cost optimization**
- Configure appropriate instance sizes based on environment.
- Apply auto-scaling policies with organizational defaults.
- Set lifecycle rules for Amazon S3 buckets to transition objects to cheaper storage classes.
- Configure default provisioned throughput for databases.

 **Compliance requirements**
- Implement required encryption settings for regulated data.
- Apply necessary backup policies for data retention requirements.
- Configure default Amazon VPC settings that meet security requirements.
- Ensure resources have required tags for cost allocation.

 **Developer productivity**
- Provide sensible defaults that reduce the need for boilerplate code.
- Create organization-specific Stack classes with built-in injectors.
- Share best practices across teams through reusable injectors.
- Simplify onboarding by encoding organizational knowledge in code.

### Getting started with Blueprints

Here’s a simple example of how to create and use a property injector:

First, create a property injector for Amazon S3 buckets:

```typescript
import { IPropertyInjector, InjectionContext } from 'aws-cdk-lib';
import { Bucket, BucketProps, BlockPublicAccess } from 'aws-cdk-lib/aws-s3';

export class SecureBucketDefaults implements IPropertyInjector {
  public readonly constructUniqueId: string;

  constructor() {
    this.constructUniqueId = Bucket.PROPERTY_INJECTION_ID;
  }

  public inject(originalProps: BucketProps, _context: InjectionContext): BucketProps {
    return {
      // Set security defaults
      blockPublicAccess: BlockPublicAccess.BLOCK_ALL,
      enforceSSL: true,

      // Include original props to allow overrides
      ...originalProps,
    };
  }
}
```

Then, use the injector in your CDK application:

```typescript
import { App, Stack } from 'aws-cdk-lib';
import { Bucket } from 'aws-cdk-lib/aws-s3';
import { SecureBucketDefaults } from './secure-bucket-defaults';

// Attach injectors when creating the App
const app = new App({
  propertyInjectors: [new SecureBucketDefaults()]
});

const stack = new Stack(app, 'MyStack');

// This bucket automatically gets the default properties
const myBucket = new Bucket(stack, 'MyBucket');
```

Alternatively, you can use the `PropertyInjectors.of()` method:

Adapted (not in the official docs): `import { Bucket } from 'aws-cdk-lib/aws-s3';` is added because the example uses `Bucket`.

```typescript
import { App, Stack, PropertyInjectors } from 'aws-cdk-lib';
import { Bucket } from 'aws-cdk-lib/aws-s3';
import { SecureBucketDefaults } from './secure-bucket-defaults';

const app = new App();
PropertyInjectors.of(app).add(new SecureBucketDefaults());

const stack = new Stack(app, 'MyStack');
const myBucket = new Bucket(stack, 'MyBucket');
```

### Best practices
- Place default properties before `…originalProps` to allow overrides.
- Place forced properties after `…originalProps` to prevent overrides.
- Use a skip flag when creating resources to prevent infinite recursion. For an example, see [What happens when you need to create a accessLogBucket for a Bucket?](https://github.com/aws/aws-cdk-rfcs/blob/main/text/0693-property-injection.md#what-happens-when-you-need-to-create-a-accesslogbucket-for-a-bucket) in the *Property Injection RFC*.
- Add logging for debugging.
- Use CDK context to enable/disable injectors for testing.

For more detailed information about property injection, including implementation details, troubleshooting tips, and reference information, see the [Property Injection RFC](https://github.com/aws/aws-cdk-rfcs/blob/main/text/0693-property-injection.md).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/blueprints.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/blueprints.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Distance: CDK Aspects and AWS CloudFormation Guard mentioned here are covered by the core-concepts category of this skill and by aws-cloudformation; Blueprints are a default-configuration mechanism, not a compliance check.
- Adapted from the official docs: the second (alternative) example adds `import { Bucket } from 'aws-cdk-lib/aws-s3';`, which it uses but did not import.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [developing-cdk-applications](./README.md)
- [Configure environments to use with the AWS CDK](./configure-env.md)
- [Customize constructs from the AWS Construct Library](./cfn-layer.md)
- [Define permissions for L2 constructs with the AWS CDK](./define-iam-l2.md)
- [AWS CDK validation at synthesis time](./policy-validation-synthesis.md)
- [Testing AWS CDK applications](./testing.md)
- [Get a value from an environment variable](./get-env-var.md)
- [Use CloudFormation parameters to get a CloudFormation value](./get-cfn-param.md)
- [Import an existing AWS CloudFormation template](./use-cfn-template.md)
- [Get a value from the Systems Manager Parameter Store](./get-ssm-value.md)
- [Get a value from AWS Secrets Manager](./get-secrets-manager-value.md)
- [Set a CloudWatch alarm](./how-to-set-cw-alarm.md)
- [Save and retrieve context variable values](./get-context-var.md)
- [Use resources from the AWS CloudFormation Public Registry](./use-cfn-public-registry.md)
- [Best practices for developing and deploying cloud infrastructure with the AWS CDK](./best-practices.md)
- [AWS CDK Constructs](../core-concepts/constructs.md)
- [Aspects and the AWS CDK](../core-concepts/aspects.md)
