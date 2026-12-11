---
source: https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-customizing.html
---

# Customize AWS CDK bootstrapping

## Signature / Usage

You can customize AWS Cloud Development Kit (AWS CDK) bootstrapping by using the AWS CDK Command Line Interface (AWS CDK CLI) or by modifying and deploying the AWS CloudFormation bootstrap template.

For an introduction to bootstrapping, see [AWS CDK bootstrapping](https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping.html).

### Use the CDK CLI to customize bootstrapping

The following are a few examples of how you can customize bootstrapping by using the CDK CLI. For a list of all `cdk bootstrap` options, see [cdk bootstrap](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-bootstrap.html).

 **Override the name of the Amazon S3 bucket**
Use the `--bootstrap-bucket-name` option to override the default Amazon S3 bucket name. This may require that you modify template synthesis. For more information, see [Customize CDK stack synthesis](https://docs.aws.amazon.com/cdk/v2/guide/configure-synth.html#bootstrapping-custom-synth).

 **Modify server-side encryption keys for the Amazon S3 bucket**
By default, the Amazon S3 bucket in the bootstrap stack is configure to use AWS managed keys for server-side encryption. To use an existing customer managed key, use the `--bootstrap-kms-key-id` option and provide a value for the AWS Key Management Service (AWS KMS) key to use. If you want more control over the encryption key, provide `--bootstrap-customer-key` to use a customer managed key.

 **Attach managed policies to the deployment role assumed by AWS CloudFormation**
By default, stacks are deployed with full administrator permissions using the `AdministratorAccess` policy. To use your own managed policies, use the `--cloudformation-execution-policies` option and provide the ARNs of the managed policies to attach to the deployment role.
To provide multiple policies, pass them a single string, separated by commas:

```
$ cdk bootstrap --cloudformation-execution-policies "arn:aws:iam::aws:policy/AWSLambda_FullAccess,arn:aws:iam::aws:policy/AWSCodeDeployFullAccess"
```

To avoid deployment failures, be sure that the policies you specify are sufficient for any deployments that you will perform into the environment being bootstrapped.

 **Change the qualifier that is added to the names of resources in your bootstrap stack**
By default, the `hnb659fds` qualifier is added to the physical ID of resources in your bootstrap stack. To change this value, use the `--qualifier` option.
This modification is useful when provisioning multiple bootstrap stacks in the same environment to avoid name clashes.
Changing the qualifier is intended for name isolation between automated tests of the CDK itself. Unless you can very precisely scope down the IAM permissions given to the CloudFormation execution role, there are no permission isolation benefits to having two different bootstrap stacks in a single account. Therefore, there’s usually no need to change this value.
When you change the qualifier, your CDK app must pass the changed value to the stack synthesizer. For more information, see [Customize CDK stack synthesis](https://docs.aws.amazon.com/cdk/v2/guide/configure-synth.html#bootstrapping-custom-synth).

 **Add tags to the bootstrap stack**
Use the `--tags` option in the format of `KEY=VALUE` to add CloudFormation tags to your bootstrap stack.

 **Specify additional AWS accounts that can deploy into the environment being bootstrapped**
Use the `--trust` option to provide additional AWS accounts that are allowed to deploy into the environment being bootstrapped. By default, the account performing the bootstrapping will always be trusted.
This option is useful when you are bootstrapping an environment that a CDK Pipeline from another environment will deploy into.
When you use this option, you must also provide `--cloudformation-execution-policies`.
To add trusted accounts to an existing bootstrap stack, you must specify all of the accounts to trust, including those that you may have previously provided. If you only provide new accounts to trust, the previously trusted accounts will be removed.
The following is an example that trusts two accounts:

```
$ cdk bootstrap aws://123456789012/us-west-2 --trust 234567890123 --trust 987654321098 --cloudformation-execution-policies arn:aws:iam::aws:policy/AdministratorAccess
 ⏳  Bootstrapping environment aws://123456789012/us-west-2...
Trusted accounts for deployment: 234567890123, 987654321098
Trusted accounts for lookup: (none)
Execution policies: arn:aws:iam::aws:policy/AdministratorAccess
CDKToolkit: creating CloudFormation changeset...
 ✅  Environment aws://123456789012/us-west-2 bootstrapped.
```

 **Specify additional AWS accounts that can look up information in the environment being bootstrapped**
Use the `--trust-for-lookup` option to specify AWS accounts that are allowed to look up context information from the environment being bootstrapped. This option is useful to give accounts permission to synthesize stacks that will be deployed into the environment, without actually giving them permission to deploy those stacks directly.

 **Enable termination protection for the bootstrap stack**
If a bootstrap stack is deleted, the AWS resources that were originally provisioned in the environment will also be deleted. After your environment is bootstrapped, we recommend that you don’t delete and recreate the environment’s bootstrap stack, unless you are intentionally doing so. Instead, try to update the bootstrap stack to a new version by running the `cdk bootstrap` command again.
Use the `--termination-protection` option to manage termination protection settings for the bootstrap stack. By enabling termination protection, you prevent the bootstrap stack and its resources from being accidentally deleted. This is especially important if you use CDK Pipelines since there is no general recovery option if you accidentally delete the bootstrap stack.
After enabling termination protection, you can use the AWS CLI or AWS CloudFormation console to verify.
 **To enable termination protection**

1. Run the following command to enable termination protection on a new or existing bootstrap stack:

   ```
   $ cdk bootstrap --termination-protection
   ```

1. Use the AWS CLI or CloudFormation console to verify. The following is an example, using the AWS CLI. If you modified your bootstrap stack name, replace `CDKToolkit` with your stack name:

   ```
   $ aws cloudformation describe-stacks --stack-name <CDKToolkit> --query "Stacks[0].EnableTerminationProtection"
   true
   ```

### Modify the default bootstrap template

When you need more customization than the CDK CLI can provide, you can modify the bootstrap template as needed. Then, deploy the template to bootstrap your environment.

 **To modify and deploy the default bootstrap template**

1. Obtain the default bootstrap template using the `--show-template` option. By default, the CDK CLI will output the template in your terminal window. You can modify the CDK CLI command to save the template to your local machine. The following is an example:

   ```
   $ cdk bootstrap --show-template > <my-bootstrap-template.yaml>
   ```

1. Modify the bootstrap template as needed. Any changes that you make should adhere to the bootstrapping template contract. For more information on the bootstrapping template contract, see [Follow the bootstrap contract](https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-customizing.html#bootstrapping-contract).

   To ensure that your customizations are not accidentally overwritten later by someone running `cdk bootstrap` using the default template, change the default value of the `BootstrapVariant` template parameter. The CDK CLI will only allow overwriting the bootstrap stack with templates that have the same `BootstrapVariant` and an equal or higher version than the template that is currently deployed.

1. Deploy your modified template using your preferred AWS CloudFormation deployment method. The following is an example that uses the CDK CLI:

   ```
   $ cdk bootstrap --template <my-bootstrap-template.yaml>
   ```

### Follow the bootstrap contract

For your CDK apps to properly deploy, the CloudFormation templates produced during synthesis must correctly specify the resources created during bootstrapping. These resources are commonly referred to as *bootstrap resources*. Bootstrapping creates resources in your AWS environment that are used by the AWS CDK to perform deployments and manage application assets. Synthesis produces CloudFormation templates from each CDK stack in your application. These templates don’t just define the AWS resources that will be provisioned from your application. They also specify the bootstrap resources to use during deployment.

During synthesis, the CDK CLI doesn’t know specifically how your AWS environment has been bootstrapped. Instead, the CDK CLI produces CloudFormation templates based on the synthesizer that you configure. Therefore, when you customize bootstrapping, you may need to customize synthesis. For instructions on customizing synthesis, see [Customize CDK stack synthesis](https://docs.aws.amazon.com/cdk/v2/guide/configure-synth.html#bootstrapping-custom-synth). The purpose is to ensure that your synthesized CloudFormation templates are compatible with your bootstrapped environment. This compatibility is referred to as the *bootstrap contract*.

The simplest method to customize stack synthesis is by modifying the `DefaultStackSynthesizer` class in your `Stack` instance. If you require customization beyond what this class can offer, you can write your own synthesizer as a class that implements [`IStackSynthesizer`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.IStackSynthesizer.html) (perhaps deriving from `DefaultStackSynthesizer`).

When you customize bootstrapping, follow the bootstrap template contract to remain compatible with `DefaultStackSynthesizer`. If you modify bootstrapping beyond the bootstrap template contract, you will need to write your own synthesizer.

#### Versioning

The bootstrap template should contain a resource to create an Amazon EC2 Systems Manager (SSM) parameter with a well-known name and an output to reflect the template’s version:

```yaml
Resources:
  CdkBootstrapVersion:
    Type: AWS::SSM::Parameter
    Properties:
      Type: String
      Name:
        Fn::Sub: '/cdk-bootstrap/${Qualifier}/version'
      Value: 4
Outputs:
  BootstrapVersion:
    Value:
      Fn::GetAtt: [CdkBootstrapVersion, Value]
```

#### Roles

The `DefaultStackSynthesizer` requires five IAM roles for five different purposes. If you are not using the default roles, you must specify your IAM role ARNs within your `DefaultStackSynthesizer` object. The roles are as follows:
- The *deployment role* is assumed by the CDK CLI and by AWS CodePipeline to deploy into an environment. Its `AssumeRolePolicy` controls who can deploy into the environment. In the template, you can see the permissions that this role needs.
- The *lookup role* is assumed by the CDK CLI to perform context lookups in an environment. Its `AssumeRolePolicy` controls who can deploy into the environment. The permissions this role needs can be seen in the template.
- The *file publishing role* and the *image publishing role* are assumed by the CDK CLI and by AWS CodeBuild projects to publish assets into an environment. They’re used to write to the Amazon S3 bucket and the Amazon ECR repository, respectively. These roles require write access to these resources.
- *The AWS CloudFormation execution role* is passed to AWS CloudFormation to perform the actual deployment. Its permissions are the permissions that the deployment will execute under. The permissions are passed to the stack as a parameter that lists managed policy ARNs.

#### Outputs

The CDK CLI requires that the following CloudFormation outputs exist on the bootstrap stack:
- `BucketName` – The name of the file asset bucket.
- `BucketDomainName` – The file asset bucket in domain name format.
- `BootstrapVersion` – The current version of the bootstrap stack.

#### Template history

The bootstrap template is versioned and evolves over time with the AWS CDK itself. If you provide your own bootstrap template, keep it up to date with the canonical default template. You want to make sure that your template continues to work with all CDK features. For more information, see [Bootstrap template version history](https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-env.html#bootstrap-template-history).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-customizing.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-customizing.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Caution: the `AdministratorAccess` execution policy (the default) and the `--trust` account lists in the examples are intentionally broad; for real use, narrow `--cloudformation-execution-policies` to a least-privilege managed policy and trust only the accounts that must deploy. Re-specify existing trusted accounts when you re-bootstrap, as the page describes.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [deploying-cdk-applications](./README.md)
- [Configure and perform CDK stack synthesis](./configure-synth.md)
- [Customize CDK stack synthesis](./customize-synth.md)
- [Bootstrap your environment for use with the AWS CDK](./bootstrapping-env.md)
- [Create and apply permissions boundaries for the AWS CDK](./customize-permissions-boundaries.md)
- [Troubleshoot AWS CDK bootstrapping issues](./bootstrapping-troubleshoot.md)
- [Continuous integration and delivery (CI/CD) using CDK Pipelines](./cdk-pipeline.md)
- [Build and deploy container image assets in CDK apps](./build-containers.md)
- [Preserve deployed resources when refactoring CDK code](./refactor.md)
- [Migrate existing resources and AWS CloudFormation templates to the AWS CDK](./migrate.md)
- [Troubleshoot AWS CDK deployments](./deploy-troubleshoot.md)
- [AWS CDK bootstrapping](../core-concepts/bootstrapping.md)
- [Environments for the AWS CDK](../core-concepts/environments.md)
- [Assets and the AWS CDK](../core-concepts/assets.md)
- [Deploying AWS CDK applications](../overview/deploy.md)
- [AWS CDK CLI](../overview/cli.md)
- [Troubleshooting common AWS CDK issues](../overview/troubleshooting.md)
