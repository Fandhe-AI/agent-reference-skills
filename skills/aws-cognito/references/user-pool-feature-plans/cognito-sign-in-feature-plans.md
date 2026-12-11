---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html
---

# User pool feature plans

## Signature / Usage

Understanding the cost is a crucial step in preparing to implement Amazon Cognito user pools authentication. Amazon Cognito has feature plans for user pools. Each plan has a set of features and a monthly cost per active user. Each feature plan unlocks access to more features than the one before it.

User pools have a variety of features that you can turn on and off. For example, you can turn on multi-factor authentication (MFA) and turn off sign-in with third-party identity providers (IdPs). Some changes require you to switch your feature plan. The following characteristics of your user pool determine the cost that AWS bills you monthly for usage.

- The features that you choose
- The requests per second that your application makes to the user pools API
- The number of users with authentication, update, or query activity in a month, also called [monthly active users](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#monthly-active-users) or MAUs
- The number of monthly active users from third-party SAML 2.0 or OpenID Connect (OIDC) IdPs
- The number of app clients and user pools that do client-credentials grants for machine-to-machine authorization

For the most current information about user pool pricing, see [Amazon Cognito pricing](https://aws.amazon.com/cognito/pricing).

Feature-plan selections apply to one user pool. Different user pools in the same AWS account can have different plan selections. You can't apply separate feature plans to app clients within a user pool. The default plan selection for new user pools is Essentials.

You can switch between feature plans at any time to fit the requirements of your applications. Some changes between plans require that you turn off active features. For more information, see [Turning off features to change feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-deactivate.html).

### Select a feature plan

#### AWS Management Console

To choose a feature plan

1. Go to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home). If prompted, enter your AWS credentials.

1. Choose **User Pools**.

1. Choose an existing user pool from the list, or create a user pool.

1. Select the **Settings** menu and review the **Feature plans** tab.

1. Review the features available to you in the Lite, Esssentials, and Plus plans.

1. To change your plan, select **Switch to Essentials**, or **Switch to Plus**. To switch to the **Lite** plan, choose **Other plans**, then **Compare with Lite**.

1. On the next screen, review your choice and select **Confirm**.

#### CLI/API/SDK

The [CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html) and [UpdateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPool.html) operations set your feature plan in the `UserPoolTier` parameter. When you don't specify a value for `UserPoolTier`, your user pool defaults to `Essentials`. If you set `AdvancedSecurityMode` to `AUDIT` or `ENFORCED`, your user pool tier must be `PLUS` and default to `PLUS` when not specified.

See [Examples in CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html#API_CreateUserPool_Examples) for syntax. See [See Also in CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html#API_CreateUserPool_SeeAlso) for links to this function in of AWS SDKs for a variety of programming languages.

```
"UserPoolTier": "PLUS"
```

In the AWS CLI, this option is `--user-pool-tier` argument.

```
--user-pool-tier PLUS
```

See [create-user-pool](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/create-user-pool.html) and [update-user-pool](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/update-user-pool.html) in the AWS CLI command reference for more information.

## Options / Props

### User pool feature plans

| Term | Description |
| --- | --- |
| Lite | Lite is a low-cost feature plan for user pools with lower numbers of monthly active users. This plan is sufficient for user directories with basic authentication features. It includes sign-in features and the classic hosted UI, a slimmer, less customizable predecessor to managed login. Many newer features, like access-token customization and passkey authentication, aren't included in the Lite plan. |
| Essentials | Essentials has all of the latest user pool authentication features. This plan adds new options to your applications, whether your login pages are managed login or custom-built. Essentials has advanced authentication features like [choice-based sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-selection-sdk.html#authentication-flows-selection-choice) and [email MFA](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa-sms-email-message.html). |
| Plus | Plus includes everything in the Essentials plan and adds advanced security features that protect your users. Monitor user sign-in, sign-up, and password-management requests for indicators of compromise. For example, user pools can detect whether users are signing in from an unexpected location or using a password that's been part of a public breach.<br>User pools with the Plus plan generate logs of user activity details and risk evaluations. You can apply your own usage and security analysis to these logs when you export them to external services. |

> [!NOTE]
> Previously, some user pool features were included in an *advanced security features* pricing structure. The features that were included in this structure are now under either the Essentials or Plus plan.

### Features by plan

**Features and plans in user pools**

| Feature | Description | Feature plan |
| --- | --- | --- |
| Protect against unsafe passwords | Check plaintext passwords for indicators of compromise at runtime | Plus |
| Protect against malicious sign-in attempts | Check session properties for indicators of compromise at runtime | Plus |
| Log and analyze user activity | Generate logs of user authentication session properties and risk scores | Plus |
| Export user activity logs | Push user session and risk logs to an external AWS service | Plus |
| Customize managed login pages with a visual editor | Use a visual editor in the Amazon Cognito console to apply branding and style to your managed login pages | Essentials \+ Plus |
| MFA with email one-time codes | Request or require local users to provide an additional email message sign-in factor after username authentication | Essentials \+ Plus |
| Customize access token scopes and claims at runtime | Use a Lambda trigger to extend the authorization capabilities of user pool access tokens | Essentials \+ Plus |
| Passwordless sign-in with one-time codes | Permit users to receive a one-time password by email or SMS as their first authentication factor | Essentials \+ Plus |
| Passkey sign-in with hardware or software FIDO2 authenticators | Permit users to use a cryptographic key stored on a FIDO2 authenticator as their first authentication factor | Essentials \+ Plus |
| Point-in-time recovery | Restore the user data in your user pool to a point in time in the past: up to 1 day with the Essentials plan and up to 14 days with the Plus plan | Essentials \+ Plus |
| Session management | Track, list, and revoke users' active sessions across devices and apps, and set a limit on active sessions for each user | Essentials \+ Plus |
| Step-up authentication | Request a target authentication level when a user signs in, and set custom ACR level URIs for your user pool | Essentials \+ Plus |
| Token exchange | Exchange a user's token for a new token that's scoped and bound to the audience of a downstream service | Essentials \+ Plus |
| Dynamic client registration | Let applications and AI agents register their own app clients at runtime through your user pool domain | Essentials \+ Plus |
| Client ID metadata documents | Let MCP clients and AI agents sign users in with an HTTPS client ID and a hosted metadata document, without a separate app client for each one | Essentials \+ Plus |
| Refresh token rotation | Issue a new refresh token each time an app client uses a refresh token | Essentials \+ Plus |
| Resource binding | Request access tokens for a specific resource server with the resource parameter in managed login | Essentials \+ Plus |
| Customer managed keys | Encrypt user pool data at rest with your own AWS KMS customer managed key | Essentials \+ Plus |
| Multi-Region replication | Keep a replica of your user pool in another AWS Region for failover. This feature is an add-on with separate charges. | Essentials \+ Plus |
| Sign-up and sign-in | Perform authentication operations and let new users register for an account in your application. | Lite \+ Essentials \+ Plus |
| User groups | Create logical groupings of users and assign default IAM roles for identity pool operations. | Lite \+ Essentials \+ Plus |
| Sign-in with social, SAML, and OIDC providers | Provide users with the options to sign in directly or with their preferred provider. | Lite \+ Essentials \+ Plus |
| OAuth 2.0/OIDC authorization server | Act as a OIDC issuer. | Lite \+ Essentials \+ Plus |
| Login pages | A hosted collection of webpages for authentication. Managed login is available in the Essentials and Plus tiers. The classic hosted UI is available in all feature tiers. | Lite \+ Essentials \+ Plus |
| Password, custom, refresh-token, and SRP authentication | Prompt users for a username and password in your application. | Lite \+ Essentials \+ Plus |
| Machine-to-machine (M2M) with client credentials | Issue access tokens for authorization of non-human entities. | Lite \+ Essentials \+ Plus |
| API authorization with resource servers | Issue access tokens with custom scopes that authorize access to external systems. | Lite \+ Essentials \+ Plus |
| User import | Set up import jobs from CSV files and perform just-in-time migration of users as they sign in. | Lite \+ Essentials \+ Plus |
| MFA with authenticator apps and SMS one-time codes | Request or require local users to provide an additional SMS message or authenticator app sign-in factor after username authentication | Lite \+ Essentials \+ Plus |
| Customize ID token scopes and claims at runtime | Use a Lambda trigger to extend the authentication capabilities of user pool identity (ID) tokens | Lite \+ Essentials \+ Plus |
| ACR and AMR claims in tokens | Read the authentication level and the completed authentication methods from access, ID, and refresh tokens | Lite \+ Essentials \+ Plus |
| Custom runtime actions with Lambda triggers | Customize the sign-in process at runtime with Lambda functions that perform external actions and influence authentication | Lite \+ Essentials \+ Plus |
| Customize managed login pages with CSS | Download a CSS template and change some styles in your managed login pages | Lite \+ Essentials \+ Plus |

### Turning off features to change feature plans

Feature plans add configuration options to your user pool. You can configure and use these features only when the related feature plan is active. For example, you can configure access token customization in the Plus and Essentials plans, but not in the Lite plan. To deactivate these features, you must deactivate each active component. The **Switch to** option in the **Settings** menu in the Amazon Cognito console notifies you of the features you must deactivate before you can change your feature plan. With this chapter, you can learn the changes that deactivation makes to your user pool configuration, and how to turn off these features individually.

| Term | Description |
| --- | --- |
| Access token customization | To switch to a plan that doesn't include access token customization, you must remove the [pre token generation Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-pre-token-generation.html#user-pool-lambda-pre-token-generation-accesstoken) from your user pool. To add a new pre token generation trigger without access token customization, assign a new function to the trigger and configure it for `V1_0` events. These version one trigger events can process changes to ID tokens only.<br>To manually deactivate access token customization, remove your pre token generation trigger and add a new version one trigger. |
| Threat protection | To switch to a plan without threat protection, deactivate all features from the **Threat protection** menu of your user pool. |
| Log export | To switch to a plan without log export, deactivate it from the **Log streaming** menu of your user pool. Your user pool no longer generates local or exported user-activity logs. You can also send a [SetLogDeliveryConfiguration](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_SetLogDeliveryConfiguration.html) API request that removes any configuration with an `EventSource` value of `userAuthEvents`. |
| Email MFA | To switch to a plan without email MFA, go to the **Sign-in** menu of your user pool. Edit **Multi-factor authentication** and deselect **Email message** as one of the available **MFA methods**. |
| Point-in-time recovery | You don't have to deactivate [point-in-time recovery](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-point-in-time-recovery.html) to change your feature plan. When you switch from the Plus to the Essentials plan, your recovery window changes immediately to 1 day. If you switch back to the Plus plan, your Plus recovery window starts again at the time of the switch, as if you had never used the Plus plan. The same applies when you switch to the Lite plan and back. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-deactivate.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/feature-plans-deactivate.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Turning off features to change feature plans" (decision 2026-12-02).
- Corrected from the official docs: the source says "UserActivity"; https://docs.aws.amazon.com/cognito/latest/developerguide/exporting-quotas-and-usage.html (retrieved 2026-12-11) shows "Advanced security user activity logs are of the `userAuthEvents` type".
- Source inconsistency: the source lists "Customize managed login pages with CSS" under Lite \+ Essentials \+ Plus, while its "Login pages" row says "Managed login is available in the Essentials and Plus tiers." The user pool managed login page https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html (retrieved 2026-12-11) describes the file-based CSS branding as part of the classic hosted UI: "Branding for the hosted UI is a file-based system. To apply branding to hosted UI pages, you upload a logo image file and a file that sets values for several predetermined CSS style options." The text is kept as in the source.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; definition lists are written as a table under Options / Props (the term in the first column, its definition in the second); tabbed sections are written as sub-sections named after the tabs; callouts are written as GitHub alerts; list markers `+` are written as `-`; the caption "User pool feature plans" that the source joins to the end of a sentence is written as a heading; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill. IAM roles for identity pools (the User groups row) are in the `aws-iam` skill, and Lambda triggers in the `aws-lambda` skill.

## Related

- [README](./README.md)
- [Essentials plan features](./feature-plans-features-essentials.md)
- [Plus plan features](./feature-plans-features-plus.md)
