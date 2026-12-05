---
source: https://docs.aws.amazon.com/signin/latest/userguide/iam-id-center-sign-in-tutorial.html
---

# Sign in to your AWS access portal

## Signature / Usage

A user in IAM Identity Center is a member of AWS Organizations. A user in IAM Identity Center can access multiple AWS accounts and business applications by signing in to your AWS access portal with a specific sign-in URL. For more information about the specific sign-in URL, see [AWS access portal](https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html#access-portal-url).

This sign-in method is only supported for accounts created with Sign up for AWS (advanced). For more information, see [Compare sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html).

Before you sign in to an AWS account as a user in IAM Identity Center, gather the following required information.
- Corporate user name
- Corporate password
- Specific sign-in URL

> [!NOTE]
> After you sign in, your AWS access portal session is valid for 8 hours by default (the administrator can change this from 15 minutes to 90 days). You are required to sign in again when the portal session ends.

### To sign in to your AWS access portal

1. In your browser window, paste in the sign-in URL that you were provided through email, such as `https://{{your_subdomain}}.awsapps.com/start` or the dual-stack URL format `https://{{[IAM Identity Center instance ID]}}.portal.{{[Region]}}.app.aws`. Then, press **Enter**.

1. Sign in using your corporate credentials (like a user name and password).

   > [!NOTE]
   > If your administrator sent you an email one-time password (OTP) and this is your first time signing in, enter that password. After you're signed in, you must create a new password for future sign-ins.

1. If you are asked for a verification code, check your email for it. Then copy and paste the code into the sign-in page.

   > [!NOTE]
   > Verification codes are typically sent through email, but the delivery method might vary. If haven't received one in your email, check with your administrator for details about your verification code.

1. If MFA is enabled for your user in IAM Identity Center, you then authenticate using it.

1. After authentication, you can access any AWS account and application that appears in the portal.

   1. To sign in to the AWS Management Console choose the **Accounts** tab and select the individual account to manage.

      The role for your user is displayed. Choose the role name for the account to open the AWS Management Console. Choose **Access keys** to get credentials for command line or programmatic access.

   1. Choose the **Applications** tab to display available applications and choose the icon of the application that you want to access.

Signing in as an user in IAM Identity Center provides you credentials to access resources for a set duration of time, called a session. By default, a user can be signed into the AWS access portal for 8 hours (the user interactive session). The IAM Identity Center Administrator can specify a different duration, from a minimum of 15 minutes to a maximum of 90 days. The role session for an AWS account that the user opens through a permission set is separate: by default 1 hour, configurable from 1 to 12 hours. After your session ends, you can sign in again.

#### Additional information

If you want more information about users in IAM Identity Center, refer to the following resources.
- For an overview of IAM Identity Center, see [What is IAM Identity Center?](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html)
- For details about your AWS access portal, see [Using the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-the-portal.html).
- For details about IAM Identity Center sessions, see [User authentications](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).
- For step-by-step directions on how to reset your IAM Identity Center user password, see [I forgot my IAM Identity Center password for my AWS account](https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-issues.html#troubleshoot-forgot-iam-identity-center-password).
- If you or your organization implement IP or domain filtering, you may need to allowlist domains to create and use your AWS access portal. IAM Identity Center supports both IPv4 and dual-stack endpoints. If your network uses IPv6, use the dual-stack endpoint domains. For details about allowlisting domains, see [Domains to add to your allow list](https://docs.aws.amazon.com/signin/latest/userguide/allowlist-domains.html).

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html

```
https://{{your_subdomain}}.awsapps.com/start
```

### Sign in to a project

> [!NOTE]
> Our new AWS experience lets you build using AWS accounts created with preconfigured defaults. If you have regulated workloads, want complete control over where your content is stored, or require advanced features right away, such as networking and security services, [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). [Compare sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html#compare-sign-up-options).

You create a project when you sign up for AWS using our new AWS experience. A project contains an AWS account where you create AWS resources, and settings for sharing with other collaborators. A project is accessible from AWS Settings or from the AWS Management Console. For more information, see [Sign up for AWS (new)](https://docs.aws.amazon.com/accounts/latest/reference/sign-in-new.html).

#### To sign in to a project

You can sign in to a project while you are already signed in to another identity in the AWS Management Console. For details, see [Signing in to multiple accounts](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/multisession.html) in the *AWS Management Console Getting Started Guide*.

1. Open the AWS Management Console at [https://console.aws.amazon.com/](https://console.aws.amazon.com/).

1. The main sign-in page appears. Choose a login type to use.

1. You'll be redirected to the login for the provider you chose.

1. If MFA is enabled, AWS requires you to confirm your identity with an authenticator. For more information, see [Using multi-factor authentication (MFA) in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).

1. If you've signed in to multiple projects, choose the project you want to access. You can always switch projects later. For more information, see [Switch between projects](https://docs.aws.amazon.com/accounts/latest/reference/switch-projects.html).

After authentication the AWS Management Console opens to the Console Home page. You can choose **Manage projects** to access AWS Settings.

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/iam-id-center-sign-in-tutorial.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/iam-id-center-sign-in-tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/signin/latest/userguide/sign-in-project.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/sign-in-project.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Sign in to a project" because the source page has no code and no page of the AWS Sign-In User Guide has an example of the project sign-in flow (the `aws login` example of command-line-sign-in.md covers root user, IAM user and IAM federation credentials, not projects). The snippet above that section is the AWS access portal URL and is not part of the project sign-in.
- Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html (retrieved 2026-12-02): borrowed because the page is related to signing in to the AWS access portal, and this snippet shows the access portal URL format; the source page has no code.
- Corrected from the official docs: the source says "8 hours. You are required to sign in again after 8 hours."; the IAM Identity Center User Guide page https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.html (retrieved 2026-12-06) states that "The default session duration for user interactive sessions is 8 hours. You can specify a different duration, from a minimum of 15 minutes to a maximum of 90 days."
- Corrected from the official docs: the source says "an AWS account for 8 hours. The IAM Identity Center Administrator can specify a different duration, from a minimum of 15 minutes to a maximum of 90 days. After your session ends, you can sign in again."; the 8-hour default and the 15-minute to 90-day range are those of the AWS access portal user interactive session (https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.html, retrieved 2026-12-06), while https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosessionduration.html (retrieved 2026-12-06) states that for a permission set "the session duration is set to 1 hour (in seconds) by default. The minimum session duration is 1 hour, and can be set to a maximum of 12 hours" (see `identity-center-aws-account-access/howtosessionduration.md`).

## Related

- [README](./README.md)
- [Determine your sign-in URL](./sign-in-urls-defined.md)
- [Domains to add to your allow list](./allowlist-domains.md)
