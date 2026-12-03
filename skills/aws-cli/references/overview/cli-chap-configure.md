---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html
---

# Configuring settings for the AWS CLI

## Signature / Usage

This section explains how to configure the settings that the AWS Command Line Interface (AWS CLI) uses to interact with AWS. These include the following:
- **Credentials** identify who is calling the API. Access credentials are used to encrypt the request to the AWS servers to confirm your identity and retrieve associated permissions policies. These permissions determine the actions you can perform. For information on setting up your credentials, see [Authentication and access credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html).
- **Other configuration details** to tell the AWS CLI how to process requests, such as the default output format and the default AWS Region.

> [!NOTE]
> AWS requires that all incoming requests are cryptographically signed. The AWS CLI does this for you. The "signature" includes a date/time stamp. Therefore, you must ensure that your computer's date and time are set correctly. If you don't, and the date/time in the signature is too far off of the date/time recognized by the AWS service, AWS rejects the request.

### Configuration and credentials precedence

Credentials and configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. Certain locations take precedence over others. The AWS CLI credentials and configuration settings take precedence in the following order:

1. **[Command line options](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html)** – Overrides settings in any other location, such as the `--region`, `--output`, and `--profile` parameters.

1. **[Environment variables](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.html)** – You can store values in your system's environment variables.

1. **[Assume role](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.html)** – Assume the permissions of an IAM role through configuration or the [`assume-role`](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role.html) command.

1. **[Assume role with web identity](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.html)** – Assume the permissions of an IAM role using web identity through configuration or the [`assume-role-with-web-identity`](https://docs.aws.amazon.com/cli/latest/reference/sts/assume-role-with-web-identity.html) command.

1. **[AWS IAM Identity Center](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html)** – The IAM Identity Center configuration settings stored in the `config` file are updated when you run the `aws configure sso` command. Credentials are then authenticated when you run the `aws sso login` command. The `config` file is located at `~/.aws/config` on Linux or macOS, or at `C:\Users\{{USERNAME}}\.aws\config` on Windows. 

1. **[Credentials file](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html)** – The `credentials` and `config` file are updated when you run the command `aws configure`. The `credentials` file is located at `~/.aws/credentials` on Linux or macOS, or at `C:\Users\{{USERNAME}}\.aws\credentials` on Windows.

1. **[Custom process](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sourcing-external.html)** – Get your credentials from an external source.

1. **[Configuration file](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html)** – The `credentials` and `config` file are updated when you run the command `aws configure`. The `config` file is located at `~/.aws/config` on Linux or macOS, or at `C:\Users\{{USERNAME}}\.aws\config` on Windows.

1. **[Container credentials](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html)** – You can associate an IAM role with each of your Amazon Elastic Container Service (Amazon ECS) task definitions. Temporary credentials for that role are then available to that task's containers. For more information, see [IAM Roles for Tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the *Amazon Elastic Container Service Developer Guide*.

1. **[Amazon EC2 instance profile credentials](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html)** – You can associate an IAM role with each of your Amazon Elastic Compute Cloud (Amazon EC2) instances. Temporary credentials for that role are then available to code running in the instance. The credentials are delivered through the Amazon EC2 metadata service. For more information, see [IAM Roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) in the *Amazon EC2 User Guide* and [Using Instance Profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) in the *IAM User Guide*.

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.html

Adapted (not in the official docs): `--profile user1` is added to every `aws configure set` command in this example; the source omits it, so the commands would overwrite the `default` profile instead of configuring `user1`.

```
$ aws configure set role_arn {{arn:aws:iam::123456789012:role/defaultrole}} --profile user1
$ aws configure set source_profile {{default}} --profile user1
$ aws configure set role_session_name {{session_user1}} --profile user1
$ aws configure set region {{us-west-2}} --profile user1
$ aws configure set output {{json}} --profile user1
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.html (retrieved 2026-12-02): the source page has no code; this example from "Setting up the AWS CLI" shows `aws configure set` writing the profile settings (role, Region, output format) that this page describes.
- Adapted (not in the official docs): the role-profile example adds `--profile user1` to each `aws configure set` command. Without it the commands write to the `default` profile, change the identity used by later commands without `--profile`, and can make `source_profile` refer to itself.

## Related

- [overview](./README.md)
- [Getting started with the AWS CLI](./cli-chap-getting-started.md)
- [Authentication and access credentials for the AWS CLI](./cli-chap-authentication.md)
