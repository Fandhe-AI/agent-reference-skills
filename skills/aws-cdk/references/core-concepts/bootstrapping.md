---
source: https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping.html
---

# AWS CDK bootstrapping

## Signature / Usage

 *Bootstrapping* is the process of preparing your AWS environment for usage with the AWS Cloud Development Kit (AWS CDK). Before you deploy a CDK stack into an AWS environment, the environment must first be bootstrapped.

### What is bootstrapping?

Bootstrapping prepares your AWS environment by provisioning specific AWS resources in your environment that are used by the AWS CDK. These resources are commonly referred to as your *bootstrap resources*. They include the following:
- **Amazon Simple Storage Service (Amazon S3) bucket** – Used to store your CDK project files, such as AWS Lambda function code and assets.
- **Amazon Elastic Container Registry (Amazon ECR) repository** – Used primarily to store Docker images.
- **AWS Identity and Access Management (IAM) roles** – Configured to grant permissions needed by the AWS CDK to perform deployments. For more information about the IAM roles created during bootstrapping, see [IAM roles created during bootstrapping](https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-env.html#bootstrapping-env-roles).

### How does bootstrapping work?

Resources and their configuration that are used by the CDK are defined in an AWS CloudFormation template. This template is created and managed by the CDK team. For the latest version of this template, see [`bootstrap-template.yaml`](https://github.com/aws/aws-cdk-cli/blob/main/packages/aws-cdk/lib/api/bootstrap/bootstrap-template.yaml) in the *aws-cdk-cli GitHub repository*.

To bootstrap an environment, you use the AWS CDK Command Line Interface (AWS CDK CLI) `cdk bootstrap` command. The CDK CLI retrieves the template and deploys it to AWS CloudFormation as a stack, known as the *bootstrap stack*. By default, the stack name is `CDKToolkit`. By deploying this template, CloudFormation provisions the resources in your environment. After deployment, the bootstrap stack will appear in the AWS CloudFormation console of your environment.

You can also customize bootstrapping by modifying the template or by using CDK CLI options with the `cdk bootstrap` command.

 AWS environments are independent. Each environment that you want to use with the AWS CDK must first be bootstrapped.

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-env.html

```bash
$ cdk bootstrap aws://123456789012/us-east-1
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Corrected from the official docs: the angle brackets around the placeholder were removed because `<...>` is shell redirection syntax; replace `123456789012` and `us-east-1` with your account ID and Region.
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/bootstrapping-env.html (retrieved 2026-12-02): the page has no code, so the `cdk bootstrap` command of the bootstrapping-environment guide is shown here to illustrate how an environment is bootstrapped.
- Distance: the bootstrap stack's Amazon ECR repository stores container images; building and running images is covered by the docker skill.
- Mechanical change (MD037): spaces just inside emphasis markers (`* text*`, `** text**`) were removed; the wording is unchanged.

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
- [Resources and the AWS CDK](./resources.md)
- [Identifiers and the AWS CDK](./identifiers.md)
