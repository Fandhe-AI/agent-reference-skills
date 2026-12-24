---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli.html
---

# AWS SAM CLI

## Signature / Usage

AWS Serverless Application Model Command Line Interface (AWS SAM CLI) is a command-line tool for local development and testing of serverless applications. The AWS SAM CLI allows you to build, transform, deploy, debug, package, initialize, and sync your serverless applications locally before deploying to the cloud.

AWS SAM CLI works with serverless applications that are defined using different frameworks and infrastructure as code (IaC) tools, with varying levels of support:
- **AWS SAM templates** – Provides native support with the full feature set, including local testing, debugging, packaging, and deployment capabilities.
- **AWS CDK applications** – Supports local testing of Lambda Event Functions after you synthesize the AWS CDK application to CloudFormation templates using the cdk synth command.
- **CloudFormation templates** – Offers direct compatibility because AWS SAM extends CloudFormation, supporting serverless resources that are defined in standard CloudFormation templates.
- **Terraform applications** – Provides limited support for building and local testing of Lambda functions. Requires you to generate AWS SAM template artifacts that represent your Terraform-defined Lambda functions.

For the most comprehensive feature support and streamlined developer experience, we recommend using native AWS SAM templates.

### How AWS SAM CLI commands are documented

AWS SAM CLI commands are documented using the following format:
- **Prompt** – The Linux prompt is documented by default and is displayed as (`$ `). For commands that are Windows specific, (`> `) is used as the prompt. Do not include the prompt when you type commands.
- **Directory** – When commands must be executed from a specific directory, the directory name is shown before the prompt symbol.
- **User input** – Command text that you enter at the command line is formatted as **user input**.
- **Replaceable text** – Variable text, such as file names and parameters are formatted as *replaceable text*. In multiple-line commands or commands where specific keyboard input is required, keyboard input can also be shown as replaceable text. For example, *ENTER*.
- **Output** – Output returned as a response to the command is formatted as `computer output`.

The following `sam deploy` command and output is an example:

Adapted (not in the official docs): the source Markdown twin wraps 10 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam deploy --guided --template template.yaml

Configuring SAM deploy
======================

    Looking for config file [samconfig.toml] :  Found
    Reading default arguments  :  Success

    Setting default arguments for 'sam deploy'
    =========================================
    Stack Name [sam-app]: ENTER
    AWS Region [us-west-2]: ENTER
    #Shows you resources changes to be deployed and require a 'Y' to initiate deploy
    Confirm changes before deploy [y/N]: ENTER
    #SAM needs permission to be able to create roles to connect to the resources in your template
    Allow SAM CLI IAM role creation [Y/n]: ENTER
    #Preserves the state of previously provisioned resources when an operation fails
    Disable rollback [y/N]: ENTER
    HelloWorldFunction may not have authorization defined, Is this okay? [y/N]: y
    Save arguments to configuration file [Y/n]: ENTER
    SAM configuration file [samconfig.toml]: ENTER
    SAM configuration environment [default]: ENTER
```

1. `sam deploy --guided --template template.yaml` is the command you enter at the command line.

1. **sam deploy --guided --template** should be provided as is.

1. *template.yaml* can be replaced with your specific file name.

1. The output starts at `Configuring SAM deploy`.

1. In the output, *ENTER* and *y* indicate replaceable values that you provide.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; the **Topics** link lists are omitted; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; the replaceable text outside the code blocks, which the source Markdown twin marks with double curly braces, is written in italics; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 10 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- `ENTER` and `y` in the example interaction and the text below it are values that you provide, and `template.yaml` is a file name that you replace.

## Related

- [README](./README.md)
- [Configuring the AWS SAM CLI](./using-sam-cli-configure.md)
- [AWS SAM CLI core commands](./using-sam-cli-corecommands.md)
- [Local testing with AWS SAM CLI](./using-sam-cli-local-testing.md)
