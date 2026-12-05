---
source: https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-new.html
---

# Troubleshooting our new AWS experience issues

## Signature / Usage

> [!NOTE]
> Our new AWS experience lets you build using AWS accounts created with preconfigured defaults. If you have regulated workloads, want complete control over where your content is stored, or require advanced features right away, such as networking and security services, [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). [Compare sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html#compare-sign-up-options).

This troubleshooting information is for issues related to signing in to our new AWS experience. When you use our new AWS experience, you have access to AWS Settings and project accounts. If you use IAM users, the IAM identity center, or federated identities, use [Troubleshooting AWS account sign-in issues](https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-issues.html) to troubleshoot.

### AWS is telling me choose an account to access

If AWS provides a list of accounts to access, you have multiple active sessions on your browser. This could be an AWS Builder ID session or a session with a project or AWS account. Choose the account you want to access. To prevent this from happening in the future, sign out of all active sessions when you are done accessing them.

### I receive an error that states 'It's not you, it's us' when I try to sign in

If you receive this error message when you try to sign in, there might be an issue with your local settings or email address.
- Verify the date and time settings on the device you're using to sign in. We recommend that you allow the date and time to be set automatically. If that's not available, we recommend syncing your date and time to a known [Network Time Protocol (NTP)](https://en.wikipedia.org/wiki/Network_Time_Protocol) server.
- Review your email address for formatting errors. The following issues will return an error when trying to sign in:
  - Space in an email address
  - Forward slash (`/`) in an email address
  - Two periods (`.`) in an email address
  - Two ampersands (`@`) in an email address
  - Comma (`,`) at the end of an email address
  - Bracket (`]`) at the end of an email address

### I forgot my password

If you forgot your password, you can reset it.

**To reset your forgotten password**

1. On Sign in to AWS, enter the email you used to sign in. Choose **Next**.

1. Choose **Forgot password?**.

1. For the security check, choose **Verify**. We send a link to the email address associated with your login where you can reset your password.

1. Follow the instructions in the email.

### I can't set a new password

For your security, you must follow these requirements whenever you set or change your password:
- Passwords are case-sensitive.
- Passwords must be between 8 and 64 characters in length.
- Passwords must contain at least one character from each of the following four categories:
  - Lowercase letters (a-z)
  - Uppercase letters (A-Z)
  - Numbers (0-9)
  - Non-alphanumeric characters (\~\!@\#$%^management portal\*\_-\+=`\|\\(){}[]:;"'<>,.?/)
- The last three passwords can't be reused.
- Passwords that are publicly known through a data set leaked from a third party can't be used.

### My password isn't working

If you remember your password, but it isn't working when you sign in, make sure that:
- Caps lock is off.
- You're not using an older password.

If you verify that your password is up-to-date and entered correctly, but it still doesn't work, follow the instructions in [I forgot my password](https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-new.html#forgot-password_sign_in_new) to reset your password.

### My password isn't working and I can no longer access emails sent to my sign in email address

If you can still sign in to AWS Settings, use the **Profile** page to update your email to your new email address. After you complete email verification, you are able to sign in to AWS and receive communications at your new email address.

If you used a work or college email address, and have left the company or school and can't receive any emails sent to that address, reach out to the administrator of that email system. They might be able to forward your email to a new address, grant you temporary access, or share content from your mailbox.

### I can't enable MFA

To enable MFA, add one or more MFA devices to your profile by following the steps in [Register MFA devices](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws-register-mfa-devices.html).

### I can't add an authenticator app as a MFA device

If you find that you can't add another MFA device, you may have reached the limit of MFA devices that you can register in that application. Try removing an unused MFA device or using a different authenticator app.

### I can't remove an MFA device

If you intend to disable MFA, then proceed with removing your MFA device by following the steps in [Register MFA devices](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws-register-mfa-devices.html). However, if you want to keep MFA enabled, you should add another MFA device before attempting to delete an existing MFA device.

### I get the message 'An unexpected error has occurred' when I try to register or sign in with an authenticator app

A time-based one-time password (TOTP) system, such as the one used by sign in for our new AWS experience in combination with a code-based authenticator app, relies on time synchronization between the client and the server. Ensure that the device where your authenticator app is installed is correctly synchronized to a reliable time source, or manually set the time on your device to match a reliable source, such as [NIST](https://www.time.gov/) or other local/regional equivalents.

### I get the message 'It's not you, it's us' when trying to sign in

Verify the date and time settings on the device you're using to sign in. We recommend that you set the date and time to be set automatically. If that's not available, we recommend syncing your date and time to a known Network Time Protocol (NTP) server.

### Sign out doesn't sign me out completely

The system is designed to sign out immediately, but full sign out may take up to an hour.

> [!NOTE]
> When using a login like Google or Apple, deleting active sessions will not log you out of your account.

### I'm still looking to solve my problem

You can fill out the [Support Feedback form](https://support.aws.amazon.com/#/contacts/aws-account-support/). In the **Request information** section, under **How can we help you**, include that you're using our new AWS experience. Provide as much detail as possible so that we can most efficiently address your issue.

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html

```
$ aws login
```

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-new.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-new.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html (retrieved 2026-12-02): borrowed because the page is related to starting the browser-based sign-in from the AWS CLI, and the source page has no code.

## Related

- [README](./README.md)
- [Troubleshooting AWS account sign-in issues](./troubleshooting-sign-in-issues.md)
- [Help me sign in to AWS](./sign-in-general-troubleshooting.md)
