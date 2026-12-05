---
source: https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html
---

# Sign in through the AWS Command Line Interface

## Signature / Usage

You must establish how the AWS CLI authenticates with AWS. Choose the method that best fits your workflow and security requirements.
- [Login with console credentials (Recommended)](https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html#command-line-sign-in-local-development) if you use root, IAM users or federation with IAM for AWS account access.
- [Login with IAM Identity Center credentials](https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html#command-line-sign-in-sso) if you use Identity Center for AWS account access.

If you're using our new AWS experience, you have access to connect your AI coding tool to your project. This lets you sign in using the command line. For more information, see [Connect an AI coding tool](https://docs.aws.amazon.com/accounts/latest/reference/connect-ai-coding-tool.html) in the *AWS Account Management Reference Guide*.

### Login with console credentials (Recommended)

This authentication method lets you use your console credentials with the AWS CLI, making it easy to get started with AWS programmatically within minutes of account set up. You can get temporary credentials that work seamlessly across local development tools like the AWS CLI, AWS SDKs and AWS Tools for PowerShell.

#### Prerequisites
- Install the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html). A minimum version of 2.32.0 is required to use the `aws login` command.
- Access to sign into the AWS Management Console as a root user, IAM user, or through federation with IAM. If you use IAM Identity Center, go to [Login with IAM Identity Center credentials](https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html#command-line-sign-in-sso) instead.
- Ensure the IAM identity has the appropriate permissions. Attach the [SignInLocalDevelopmentAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/SignInLocalDevelopmentAccess.html) managed policy to your IAM user, role, or group. If you sign in as a root user, no additional permissions are required.

**To login with console credentials**

1. Run the following command to start the browser-based authentication process:

   ```
   $ aws login
   ```

   The `aws login` command supports several optional parameters:
   - `aws login --remote` - For cross-device authentication when your device doesn't support a browser
   - `aws login --profile {{profile-name}}` - To authenticate with a specific profile
   - `aws login --region {{region}}` - To authenticate in a specific region

   > [!NOTE]
   > You can control access to same-device (`aws login`) and cross-device (`aws login --remote`) authentication. Use the following resource ARNs in any relevant IAM policy.  
   > `arn:aws:signin:{{region}}:{{account-id}}:oauth2/public-client/localhost` — Use this ARN for same-device authentication with `aws login`.  
   > `arn:aws:signin:{{region}}:{{account-id}}:oauth2/public-client/remote` — Use this ARN for cross-device authentication with `aws login --remote`.

1. Follow the prompts in your terminal. The command will automatically open your default browser and guide you through the authentication process. After successful authentication, your AWS CLI session will be valid for up to 12 hours.

1. To end your session, use:

   ```
   $ aws logout
   ```

If you are accessing AWS services programmatically by using AWS Tools for PowerShell, please see [Authenticating the AWS Tools for PowerShell with AWS](https://docs.aws.amazon.com/powershell/v5/userguide/creds-idc.html). If you are using AWS SDKs, please see [Authentication and access using AWS SDKs and tools](https://docs.aws.amazon.com/sdkref/latest/guide/access.html).

### Login with IAM Identity Center credentials

The AWS access portal makes it easy for IAM Identity Center users to select an AWS account and get temporary security credentials for the AWS CLI. For more information about how to get these credentials, see [Getting IAM Identity Center user credentials for the AWS CLI or AWS SDKs](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtogetcredentials.html) in the *IAM Identity Center User Guide*. You can also configure the AWS CLI directly to authenticate users with IAM Identity Center.

**To login with IAM Identity Center credentials**

1. Check that you've completed the [Prerequisites](https://docs.aws.amazon.com/cli/latest/userguide/sso-configure-profile-token.html#sso-configure-profile-prereqs).

1. If you're signing in for the first time, [configure your profile with the `aws configure sso` wizard](https://docs.aws.amazon.com/cli/latest/userguide/sso-configure-profile-token.html#sso-configure-profile-token-auto-sso).

1. After you configure your profile, run the following command, then follow the prompts in your terminal:

   ```
   $ aws sso login --profile {{my-profile}}
   ```

If your organization requires private network connectivity for IAM Identity Center sign-in, see [AWS PrivateLink for Access Portal](https://docs.aws.amazon.com/signin/latest/userguide/iam-id-center-privatelink.html).

### Additional information

If you want more information about signing-in using the command line, refer to the following resources.
- For more information on using your console credentials to login for AWS local development, see [Authentication and access credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html).
- For more information on the AWS CLI sign-in process, see [Authenticating with short-term credentials for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-authentication.html).
- For details on IAM Identity Center configuration, see [Configuring the AWS CLI to use IAM Identity Center](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html).

### Sign in to AWS Settings

> [!NOTE]
> Our new AWS experience lets you build using AWS accounts created with preconfigured defaults. If you have regulated workloads, want complete control over where your content is stored, or require advanced features right away, such as networking and security services, [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). [Compare sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html#compare-sign-up-options).

If you sign up for AWS using our new AWS experience, you can access AWS Settings. This portal lets you access all the projects you own, and projects shared with you. You can also use AWS Settings to modify your billing settings and invite team members.

#### To sign in to AWS Settings

You can sign in to AWS Settings while you are already signed in to another identity in the AWS Management Console. For details, see [Signing in to multiple accounts](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/multisession.html) in the *AWS Management Console Getting Started Guide*.

1. Open AWS Settings at [https://settings.aws.com](https://settings.aws.com).

1. The main sign-in page appears. Choose a login type to use.

1. You'll be redirected to the login for the provider you chose.

1. If MFA is enabled, AWS requires you to confirm your identity with an authenticator. For more information, see [Using multi-factor authentication (MFA) in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).

After authentication, AWS Settings opens. Choose **Project accounts** to view and access your projects.

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/signin/latest/userguide/sign-in-aws-settings.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/sign-in-aws-settings.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Sign in to AWS Settings" (decision 2026-12-02).
- The AWS Tools for PowerShell sentence is guidance that points to another guide, not code, so it is kept verbatim (no tab or fence was dropped).

## Related

- [README](./README.md)
- [Controlling console access with resource-based policies and resource control policies](./console-access-control.md)
- [AWS Sign-In condition keys reference](./reference-signin-condition-keys.md)
- [Sign in for AWS](./what-is-sign-in.md)
