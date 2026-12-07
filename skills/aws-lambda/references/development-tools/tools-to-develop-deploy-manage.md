---
source: https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html
---

# Development tools for Lambda

## Signature / Usage

You have access to a variety of tools that increase productivity and ease-of-use throughout the entire development lifecycle. This section provides information on tools that help many Lambda customers design, develop, and manage their applications. From local development in your IDE to deploying and managing complex serverless applications, these tools help you streamline your workflow, improve code quality, and accelerate the development of robust Lambda-based solutions.
- **Local development** – Write and test Lambda Event Functions faster in your preferred development environment. The AWS Toolkit for VS Code enables local function development, debugging, and testing with direct deployment capabilities to Lambda.
- **Infrastructure as Code (IaC)** – Deploy and manage serverless applications consistently from local testing to production. AWS SAM, AWS CDK, and CloudFormation let you define and manage your serverless infrastructure through code for consistent, version-controlled deployments.
- **GitHub Actions** – Automate Lambda deployments directly from your code repository. With GitHub Actions, you can set up workflows that automatically deploy your Lambda functions whenever you push code or configuration changes, simplifying your CI/CD pipeline.
- **Powertools for AWS Lambda** – Build production-ready serverless applications with less custom code. Powertools for AWS Lambda (also referred to as Powertools for AWS) is an open-source developer toolkit that simplifies implementing serverless best practices such as observability, parameter retrieval, and idempotency across Python, TypeScript, Java, and .NET.
- **Workflows and events** – Coordinate Lambda functions with AWS services, APIs, and external systems. Lambda provides two orchestration options: [Lambda durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) for application-centric orchestration using standard programming languages within Lambda, and [AWS Step Functions](https://docs.aws.amazon.com/lambda/latest/dg/with-step-functions.html) for workflow-centric orchestration with visual design across multiple services. Amazon EventBridge provides event management capabilities for event-driven architectures. For help choosing an orchestration approach, see [Durable functions or Step Functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-step-functions.html).

### Local development tools

Local development environments enable you to work offline and use advanced IDE features while iterating quickly on your Lambda functions. These tools help you debug complex functions and develop in environments with limited connectivity. They also support team collaboration and integration with version control systems.

For more information on developing Lambda functions locally, see [Developing Event Functions locally](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.html). This page describes how to move Lambda function development from the AWS console to Visual Studio Code, which provides a rich development environment with features like debugging and code completion. To make the transition, you need to set up the AWS Toolkit for Visual Studio Code and credentials, after which you can use advanced features in VS Code while maintaining the ability to deploy directly to AWS.

Local development for Lambda provides several key capabilities:
- Use Visual Studio Code integration with the Lambda console
- Configure local Lambda development environments
- Debug and test functions locally
- Apply best practices for local function management

For more information, see [Developing Event Functions locally](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.html).

### Infrastructure as Code (IaC) tools

With Infrastructure as Code (IaC) tools, you can define and manage your serverless architecture using code. This approach helps maintain consistency across environments, gives you control over your infrastructure versions, and supports DevOps practices. IaC is especially valuable for automating deployments, ensuring consistent environments, and managing multi-region deployments.

Key IaC tools and concepts for Lambda include frameworks for template creation, deployment management, and best practices for serverless infrastructure:
- Core IaC principles for Lambda development
- CloudFormation, AWS SAM, and AWS CDK capabilities
- Tool selection criteria and comparison
- Best practices for Lambda IaC implementation

Whether you're working independently on a small project or as part of a large team managing enterprise-scale serverless applications, these development and deployment tools can help you write, deploy, and manage your Lambda functions more effectively.

For more information, see [Using Lambda with infrastructure as code (IaC)](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac.html).

### GitHub Actions tools

GitHub Actions provides automated deployment capabilities for your Lambda functions directly from your code repository. By creating workflow files in your repository, you can automatically deploy Lambda functions whenever code or configuration changes are pushed, streamlining your continuous integration and continuous deployment (CI/CD) pipeline. The Deploy Lambda function action offers a declarative YAML interface that simplifies the deployment process, handles AWS credentials through OpenID Connect (OIDC), and supports various deployment scenarios including code updates, configuration changes, and dry run validations. This integration enables teams to maintain a consistent and automated deployment process while using their existing GitHub workflows.

For more information, see [Using GitHub Actions to deploy Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/deploying-github-actions.html).

### Powertools for AWS Lambda

Powertools for AWS is an open-source developer toolkit that helps you implement serverless best practices with minimal custom code. Available for Python, TypeScript/Node.js, Java, and .NET, it provides utility functions, decorators, and middleware that streamline common Lambda development tasks. The toolkit includes built-in observability features like structured logging, tracing, and metrics collection, such as utilities for parameter retrieval, secrets management, and idempotency patterns. These tools align with AWS well-architected best practices and help developers build production-ready serverless applications more efficiently. By reducing boilerplate code and standardizing common patterns, Powertools for AWS enables teams to focus on business logic while maintaining consistent implementation of serverless best practices across their applications.

For more information, see [Powertools for AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/powertools-for-lambda.html).

### Workflow and event management tools

Lambda applications can be used in orchestration of complex workflows and handling of various events. AWS provides specialized tools to help you manage these aspects of serverless development. Learn about AWS Step Functions for workflow orchestration and Amazon EventBridge for event management, and how to integrate them with your Lambda functions. These tools can significantly enhance the scalability and reliability of your serverless applications by providing robust state management and event-driven architectures. By using these services, you can build more sophisticated and resilient Lambda-based solutions that can handle complex business processes and react to a wide range of system and application events.

For more information, see [Managing Lambda workflows and events](https://docs.aws.amazon.com/lambda/latest/dg/workflow-event-management.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-getting-started.html

```YAML
# This AWS SAM template has been generated from your function's
# configuration. If your function has one or more triggers, note
# that the AWS resources associated with these triggers aren't fully
# specified in this template and include placeholder values.Open this template
# in AWS Application Composer or your favorite IDE and modify
# it to specify a serverless application with other AWS resources.
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Description: An AWS Serverless Specification template describing your function.
Resources:
  LambdaIaCDemo:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: .
      Description: ''
      MemorySize: 128
      Timeout: 3
      Handler: lambda_function.lambda_handler
      Runtime: python3.11
      Architectures:
        - x86_64
      EventInvokeConfig:
        MaximumEventAgeInSeconds: 21600
        MaximumRetryAttempts: 2
      EphemeralStorage:
        Size: 512
      RuntimeManagementConfig:
        UpdateRuntimeOn: Auto
      SnapStart:
        ApplyOn: None
      PackageType: Zip
      Policies:
        Statement:
          - Effect: Allow
            Action:
              - logs:CreateLogGroup
            Resource: arn:aws:logs:us-east-1:123456789012:*
          - Effect: Allow
            Action:
              - logs:CreateLogStream
              - logs:PutLogEvents
            Resource:
              - >-
                arn:aws:logs:us-east-1:123456789012:log-group:/aws/lambda/LambdaIaCDemo:*
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/tools-to-develop-deploy-manage.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-getting-started.html (retrieved 2026-12-02): the AWS SAM template of a Lambda function, an example of the infrastructure as code (IaC) tooling summarized here.

## Related

- [development-tools](./README.md)
- [foundation-iac-local-development](./foundation-iac-local-development.md)
- [deploying-github-actions](./deploying-github-actions.md)
- [foundation-iac-getting-started](./foundation-iac-getting-started.md)
- [lambda-cdk-tutorial](./lambda-cdk-tutorial.md)
- [powertools-for-lambda](./powertools-for-lambda.md)
- [workflow-event-management](./workflow-event-management.md)
- [testing-guide](./testing-guide.md)
