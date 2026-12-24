---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-testing.html
---

# Local testing with AWS SAM CLI

## Signature / Usage

The AWS SAM CLI enables you to test serverless applications locally across different infrastructure as code (IaC) tools. This guide explains how to use the AWS SAM CLI for local testing with various IaC frameworks.

Key benefits of using AWS SAM CLI for local testing include:
- **Rapid development** - Test code changes without deploying to AWS
- **Cost efficiency** - Develop and test without incurring AWS charges
- **Offline capability** - Work on your applications without an internet connection
- **Simplified debugging** - Step through Lambda Event Function code locally using a debugger
- **Realistic testing** - Test your applications using local emulation of AWS services

### Test AWS SAM applications locally

For information about testing applications defined using AWS SAM templates, see [Testing and debugging serverless applications](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-test-and-debug.html) in this guide.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html (retrieved 2026-12-24), the command that invokes a function locally:

```
$ sam local invoke
```

### Test CloudFormation templates locally

To use the AWS SAM CLI's local testing capabilities with CloudFormation, add the AWS SAM transform to your CloudFormation template. For more information, see [AWS SAM template anatomy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-template-anatomy.html) for:
- Adding AWS SAM transform to CloudFormation templates
- Understanding template compatibility
- Exploring serverless resource syntax

### Test AWS CDK applications locally

You can use the AWS SAM CLI to test AWS CDK applications locally after you synthesize the AWS CDK application to CloudFormation templates using the cdk synth command.

For more information, look at [Locally test and build AWS CDK applications with the AWS SAM CLI](https://docs.aws.amazon.com/cdk/v2/guide/testing-locally.html) in the AWS CDK developer guide. This includes:
- [Getting started with locally testing](https://docs.aws.amazon.com/cdk/v2/guide/testing-locally.html#testing-locally-getting-started)
- [Local testing AWS CDK applications with AWS SAM](https://docs.aws.amazon.com/cdk/v2/guide/testing-locally.html#testing-locally-sam)

### Test Terraform applications locally

The AWS SAM CLI supports Terraform projects and Terraform Cloud. You can use it to perform local debugging and testing of: Lambda functions and layers and the Amazon API Gateway HTTP and REST APIs.

To set up your environment and learn about all available features, see [Terraform Support](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/terraform-support.html) in this guide. This includes:
- [Getting started with Terraform support for AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/gs-terraform-support.html)
- [Using the AWS SAM CLI with Terraform for local debugging and testing](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html)

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-testing.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-testing.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- The source page has no code block; the snippet above is taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html.

## Related

- [README](./README.md)
- [AWS SAM CLI](./using-sam-cli.md)
- [Getting started with Terraform support for AWS SAM CLI](../terraform/gs-terraform-support.md)
