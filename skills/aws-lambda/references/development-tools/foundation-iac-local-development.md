---
source: https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.html
---

# Developing Event Functions locally

## Signature / Usage

You can move your Lambda Event Functions from the Lambda console to your preferred integrated development environment (IDE), which provides a full development environment where you can use other local development options like AWS SAM and AWS CDK. The Lambda console supports opening functions directly in Visual Studio Code, Kiro, or Cursor.

### Key benefits of local development

While the Lambda console provides a quick way to edit and test functions, local development offers more advanced capabilities:
- **Advanced IDE features**: Debugging, code completion, and refactoring tools
- **Offline development**: Work and test changes locally before cloud deployment
- **Infrastructure as code integration**: Seamless use with AWS SAM, AWS CDK, and Infrastructure Composer
- **Dependency management**: Full control over function dependencies

### Prerequisites

Before developing Lambda functions locally using Visual Studio Code, Kiro, and Cursor, you must install them using the instructions below:
- **Visual Studio Code**: For installation instructions, see [Download Visual Studio Code](https://code.visualstudio.com/download).
- **Kiro**: For installation instructions, see [Getting started with Kiro](https://kiro.dev/docs/getting-started/installation/).
- **Cursor**: For installation instructions, see [Download Cursor](https://cursor.com/download).

You also need the following:
- **AWS Toolkit for Visual Studio Code**: For Visual Studio Code installation instructions, see [Setting up the AWS Toolkit for Visual Studio Code](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/setup-toolkit.html). For an overview, see [AWS Toolkit for Visual Studio Code](https://aws.amazon.com/visualstudiocode/).
- **AWS credentials**: For information about configuring credentials, see [Setting up your AWS credentials](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/setup-credentials.html).
- **AWS SAM CLI**: For installation instructions, see [Installing the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-install.html).
- **Docker installed (optional, but required for local testing)**: For installation instructions, see [Get Docker](https://docs.docker.com/get-docker/).

> [!NOTE]
> If you already have an AWS account and profile configured locally, ensure that the AdministratorAccess managed policy is added to your configured AWS profile.

### Authentication and access control

To develop Lambda functions locally, you need AWS credentials to securely access and manage AWS resources on your behalf, just like they would in the cloud.

The AWS Toolkit for Visual Studio Code supports the following authentication methods:
- IAM user long-term credentials
- Temporary credentials from assumed roles
- Identity federation
- AWS account root user credentials (not recommended)

This section guides you through obtaining and configuring these credentials using IAM user long-term credentials.

#### Get IAM Credentials

If you already have an IAM user with access keys, have both the access key ID and secret access key ready for the next section. If you don't have these keys, follow these steps to create them:

> [!NOTE]
> You must use both the access key ID and secret access key together to authenticate your requests.

To create an IAM user and access keys:

1. Open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/)

1. In the navigation pane, choose **Users**.

1. Choose **Create user**.

1. For **User name**, enter a name and choose **Next**.

1. Under **Set permissions**, choose **Attach policies directly**.

1. Select **AdministratorAccess** and choose **Next**.

1. Choose **Create user**.

1. In the success banner, choose **View user**.

1. Choose **Create access key**.

1. For **Use case**, select **Local code**.

1. Select the confirmation check box and choose **Next**.

1. (Optional) Enter a description tag value.

1. Choose **Create access key**.

1. Copy your access key and secret access key immediately. **You won't be able to access the secret access key again after you leave this page.**

> [!IMPORTANT]
> Never share your secret key or commit it to source control. Store these keys securely and delete them when no longer needed.

> [!NOTE]
> For more information, see [Create an IAM user in your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html) and [Manage access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) in the *IAM User Guide*.

#### Configure AWS credentials using the AWS Toolkit

The following table summarizes the credential setup process you complete in the following procedure.

| What to do | Why? |
| --- | --- |
| Open Sign In panel | Start authentication |
| Use Command Palette, search for AWS Add a New Connection | Access the sign-in UI |
| Choose IAM Credential | Use your access keys for programmatic access |
| Enter profile name, access key, secret key | Provide credentials for connection |
| See AWS Explorer update | Confirm you're connected |

Complete the following steps to authenticate to your AWS account:

> [!NOTE]
> The following steps apply to Visual Studio Code, Kiro, and Cursor. Because Kiro and Cursor are built on Visual Studio Code, the authentication flow is the same across all three IDEs.

1. Open the Sign In panel in your IDE:

   To start the authentication process, select the AWS icon in the left navigation pane or open the Command Palette (Cmd\+Shift\+P on Mac or Ctrl\+Shift\+P on Windows/Linux) and search for and select **AWS Add a New Connection**.

1. In the sign in panel, choose **IAM Credentials** and select **Continue**.

> [!NOTE]
> To proceed, you need to allow AWS IDE Extensions to access your data.

1. Enter your profile name, access key ID, and secret access key, then select **Continue**.

1. Verify the connection by checking the AWS Explorer in your IDE for your AWS services and resources.

For information on setting up authentication with long-term credentials, see [Using long-term credentials to authenticate AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/access-iam-users.html).

For information about configuring authentication, see [AWS IAM credentials](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/iam-credentials.html) in the AWS Toolkit for Visual Studio Code User Guide.

### Moving from console to local development

> [!NOTE]
> If you've made changes in the console, make sure you don't have any undeployed changes before transitioning to local development.

To move a Lambda function from the Lambda console to a local IDE, complete the following steps:

1. Open the [Lambda console](https://console.aws.amazon.com/lambda).

1. Choose the name of your function.

1. Select the **Code source** tab.

1. Open your function in your IDE of choice by choosing the dropdown arrow next to the button. The supported options are **Open in Visual Studio Code**, **Open in Kiro**, and **Open in Cursor**.

> [!NOTE]
> Your IDE selection is persisted. Once you choose an IDE, subsequent visits show that IDE as the primary button.

1. When prompted, allow your browser to open the selected IDE.

When you open your function in your IDE, Lambda creates a local project with your function code in a temporary location that's designed for quick testing and deployment. This includes the function code, dependencies, and a basic project structure that you can use for local development.

> [!NOTE]
> The Open in IDE button requires AWS Toolkit version **3.69.0** or later. If you have an earlier version of the AWS Toolkit installed, you may see a `Cannot open the handler` message. To resolve this, update your AWS Toolkit to the latest version.

For details on using AWS in your IDE, see the *[AWS Toolkit for Visual Studio Code User Guide](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/welcome.html)*.

### Working with functions locally

After opening your function in your preferred IDE, follow these steps to access and manage your functions. For the example below we have used Visual Studio Code.

1. Select the AWS icon in the sidebar to open the AWS Explorer:

1. In the AWS Explorer, select the region with your Lambda function:

1. Under your selected region, expand the Lambda section to view and manage your functions:

With your function opened in your IDE, you can:
- Edit function code with full language support and code completion.
- Use the [LocalStack integration](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/lambda-localstack.html) to test Lambda functions that make API calls to other AWS services during execution, such as reading from DynamoDB tables or writing to Amazon S3 buckets. LocalStack is a cloud service emulator that provides a complete local development environment for testing service integrations. You can also [use AWS SAM CLI to test your function in a local container](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-invoke.html). If your function makes API calls to other AWS services, those calls will reach real AWS resources, not emulated ones.
- Debug your function with breakpoints and variable inspection. For more information, see [Running and debugging Lambda functions directly from code](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/debug-direct.html) in the *AWS Toolkit for Visual Studio Code User Guide*.
- Deploy your updated function back to AWS using the cloud icon.
- Install and manage dependencies for your function.

### Convert your function to an AWS SAM template and use IaC tools

In all supported IDEs (Visual Studio Code, Kiro, and Cursor), you can convert your Lambda function to an AWS SAM template by choosing the **Convert to AWS SAM Application** icon next to your Lambda function. You are prompted to select an AWS SAM project location. Once selected, your Lambda function is converted to a `template.yaml` file that is saved in your new AWS SAM project.

With your function converted to an AWS SAM template, you can:
- Control the versioning of your infrastructure
- Automate deployments
- Remotely debug functions
- Add additional AWS resources to your application
- Maintain consistent environments across your development lifecycle
- Use Infrastructure Composer to visually edit your AWS SAM template

For more information on using IaC tools, refer to the following guides:
- [The AWS Serverless Application Model Developer Guide](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam.html)
- [The AWS Cloud Development Kit (AWS CDK) Developer Guide](https://docs.aws.amazon.com/cdk/v2/guide/home.html)
- [The Infrastructure Composer Developer Guide](https://docs.aws.amazon.com/application-composer/latest/dg/what-is-composer.html)
- [The AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)

These tools provide additional capabilities for defining, testing, and deploying your serverless applications.

### Next steps

To learn more about working with Lambda functions in Visual Studio Code, see the following resources:
- [Working with AWS Lambda functions](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/building-lambda.html) in the AWS Toolkit for Visual Studio Code User Guide
- [Working with serverless applications](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/serverless-apps.html) in the AWS Toolkit for Visual Studio Code User Guide
- [Infrastructure as code](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac.html) in the Lambda Developer Guide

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

- Source: https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-getting-started.html (retrieved 2026-12-02): the AWS SAM template that the Lambda console generates for a function, the template the "Convert your function to an AWS SAM template" section of this page leads to.
- The prerequisites note asks that the `AdministratorAccess` managed policy is added to the configured AWS profile, as in the source; it is intentionally broad and should be replaced by a narrower policy where possible.
- The source illustrates the AWS Toolkit steps with screenshots; the images are not reproduced here.
- Docker is covered by the `docker` skill; this page only lists it as an optional prerequisite for local testing.

## Related

- [development-tools](./README.md)
- [tools-to-develop-deploy-manage](./tools-to-develop-deploy-manage.md)
- [deploying-github-actions](./deploying-github-actions.md)
- [foundation-iac-getting-started](./foundation-iac-getting-started.md)
- [lambda-cdk-tutorial](./lambda-cdk-tutorial.md)
- [powertools-for-lambda](./powertools-for-lambda.md)
- [workflow-event-management](./workflow-event-management.md)
- [testing-guide](./testing-guide.md)
