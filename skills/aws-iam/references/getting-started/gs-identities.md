---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities.html
---

# Plan access to your AWS account

## Signature / Usage

When setting up AWS, plan how you intend people to access your AWS account and resources. A well-designed identity management solution keeps your account secure. 

### Identity sources

According to IAM best practices, we recommend that human users and workloads use temporary credentials to access your AWS resources. You grant temporary credentials through IAM roles. Both users federated into IAM and user in IAM Identity Center (either federated or created in the IAM Identity Center directory) use IAM roles to access resources.

Before you start using AWS, plan how to set up your identities by using one of the following approaches:
- Enabling IAM Identity Center with AWS Organizations and adding users in IAM Identity Center directly to the organizational directory.

  For instructions on adding users directly to the IAM Identity Center organizational directory, see [Add users](https://docs.aws.amazon.com/singlesignon/latest/userguide/addusers.html)
- Federating your existing external identity provider with either IAM Identity Center or IAM.

  For instructions on federating an external identity provider to the IAM Identity Center organizational directory, see the appropriate [Getting started tutorial](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html).

### Access management

Identify the AWS resources and services that your users need. Then define the access permissions and policies for each user, group, or role.
- If you use IAM Identity Center, an IAM identity provider, IAM roles, and permissions policies are created in each AWS account in your organization. These roles and permissions match what you specify when you assign people or groups to applications or AWS accounts.

  For more information, see [Assign user access](https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-assign-account-access-user.html) and [Set up single sign-on access to your applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/set-up-single-sign-on-access-to-applications.html).
- You can use [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html) — an IAM feature that lets you assign existing IAM roles you create and manage to IAM Identity Center users and groups. Account access manager gives you access to the full IAM role feature set. You can use it alongside permission sets or on its own.
- If you federate your identity provider directly with IAM in your AWS account, you must create a role for your users to assume. The role needs a trust policy and a permissions policy. The trust policy states who can assume the role. The permissions policy states which AWS actions and resources the role is allowed or denied access to.

  For more information, see [Identity providers and federation into AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html)

For instructions on adding an extra layer of security for sign-in, see [Use multi-factor authentication with your identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities-mfa.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": "dynamodb:*",
    "Resource": "arn:aws:dynamodb:us-east-2:123456789012:table/Books"
  }
}
```

### Use multi-factor authentication with your identities

Using multi-factor authentication (MFA) with your identities is another IAM best practice. MFA is an additional security layer that requires users to provide additional authentication factors after providing their username and password to verify their identity. It significantly enhances security by making it much harder for attackers to gain unauthorized access, even if a user's password is compromised. MFA is widely adopted as a best practice for securing access to online accounts, cloud services, and other sensitive resources. AWS supports MFA for root user, IAM users, users in IAM Identity Center, Builder ID, and federated users. For additional security, you can create policies that require MFA be configured before allowing a user to access resources or take specific actions and attach these policies to your IAM roles. IAM Identity Center comes preconfigured with MFA turned on by default so that all users in IAM Identity Center must sign in with MFA in addition to their user name and password.

> [!NOTE]
> All AWS account types (standalone, management, and members accounts) require MFA to be configured for their root user. Users must register MFA within 14 days of their first sign-in attempt to access the AWS Management Console if MFA is not already enabled.

For more information, see [Configure MFA in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/mfa-getting-started.html) and [AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the "Access management" section describes granting permissions to identities, and the borrowed policy is an example of such a permission from the page on how permissions and policies provide access management.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities-mfa.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities-mfa.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Use multi-factor authentication with your identities" (decision 2026-12-02).
- Distance: this page describes IAM identities and federation only; for GitHub Actions OIDC federation see `github-docs`, and for organization administration of other vendors see `anthropic-admin-platform` and `openai-platform-ops`.
- Caution: the policy allows every DynamoDB action (`dynamodb:*`) on one table; it is an example and must be narrowed to the required actions for real use.

## Related

- [getting-started](./README.md)
- [Deleting an account alias](./account-alias-delete.md)
- [Use cases for IAM users](./gs-identities-iam-users.md)
