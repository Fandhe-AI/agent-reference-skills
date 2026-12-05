---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/end-user-how-to-end-active-sessions-accessportal.html
---

# Viewing and ending your active session

## Signature / Usage

You can use your AWS access portal to view the list of your active sessions, and if required, end one or more sessions.

**End your active session using your AWS access portal**

1. Sign in to your AWS access portal. For more information, see [Signing in to the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosignin.html).

1. Near the top-right of the page, choose **Security**.

1. On the **Security** page, the number in parentheses next to **Active sessions** indicates how many active sessions you have. Select the check box next to each session that you want to end, and then choose **End sessions**.

   > [!TIP]
   > For user background session, you can search for sessions by the Amazon Resource Name (ARN) of the job that is using the session. In the **Session type** list, choose **User background sessions**, and then enter the job ARN in the search box.

   You can only end active sessions that are loaded. If you have many sessions, choose **Load more active sessions** to display additional sessions.

1. Select the check box next to each session that you want to end, and then choose **End sessions**.

1. A dialog box appears that confirms you are ending active sessions. Review the information, and if you want to continue, type `confirm`, and then choose **End sessions**.

1. You are returned to your list of active sessions. A green notification message appears to indicate that the selected sessions were successfully ended.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/end-user-how-to-end-active-sessions-accessportal.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/end-user-how-to-end-active-sessions-accessportal.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; ending an active session does not end IAM role sessions, and the borrowed SCP shows how to deny a user immediately.
- Caution: the SCP is a `Deny` statement with `"Action": "*"` and `"Resource": "*"` whose scope is set only by its `Condition` on one user; it is an intentionally broad official example, so replace the `{{...}}` placeholder with the target user and check the identities it applies to before real use.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Use the AWS access portal](./access-portal-for-workforce-users.md)
- [View and end active sessions for your workforce users](../identity-center-workforce-access/end-active-sessions.md)
