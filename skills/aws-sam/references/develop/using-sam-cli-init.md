---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-init.html
---

# Create your application in AWS SAM

## Signature / Usage

After completing [Getting started](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started.html) and reading [How to use AWS Serverless Application Model (AWS SAM)](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/chapter-using-sam.html), you will be ready to create an AWS SAM project in your developer environment. Your AWS SAM project will serve as the starting point for writing your serverless application. For a list of AWS SAM CLI `sam init` command options, see [sam init](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-init.html).

The AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam init` command provides options to initialize a new serverless application that consists of:
- An AWS SAM template to define your infrastructure code.
- A folder structure that organizes your application.
- Configuration for your AWS Lambda Event Functions.

To create an AWS SAM project, refer to the topics in this sections.

> [!IMPORTANT]
> Custom templates can include hooks that run code on your machine while `sam init` creates the project. Get custom templates only from authors that you trust.

> [!NOTE]
> `sam init` includes project templates for durable functions in supported runtimes (TypeScript, Python, Java). These templates provide starter code and configuration for building stateful serverless applications.

### Initialize a new serverless application

**To initialize a new serverless application using the AWS SAM CLI**

1. `cd` to a starting directory.

1. Run the following at the command line:

   ```
   $ sam init
   ```

1. The AWS SAM CLI will guide you through an interactive flow to create a new serverless application.

   > [!NOTE]
   > As detailed in [Tutorial: Deploy a Hello World application with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html), this command initializes your serverless application, creating your project directory. This directory will contain several files and folders. The most important file is `template.yaml`. This is your AWS SAM template. Your version of python must match the version of python listed in the `template.yaml` file that the **sam init** command created.

#### Choose a starting template

A *template* consists of the following:

1. An AWS SAM template for your infrastructure code.

1. A starting project directory that organizes your project files. For example, this may include:

   1. A structure for your Lambda function code and their dependencies.

   1. An `events` folder that contains test events for local testing.

   1. A `tests` folder to support unit testing.

   1. A `samconfig.toml` file to configure project settings.

   1. A `ReadMe` file and other basic starting project files.

   The following is an example of a starting project directory:

   ```
   sam-app
   ├── README.md
   ├── __init__.py
   ├── events
   │   └── event.json
   ├── hello_world
   │   ├── __init__.py
   │   ├── app.py
   │   └── requirements.txt
   ├── samconfig.toml
   ├── template.yaml
   └── tests
       ├── __init__.py
       ├── integration
       │   ├── __init__.py
       │   └── test_api_gateway.py
       ├── requirements.txt
       └── unit
           ├── __init__.py
           └── test_handler.py
   ```

You can select from a list of available *AWS Quick Start Templates* or provide your own *Custom Template Location*.

**To choose an AWS Quick Start Template**

1. When prompted, select **AWS Quick Start Templates**.

1. Select an AWS Quick Start template to begin with. The following is an example:

   Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   Which template source would you like to use?
       1 - AWS Quick Start Templates
       2 - Custom Template Location
   Choice: 1

   Choose an AWS Quick Start application template
       1 - Hello World Example
       2 - Multi-step workflow
       3 - Serverless API
       4 - Scheduled task
       5 - Standalone function
       6 - Data processing
       7 - Hello World Example With Powertools
       8 - Infrastructure event management
       9 - Serverless Connector Hello World Example
       10 - Multi-step workflow with Connectors
       11 - Lambda EFS example
       12 - DynamoDB Example
       13 - Machine Learning
   Template: 4
   ```

**To choose your own custom template location**

1. When prompted, select the **Custom Template Location**.

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   Which template source would you like to use?
       1 - AWS Quick Start Templates
       2 - Custom Template Location
   Choice: 2
   ```

1. The AWS SAM CLI will prompt you to provide a template location.

   ```
   Template location (git, mercurial, http(s), zip, path):
   ```

   Provide any of the following locations to your template .zip file archive:
   - **GitHub repository** – The path to the .zip file in your GitHub repository. The file must be in the root of your repository.
   - **Mercurial repository** – The path to the .zip file in your Mercurial repository. The file must be in the root of your repository.
   - **.zip path** – An HTTPS or local path to your .zip file.

1. The AWS SAM CLI will initialize your serverless application using your custom template.

#### Choose a runtime

When you choose an *AWS Quick Start Template*, the AWS SAM CLI prompts you to select a runtime for your Lambda functions. The list of options displayed by the AWS SAM CLI are the runtimes supported natively by Lambda.
- The [runtime](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-concepts.html#gettingstarted-concepts-runtime) provides a language-specific environment that runs in an execution environment.
- When deployed to the AWS Cloud, the Lambda service invokes your function in an [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html).

You can use any other programming language with a custom runtime. To do this, you need to manually create your starting application structure. You can then use `sam init` to quickly initialize your application by configuring a custom template location.

From your selection, the AWS SAM CLI creates the starting directory for your Lambda function code and dependencies.

If Lambda supports multiple dependency managers for your runtime, you will be prompted to choose your preferred dependency manager.

#### Choose a package type

When you choose an *AWS Quick Start Template* and a *runtime*, the AWS SAM CLI prompts you to select a *package type*. The package type determines how your Lambda functions are deployed to use with the Lambda service. The two supported package types are:

1. **Container image** – Contains the base operating system, the runtime, Lambda extensions, your application code, and its dependencies.

1. **.zip file archive** – Contains your application code and its dependencies.

To learn more about deployment package types, see [Lambda deployment packages](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-package.html) in the *AWS Lambda Developer Guide*.

The following is an example directory structure of an application with a Lambda function packaged as a container image. The AWS SAM CLI downloads the image and creates a `Dockerfile` in the function's directory to specify the image.

```
sam-app
├── README.md
├── __init__.py
├── events
│   └── event.json
├── hello_world
│   ├── Dockerfile
│   ├── __init__.py
│   ├── app.py
│   └── requirements.txt
├── samconfig.toml
├── template.yaml
└── tests
    ├── __init__.py
    └── unit
        ├── __init__.py
        └── test_handler.py
```

The following is an example directory structure of an application with a function packaged as a .zip file archive.

```
sam-app
├── README.md
├── __init__.py
├── events
│   └── event.json
├── hello_world
│   ├── __init__.py
│   ├── app.py
│   └── requirements.txt
├── samconfig.toml
├── template.yaml
└── tests
    ├── __init__.py
    ├── integration
    │   ├── __init__.py
    │   └── test_api_gateway.py
    ├── requirements.txt
    └── unit
        ├── __init__.py
        └── test_handler.py
```

#### Configure AWS X-Ray tracing

You can choose to activate AWS X-Ray tracing. To learn more, see [What is AWS X-Ray?](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html) in the *AWS X-Ray Developer Guide*.

If you activate, the AWS SAM CLI configures your AWS SAM template. The following is an example:

```yaml
Globals:
  Function:
    ...
    Tracing: Active
  Api:
    TracingEnabled: True
```

#### Configure monitoring with Amazon CloudWatch Application Insights

You can choose to activate monitoring using Amazon CloudWatch Application Insights. To learn more, see [Amazon CloudWatch Application Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-application-insights.html) in the *Amazon CloudWatch User Guide*.

If you activate, the AWS SAM CLI configures your AWS SAM template. The following is an example:

```yaml
Resources:
  ApplicationResourceGroup:
    Type: AWS::ResourceGroups::Group
    Properties:
      Name:
        Fn::Join:
        - ''
        - - ApplicationInsights-SAM-
          - Ref: AWS::StackName
      ResourceQuery:
        Type: CLOUDFORMATION_STACK_1_0
  ApplicationInsightsMonitoring:
    Type: AWS::ApplicationInsights::Application
    Properties:
      ResourceGroupName:
        Fn::Join:
        - ''
        - - ApplicationInsights-SAM-
          - Ref: AWS::StackName
      AutoConfigurationEnabled: 'true'
    DependsOn: ApplicationResourceGroup
```

#### Name your application

Provide a name for your application. The AWS SAM CLI creates a top-level folder for your application using this name.

### Options for sam init

The following are some of the main options you can use with the `sam init` command. For a list of all options, see [sam init](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-init.html).

#### Initialize an application using a custom template location

Use the `--location` option and provide a supported custom template location. The following is an example:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam init --location https://github.com/aws-samples/sessions-with-aws-sam/raw/master/starter-templates/web-app.zip
```

#### Initialize an application without the interactive flow

Use the `--no-interactive` option and provide your configuration choices at the command line to skip the interactive flow.

### Troubleshooting

To troubleshoot the AWS SAM CLI, see [AWS SAM CLI troubleshooting](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-troubleshooting.html).

### Examples

#### Initialize a new serverless application using the Hello World AWS Starter Template

For this example, see [Step 1: Initialize the sample Hello World application](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-getting-started-hello-world.html#serverless-getting-started-hello-world-init) in *Tutorial: Deploying a Hello World application*.

#### Initialize a new serverless application with a custom template location

The following are examples of providing a GitHub location to your custom template:

Adapted (not in the official docs): the source Markdown twin wraps 3 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept. The `git+sh` scheme is written as `git+ssh`.

```
$ sam init --location gh:aws-samples/cookiecutter-aws-sam-python
$ sam init --location git+ssh://git@github.com/aws-samples/cookiecutter-aws-sam-python.git
$ sam init --location hg+ssh://hg@bitbucket.org/repo/template-name
```

The following is an example of a local file path:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam init --location /path/to/template.zip
```

The following is an example of a path reachable by HTTPS:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam init --location https://github.com/aws-samples/sessions-with-aws-sam/raw/master/starter-templates/web-app.zip
```

### Learn more

To learn more about using the `sam init` command, see the following:
- **[Learning AWS SAM: sam init](https://www.youtube.com/watch?v=9m3R-leD5Xo)** – Serverless Land "Learning AWS SAM" series on YouTube.
- **[Structuring serverless applications for use with the AWS SAM CLI (Sessions with SAM S2E7)](https://www.youtube.com/watch?v=k9IRdgze9fQ)** – Sessions with AWS SAM series on YouTube.

### Next steps

Now that you have created your AWS SAM project, you are ready to start authoring your application. See [Define your infrastructure with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-authoring.html) for detailed instructions on the tasks you need to complete to do this.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-init.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-init.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; trailing spaces in the code are removed; a space just inside emphasized text is removed; apart from the omission below, the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 9 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Adapted from the official docs: the source writes `git+sh://git@github.com/...`; the help text of `sam init` in the AWS SAM CLI source (https://github.com/aws/aws-sam-cli/blob/v1.176.0/samcli/commands/init/core/command.py, retrieved 2026-12-24) writes `git+ssh://git@github.com/aws-samples/cookiecutter-aws-sam-python.git`.
- In the example interactions, the values after a prompt are typed answers; the source marks them with double curly braces.
- Omitted: the example of the `--no-interactive` option, because it sets `--runtime go1.x`, which is not in the list of values of `--runtime` in https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-init.html (retrieved 2026-12-24).

## Related

- [README](./README.md)
- [Define your infrastructure with AWS SAM](./serverless-authoring.md)
- [Define application resources in your AWS SAM template](./authoring-define-resources.md)
- [How to use AWS Serverless Application Model (AWS SAM)](../overview/chapter-using-sam.md)
- [Tutorial: Deploy a Hello World application with AWS SAM](../getting-started/serverless-getting-started-hello-world.md)
