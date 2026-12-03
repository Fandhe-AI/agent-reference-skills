---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reset-root-password.html
---

# Reset a lost or forgotten root user password

## Signature / Usage

When you first created your AWS account, you provided an email address and password. These are your AWS account root user credentials. If you forget your root user password, you can reset the password from the AWS Management Console.

AWS accounts managed using AWS Organizations might have [centralized root access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) enabled for member accounts. These member accounts do not have root user credentials, can't sign in as a root user, and are prevented from recovering the root user password. Contact your administrator if you need to perform a task that requires root user credentials.

> [!IMPORTANT]
> **Having trouble signing in to AWS?** Make sure that you're on the correct [AWS sign-in page](https://docs.aws.amazon.com/signin/latest/userguide/console-sign-in-tutorials.html) for your type of user. If you are the AWS account root user (account owner), you can sign in to AWS using the credentials that you set up when you created the AWS account. If you are an IAM user, your account administrator can give you the credentials that you can use to sign in to AWS. If you need to request support, do not use the feedback link on this page, as the form is received by the AWS Documentation team, not Support. Instead, on the [Contact Us](https://aws.amazon.com/contact-us/) page choose **Still unable to log into your AWS account** and then choose one of the available support options.

**To reset your root user password**

1. Open the [AWS Management Console](https://console.aws.amazon.com/) and sign in using your root user credentials.

   For instructions, see [Sign in to the AWS Management Console as the root user](https://docs.aws.amazon.com/signin/latest/userguide/introduction-to-root-user-sign-in-tutorial.html) in the *AWS Sign-In User Guide*.

   > [!NOTE]
   > If you are signed in to the [AWS Management Console](https://console.aws.amazon.com/) with *IAM user* credentials, then you must sign out before you can reset the root user password. If you see the account-specific IAM user sign-in page, choose **Sign-in using root account credentials** near the bottom of the page. If necessary, provide your account email address and choose **Next** to access the **Root user sign in** page.

1. Choose **Forgot your password?**.

   > [!NOTE]
   > If you are an IAM user, this option is not available. The **Forgot your password?** option is only available for the root user account. IAM users must ask their administrator to reset a forgotten password. For more information, see [I forgot my IAM user password for my AWS account](https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-issues.html#troubleshoot-forgot-iam-password). If you sign in through the AWS access portal, see [Resetting your IAM Identity Center user password](https://docs.aws.amazon.com/singlesignon/latest/userguide/resetpassword-accessportal.html).

1. Provide the email address that is associated with the account. Then provide the CAPTCHA text and choose **Continue**.

1. Check the email that is associated with your AWS account for a message from Amazon Web Services. The email will come from an address ending in `@verify.signin.aws`. Follow the directions in the email. If you don't see the email in your account, check your spam folder. If you no longer have access to the email, see [I don't have access to the email for my AWS account](https://docs.aws.amazon.com/signin/latest/userguide/console-sign-in-troubleshooting.html#credentials-not-working-console) in the *AWS Sign-In User Guide*.

Adapted (not in the official docs): the example below uses the `IAMCreateRootUserPassword` task policy, which the centralized root access page lists for the Allow password recovery task, instead of the `IAMDeleteRootUserCredentials` policy used in that page's example (which deletes root credentials). It applies to member accounts under centralized root access.

   ```bash
   aws sts assume-root \
     --target-principal {{111122223333}} \
     --task-policy-arn arn={{arn:aws:iam::aws:policy/root-task/IAMCreateRootUserPassword}} \
     --duration-seconds {{900}}
   ```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reset-root-password.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reset-root-password.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet adapted from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html (retrieved 2026-12-02): the source page has no code; the borrowed command launches a centralized-root-access session scoped by `task-policy-arn`, and the donor page lists `IAMCreateRootUserPassword` for the Allow password recovery task for member-account root user credentials. The donor example's `IAMDeleteRootUserCredentials` policy was replaced because it deletes credentials and cannot recover a password.

## Related

- [identities](./README.md)
- [Change the password for the AWS account root user](./root-user-password.md)
- [Create access keys for the root user](./id-root-user-manage-add-key.md)
