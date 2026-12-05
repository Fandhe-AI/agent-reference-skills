---
source: https://docs.aws.amazon.com/signin/latest/userguide/sign-in-project.html
---

# Sign in to a project

## Signature / Usage

> [!NOTE]
> Our new AWS experience lets you build using AWS accounts created with preconfigured defaults. If you have regulated workloads, want complete control over where your content is stored, or require advanced features right away, such as networking and security services, [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). [Compare sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html#compare-sign-up-options).

You create a project when you sign up for AWS using our new AWS experience. A project contains an AWS account where you create AWS resources, and settings for sharing with other collaborators. A project is accessible from AWS Settings or from the AWS Management Console. For more information, see [Sign up for AWS (new)](https://docs.aws.amazon.com/accounts/latest/reference/sign-in-new.html).

### To sign in to a project

You can sign in to a project while you are already signed in to another identity in the AWS Management Console. For details, see [Signing in to multiple accounts](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/multisession.html) in the *AWS Management Console Getting Started Guide*.

1. Open the AWS Management Console at [https://console.aws.amazon.com/](https://console.aws.amazon.com/).

1. The main sign-in page appears. Choose a login type to use.

1. You'll be redirected to the login for the provider you chose.

1. If MFA is enabled, AWS requires you to confirm your identity with an authenticator. For more information, see [Using multi-factor authentication (MFA) in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).

1. If you've signed in to multiple projects, choose the project you want to access. You can always switch projects later. For more information, see [Switch between projects](https://docs.aws.amazon.com/accounts/latest/reference/switch-projects.html).

After authentication the AWS Management Console opens to the Console Home page. You can choose **Manage projects** to access AWS Settings.

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html

   ```
   $ aws login
   ```

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/sign-in-project.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/sign-in-project.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html (retrieved 2026-12-02): borrowed because the page is related to signing in to AWS (the `aws login` command starts a browser-based sign-in with console credentials), and the source page has no code.

## Related

- [README](./README.md)
- [Sign in through the AWS Command Line Interface](./command-line-sign-in.md)
- [Sign in for AWS](./what-is-sign-in.md)
