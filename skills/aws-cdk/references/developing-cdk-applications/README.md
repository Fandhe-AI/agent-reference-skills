# developing-cdk-applications

| Name | Description | Path |
| --- | --- | --- |
| Configure environments to use with the AWS CDK | You can configure AWS environments in multiple ways to use with the AWS Cloud Development Kit (AWS CDK). | [configure-env.md](./configure-env.md) |
| Customize constructs from the AWS Construct Library | Customize constructs from the AWS Construct Library through Mixins, Facades, escape hatches, raw overrides, and custom resources. | [cfn-layer.md](./cfn-layer.md) |
| Define permissions for L2 constructs with the AWS CDK | Define AWS Identity and Access Management (IAM) roles and policies for L2 constructs when using the AWS Cloud Development Kit (AWS CDK). | [define-iam-l2.md](./define-iam-l2.md) |
| AWS CDK validation at synthesis time | CDK applications are validated at synthesis time. | [policy-validation-synthesis.md](./policy-validation-synthesis.md) |
| Configure constructs with CDK Blueprints | CDK Blueprints allow organizations to standardize L2 construct configurations through property injection, making it easier for developers to follow best practices while maintaining flexibility. | [blueprints.md](./blueprints.md) |
| Testing AWS CDK applications | With the AWS CDK, your infrastructure can be as testable as any other code you write. | [testing.md](./testing.md) |
| Get a value from an environment variable | To get the value of an environment variable, use code like the following. | [get-env-var.md](./get-env-var.md) |
| Use CloudFormation parameters to get a CloudFormation value | Use AWS CloudFormation parameters within AWS Cloud Development Kit (AWS CDK) applications to input custom values into your synthesized CloudFormation templates at deployment. | [get-cfn-param.md](./get-cfn-param.md) |
| Import an existing AWS CloudFormation template | Import resources from an AWS CloudFormation template into your AWS Cloud Development Kit (AWS CDK) applications by using the cloudformation-include.CfnInclude construct to convert resources to L1 constructs. | [use-cfn-template.md](./use-cfn-template.md) |
| Get a value from the Systems Manager Parameter Store | The AWS Cloud Development Kit (AWS CDK) can retrieve the value of AWS Systems Manager Parameter Store attributes. | [get-ssm-value.md](./get-ssm-value.md) |
| Get a value from AWS Secrets Manager | To use values from AWS Secrets Manager in your AWS CDK app, use the fromSecretAttributes() method. | [get-secrets-manager-value.md](./get-secrets-manager-value.md) |
| Set a CloudWatch alarm | Use the aws-cloudwatch package to set up Amazon CloudWatch alarms on CloudWatch metrics. | [how-to-set-cw-alarm.md](./how-to-set-cw-alarm.md) |
| Save and retrieve context variable values | You can specify context variables with the AWS Cloud Development Kit (AWS CDK) CLI or in the cdk.json file. | [get-context-var.md](./get-context-var.md) |
| Use resources from the AWS CloudFormation Public Registry | The AWS CloudFormation Public Registry lets you manage extensions, both public and private, such as resources, modules, and hooks that are available for use in your AWS account. | [use-cfn-public-registry.md](./use-cfn-public-registry.md) |
| Best practices for developing and deploying cloud infrastructure with the AWS CDK | With the AWS CDK, developers or administrators can define their cloud infrastructure by using a supported programming language. | [best-practices.md](./best-practices.md) |
