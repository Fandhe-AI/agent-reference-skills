---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin-how-to-register.html
---

# Register a member account

## Signature / Usage

To configure delegated administration, you must first register a member account in your organization as a delegated administrator. Users in that member account who have sufficient permissions will have administrative access to IAM Identity Center. After a member account is successfully registered for delegated administration, it is referred to as the *delegated administrator account*. To learn more about tasks that the delegated administrator account can perform, see [AWS account types](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-accounts.html#account-types).

IAM Identity Center supports registering only one member account as a delegated administrator at a time. You can only register a member account while signed in with credentials from the management account.

Use the following procedure to grant administrative access to IAM Identity Center by registering a specific member account in your AWS organization as a delegated administrator.

> [!IMPORTANT]
> This operation delegates IAM Identity Center administrative access to admin users in this member account. All users who have sufficient permissions to this delegated administrator account can perform all IAM Identity Center administrative tasks from the account, except for:  
> Enabling IAM Identity Center  
> Deleting IAM Identity Center configurations  
> Managing permission sets provisioned in the management account  
> Registering or deregistering other member accounts as delegated administrators  
> Enabling or disabling user access in the management account  
> The delegated administrator can edit group membership.

**To register a member account**

1. Sign in to the AWS Management Console using the credentials of your management account in AWS Organizations. Management account credentials are required to run the [RegisterDelegatedAdministrator](https://docs.aws.amazon.com/organizations/latest/APIReference/API_RegisterDelegatedAdministrator.html) API.

1. Select the Region where IAM Identity Center is enabled, and then open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**, and then select the **Management** tab.

1. In the **Delegated administrator** section, choose **Register account**.

1. On the **Register delegated administrator** page, select the AWS account you want to register, and then choose **Register account**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Deny",
      "Action": [
        "identitystore:CreateGroupMembership"
      ],
      "Resource": [
        "arn:{{partition}}:identitystore:::group/{{group-id-1}}",
        "arn:{{partition}}:identitystore:::group/{{group-id-2}}"
      ]
    },
    {
      "Effect": "Deny",
      "Action": [
        "sso-directory:CreateBearerToken"
      ],
      "Resource": [
        "*"
      ]
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin-how-to-register.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin-how-to-register.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/delegated-admin.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed Deny policy limits identity store actions in a delegated administration account, which relates to registering, deregistering and delegating administration.
- Caution: the borrowed policy is a `Deny` with `"Resource"` entries set to specific group ARN placeholders plus `sso-directory:CreateBearerToken` on `"*"`; replace the `{{...}}` placeholders and review it before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Delegated administration](./delegated-admin.md)
- [Deregister a member account](./delegated-admin-how-to-deregister.md)
