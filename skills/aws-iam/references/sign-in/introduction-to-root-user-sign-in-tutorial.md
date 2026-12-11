---
source: https://docs.aws.amazon.com/signin/latest/userguide/introduction-to-root-user-sign-in-tutorial.html
---

# Sign in to the AWS Management Console as the root user

## Signature / Usage

When you first create an AWS account, you begin with one sign-in identity that has complete access to all AWS services and resources in the account. This identity is called the AWS account *root user* and is accessed by signing in with the email address and password that you used to create the account.

> [!IMPORTANT]
> We strongly recommend that you don't use the root user for your everyday tasks. Safeguard your root user credentials and use them to perform the tasks that only the root user can perform. For the complete list of tasks that require you to sign in as the root user, see [Tasks that require root user credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#root-user-tasks) in the *IAM User Guide*.

This sign-in method is only supported for accounts created with Sign up for AWS (advanced). For more information, see [Compare sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html).

> [!NOTE]
> AWS root user sign-in is now served across US East (N. Virginia), US East (Ohio), and US West (Oregon), with sign-in traffic distributed across all three Regions. This change reduces reliance on US East (N. Virginia) and improves resiliency during service disruptions.

### To sign in as the root user

You can sign in as the root user while you are already signed in to another identity in the AWS Management Console. For details, see [Signing in to multiple accounts](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/multisession.html) in the *AWS Management Console Getting Started Guide*.

AWS accounts managed using AWS Organizations may not have root user credentials, and you must contact an administrator to perform root user actions in your member account. If you can't sign in as the root user, see [Troubleshooting AWS account sign-in issues](https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-issues.html).

1. Open the AWS Management Console at [https://console.aws.amazon.com/](https://console.aws.amazon.com/).
> [!NOTE]
> If you signed in previously as an **IAM user** using this browser, your browser might display the IAM user sign-in page instead. Choose **Sign in using root user email**.

1. Choose **Root user**.  

1. Under **Root user email address**, enter the email address associated with your root user. Then, select **Next**.

1. If you’re prompted to complete a security check, enter the characters presented to you to continue. If you can't complete the security check, try listening to the audio or refreshing the security check for a new set of characters.
> [!TIP]
> Type the alphanumeric characters you see (or hear) in order without spaces.  

1. Enter your password.  

1. Authenticate with MFA. MFA is enforced by default on the root user. For root users of standalone and member accounts, you must manually enable MFA, which is strongly recommended. For more information, see [Multi-factor authentication for AWS account root user](https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-mfa-for-root.html) in the *AWS Identity and Access Management User Guide*.
> [!TIP]
> As a security best practice, we recommend removing all root user credentials from member accounts in your AWS organization to help prevent unauthorized use. If you choose this option, member accounts can't sign in as the root user, perform password recovery, or set up MFA. In this case, only the management account administrator can perform a task that requires root user credentials in a member account. For details, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) in the *AWS Identity and Access Management User Guide*.

1. Choose **Sign in**. The AWS Management Console appears.

After authentication the AWS Management Console opens to the Console Home page.

### To sign in as the root user using our new AWS experience

If you signed up for AWS using our new AWS experience, you can sign in to the AWS Management Console as the root user of your management account.

1. Open the AWS Management Console at [https://console.aws.amazon.com/](https://console.aws.amazon.com/).

1. Choose our new AWS experience.

1. Choose the **IAM user** icon.

1. Choose **Sign in using root user email**.

1. Under **Root user email address**, enter the email address associated with your root user. Then, select **Next**.

1. If you're prompted to complete a security check, enter the characters presented to you to continue. If you can't complete the security check, try listening to the audio or refreshing the security check for a new set of characters.
> [!TIP]
> Type the alphanumeric characters you see (or hear) in order without spaces.  

1. Enter your password.  

1. Authenticate with MFA. MFA is enforced by default on the root user. For root users of standalone and member accounts, you must manually enable MFA, which is strongly recommended. For more information, see [Multi-factor authentication for AWS account root user](https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-mfa-for-root.html) in the *AWS Identity and Access Management User Guide*.
> [!TIP]
> As a security best practice, we recommend removing all root user credentials from member accounts in your AWS organization to help prevent unauthorized use. If you choose this option, member accounts can't sign in as the root user, perform password recovery, or set up MFA. In this case, only the management account administrator can perform a task that requires root user credentials in a member account. For details, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) in the *AWS Identity and Access Management User Guide*.

1. Choose **Sign in**. The AWS Management Console appears.

### Additional information

If you want more information about the AWS account root user, refer to the following resources.
- For an overview of the root user, see [AWS account root user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html).
- For details about using the root user, see [Using the AWS account root user](https://docs.aws.amazon.com/accounts/latest/reference/root-user.html).
- For step-by-step directions on how to reset your root user password, see [I forgot my root user password for my AWS account](https://docs.aws.amazon.com/signin/latest/userguide/troubleshooting-sign-in-issues.html#troubleshoot-forgot-root-password).

> [!NOTE]
> In AWS CloudTrail, `ConsoleLogin` events for root user sign-ins are recorded in the Region that processed the request—US East (N. Virginia), US East (Ohio), or US West (Oregon). To maintain full visibility into root user sign-in activity, make sure your monitoring and alerting cover all three Regions. For more information, see [AWS Management Console sign-in events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-aws-console-sign-in-events.html#cloudtrail-event-reference-aws-console-sign-in-events-root) in the *AWS CloudTrail User Guide*.

### Sign in to the AWS Management Console

When you sign in to the AWS Management Console from the main AWS sign-in URL ([https://console.aws.amazon.com/](https://console.aws.amazon.com/)) you must choose your user type: **Root user**, **IAM user**, or **project user**. If you're not sure what kind of user you are, see [Determine your user type](https://docs.aws.amazon.com/signin/latest/userguide/user-types-list.html).

The [root user](https://docs.aws.amazon.com/signin/latest/userguide/account-root-user-type.html) has unrestricted account access and is associated with the person who created the AWS account. The root user then creates other types of users, such as IAM users and users in AWS IAM Identity Center, and assigns them access credentials.

A project user is someone who accesses a project. Projects are only available if you use our new AWS experience. When you're a project user, you also have access to AWS Settings. We're currently releasing our new experience to a limited number of customers. You might not be able to access this experience yet.

An [IAM user](https://docs.aws.amazon.com/signin/latest/userguide/iam-user-type.html) is an identity within your AWS account that has specific custom permissions. When an IAM user signs in, they can use a sign-in URL that includes their AWS account or alias, such as ` https://{{account_alias_or_id}}.signin.aws.amazon.com/console/` instead of the main AWS sign in URL [`https://console.aws.amazon.com/`](https://console.aws.amazon.com/).

You can sign in to up to 5 different identities simultaneously in a single browser in the AWS Management Console. These can be a combination of root users, IAM users, or federated roles in different accounts or in the same account. If you sign in to a project, this is automatically enabled and can't be turned off. For details, see [Signing in to multiple accounts](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/multisession.html) in the *AWS Management Console Getting Started Guide*.

If you're not sure what kind of user you are, see [Determine your user type](https://docs.aws.amazon.com/signin/latest/userguide/user-types-list.html).

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html

```
$ aws login
```

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/introduction-to-root-user-sign-in-tutorial.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/introduction-to-root-user-sign-in-tutorial.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/signin/latest/userguide/how-to-sign-in.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/how-to-sign-in.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Sign in to the AWS Management Console" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html (retrieved 2026-12-02): borrowed because the page is related to starting the browser-based sign-in from the AWS CLI, and the source page has no code.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [README](./README.md)
- [Sign in to the AWS Management Console as an IAM user](./introduction-to-iam-user-sign-in-tutorial.md)
- [Determine your user type](./user-types-list.md)
- [Determine your sign-in URL](./sign-in-urls-defined.md)
