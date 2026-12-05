---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/aws-managed-applications-view-details.html
---

# Viewing and changing details about an AWS managed application

## Signature / Usage

After you connect an AWS managed application to IAM Identity Center by using the console or APIs for the application, the application is registered with IAM Identity Center. After an application is registered with IAM Identity Center, you can view and change details about the application in the IAM Identity Center console.

Information about the application includes whether user and group assignments are required, and if applicable, assigned users and groups and trusted applications for identity propagation. For information about trusted identity propagation, see [Trusted identity propagation overview](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html).

**To view and change information about an AWS managed application in the IAM Identity Center console**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. Choose the **AWS managed** tab.

1. Choose the link for the managed application you'd like to open and view.

1. If you want to change information about an AWS managed application, choose **Action** and then choose **Edit Details**.

1. You can change the application's display name, description, as well as the user and group assignment method.

   1. To change the display name, enter the desired name in the **Display name** field and choose **Save changes**.

   1. To change the description, enter the desired description in the **Description** field and choose **Save changes**.

   1. To change the user and group assignment method, make the desired change and choose **Save changes**. For more information, see [Users, groups, and provisioning in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.html).

### Disabling an AWS managed application

To prevent users from authenticating to an AWS managed application, you can disable the application in the IAM Identity Center console.

**To disable an AWS managed application**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. On the **Applications** page, under **AWS managed applications**, choose the application that you want to disable.

1. With the application selected, choose **Actions**, and then choose **Disable**.

1. In the **Disable application** dialog box, choose **Disable**.

1. In the **AWS managed applications** list, the application status appears as **Inactive**.

> [!NOTE]
> If an AWS managed application is disabled, you can restore users abilty to authenticate to the application by choosing **Actions** and then **Enable**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html

```json
{
  "Sid": "DenyIdCExceptInDesignatedAWSAccounts",
  "Effect": "Deny",
  "Action": [
    "identitystore:*",
    "sso:*",
    "sso-directory:*",
    "sso-oauth:*"
  ],
  "Resource": "*",
  "Condition": {
    "StringNotEquals": {
      "aws:PrincipalAccount": [
        "{{111111111111}}",
        "{{222222222222}}"
      ]
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/aws-managed-applications-view-details.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/aws-managed-applications-view-details.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-remove.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps-remove.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Disabling an AWS managed application" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed SCP restricts the use of IAM Identity Center for AWS managed applications.
- Caution: the SCP is a `Deny` statement with `"Resource": "*"` and wildcard actions (`identitystore:*`, `sso:*`, `sso-directory:*`, `sso-oauth:*`) that is scoped only by its `Condition` on `aws:PrincipalAccount`; it restricts access instead of granting it, and the `{{...}}` account IDs must be replaced with your own before it is attached.

## Related

- [identity-center-application-access](./README.md)
- [Quick start: Setting up IAM Identity Center to test AWS managed applications](./awsapps-identity-center-quick-start.md)
- [Enabling identity-enhanced console sessions](./identity-enhanced-sessions.md)
