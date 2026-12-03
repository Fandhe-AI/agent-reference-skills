---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html
---

# Getting started with the AWS CLI

## Signature / Usage

This chapter provides steps to get started with version 2 of the AWS Command Line Interface (AWS CLI) and provides links to the relevant instructions. 

1. **[Complete all prerequisites](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-prereqs.html)** - To access AWS services with the AWS CLI, you need at minimum an AWS account and IAM credentials. To increase the security of your AWS account, we recommend that you do not use your root account credentials. You should create a user with least privilege to provide access credentials to the tasks you'll be running in AWS. 

1. Install or gain access to the AWS CLI using one of the following methods:
   - **(Recommended)** [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html).
   - [Installing past releases of the AWS CLI version 2](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-version.html). Installing a specific version is primarily used if your team aligns their tools to a specific version.
   - [Building and installing the AWS CLI from source](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-source-install.html). Building the AWS CLI from GitHub source is a more in-depth method that is primarily used by customers who work on platforms that we do not directly support with our pre-built installers.
   - [Running the official Amazon ECR Public or Docker images for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-docker.html).
   - Access the AWS CLI version 2 in the AWS console from your browser using AWS CloudShell. For more information, see the [AWS CloudShell User Guide](https://docs.aws.amazon.com/cloudshell/latest/userguide/).

1. **(Optional)** Install AWS Credential Daemon to store your credentials in a protected local daemon instead of in plaintext files. For more information, see [Installing AWS Credential Daemon](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-credsd-install.html). To use the daemon with the AWS CLI and AWS SDKs through a credential process, see [Using AWS Credential Daemon with the AWS CLI and AWS SDKs](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-credsd-credential-process.html).

1. [After you have access to the AWS CLI, configure your AWS CLI with your IAM credentials for first time use](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.html).

**Troubleshooting installer or configure errors**  
If you have issues after installing, uninstalling, or configuring the AWS CLI, see [Troubleshooting errors for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-troubleshooting.html) for troubleshooting steps.

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html

```
$ aws --version
aws-cli/2.27.41 Python/3.11.6 Linux/5.10.205-195.807.amzn2.x86_64 botocore/1.18.6
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html (retrieved 2026-12-02): the source page has no code; the version check is the first thing to run after the installation steps this chapter links to.

## Related

- [overview](./README.md)
- [What is the AWS Command Line Interface?](./cli-chap-welcome.md)
- [Configuring settings for the AWS CLI](./cli-chap-configure.md)
