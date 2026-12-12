---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/managing-security.html
---

# Protecting user pools with threat protection

## Signature / Usage

You might want to secure your application against network intrusion, password guessing, user impersonation, and malicious sign-up and sign-in. Your configuration of Amazon Cognito user pools security features can be a key component in your security architecture. The security of your application is *Customer responsibility "Security in the cloud"* as described in the AWS [Shared Responsibility Model](https://aws.amazon.com/compliance/shared-responsibility-model/). The tools in this chapter contribute to the ability of your application security design to be in line with these goals.

For account-level and service-wide security guidance—the shared responsibility model, data protection, compliance, and infrastructure security—see [Security in Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/security.html).

An important decision that you must make when you configure your user pool is whether to permit public sign-up and sign-in. Some user pool options like confidential clients, administrative creation and confirmation of users, and user pools without a domain are less subject to attacks over the internet. However, a common use case is public clients that accept sign-up from anyone on the internet and send all operations directly to your user pool. In any configuration, but especially in the case of these public configurations, we recommend that you plan and deploy your user pool with security features in mind. Insufficient security can also affect your AWS bill when unwanted sources create new active users or attempt to exploit existing users.

MFA and threat protection apply to [local users](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-localuser). Third-party IdPs are responsible for the security posture of [federated users](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-terms.html#terms-federateduser).User pools' security features

### User pool case sensitivity

Amazon Cognito user pools that you create in the AWS Management Console are case insensitive by default. When a user pool is case insensitive, *user@example.com* and *User@example.com* refer to the same user. When usernames in a user pool are case insensitive, the `preferred_username` and `email` attributes also are case insensitive.

Case insensitivity applies not only to attribute inputs, but outputs too. Mixed-case attribute values in case-insensitive user pools are flattened to lowercase in user pool text output. Examples of user pool text output are [userInfo](https://docs.aws.amazon.com/cognito/latest/developerguide/userinfo-endpoint.html) responses, user query responses like the output of [GetUser](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_GetUser.html), and input events to [Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html).

To account for user pool case sensitivity settings, identify users in your app code based on an alternative user attribute. Because the case of a username, preferred username, or email address attribute can vary in different user profiles, refer instead to the `sub` attribute. You can also create an immutable custom attribute in your user pool, and assign your own unique identifier value to the attribute in each new user profile. When you first create a user, you can write a value to the immutable custom attribute that you created.

> [!NOTE]
> Regardless of the case sensitivity settings of your user pool, Amazon Cognito requires that a federated user from a SAML or OIDC identity provider (IdP) pass a unique and case-sensitive `NameId` or `sub` claim. For more information about unique identifier case sensitivity and SAML IdPs, see [Implement SP-initated SAML sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-SAML-session-initiation.html#cognito-user-pools-saml-idp-authentication).

Creating a case-sensitive user pool  
If you create resources with the AWS Command Line Interface (AWS CLI) and API operations such as [CreateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_CreateUserPool.html), you must set the Boolean `CaseSensitive` parameter to `false`. This setting creates a case-insensitive user pool. If you do not specify a value, `CaseSensitive` defaults to `true`. User pools that you create in the Amazon Cognito console are not case-sensitive. To produce a case-sensitive user pool, you must use the `CreateUserPool` operation. Before February 12, 2020, user pools defaulted to case sensitive regardless of platform.   
In the **Sign-in** menu of the AWS Management Console and in the `UsernameConfiguration` property of [DescribeUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UserPoolType.html#CognitoUserPools-Type-UserPoolType-UsernameConfiguration), you can review the case sensitivity settings for each user pool in your account.

Migrating to a new user pool  
Because of potential conflicts between user profiles, you can't change an Amazon Cognito user pool from case-sensitive to case-insensitive. Instead, migrate your users to a new user pool. You must build migration code to resolve case-related conflicts. This code must either return a unique new user or reject the sign-in attempt when it detects a conflict. In a new case-insensitive user pool, assign a [Migrate user Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-migrate-user.html). The AWS Lambda function can create users in the new case-insensitive user pool. When the user fails sign-in with the case-insensitive user pool, the Lambda function finds and duplicates the user from the case-sensitive user pool. You can also activate a migrate user Lambda trigger on [ForgotPassword](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ForgotPassword.html) events. Amazon Cognito passes user information and event metadata from the sign-in or password-recovery action to your Lambda function. You can use event data to manage conflicts between usernames and email addresses when your function creates the new user in your case-insensitive user pool. These conflicts are between usernames and email addresses that would be unique in a case-sensitive user pool, but identical in a case-insensitive user pool.   
For more information about how to use a migrate user Lambda trigger between Amazon Cognito user pools, see [Migrating Users to Amazon Cognito user pools](https://aws.amazon.com/blogs/mobile/migrating-users-to-amazon-cognito-user-pools/) in the AWS blog.

### User pool deletion protection

To make it so that your administrators don't accidentally delete your user pool, activate deletion protection. With deletion protection active, you can only delete your user pool after you confirm that you want to delete it. When you delete a user pool in the AWS Management Console, you can deactivate deletion protection at the same time. When you accept the prompt to deactivate deletion protection and confirm your intention to delete, as shown in the following image, Amazon Cognito deletes your user pool.

When you want to delete a user pool with an Amazon Cognito API request, you must first change `DeletionProtection` to `INACTIVE` in an [UpdateUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_UpdateUserPool.html) request. If you don't deactivate deletion protection, Amazon Cognito returns an `InvalidParameterException` error. After you deactivate deletion protection, you can delete the user pool in a [DeleteUserPool](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_DeleteUserPool.html) request.

Amazon Cognito activates **Deletion protection** by default when you create a new user pool in the AWS Management Console. When you create a user pool with the `CreateUserPool` API, deletion protection is inactive by default. To use this feature in user pools that you create with the AWS CLI or an AWS SDK, set the `DeletionProtection` parameter to `ACTIVE`.

You can activate or deactivate deletion protection status in the **Deletion protection** container in the **Settings** menu in the Amazon Cognito console.

**To configure deletion protection**

1. Go to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home). You might be prompted for your AWS credentials.

1. Choose **User Pools**.

1. Choose an existing user pool from the list, or [create a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-as-user-directory.html).

1. Choose the **Settings** menu, navigate to the **User pool security** tab, and locate **Deletion Protection**. Select **Activate** or **Deactivate**.

1. Confirm your choice in the next dialogue.

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html

```json
"UserPoolAddOns": { 
      "AdvancedSecurityMode": "ENFORCED"
   }
```

## Options / Props

| Term | Description |
| --- | --- |
| Multi-factor authentication (MFA) | Request a code that your user pool sends by email (with the Essentials or Plus feature plan) or SMS message, or from an authenticator app, to confirm user pool sign-in. |
| Threat protection | Monitor sign-in for indicators of risk and apply MFA or block sign-in. Add custom claims and scopes to access tokens. Send MFA codes by email. |
| AWS WAF web ACLs | Inspect incoming traffic to your [user pool endpoints and authentication API](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html#user-pools-API-operations) for unwanted activity at the network and application layers. |
| Case sensitivity | Prevent creation of users whose email address or preferred username is identical to another user except for character case. |
| Deletion protection | Prevent automated systems from accidentally deleting your user pools. Require additional confirmation of user pool deletion in the AWS Management Console. |
| User existence errors | Guard against disclosure of existing usernames and aliases in your user pool. Return a generic error in response to unsuccessful authentication, whether the username is valid or not. |

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/managing-security.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/managing-security.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-case-sensitivity.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-case-sensitivity.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "User pool case sensitivity" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-deletion-protection.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-deletion-protection.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "User pool deletion protection" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html (retrieved 2026-12-11): the source page has no code, so the partial request body that turns on threat protection (`AdvancedSecurityMode`), one of the user pool security features this page introduces, is borrowed.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; definition lists are written as a table under Options / Props (the term in the first column, its definition in the second); tabs are written as sub-headings; callouts are written as GitHub alerts; list markers `+` are written as `-`; merged pages are written as sub-headings in the order of the parent page's topic list; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Corrected from the official docs: the source says "change `DeletionProtection` to `Inactive` in an"; the `DeletionProtectionType` enum of the Amazon Cognito Identity Provider API model (https://github.com/aws/api-models-aws, commit 5f67801665323ce243c208079783ed895324e99a, retrieved 2026-12-11) accepts only `ACTIVE` and `INACTIVE`, so the value is written as `INACTIVE`.
- Corrected from the official docs: the source says "set the `DeletionProtection` parameter to `True`."; the `DeletionProtectionType` enum of the Amazon Cognito Identity Provider API model (https://github.com/aws/api-models-aws, commit 5f67801665323ce243c208079783ed895324e99a, retrieved 2026-12-11) accepts only `ACTIVE` and `INACTIVE`, so the value is written as `ACTIVE`.

## Related

- [README](./README.md)
- [Security best practices for Amazon Cognito user pools](./user-pool-security-best-practices.md)
- [Advanced security with threat protection](./cognito-user-pool-settings-threat-protection.md)
- [Adding MFA to a user pool](./user-pool-settings-mfa.md)
