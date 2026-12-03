---
source: https://docs.aws.amazon.com/cdk/v2/guide/deploy-troubleshoot.html
---

# Troubleshoot AWS CDK deployments

## Signature / Usage

Troubleshoot common issues when deploying AWS Cloud Development Kit (AWS CDK) applications.

### Incorrect service principals are being created at deployment

When deploying CDK applications that contain AWS Identity and Access Management (IAM) roles with service principals, you find that incorrect domains for the service principals are being created.

The following is a basic example of creating an IAM role that can be assumed by Amazon CloudWatch Logs using its service principal:

Adapted (not in the official docs): changed the managed policy name `service-role/AWSCloudWatchLogsFullAccess` (no such AWS managed policy) to `CloudWatchLogsFullAccess`.

```javascript
import * as cdk from 'aws-cdk-lib';
import * as iam from 'aws-cdk-lib/aws-iam';
import { Construct } from 'constructs';

export class MyCdkProjectStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    // Create an IAM role for CloudWatch Logs to assume
    const cloudWatchLogsRole = new iam.Role(this, 'CloudWatchLogsRole', {
      assumedBy: new iam.ServicePrincipal('logs.amazonaws.com'), // This is for CloudWatch Logs
      managedPolicies: [
        iam.ManagedPolicy.fromAwsManagedPolicyName('CloudWatchLogsFullAccess')
      ]
    });

    // You can then use this role in other constructs or configurations where CloudWatch Logs needs to assume a role
  }
}
```

When you deploy this stack, a service principal named `logs.amazonaws.com` should be created. In most cases, AWS services use the following naming for service principals: `<service>.amazonaws.com`.

#### Common causes

If you are using a version of the AWS CDK older than v2.150.0, you may encounter this bug. In older AWS CDK versions, the naming of service principals were not standardized, which could lead to the creation of service principals with incorrect domains.

In AWS CDK v2.51.0, a fix was implemented by standardizing all automatically created service principals to use `<service>.amazonaws.com` when possible. This fix was available by allowing the `@aws-cdk/aws-iam:standardizedServicePrincipals` feature flag.

Starting in AWS CDK v2.150.0, this became default behavior.

#### Resolution

Upgrade to AWS CDK v2.150.0 or newer.

If you are unable to upgrade to AWS CDK v2.150.0 or newer, you must upgrade to at least v2.51.0 or newer. Then, allow the following feature flag in your `cdk.json` file: `@aws-cdk/aws-iam:standardizedServicePrincipals`.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/deploy-troubleshoot.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/deploy-troubleshoot.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Corrected from the official docs: the example's `fromAwsManagedPolicyName('service-role/AWSCloudWatchLogsFullAccess')` names a policy that does not exist; the AWS managed policy is `CloudWatchLogsFullAccess` (arn:aws:iam::aws:policy/CloudWatchLogsFullAccess). The example uses it, and the policy grants full CloudWatch Logs access, so narrow it for real use.
- Adapted (not in the official docs): the example fence uses `CloudWatchLogsFullAccess` instead of `service-role/AWSCloudWatchLogsFullAccess`.

## Related

- [deploying-cdk-applications](./README.md)
- [Configure and perform CDK stack synthesis](./configure-synth.md)
- [Customize CDK stack synthesis](./customize-synth.md)
- [Bootstrap your environment for use with the AWS CDK](./bootstrapping-env.md)
- [Customize AWS CDK bootstrapping](./bootstrapping-customizing.md)
- [Create and apply permissions boundaries for the AWS CDK](./customize-permissions-boundaries.md)
- [Troubleshoot AWS CDK bootstrapping issues](./bootstrapping-troubleshoot.md)
- [Continuous integration and delivery (CI/CD) using CDK Pipelines](./cdk-pipeline.md)
- [Build and deploy container image assets in CDK apps](./build-containers.md)
- [Preserve deployed resources when refactoring CDK code](./refactor.md)
- [Migrate existing resources and AWS CloudFormation templates to the AWS CDK](./migrate.md)
- [AWS CDK bootstrapping](../core-concepts/bootstrapping.md)
- [Environments for the AWS CDK](../core-concepts/environments.md)
- [Assets and the AWS CDK](../core-concepts/assets.md)
- [Deploying AWS CDK applications](../overview/deploy.md)
- [AWS CDK CLI](../overview/cli.md)
- [Troubleshooting common AWS CDK issues](../overview/troubleshooting.md)
