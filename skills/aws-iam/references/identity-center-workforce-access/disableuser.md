---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/disableuser.html
---

# Disable user access to AWS accounts and applications in IAM Identity Center

## Signature / Usage

When you disable user access in your IAM Identity Center directory, you cannot edit their user details, reset their password, add the user to a group, or view their group membership. Disabling user access prevents them from signing in to the AWS access portal and they will no longer have access to their assigned AWS accounts and applications. Use disable user access for temporary access removal when you might need to restore access later.

Use the following procedure to disable user access in your Identity Center directory using the IAM Identity Center console.

> [!NOTE]
> When you disable user access or delete a user in IAM Identity Center, that user will immediately be prevented from signing in to the AWS access portal and will not be able to create new sign in sessions. For more information, see [Understanding authentication sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).

**To disable user access in IAM Identity Center**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

   > [!IMPORTANT]
   > The instructions on this page apply to [AWS IAM Identity Center](https://aws.amazon.com/iam/identity-center/). They do not apply to [AWS Identity and Access Management](https://aws.amazon.com/iam/) (IAM). IAM Identity Center users, groups, and user credentials are different from IAM users, groups, and IAM user credentials. If you are looking for instructions on deactivating users in IAM, see [Managing IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_manage.html) in the *AWS Identity and Access Management User Guide*.

1. Choose **Users**.

1. Select the username of the user whose access you want to disable.

1. Below the username of the user whose access you want to disable, in the **General information** section, choose **Disable user access**.

1. In the **Disable user access** dialog box, choose **Disable user access**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html

```json
{
    "Version":"2012-10-17",
    "Statement" : [
        {
            "Effect": "Deny",
            "Action": "*",
            "Resource": "*",
            "Condition": {
                 "StringEquals": {
                    "identitystore:UserId": "{{DELETEDUSER_ID}}"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/disableuser.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/disableuser.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed SCP denies a disabled or deleted user's API calls by `identitystore:UserId`.
- Caution: the SCP is a `Deny` statement with `"Action": "*"` and `"Resource": "*"` whose scope is set only by its `Condition` on one user; it is an intentionally broad official example, so replace the `{{...}}` placeholder with the target user and check the identities it applies to before real use.

## Related

- [identity-center-workforce-access](./README.md)
- [Understanding authentication sessions in IAM Identity Center](./authconcept.md)
- [Deny user access with Service Control Policies](./authconcept-revoke-access.md)
- [View and end active sessions for your workforce users](./end-active-sessions.md)
