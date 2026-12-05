---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/assignuserstoapp.html
---

# Assign user access to applications in the IAM Identity Center console

## Signature / Usage

You can assign users single sign-on access to SAML 2.0 applications in the application catalog or to custom SAML 2.0 applications.

 Considerations for group assignments:
- **Assign access directly to groups.** To help simplify administration of access permissions, we recommend that you assign access directly to groups rather than to individual users. With groups you can grant or deny permissions to groups of users, instead of applying those permissions to each individual. If a user moves to a different organization, you simply move that user to a different group. The user then automatically receives the permissions that are needed for the new organization.
- **Nested groups aren't supported.** When assigning user access to applications, IAM Identity Center doesn't support users being added to nested groups. If a user is added to a nested group, they might receive a “You do not have any applications” message during sign-in. Assignments must be made against the immediate group for which the user is a member.

**To assign user or group access to applications**
> [!IMPORTANT]
> For AWS managed applications, you must add users directly from within the relevant application consoles or through the APIs.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).
> [!NOTE]
> If you manage users in AWS Managed Microsoft AD, make sure that the IAM Identity Center console is using the AWS Region where your AWS Managed Microsoft AD directory is located before taking the next step.

1. Choose **Applications**.

1. In the list of applications, choose the application name to which you want to assign access.

1. On the application details page, in the **Assigned users** section, choose **Assign users**.

1. In the **Assign users** dialog box, enter a user display name or group name. You can specify multiple users or groups by selecting the applicable accounts as they appear in search results.

1. Choose **Assign users**.

### Remove user access to SAML 2.0 applications

Use this procedure to remove user access to SAML 2.0 applications in the application catalog or custom SAML 2.0 applications. For more information on authentication sessions and durations, see [Understanding authentication sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).

**To remove user access to an application**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose the application from which you want to remove user access.

1. On the application details page, in the **Assigned users** section, select the user or group that you want to remove and then choose the **Remove access** button.

1. In the **Remove access** dialog box, verify the user or group name. Then choose **Remove access**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html

```bash
aws sso-admin put-application-access-scope \
  --application-arn arn:aws:sso::{{123456789012}}:application/{{ssoins-1234567890abcdef}}/{{apl-1234567890abcdef}} \
  --scope "sso:account:access"
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/assignuserstoapp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/assignuserstoapp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/removeaccessfromapp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/removeaccessfromapp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Remove user access to SAML 2.0 applications" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-account-access-customer-managed-apps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed command enables an application access scope with the AWS CLI, which is an application management operation like the one this page describes.
- Caution: the borrowed command enables the `sso:account:access` scope, which lets the application reach all accounts and roles available to an authenticated user; replace the `{{...}}` placeholders and run it only as the source page of that snippet describes.

## Related

- [identity-center-application-access](./README.md)
- [Single sign-on access to SAML 2.0 and OAuth 2.0 applications](./customermanagedapps-saml2-oauth2.md)
- [Understand application properties in the IAM Identity Center console](./appproperties.md)
- [Map attributes in your application to IAM Identity Center attributes](./mapawsssoattributestoapp.md)
