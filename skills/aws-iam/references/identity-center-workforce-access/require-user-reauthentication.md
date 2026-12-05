---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/require-user-reauthentication.html
---

# Require user re-authentication

## Signature / Usage

User re-authentication is a setting on your external identity provider (IdP) configuration in IAM Identity Center. By default, it's set to **Not required**: when a user's IAM Identity Center session expires, IAM Identity Center renews it through the user's existing IdP session, and the user isn't prompted to sign in to the AWS access portal again.

When user re-authentication is set to **Required** and a user's [user interactive session](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.html) expires, IAM Identity Center prompts the user to authenticate with your external IdP again. This applies only to service provider (SP)-initiated sign-ins, where users sign in to AWS through your AWS access portal URL.

Set user re-authentication to **Required** when your security or compliance requirements call for users to prove their identity at the start of every IAM Identity Center session. To request re-authentication, IAM Identity Center adds the SAML 2.0 `ForceAuthn` attribute to the SAML request that it sends to your IdP when a user signs in through the AWS access portal.

To complete the steps on this page, you need an instance of IAM Identity Center that's connected to an external IdP as its identity source. For more information, see [External identity providers](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html). Review [Considerations for requiring user re-authentication](https://docs.aws.amazon.com/singlesignon/latest/userguide/require-user-reauthentication.html#require-user-reauthentication-considerations) on this page before you change the setting.

AWS CloudTrail logs changes to this setting. To audit them, filter on the event name `UpdateExternalIdPConfigurationForDirectory`. For more information, see [Logging IAM Identity Center API calls with AWS CloudTrail](https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-using-cloudtrail.html).

In the CloudTrail event, the setting appears in `requestParameters.idpSAMLConfig` as `forceAuthn`, with the value `ENABLED` when user re-authentication is required.

The following example shows the relevant fields of a CloudTrail event in which an administrator set user re-authentication to **Required**.

```json
{
  "eventName": "UpdateExternalIdPConfigurationForDirectory",
  "eventSource": "sso-directory.amazonaws.com",
  "requestParameters": {
    "idpSAMLConfig": {
      "forceAuthn": "ENABLED"
    }
  }
}
```

### Setting user re-authentication for an external IdP

**To set user re-authentication to Required**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab. In the **Sign-in** section, choose **Manage authentication**.

1. On the **User sign-in configurations** card, next to **Require user re-authentication**, choose **Edit**.

1. Under **User re-authentication**, select one of the following:

   1. **Require** – Users must authenticate with your IdP each time their IAM Identity Center session expires, even if they have an active IdP session.

   1. **Do not require** – Users stay signed in as long as they have an active IdP session. This is the default.

1. Choose **Save changes**.

Expected result: On the **Identity source** tab, **Require user re-authentication** shows **Required** or **Not required**, depending on the option that you selected.

> [!NOTE]
> The change applies to new SP-initiated sign-ins, which start from your AWS access portal URL. Sessions that are active when you save aren't interrupted or ended.

### Testing user re-authentication

After you set user re-authentication to **Required**, you can confirm that it works by signing in as a test user, or as an existing user whose credentials you have. Sessions that were active before you changed the setting aren't affected, so you can test without interrupting other users.

**To test user re-authentication**

1. Open your AWS access portal URL (for example, `https://d-xxxxxxxxxx.awsapps.com/start`) and sign in through your external IdP.

1. On the navigation bar of the AWS access portal, choose **Sign out**.

1. On the same page, choose **Sign in**.

Expected result: Your IdP's sign-in page opens and asks you to authenticate, even though you have an active IdP session.

If you aren't prompted to authenticate, see [Users are not prompted to re-authenticate after you require re-authentication](https://docs.aws.amazon.com/singlesignon/latest/userguide/troubleshooting.html#issue-force-reauthentication) before you contact AWS Support.

### Considerations for requiring user re-authentication

Review the following before you change this setting.
- External IdP compatibility – This setting works only if your external identity provider (IdP) honors the `ForceAuthn` attribute in the SAML requests that IAM Identity Center sends. Check your IdP's documentation to confirm that it supports `ForceAuthn`, and turn it on if your IdP requires it. For known IdP-specific issues, including Okta and Google Workspace, see [Users are not prompted to re-authenticate after you require re-authentication](https://docs.aws.amazon.com/singlesignon/latest/userguide/troubleshooting.html#issue-force-reauthentication).
- This setting applies only to sign-ins that start from the AWS access portal – If your users start from your IdP's own portal or application dashboard, that's an IdP-initiated sign-in. IAM Identity Center doesn't send a SAML request for those sign-ins, so this setting has no effect on them.
- More sign-in prompts – Your users enter credentials, and complete multi-factor authentication if your IdP requires it, each time their IAM Identity Center session expires. Your session duration determines how often that happens, so review it at the same time you change this setting. See [Configure the session duration in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-user-session.html). Changing this setting doesn't interrupt sessions that are already active; to end those, see [View and end active sessions for your workforce users](https://docs.aws.amazon.com/singlesignon/latest/userguide/end-active-sessions.html).

### User interactive sessions

User interactive sessions are sessions tied to a user's sign-in to the AWS access portal or access to [AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html). The session duration of authentication into the AWS access portal and applications is the maximum length of time that a user can be signed in without re-authenticating. If you end an active AWS access portal session, this also ends any sessions for these managed applications.

The default session duration for user interactive sessions is 8 hours. You can specify a different duration, from a minimum of 15 minutes to a maximum of 90 days. Custom duration values must be entered in minutes and be between 15 minutes and 129,600 minutes (90 days). For more information, see [Understanding authentication sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).

For considerations such as how IAM Identity Center identity sources might affect the user interactive session duration, see [Session duration considerations for using identity sources, the AWS CLI, and AWS SDKs](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-session-duration-prereqs-considerations.html).

**To configure the duration of a user interactive session**

1. Open the IAM Identity Center console.

1. Choose **Settings**.

1. On the **Settings** page, choose the **Authentication** tab.

1. Under **Authentication**, next to **Session duration**, choose **Configure**. A **Configure session duration** dialog box appears.

1. In the **Configure session duration** dialog box, under **User interactive sessions**, choose the maximum session duration for your users by selecting the drop-down arrow. Choose the length for the session, and then choose **Save**.

   > [!NOTE]
   > Changes to session duration apply only to new sessions. Current sessions keep their original duration.

1. You are returned to the **Authentication** tab. A green notification message appears above the tab indicates that the session settings were updated successfully.

### Session duration considerations for using identity sources, the AWS CLI, and AWS SDKs

Following are considerations for configuring the session duration if you use Microsoft Active Directory (AD) or an external identity provider (IdP) as the identity source, or the AWS Command Line Interface, AWS Software Development Kits (SDKs), or other AWS development tools to access AWS services programmatically.

#### Microsoft Active Directory, user interactive sessions, and extended sessions for Kiro

If you use Microsoft Active Directory (AD) as the identity source and you configure the session duration for user interactive sessions or extended sessions for Kiro, keep the following considerations in mind.

> [!NOTE]
> These considerations do not apply to user background sessions.

Whether you use AWS Managed Microsoft AD or AD Connector configured in AWS Directory Service, the maximum lifetime for user Kerberos tickets defined in Microsoft AD can affect how long user interactive sessions and extended sessions for Kiro are valid. For more information about this setting, see [Maximum lifetime for user ticket](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/security-policy-settings/maximum-lifetime-for-user-ticket) on the Microsoft website.
- **AWS Managed Microsoft AD**: If you use AWS Managed Microsoft AD configured in AWS Directory Service, the maximum lifetime for user Kerberos tickets is fixed at 10 hours. Therefore, the user interactive session duration is set to the shorter of the IAM Identity Center setting and 10 hours. For example, if you set the user interactive session duration to 12 hours, your users must re-authenticate in the AWS access portal after 10 hours. The same 10-hour limit applies to extended sessions for Kiro.
- **AD Connector**: If you use AD Connector configured in AWS Directory Service, the maximum lifetime for user Kerberos tickets is defined in Microsoft AD behind the AD Connector. The default value is 10 hours, and it has the same effect on user interactive sessions and extended sessions as for AWS Managed Microsoft AD. Although this limit might be configurable in Microsoft AD, we recommend that you work with your IT administrator to consider the risks, especially because this setting can affect the session duration for other Microsoft AD client applications.

#### External identity providers, user interactive sessions, and extended sessions for Kiro

If you use an external identity provider (IdP) and you configure the session duration for user interactive sessions or extended sessions for Kiro, keep the following considerations in mind.

> [!NOTE]
> These considerations do not apply to user background sessions.

IAM Identity Center uses `SessionNotOnOrAfter` attribute from SAML assertions to help determine how long the session can be valid.
- If `SessionNotOnOrAfter` is not passed in a SAML assertion, the duration of an AWS access portal (user interactive) session and an extended session is not impacted by the duration of your external IdP session. For example, if your IdP session duration is 24 hours and you set an 18-hour session duration in IAM Identity Center, your users must re-authenticate in the AWS access portal after 18 hours. Similarly, if you set a 90-day extended session for Kiro, your Kiro users need to re-authenticate after 90 days.
- If `SessionNotOnOrAfter` is passed in a SAML assertion, the session duration value is set to the shorter of the AWS access portal (user interactive) session or extended session duration and your SAML IdP session duration. If you set a 72-hour session duration in IAM Identity Center and your IdP has a session duration of 18 hours, your users will have access to AWS resources for the 18 hours defined in your IdP. Similarly, if you set a 90-day extended session for Kiro, your Kiro users need to re-authenticate in Kiro after 18 hours.
- If the session duration of your IdP is longer than the one set in IAM Identity Center, your users can start a new IAM Identity Center session without re-entering their credentials, based on their still-valid login session with your IdP.

#### AWS CLI and SDK sessions

If you are using the AWS CLI, AWS SDKs, or other AWS development tools to access AWS services programmatically, the following prerequisites must be met to set session duration for the AWS access portal and the AWS managed applications.
- You must [configure the AWS access portal session duration](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.html) in the IAM Identity Center console.
- You must define a profile for single sign-on settings in your shared AWS config file. This profile is used to connect to the AWS access portal. We recommend that you use the SSO token provider configuration. With this configuration, your AWS SDK or tool can automatically retrieve refreshed authentication tokens. For more information, see [SSO token provider configuration](https://docs.aws.amazon.com/sdkref/latest/guide/feature-sso-credentials.html#sso-token-config) in the *AWS SDK and Tools Reference Guide*.
- Users must run a version of the AWS CLI or an SDK that supports session management.

##### Minimum versions of the AWS CLI that support session management

Following are the minimum versions of the AWS CLI that support session management.
- AWS CLI V2 2.9 or later
- AWS CLI V1 1.27.10 or later

> [!NOTE]
> For account access use cases, if your users are running the AWS CLI, if you refresh your permission set just before the IAM Identity Center session is set to expire and the session duration is set to 20 hours while the permission set duration is set to 12 hours, the AWS CLI session runs for the maximum of 20 hours plus 12 hours for a total of 32 hours. For more information about the IAM Identity Center CLI, see [AWS CLI Command Reference.](https://docs.aws.amazon.com/cli/latest/reference/identitystore)

#### Extended sessions for Kiro

If your developers use Kiro as part of an integrated development environment (IDE), you can set the session duration for Kiro to 90 days. Depending on when you enabled IAM Identity Center, extended session duration for Kiro might be enabled by default. This extended session doesn't affect the session duration of the AWS access portal or other AWS managed applications.

For considerations such as how IAM Identity Center identity sources might affect the extended session duration, see [Session duration considerations for using identity sources, the AWS CLI, and AWS SDKs](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-session-duration-prereqs-considerations.html).

> [!NOTE]
> Kiro is accessible from consoles set to commercial AWS Regions that are enabled by default. If your IAM Identity Center instance is located in a Region where Kiro isn't currently accessible, enabling 90 day extended session duration won't override the default setting. This means that your session duration remains unchanged, whether you enable 90 day extended session duration or not. For information, [Supported AWS Regions for Kiro](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/regions.html).

**To extend a session for Kiro**

1. Open the IAM Identity Center console.

1. Choose **Settings**.

1. On the **Settings** page, choose the **Authentication** tab.

1. Under **Authentication**, next to **Session duration**, choose **Configure**. A **Configure session duration** dialog box appears.

1. In the **Configure session duration** dialog box, select the **Enable extended sessions for Kiro** check box. Clear the check box to disable extended session sessions for Kiro.

1. Choose **Save** to return to the **Settings** page.

## Options / Props

### Minimum versions of SDKs that support IAM Identity Center session management

Following are the minimum versions of the SDKs that support IAM Identity Center session management.

| SDK | Minimum version |
| --- | --- |
| Python | 1.26.10 |
| PHP | 3.245.0 |
| Ruby | aws-sdk-core 3.167.0 |
| Java V2 | AWS SDK for Java v2 (2.18.13) |
| Go V2 | Whole SDK: release-2022-11-11 and specific Go modules: credentials/v1.13.0, config/v1.18.0 |
| JS V2 | 2.1253.0 |
| JS V3 | v3.210.0 |
| C\+\+ | 1.9.372 |
| .NET | v3.7.400.0 |

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/require-user-reauthentication.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/require-user-reauthentication.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/user-session-duration-prereqs-considerations.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/user-session-duration-prereqs-considerations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/90-day-extended-session-duration.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/90-day-extended-session-duration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Extended sessions for Kiro" (the source page has no code of its own).

## Related

- [identity-center-workforce-access](./README.md)
- [View and end active sessions for your workforce users](./end-active-sessions.md)
