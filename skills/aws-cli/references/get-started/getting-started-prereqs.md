---
source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-prereqs.html
---

# Prerequisites to use the AWS CLI version 2

## Signature / Usage

To access AWS services with the AWS CLI, you need an AWS account with IAM or IAM Identity Center credentials. When running AWS CLI commands, the AWS CLI needs to have access to those AWS credentials. To increase the security of your AWS account, we recommend that you only use short-lived credentials when using root or IAM users. You should create a user with least privilege to provide access credentials to the tasks you'll be running in AWS. For information about best practices, see [Security best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#bp-users-federation-idp) in the IAM User Guide. 

### Create an IAM or IAM Identity Center administrative account

Before you can configure the AWS CLI, you need to create an IAM or IAM Identity Center account.

**Account creation options**  

| Choose a way to manage your credentials | To | How to create an account | How to configure programmatic access to the account | 
| --- | --- | --- | --- | 
| AWS Management Console credentials | Use short-term credentials corresponding to the root user created during initial account set up, an IAM user, or a federated identity from your identity provider. | Open [https://signin.aws.amazon.com/signup?request\_type=register](https://signin.aws.amazon.com/signup?request_type=register) and follow the online instructions. | No additional steps are necessary. To sign in to the AWS CLI with your AWS account, see [Login for AWS local development using console credentials](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html) | 
| IAM Identity Center | Use short-term credentials to access AWS services. | Following the instructions in Getting started in the AWS IAM Identity Center User Guide. | Configure programmatic access by Configuring the to use in the AWS IAM Identity Center User Guide. | 
| AWS Identity and Access Management(Not recommended) | Use long-term credentials to access AWS services. | Following the instructions in Create an for emergency access in the IAM User Guide. | Configure programmatic access by Manage access keys for users in the IAM User Guide. | 

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html

```
$ aws --version
aws-cli/2.27.41 Python/3.11.6 Linux/5.10.205-195.807.amzn2.x86_64
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-prereqs.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/getting-started-prereqs.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html (retrieved 2026-12-02): the source page has no code; this is the check to run once the prerequisites are met and the AWS CLI is installed.
- Source inconsistency: the table cells under "How to configure programmatic access" and "How to create an account" lack some link texts in the source (for example "Configuring the to use"); the text is kept as written.

## Related

- [get-started](./README.md)
- [Installing or updating to the latest version of the AWS CLI](./getting-started-install.md)
