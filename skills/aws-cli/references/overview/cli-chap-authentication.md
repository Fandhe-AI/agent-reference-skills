---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html
---

# Authentication and access credentials for the AWS CLI

## Signature / Usage

You must establish how the AWS CLI authenticates with AWS when you develop with AWS services. To configure credentials for programmatic access for the AWS CLI, choose one of the following options. The options are in order of recommendation.

| Authentication type | Purpose | Instructions | 
| --- | --- | --- | 
| AWS Management Console credentials | **(Recommended)**Use short-term credentials by logging into the AWS CLI with your console credentials. Recommended if you use root, IAM users, or federation with IAM for AWS account access | [Login for AWS local development using console credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html) | 
| IAM Identity Center workforce users short-term credentials | Use short-term credentials for an IAM Identity Center workforce user.Security best practice is to use AWS Organizations with IAM Identity Center. It combines short-term credentials with a user directory, such as the built-in IAM Identity Center directory or Active Directory. | [Configuring IAM Identity Center authentication with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html) | 
| IAM user short-term credentials | Use IAM user short-term credentials, which are more secure than long-term credentials. If your credentials are compromised, there is a limited time they can be used before they expire. | [Authenticating with short-term credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-short-term.html) | 
| IAM or IAM Identity Center users on an Amazon EC2 instance.  | Use Amazon EC2 instance metadata to query for temporary credentials using the role assigned to the Amazon EC2 instance. | [Using Amazon EC2 instance metadata as credentials in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-metadata.html) | 
| Assume roles for permissions | Pair another credential method and assume a role for temporary access to AWS services your user might not have access to. | [Using an IAM role in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-role.html) | 
| IAM user long-term credentials | (Not recommended) Use long-term credentials, which have no expiration. | [Authenticating using IAM user credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-user.html) | 
| External storage of IAM or IAM Identity Center workforce users   | (Not recommended) Pair another credential method but store credential values in a location outside of the AWS CLI. This method is only as secure as the external location the credentials are stored. | [Sourcing credentials with an external process in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sourcing-external.html) | 

### Configuration and credential precedence

Credentials and configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. Certain authentication take precedence over others. The AWS CLI authentication settings take precedence in the following order:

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

```
$ aws configure
AWS Access Key ID [None]: {{AKIAIOSFODNN7EXAMPLE}}
AWS Secret Access Key [None]: {{wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY}}
Default region name [None]: {{us-west-2}}
Default output format [None]: {{json}}
$ aws configure set aws_session_token {{fcZib3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZ2luX2IQoJb3JpZVERYLONGSTRINGEXAMPLE}}
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.md; retrieved 2026-12-24; guide Document history latest entry 2025-03-20)
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-quickstart.html (retrieved 2026-12-02): the source page has no code; this example from "Setting up the AWS CLI" configures one of the credential types in the table (IAM user short-term credentials).

## Related

- [overview](./README.md)
- [Configuring settings for the AWS CLI](./cli-chap-configure.md)
- [Using the AWS CLI](./cli-chap-using.md)
- [Sealing credentials with AWS Credential Daemon](../authentication-and-access-credentials/cli-authentication-credsd.md)
