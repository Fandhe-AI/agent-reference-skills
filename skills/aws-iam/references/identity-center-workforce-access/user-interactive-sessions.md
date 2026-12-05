---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.html
---

# User interactive sessions

## Signature / Usage

User interactive sessions are sessions tied to a user's sign-in to the AWS access portal or access to [AWS managed applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/awsapps.html). The session duration of authentication into the AWS access portal and applications is the maximum length of time that a user can be signed in without re-authenticating. If you end an active AWS access portal session, this also ends any sessions for these managed applications.

The default session duration for user interactive sessions is 8 hours. You can specify a different duration, from a minimum of 15 minutes to a maximum of 90 days. Custom duration values must be entered in minutes and be between 15 minutes and 129,600 minutes (90 days). For more information, see [Understanding authentication sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html).

For considerations such as how IAM Identity Center identity sources might affect the user interactive session duration, see [Session duration considerations for using identity sources, the AWS CLI, and AWS SDKs](https://docs.aws.amazon.com/singlesignon/latest/userguide/user-session-duration-prereqs-considerations.html).

**To configure the duration of a user interactive session**

1. Open the IAM Identity Center console.

1. Choose **Settings**.

1. On the **Settings** page, choose the **Authentication** tab.

1. Under **Authentication**, next to **Session duration**, choose **Configure**. A **Configure session duration** dialog box appears.

1. In the **Configure session duration** dialog box, under **User interactive sessions**, choose the maximum session duration for your users by selecting the drop-down arrow. Choose the length for the session, and then choose **Save**.

   > [!NOTE]
   > Changes to session duration apply only to new sessions. Current sessions keep their original duration.

1. You are returned to the **Authentication** tab. A green notification message appears above the tab indicates that the session settings were updated successfully.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/require-user-reauthentication.html

```json
{
  "eventName": "UpdateExternalIdPConfigurationForDirectory",
  "eventSource": "sso-directory.amazonaws.com",
  "requestParameters": {
    "idpSAMLConfig": {
      "forceAuthn": "ENABLED"
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/user-interactive-sessions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/require-user-reauthentication.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed CloudTrail record shows how a related authentication setting change is logged.

## Related

- [identity-center-workforce-access](./README.md)
- [Understanding authentication sessions in IAM Identity Center](./authconcept.md)
- [Session duration considerations for using identity sources, the AWS CLI, and AWS SDKs](./user-session-duration-prereqs-considerations.md)
- [Require user re-authentication](./require-user-reauthentication.md)
