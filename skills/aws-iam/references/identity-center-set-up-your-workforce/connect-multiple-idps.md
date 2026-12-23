---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-multiple-idps.html
---

# Connect multiple external identity providers

## Signature / Usage

You can connect your existing workforce identities from multiple external identity providers (IdPs) to the same instance of IAM Identity Center through the Security Assertion Markup Language (SAML) 2.0 and System for Cross-Domain Identity Management (SCIM) protocols. Each IdP provisions its own users and groups. Each IdP has an authentication scope that controls which users can sign in through it. By default, each new additional IdP that you connect can sign in only the users that it provisions. You can change the sign-in setting for each IdP. For more information, see [Configure authentication scope for an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html). To control what your users can do after they sign in, you can assign them permissions centrally across your AWS accounts and applications, regardless of which IdP they come from.

### How it works

When you connect multiple external IdPs, IAM Identity Center works as follows:
- You connect each IdP separately. Each IdP has its own name, its own IdP metadata (IdP sign-in URL, IdP issuer URL, and certificate), and its own SCIM endpoint and access tokens for automatic provisioning. Each IdP also has its own authentication scope that controls the users the IdP can sign in.
- Each IdP provisions its own users and groups. IAM Identity Center records which IdP provisioned each user and group. Usernames, email addresses, and group names must be unique across all IdPs.
- IAM Identity Center routes each sign-in to an IdP. Sign-in can start from AWS or from the IdP. Each IdP's authentication scope controls which users can sign in through it. For details, see [Sign-in routing with multiple external identity providers](https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-multiple-idps.html#sign-in-routing-multiple-idps).
- Users access their assigned AWS accounts and applications. After users sign in, they can access the AWS accounts and applications that you assigned to them directly or through their groups. Assignments work the same way as they do with a single external IdP.

Connecting another IdP doesn't change your identity store ID, your AWS access portal URL, your existing users, groups, and assignments, or your existing IdPs' authentication scope. For details about authentication and provisioning with multiple IdPs, see [Using SAML and SCIM with multiple external identity providers](https://docs.aws.amazon.com/singlesignon/latest/userguide/saml-scim-multiple-idps.html).

#### Sign-in routing with multiple external identity providers

When your instance has more than one external IdP, IAM Identity Center routes each sign-in to an IdP. Which IdP it routes to depends on where the sign-in starts, each IdP's authentication scope, and whether the user is connected to an IdP.

##### Where sign-in starts

A sign-in can start in one of two places:
- From AWS (service provider-initiated sign-in) – The user starts from the AWS access portal, the AWS Command Line Interface (AWS CLI), or an AWS managed application. When your instance has two or more IdPs, the user enters their username on the IAM Identity Center sign-in page, and IAM Identity Center redirects them to the IdP that provisioned the user. Users can't choose which IdP the sign-in page redirects them to.
- From the IdP (IdP-initiated sign-in) – The user first signs in to their IdP, and then opens the IAM Identity Center application from the IdP's portal or app dashboard. The IdP sends a SAML assertion to IAM Identity Center. IAM Identity Center uses the issuer in the assertion to identify which connected IdP sent it, and uses the `NameID` in the assertion to find the user to sign in.

##### Authentication scope

Each IdP's authentication scope controls which users can sign in through it. You can choose one of the following options:
- Restrict – Only users that this IdP provisioned can sign in through it. Users from other IdPs, and users that you create in the IAM Identity Center console or with the Identity Store API, can't sign in through this IdP. This is the default setting for each additional IdP that you add.
- Do not restrict – This IdP can sign in any user in your instance whose username matches the `NameID` that the IdP sends. This includes users that other IdPs provisioned and users that aren't connected to an IdP.

  For example, IdP A provisioned `jane@example.com`, and IdP B is set to Do not restrict. If someone signs in to IdP B with an account whose `NameID` is `jane@example.com`, IAM Identity Center signs them in as Jane, with Jane's permissions.

Recommendation: Set the authentication scope to Restrict for each IdP that you don't fully control. If you don't fully control your first IdP, set it to Restrict as well.

> [!NOTE]
> Before you set all of your IdPs to Restrict, make sure that every user is associated with an IdP. Otherwise, those users can't sign in. For more information, see [Configure authentication scope for an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html).

##### Users that aren't connected to an IdP

Users that you create in the IAM Identity Center console or with the Identity Store API (for example, with the AWS CLI or an AWS SDK) aren't connected to an IdP. Users whose IdP was removed also aren't connected to an IdP. Here's how these users sign in:
- Service provider-initiated sign-in – IAM Identity Center redirects these users to the first IdP that has its authentication scope set to Do not restrict. These users sign in there with a matching username.
- IdP-initiated sign-in – These users can sign in through any IdP that has its authentication scope set to Do not restrict.

If every IdP is set to Restrict, these users can't sign in. For more information, see [Configure authentication scope for an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html).

### Prerequisites

Before you add an external IdP, make sure that you meet the following requirements:
- External IdP as your identity source – Your identity source must be an external IdP. You can't connect multiple external IdPs when your identity source is the Identity Center directory or Microsoft Active Directory. For more information, see [Connect an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-connect-idp.html).
- Automatic provisioning for your current IdP – Your current IdP must provision its users and groups with automatic provisioning (SCIM). After you add another IdP, each IdP can manage only the users and groups that it provisioned.
- SAML 2.0 and SCIM support – Each IdP must meet the requirements in [Using SAML and SCIM identity federation](https://docs.aws.amazon.com/singlesignon/latest/userguide/other-idps.html).
- Multiple ACS URLs (multi-Region only) – If you replicated IAM Identity Center to additional Regions, each IdP must support multiple assertion consumer service (ACS) URLs, and you must add the ACS URLs for each Region to each IdP. When you add a Region later, update every IdP. For more information, see [Using IAM Identity Center across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html).

### Considerations
- Number of IdPs – You can connect up to 3 external IdPs to an Identity Center instance. To request an increase, contact AWS Support. For more information, see [Quotas and limits in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/limits.html).
- Supported Regions – Support for multiple external IdPs is available in the 17 enabled-by-default commercial AWS Regions. For Regional availability, visit the [AWS Capabilities by Region](https://builder.aws.com/build/capabilities/explore).
- Opt-in Regions with multiple external IdPs – You can't use multiple external IdPs and opt-in Regions together in the same IAM Identity Center instance. You can use one external IdP with opt-in Regions. This restriction applies in the following cases:
  - Replicate to an opt-in Region – If your IAM Identity Center instance has two or more external IdPs, remove the additional external IdPs before you replicate IAM Identity Center to an opt-in Region. Only one external IdP can remain.
  - Add a second external IdP – If you replicated IAM Identity Center to an opt-in Region, remove that Region from your IAM Identity Center instance before you add a second external IdP.

  For more information, see [Using IAM Identity Center across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html).
- SAML 2.0 only – Each IdP must use SAML 2.0. OpenID Connect (OIDC) IdPs aren't supported as identity sources.
- Unique users and groups – Usernames, email addresses, and group names must be unique across all IdPs. If an IdP tries to provision a user or group that already exists, provisioning of that user or group fails.
- One IdP per user – Each user belongs to the IdP that provisioned the user, and only that IdP can update the user. You can't edit these users in the IAM Identity Center console. To move a user to a different IdP, deprovision the user from previous IdP and re-provision the user from the target IdP. This creates a new user. For more information, see [Move a user to a different IdP](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html#move-user-different-idp).
- Authentication scope applies to sign-in only – The authentication scope controls which users an IdP can sign in. It doesn't change automatic provisioning. Each IdP can provision, update, and delete only its own users and groups.
- Sign-in page – When your instance has two or more IdPs, users must enter their username on the sign-in page. IAM Identity Center then redirects them to their IdP. This applies to all service provider (SP)-initiated sign-in, including sign-in through the AWS CLI and shortcut links. Users cannot skip it by passing the username in advance. For more information, see [Sign in from the AWS CLI, SDKs, and IDE toolkits](https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-multiple-idps.html#sign-in-cli-multiple-idps).
- MFA and sessions – Each IdP enforces its own multi-factor authentication (MFA) and session policies. The AWS access portal session duration that you set in IAM Identity Center applies to all users.
- Shared quotas – All IdPs connected to an instance share the instance's request quotas for sign-in and automatic provisioning.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html

```bash
aws identitystore describe-user \
    --identity-store-id d-1234567890 \
    --user-id 94482488-3041-7026-18f3-be45837cd0e4
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-multiple-idps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-multiple-idps.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; the page says IAM Identity Center records which IdP provisioned each user, and the borrowed command shows a user's `ExternalIds`.
- The source's "Topics" link list is not reproduced.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Connect an additional external identity provider](./connect-additional-idp.md)
- [Using SAML and SCIM with multiple external identity providers](./saml-scim-multiple-idps.md)
- [How users sign in with multiple external identity providers](./sign-in-multiple-idps.md)
- [Configure authentication scope for an external identity provider](./configure-idp-authentication-scope.md)
- [Manage users and groups with multiple IdPs](./manage-users-groups-multiple-idps.md)
- [Monitor multiple external identity providers](./monitor-multiple-idps.md)
- [Remove an external identity provider](./remove-external-idp.md)
- [How to connect to an external identity provider](./how-to-connect-idp.md)
- [Using SAML and SCIM identity federation with external identity providers](./other-idps.md)
- [Using IAM Identity Center across multiple AWS Regions](../identity-center-aws-access-portal/multi-region-iam-identity-center.md)
- [Quotas and limits in IAM Identity Center](../identity-center-getting-started/limits.md)
