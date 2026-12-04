---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshooting_root-user.html
---

# Troubleshoot issues with the root user

## Signature / Usage

Use the information here to help you troubleshoot issues related to the root user of an AWS account.

> [!NOTE]
> AWS accounts managed using AWS Organizations may have [centralized root access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) enabled for member accounts. These member accounts do not have root user credentials, can't sign in as a root user, and are prevented from recovering the root user password. Contact your administrator if you need to perform a task that requires root user credentials.

### I can't perform tasks that I expect to be able to do when signed in as the account root user

Your account might be a member of an organization in AWS Organizations. Your organizational administrator may have a service control policy (SCP) to limit the permissions of your account. SCPs impact all users, including the root user. For more information, see [Service control policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_type-auth.html) in the *AWS Organizations User Guide*.

### I forgot the root user password for my AWS account

If you're a root user and you have lost or forgot the password for your AWS account, you can reset your password. You must know the email address used to create the AWS account, and you must have access to the email account. For more information, see [Reset a lost or forgotten root user password](https://docs.aws.amazon.com/IAM/latest/UserGuide/reset-root-password.html).

### I don't have access to the email for my AWS account

When you create an AWS account, you provide an email address and password. These are the credentials for the AWS account root user. If you aren't sure of the email address associated with your AWS account, search for messages sent from `@signin.aws` or `@verify.signin.aws` to any email address for your organization that might have been used to open the AWS account.

If you know the email address but no longer have access to the email, try to recover access to the email. Use one of the following options to regain access to your email:
- If you own the domain for the email address, you can restore a deleted email address. Alternatively, you can set up a catch-all for your email account. A catch-all collects all messages sent to email addresses that no longer exist in the mail server and redirects them to another email address.
- If the email address on the account is part of your corporate email system, we recommend that you contact your IT system administrators. They might be able to help you regain access to the email.

If you're still not able to sign in to your AWS account, you can find alternate support options at [Contact us](https://aws.amazon.com/contact-us/).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html

```bash
aws sts assume-root \
  --target-principal {{111122223333}} \
  --task-policy-arn arn={{arn:aws:iam::aws:policy/root-task/IAMDeleteRootUserCredentials}} \
  --duration-seconds {{900}}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshooting_root-user.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshooting_root-user.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page's Note describes centralized root access for member accounts, and the borrowed command shows a delegated administrator running a privileged root task with `sts assume-root` in that setup.

## Related

- [README](./README.md)
- [Troubleshoot access denied error messages with authorization ID](./troubleshoot-access-denied-authorization-id.md)
- [Troubleshoot IAM policies](./troubleshoot-policies.md)
