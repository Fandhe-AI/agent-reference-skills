---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html
---

# Create an IAM user in your AWS account

## Signature / Usage

> [!IMPORTANT]
> IAM [best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html) recommend that you require human users to use federation with an identity provider to access AWS using temporary credentials instead of using IAM users with long-term credentials. We recommend that you only use IAM users for [specific use cases](https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities-iam-users.html) not supported by federated users.
> If you're using our [new AWS experience](https://docs.aws.amazon.com/accounts/latest/reference/sign-in-new.html) and want to provide human users with access to your projects or AWS Settings, you must add them to your team. In our new experience, you cannot create IAM users with console access. For more information, see [Invite team members](https://docs.aws.amazon.com/accounts/latest/reference/invite-team-members.html).

The process of creating an IAM user and enabling that user to perform tasks consists of the following steps:

1. Create the [user in the AWS Management Console, the AWS CLI](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-workloads.html), Tools for Windows PowerShell, or using an AWS API operation. If you create the user in the AWS Management Console, then steps 1–4 are handled automatically, based on your choices. If you create the IAM users programmatically, then you must perform each of those steps individually.

1. Create credentials for the user, depending on the type of access the user requires:
   - **Enable console access – *optional***: If the user needs to access the AWS Management Console, [create a password for the user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_admin-change-user.html). Disabling console access for a user prevents them from signing in to the AWS Management Console using their user name and password. It does not change their permissions or prevent them from accessing the console using an assumed role.

     > [!TIP]
     > Create only the credentials that the user needs. For example, for a user who requires access only through the AWS Management Console, do not create access keys.

1. Give the user permissions to perform the required tasks. We recommend that you put your IAM users in groups and manage permissions through policies that are attached to those groups. However, you can also grant permissions by attaching permissions policies directly to the user. If you use the console to add the user, you can copy the permissions from an existing user to the new user.

   You can also add a [permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) to limit the user’s permissions by specifying a policy that defines the maximum permissions that the user can have. Permissions boundaries don't grant any permissions.

   For instructions on creating a custom permission policy to use to either grant permissions or set a permissions boundary, see [Define custom IAM permissions with customer managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html).

1. (Optional) Add metadata to the user by attaching tags. For more information about using tags in IAM, see [Tags for AWS Identity and Access Management resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html).

1. Provide the user with the necessary sign-in information. This includes the password and the console URL for the account sign-in page where the user provides those credentials. For more information, see [How IAM users sign in to AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_sign-in.html).

1. (Optional) Configure [multi-factor authentication (MFA)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) for the user. MFA requires the user to provide a one-time-use code each time he or she signs into the AWS Management Console.

1. (Optional) Give IAM users permissions to manage their own security credentials. (By default, IAM users do not have permissions to manage their own credentials.) For more information, see [Permit IAM users to change their own passwords](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_enable-user-change.html).

   > [!NOTE]
   > If you use the console to create the user and you select **User must create a new password at next sign-in (recommended)**, the user has the required permissions.

For information about the permissions that you need in order to create a user, see [Permissions required to access IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_permissions-required.html).

For instructions on creating IAM users for specific use cases, see the following topics:
- [Create an IAM user for emergency access](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-emergency-iam-user.html)
- [Create an IAM user for workloads that can't use IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-workloads.html)

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_signin-duration.html

   Adapted (not in the official docs): `--password` is required for `create-login-profile` outside an `AssumeRoot` session, so the password is read without echo (run this line on its own and type the password at the prompt). The command creates a console login profile for an existing IAM user; it does not create the IAM user itself (use `aws iam create-user` first).

   ```bash
   read -r -s -p "Initial password: " INITIAL_PASSWORD; echo
   ```

   Adapted (not in the official docs): the command that uses `$INITIAL_PASSWORD` is a separate fence, with `--password-reset-required` added, so that pasted lines are not read as the password.

   ```bash
   aws iam create-login-profile --user-name ExampleUser --password "$INITIAL_PASSWORD" --password-reset-required --max-signin-session-duration 7776000
   unset INITIAL_PASSWORD
   ```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_create.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_signin-duration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes creating an IAM user and its credentials, and the borrowed command creates the console password (login profile) for an existing user (it does not create the IAM user itself). Adapted: `--password` (required outside an `AssumeRoot` session) and `--password-reset-required` were added to the official example, with the password read without echo.
- Adapted (not in the official docs): `--password` is required for `create-login-profile` outside an `AssumeRoot` session, so the password is read without echo (run this line on its own and type the password at the prompt). The command creates a console login profile for an existing IAM user; it does not create the IAM user itself (use `aws iam create-user` first).
- Adapted (not in the official docs): the command that uses `$INITIAL_PASSWORD` is a separate fence, with `--password-reset-required` added, so that pasted lines are not read as the password.

## Related

- [identities](./README.md)
- [MFA enabled sign-in](./console-sign-in-mfa.md)
- [View IAM users](./id-users-list.md)
