---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html
---

# Provision users and groups from an external identity provider using SCIM

## Signature / Usage

IAM Identity Center supports automatic provisioning (synchronization) of user and group information from your identity provider (IdP) into IAM Identity Center using the System for Cross-domain Identity Management (SCIM) v2.0 protocol. When you configure SCIM synchronization, you create a mapping of your identity provider (IdP) user attributes to the named attributes in IAM Identity Center. This causes the expected attributes to match between IAM Identity Center and your IdP. You configure this connection in your IdP using your SCIM endpoint for IAM Identity Center and a bearer token that you create in IAM Identity Center.

### Considerations for using automatic provisioning

Before you begin deploying SCIM, we recommend that you first review the following important considerations about how it works with IAM Identity Center. For additional provisioning considerations, see the [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html) applicable to your IdP.
- If you are provisioning a primary email address, this attribute value must be unique for each user. In some IdPs, the primary email address might not be a real email address. For example, it might be a Universal Principal Name (UPN) that only looks like an email. These IdPs may have a secondary or “other” email address that contains the user’s real email address. You must configure SCIM in your IdP to map the non-Null unique email address to the IAM Identity Center primary email address attribute. And you must map the users non-Null unique sign-in identifier to the IAM Identity Center user name attribute. Check to see whether your IdP has a single value that is both the sign-in identifier and the user’s email name. If so, you can map that IdP field to both the IAM Identity Center primary email and the IAM Identity Center user name.
- For SCIM synchronization to work, every user must have a **First name**, **Last name**, **Username** and **Display name** value specified. If any of these values are missing from a user, that user will not be provisioned.
- If you need to use third-party applications, you will first need to map the outbound SAML subject attribute to the user name attribute. If the third-party application needs a routable email address, you must provide the email attribute to your IdP.
- For SCIM-provisioned users, make sure the attribute your IdP sends as the SAML `Subject` `NameID` is the same attribute you map to **Username** in your SCIM configuration. If they differ, sign-in fails.
- SCIM provisioning and update intervals are controlled by your identity provider. Changes to users and groups in your identity provider are only reflected in IAM Identity Center after your identity provider sends those changes to IAM Identity Center. Check with your identity provider for details on the frequency of user and group updates.
- Currently, multivalue attributes (such as multiple emails or phone numbers for a given user) are not provisioned with SCIM. Attempts to synchronize multivalue attributes into IAM Identity Center with SCIM will fail. To avoid failures, ensure that only a single value is passed for each attribute. If you have users with multivalue attributes, remove or modify the duplicate attribute mappings in SCIM at your IdP for the connection to IAM Identity Center.
- Verify that the `externalId` SCIM mapping at your IdP corresponds to a value that is unique, always present, and least likely to change for your users. For example, your IdP might provide a guaranteed `objectId` or other identifier that’s not affected by changes to user attributes like name and email. If so, you can map that value to the SCIM `externalId` field. This ensures that your users won’t lose AWS entitlements, assignments, or permissions if you need to change their name or email.
- Users who have not yet been assigned to an application or AWS account cannot be provisioned into IAM Identity Center. To synchronize users and groups, make sure that they are assigned to the application or other setup that represents your IdP’s connection to IAM Identity Center.
- User deprovisioning behavior is managed by the identity provider and may vary by their implementation. Check with your identity provider for details on user deprovisioning.
- After setting up automatic provisioning with SCIM for your IdP, you can no longer add or edit users in the IAM Identity Center console. If you need to add or modify a user, you must do so from your external IdP or identity source.

For more information about IAM Identity Center’s SCIM implementation, see the [IAM Identity Center SCIM Implementation Developer Guide](https://docs.aws.amazon.com/singlesignon/latest/developerguide/what-is-scim.html).

### Provisioning isolation with multiple external identity providers

When you connect more than one external identity provider (IdP), IAM Identity Center keeps each IdP's users and groups separate. This is called provisioning isolation. Each IdP has its own SCIM endpoint and access tokens. Provisioning isolation turns on when you add an additional IdP. It turns off when only one IdP remains.
- Each IdP manages only its own users and groups – An IdP can't view, update, or delete users and groups that another IdP provisioned. An IdP also can't manage users and groups that you create in the IAM Identity Center console or with the Identity Store API.
- Each group contains users from only one IdP – To give users from different IdPs the same access, assign each IdP's group to the same permission set or application.
- Usernames, email addresses, and group names must be unique across IdPs – If a username, email address, or group name already exists in IAM Identity Center, the SCIM request fails with a conflict error.
- SCIM throttling limits are shared – All IdPs in your instance share the same SCIM throttling limits. To avoid throttling, stagger large syncs or contact AWS Support to request a limit increase.

Provisioning isolation applies only to automatic provisioning. It doesn't affect which users each IdP can sign in. For more information, see [Connect an additional external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-additional-idp.html) and [Configure authentication scope for an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html).

### IdentityStore API access with SCIM provisioning

When you configure SCIM provisioning from an external IdP, the Identity Store APIs that allow for mutating users and group membership remain accessible. Principals in the management account and the delegated administrator account can call them.

There are valid reasons to use these APIs alongside SCIM. For example, some IdPs such as Google Workspace do not support SCIM group provisioning, and require you to [create and manage groups manually](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-gwp.html) through the Identity Store APIs. Other use cases include rapid user disablement and pre-provisioning groups before IdP synchronization.

> [!IMPORTANT]
> If your organization does not require direct API access, be aware that using mutating Identity Store APIs on a SCIM-provisioned directory can cause the directory in IAM Identity Center to drift from your external IdP. SCIM synchronization operates on deltas from the source IdP. This means changes made through the API may not be corrected by subsequent SCIM syncs. This can result in:
> - Users or group memberships in IAM Identity Center that do not match your external IdP, breaking the expectation that the IdP is the single source of truth.
> - Unintended privilege escalation if a principal adds themselves or others to groups that grant access to AWS accounts or applications.
> - Audit and compliance gaps, because entitlement reviews conducted against the external IdP may not reflect the actual state of access in AWS.

If you want to prevent API-based mutations, attach a service control policy (SCP) to the delegated administrator account. Note that SCPs do not apply to the management account itself.

The following example SCP denies all mutating Identity Store actions:

```JSON
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyIdentityStoreMutations",
      "Effect": "Deny",
      "Action": [
        "identitystore:Create*",
        "identitystore:Update*",
        "identitystore:Delete*"
      ],
      "Resource": "*"
    }
  ]
}
```

### How to monitor access token expiry

SCIM access tokens are generated with a validity of one year. When your SCIM access token is set to expire in 90 days or less, AWS sends you reminders in the IAM Identity Center console and over the AWS Health Dashboard to help you rotate the token. By rotating the SCIM access token before it expires, you continually secure automatic provisioning of user and group information. If the SCIM access token expires, the synchronization of user and group information from your identity provider into IAM Identity Center stops, so automatic provisioning can no longer make updates or create and delete information. Disruption to automatic provisioning may impose increased security risks and impact access to your services.

The Identity Center console reminders persist until you rotate the SCIM access token and delete any unused or expired access tokens. The AWS Health Dashboard events are renewed weekly between 90 to 60 days, twice per week from 60 to 30 days, three times per week from 30 to 15 days, and daily from 15 days until the SCIM access tokens expires.

### Manual provisioning

Some IdPs do not have System for Cross-domain Identity Management (SCIM) support or have an incompatible SCIM implementation. In those cases, you can manually provision users through the IAM Identity Center console. When you add users to IAM Identity Center, ensure that you set the user name to be identical to the user name that you have in your IdP. At a minimum, you must have a unique email address and user name. For more information, see [Username and email address uniqueness](https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.html#username-email-unique).

You must also manage all groups manually in IAM Identity Center. To do this, you create the groups and add them using the IAM Identity Center console. These groups do not need to match what exists in your IdP. For more information, see [Groups](https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.html#groups-concept).

### Generate an access token

Use the following procedure to generate a new access token in the IAM Identity Center console.

> [!NOTE]
> This procedure requires that you have previously enabled automatic provisioning. For more information, see [Enable automatic provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-with-scim.html).

**To generate a new access token**

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose **Settings** in the left navigation pane.

1. On the **Settings** page, choose the **Identity source** tab, and then choose **Actions > Manage provisioning**.

1. On the **Automatic provisioning** page, under **Access tokens**, choose **Generate token**.

1. In the **Generate new access token** dialog box, copy the new access token and save it in a safe place.

1. Choose **Close**.

### Delete an access token

Use the following procedure to delete an existing access token in the IAM Identity Center console.

**To to delete an existing access token**

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose **Settings** in the left navigation pane.

1. On the **Settings** page, choose the **Identity source** tab, and then choose **Actions > Manage provisioning**.

1. On the **Automatic provisioning** page, under **Access tokens**, select the access token you want to delete, and then choose **Delete**.

1. In the **Delete access token** dialog box, review the information, type **DELETE**, and then choose **Delete access token**.

### Disable automatic provisioning

Use the following procedure to disable automatic provisioning in the IAM Identity Center console.

> [!IMPORTANT]
> You must delete the access token before you start this procedure. For more information, see [Delete an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-token.html).

**To disable automatic provisioning in the IAM Identity Center console**

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose **Settings** in the left navigation pane.

1. On the **Settings** page, choose the **Identity source** tab, and then choose **Actions > Manage provisioning**.

1. On the **Automatic provisioning** page, choose **Disable**.

1. In the **Disable automatic provisioning** dialog box, review the information, type **DISABLE**, and then choose **Disable automatic provisioning**.

### Rotate an access token

An IAM Identity Center directory supports up to two access tokens at a time. To generate an additional access token prior to any rotation, delete any expired or unused access tokens.

If your SCIM access token is close to expiring, you can use the following procedure to rotate an existing access token in the IAM Identity Center console.

**To rotate an access token**

1. In the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon), choose **Settings** in the left navigation pane.

1. On the **Settings** page, choose the **Identity source** tab, and then choose **Actions > Manage provisioning**.

1. On the **Automatic provisioning** page, under **Access tokens**, make a note of the token ID of the token you want to rotate.

1. Follow the steps in [Generate an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/generate-token.html) to create a new token. If you have already created the maximum number of SCIM access tokens, you will first need to delete one of the existing tokens.

1. Go to your identity provider's website and configure the new access token for SCIM provisioning, and then test connectivity to IAM Identity Center using the new SCIM access token. Once you've confirmed that provisioning is working successfully using the new token, continue to the next step in this procedure.

1. Follow the steps in [Delete an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-token.html) to delete the old access token you noted earlier. You can also use the token’s creation date as a hint for which token to remove.

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/generate-token.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/generate-token.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13): merged as "Generate an access token" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-token.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-token.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13): merged as "Delete an access token" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/disable-provisioning.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/disable-provisioning.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13): merged as "Disable automatic provisioning" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/rotate-token.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/rotate-token.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13): merged as "Rotate an access token" (decision 2026-12-02).
- Caution: the example SCP is a Deny guardrail with "Resource": "*" for `identitystore:Create*`, `identitystore:Update*` and `identitystore:Delete*`; the source says to attach it to the delegated administrator account (SCPs do not apply to the management account itself), and for real use scope it to the accounts and principals you intend to restrict.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [SCIM profile and SAML 2.0 implementation](./scim-profile-saml.md)
- [Enable automatic provisioning](./how-to-with-scim.md)
- [Connect multiple external identity providers](./connect-multiple-idps.md)
