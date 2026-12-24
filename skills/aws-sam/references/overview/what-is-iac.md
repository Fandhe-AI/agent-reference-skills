---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-iac.html
---

# Infrastructure as Code (IaC)

## Signature / Usage

With Infrastructure as Code (IaC), you can automate the deployment and management of your AWS resources, including serverless applications. IaC allows you to define your infrastructure using code, making it easier to version, share, and replicate your deployments. This approach helps you:
- Speed up your development cycle
- Simplify configuration management
- Improve reliability and consistency of your deployments

### IaC tools for AWS serverless applications

AWS offers several IaC tools to help you build, deploy, and manage your cloud resources. This section explains how AWS SAM fits within this ecosystem and works with other AWS IaC tools.

**AWS CloudFormation**  
Using [CloudFormation](https://aws.amazon.com/cloudformation/), you can model and provision your entire AWS infrastructure with YAML or JSON templates. CloudFormation handles resource creation, updates, and deletion automatically. When you deploy AWS SAM applications, CloudFormation processes the transformed templates to create and manage your resources.

**AWS Serverless Application Model (AWS SAM)**  
AWS SAM helps you build serverless applications with simplified syntax for defining serverless resources. You can use AWS SAM templates to provision Lambda Event Functions, APIs, databases, and event sources using concise YAML syntax. AWS SAM transforms these templates into CloudFormation templates during deployment.  
While AWS SAM specializes in serverless applications, you can use any CloudFormation resource types in your AWS SAM templates. This gives you the flexibility to include non-serverless resources when needed.

**AWS Cloud Development Kit (AWS CDK)**  
With [AWS CDK](https://aws.amazon.com/cdk/), you can define your serverless infrastructure using familiar programming languages like TypeScript, Python, Java, C\#/.Net, or Go. You can use programming constructs such as loops and conditions to define your infrastructure, and AWS CDK generates CloudFormation templates for deployment. You can use the AWS SAM CLI to locally test and debug applications created with AWS CDK. To learn more, see [Testing CDK applications locally](https://docs.aws.amazon.com/cdk/v2/guide/testing-locally.html).

### Comparing IaC tools for Serverless Applications

When choosing an IaC tool for your serverless applications, consider your team's preferences, project requirements, and existing workflows. The following table compares the key characteristics of AWS IaC tools for serverless development:

| **Tool** | **Primary use** | **Best for** | **Works with AWS SAM** | **When to choose** |
| --- | --- | --- | --- | --- |
| **CloudFormation** | Managing complex AWS infrastructure | Applications requiring detailed control of AWS resources | AWS SAM templates transform into CloudFormation templates during deployment | For fine-grained control over non-serverless resources |
| **AWS SAM** | Serverless application development | Teams building serverless applications using Lambda | Native functionality | When focusing primarily on serverless architectures with Lambda functions, API Gateway APIs, and other serverless resources |
| **AWS CDK** | Infrastructure definition using programming languages | Teams preferring typed languages and code-first approach | Generate AWS SAM templates and use AWS SAM CLI for testing | When you need programmatic infrastructure definition or complex resource configuration logic |

> [!NOTE]
> While this guide focuses on AWS-native IaC tools, Terraform is another popular IaC solution that can be used to define serverless applications. The AWS SAM CLI supports local testing of Lambda functions defined in Terraform. For more information, see [AWS SAM CLI Terraform support](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/terraform-support.html).

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/gs-terraform-support.html (retrieved 2026-12-24), the AWS SAM CLI command for a Terraform project:

```
$ sam local invoke --hook-name terraform
```

### Learn more
- To learn more about DevOps practices on AWS, see [Introduction to DevOps on AWS](https://docs.aws.amazon.com/whitepapers/latest/introduction-devops-aws/infrastructure-as-code.html)
- For information about using Lambda with different IaC tools, see [Using Lambda with infrastructure as code (IaC)](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac.html)

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-iac.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-iac.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- The source page has no code block; the snippet above is taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/gs-terraform-support.html.

## Related

- [README](./README.md)
- [Serverless concepts for AWS Serverless Application Model](./what-is-concepts.md)
- [AWS SAM CLI Terraform support](../terraform/terraform-support.md)
