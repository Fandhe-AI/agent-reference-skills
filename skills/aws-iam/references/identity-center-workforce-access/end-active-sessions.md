---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/end-active-sessions.html
---

# View and end active sessions for your workforce users

## Signature / Usage

As an IAM Identity Center administrator, you can view the list of your workforce users' active sessions, and if required, end one or more sessions for a user. For example, you might need to end a user's sessions when:
- The user no longer requires the sessions.
- The user shouldn't maintain their current authentication state. This can occur when they leave the company or their permissions change.

You can view and end these sessions by using the IAM Identity Center console. Your users can also view and end their own sessions by using the AWS access portal. For information about how your workforce users can view and end their sessions without assistance from an administrator, see [Viewing and ending your active session](https://docs.aws.amazon.com/singlesignon/latest/userguide/end-user-how-to-end-active-sessions-accessportal.html).

> [!NOTE]
> Ending an active session for an IAM Identity Center user doesn't end any active IAM role sessions in the AWS Management Console or AWS CLI. For more information, see [Understanding authentication sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).

**To end an active session for a workforce user (IAM Identity Center console)**

1. Open the IAM Identity Center console.

1. Choose **Users**.

1. On the **Users** page, choose the username of the user whose sessions you want to manage. This takes you to a page with the user's information.

1. On the user's page, choose the **Active sessions** tab. The number in parentheses next to **Active sessions** indicates the number of active sessions for this user.

1.

   **Search for user background sessions (optional)**

   To search for sessions by the Amazon Resource Name (ARN) of the job that is using the session, in the **Session type** list, choose **User background sessions**, and then enter the job ARN in the search box.

   > [!NOTE]
   > You can only end active sessions that are loaded. If a user has many sessions, choose **Load more active sessions** to display additional sessions.

1. Select the check box next to each session that you want to end, and then choose **End sessions**.

1. A dialog box appears that confirms you are ending active sessions for this user. Review the information, and if you want to continue, type `confirm`, and then choose **End sessions**.

   > [!NOTE]
   > In multi-Region IAM Identity Center instances, when you end an active session for a workforce user, the session ends across all your enabled Regions.

1. You are returned to the user's page. A green notification message appears to indicate that the selected sessions were successfully ended.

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
                 "StringLike": {
                    "aws:UserId": "*:{{deleteduser@domain.com}}"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/end-active-sessions.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/end-active-sessions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; ending an active session does not end IAM role sessions, and the borrowed SCP shows how to deny a user immediately.
- Caution: the SCP is a `Deny` statement with `"Action": "*"` and `"Resource": "*"` whose scope is set only by its `Condition` on one user; it is an intentionally broad official example, so replace the `{{...}}` placeholder with the target user and check the identities it applies to before real use.

## Related

- [identity-center-workforce-access](./README.md)
- [Understanding authentication sessions in IAM Identity Center](./authconcept.md)
- [User background sessions](./user-background-sessions.md)
- [Disable user access to AWS accounts and applications in IAM Identity Center](./disableuser.md)
