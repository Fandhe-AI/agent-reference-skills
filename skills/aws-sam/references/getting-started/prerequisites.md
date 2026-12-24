---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/prerequisites.html
---

# AWS SAM prerequisites

## Signature / Usage

Complete the following prerequisites before installing and using the AWS Serverless Application Model Command Line Interface (AWS SAM CLI).

To use the AWS SAM CLI, you need the following:
- An AWS account and AWS Identity and Access Management (IAM) credentials.
- The AWS Command Line Interface (AWS CLI) to configure AWS credentials.

### Sign up for an AWS account

To get started with AWS, you need an AWS account. There are two ways to sign up for AWS. If you want complete control over account configuration and where your content is stored, or if you have regulated workloads such as HIPAA or FedRAMP, use [Sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). If you are a new user and want to use a login you already own to sign in to AWS and create an AWS environment with preconfigured defaults in select [AWS Regions](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html), use [Sign up for AWS](https://docs.aws.amazon.com/accounts/latest/reference/sign-in-new.html).

### Step 1: Install the AWS CLI

The AWS CLI is an open source tool that enables you to interact with AWS services using commands in your command-line shell. The AWS SAM CLI requires the AWS CLI for activities such as configuring credentials. To learn more about the AWS CLI, see [What is the AWS Command Line Interface?](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html) in the *AWS Command Line Interface User Guide*.

To install the AWS CLI, see [Installing or updating the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

### Step 2: Use the AWS CLI to configure AWS credentials

To configure credentials with your console sign-in, you need AWS CLI version 2.32.0 or later. The AWS CLI signs you in through your browser and creates temporary credentials, so you don't need an access key. For more information, see [Login for AWS local development using console credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html) in the *AWS Command Line Interface User Guide*.

**To configure credentials with your console sign-in**
- At the command line, run the following AWS CLI command.

  ```
  $ aws login
  ```

**To configure credentials with IAM Identity Center**
- To configure credentials with IAM Identity Center, see [Configure your profile with the AWS configure sso wizard](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html#cli-configure-sso-configure).

We recommend that you use temporary credentials, such as console sign-in or IAM Identity Center. To configure credentials with an IAM user access key, store it in a profile with the `aws configure` command.

**To configure credentials with the AWS CLI**

1. Run the `aws configure` command from the command line.

1. Configure the following. Select each link to learn more:

   1. [Access key ID](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html#cli-configure-quickstart-creds)

   1. [Secret access key](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html#cli-configure-quickstart-creds)

   1. [AWS Region](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html#cli-configure-quickstart-region)

   1. [Output format](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-quickstart.html#cli-configure-quickstart-format)

   The following example shows sample values.

   Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept. The sample access key ID and secret access key are written as `<access-key-id>` and `<secret-access-key>` placeholders.

   ```
   $ aws configure
   AWS Access Key ID [None]: <access-key-id>
   AWS Secret Access Key [None]: <secret-access-key>
   Default region name [None]: us-west-2
   Default output format [None]: json
   ```

The AWS CLI stores this information in a *profile* (a collection of settings) named `default` in the `credentials` and `config` files. These files are located in the `.aws` file in your home directory. By default, the information in this profile is used when you run an AWS CLI command that doesn't explicitly specify a profile to use. For more information on the `credentials` file, see [Configuration and credential file settings](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html) in the *AWS Command Line Interface User Guide*.

For more information on configuring credentials, such as using an existing configuration and credentials file, see [Quick setup](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.html) in the *AWS Command Line Interface User Guide*.

### Step 3: (Optional) Install AWS Toolkit for VS Code

For developers who prefer an integrated development environment, the AWS Toolkit for VS Code provides powerful features for serverless development including visual debugging, CodeLens integration, and streamlined deployment workflows.

**Prerequisites for VS Code development**
- Visual Studio Code (version 1.73.0 or a later version) installed on your system
- YAML language support extension for VS Code

**To install the AWS Toolkit for VS Code**

1. Open Visual Studio Code

1. Open the Extensions view (Ctrl\+Shift\+X or Cmd\+Shift\+X)

1. Search for "AWS Toolkit"

1. Install the "AWS Toolkit" extension by Amazon Web Services

1. Install the "YAML" extension by Red Hat (required for SAM template CodeLens features)

**Benefits of using VS Code with AWS SAM**
- Visual debugging: Set breakpoints and step through your Lambda Event Functions locally
- CodeLens integration: Build, deploy, and invoke functions directly from your SAM template
- Integrated terminal: Access AWS SAM AWS CLI commands without leaving your editor
- Template validation: Real-time validation and IntelliSense for SAM templates

For information about configuring your AWS credentials in VS Code, see [Setting up credentials](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/setup-credentials.html) in the AWS Toolkit for VS Code User Guide.

### Next steps
- You are now ready to install the AWS SAM CLI and start using AWS SAM. To install the AWS SAM CLI, see [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).
- To set up Visual Studio Code for serverless development, see [Setting up the AWS Toolkit for VS Code](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/setting-up.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/prerequisites.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/prerequisites.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; the **Topics** link lists are omitted; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; spaces just inside link texts are removed; non-breaking spaces are written as spaces; apart from the changes noted below, the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged apart from the two sample keys below.
- Adapted from the official docs: the sample access key ID and secret access key in the `aws configure` example are written as `<access-key-id>` and `<secret-access-key>` placeholders, so that no key-shaped value is stored in this page.

## Related

- [README](./README.md)
- [Install the AWS SAM CLI](./install-sam-cli.md)
