---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/revoke-user-permissions.html
---

# Revoke user access

## Signature / Usage

The following is a general procedure for revoking an active permission set session for an IAM Identity Center user. The procedure assumes that you want to remove all access for a user who has compromised credentials or for a bad actor who is in the system. The prerequisite is to have followed the guidance in [Prepare to revoke an active IAM role session created by a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/prereqs-revoking-user-permissions.html#prepare-to-revoke-session). We assume that the deny all policy is present in a service control policy (SCP).

> [!NOTE]
> AWS recommends you build automation to handle all steps except console-only operations.

1. **Obtain the user ID of the person whose access you must revoke.** You can use the identity store APIs to find the user by their username.

1. **Update the Deny policy to add the user ID from step 1 in your service control policy (SCP).** After completing this step, the target user loses access and is unable to take actions with any roles that the policy affects.

1. **Remove all permission set assignments for the user.** If access is assigned through group memberships, remove the user from all groups and all direct permission set assignments. This step prevents the user from assuming any additional IAM roles. If a user has an active AWS access portal session and you disable the user, they can continue to assume new roles until you remove their access.

1. Remove all IAM role assignments for the user in account access manager. If access is assigned through group memberships, remove the user from all groups and all direct IAM role assignments. This step prevents the user from assuming any additional IAM roles managed in account access manager. If a user has an active AWS account access portal session and you disable the user, they can continue to assume new roles until you remove their access.

1. **If you use an identity provider (IdP) or Microsoft Active Directory as an identity source, disable the user in the identity source. ** Disabling the user prevents the creation of additional AWS access portal sessions. Use your IdP or Microsoft Active Directory API documentation to learn how to automate this step. If you are using the IAM Identity Center directory as an identity source, do not disable user access yet. You'll disable user access in step 7.

1.  **In the IAM Identity Center console, find the user and delete their active session.**

   1. Choose **Users**.

   1. Choose the user whose active session you want to delete.

   1. On the user's detail page, choose the **Active sessions **tab.

   1. Select the check boxes next to the sessions you want to delete and choose **Delete session**.

      After deleting a user session, the user will immediately lose access to the AWS access portal. Learn about [session duration](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).

1. **In the IAM Identity Center console, disable user access. **

   1. Choose **Users**.

   1. Choose the user whose access you want to disable.

   1. On the user's detail page, expand **General information** and choose the **Disable user access** button to prevent further logins of the user.

1. **Leave the Deny policy in place for at least 12 hours.** Otherwise, the user with an active IAM role session will have restored actions with the IAM role. If you wait 12 hours, active sessions expire and the user will not be able to access the IAM role again.

> [!IMPORTANT]
> If you disable a user’s access before stopping the user session (you completed step 7 without completing step 6), you can no longer stop the user session through the IAM Identity Center console. If you inadvertently disable user access before stopping the user session, you can re-enable the user, stop their session, and then disable their access again.

You can now change the user's credentials if their password was compromised and [restore their assignments](https://docs.aws.amazon.com/singlesignon/latest/userguide/useraccess.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/prereqs-revoking-user-permissions.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Action": [
                "*"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "identitystore:userId": "{{Add user ID here}}"
                }
            }
        }
    ]
}
```

## Notes

<!-- markdownlint-disable-file MD037 MD030 MD005 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/revoke-user-permissions.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/revoke-user-permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/prereqs-revoking-user-permissions.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed Deny policy revokes the active sessions of a permission set user, which relates to this permission set setting.
- Caution: the borrowed policy is a `Deny` with `"Action": ["*"]` and `"Resource": "*"` whose scope is set only by the `identitystore:userId` condition; it is an intentionally broad official example, so replace the `{{...}}` placeholder with the target user ID and review where it is attached before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Use a Deny policy to revoke active user permissions](./prereqs-revoking-user-permissions.md)
- [Assign user or group access to AWS accounts](./assignusers.md)
