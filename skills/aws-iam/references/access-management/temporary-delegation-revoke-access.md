---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-revoke-access.html
---

# Revoke Temporary delegation access

## Signature / Usage

Although product provider access sessions are designed to expire automatically after their approved duration, you might need to terminate access immediately in certain situations. Revoking active product provider access provides an emergency control mechanism when security concerns arise, when the product provider's work is completed early, or when business requirements change. Both request initiators and administrators can revoke access to maintain security and operational control.

**To revoke temporary delegation access**

1. Sign in to the AWS Management Console and open the IAM console at https://console.aws.amazon.com/iam/.

1. In the navigation pane on the left, choose *Temporary delegation requests*.

1. Locate the request ID for the access session you want to revoke.

1. Choose *Actions* and then choose *Revoke access*.

1. In the dialog, choose *Revoke access* to confirm that you want to immediately terminate the access session.

After revoking access, the product provider will no longer be able to access your AWS resources. The revocation is logged in AWS CloudTrail for audit purposes.

> [!IMPORTANT]
> Revoking access immediately terminates the product provider access session. Any ongoing work or processes using the access will be interrupted. Make sure that revocation won't disrupt critical operations.

> [!NOTE]
> You cannot revoke access for requests that were approved using a root user. AWS recommends that you avoid using a root user to approve delegation requests. Use an IAM role with appropriate permissions instead.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-cloudtrail.html

Adapted (not in the official docs): `accessKeyId` is shown as `[REDACTED:AWS_ACCESS_KEY]` instead of the access key ID example of the source page.

```json
{
    "eventVersion": "1.09",		 	 	 
    "userIdentity": {
        "type": "AssumedRole",
        "principalId": "AIDACKCEVSQ6C2EXAMPLE:Role-Session-Name",
        "arn": "arn:aws:sts::111122223333:assumed-role/Role-Name/Role-Session-Name",
        "accountId": "111122223333",
        "accessKeyId": "[REDACTED:AWS_ACCESS_KEY]",
        "sessionContext": {
            "sessionIssuer": {
                "type": "Role",
                "principalId": "AIDACKCEVSQ6C2EXAMPLE",
                "arn": "arn:aws:iam::111122223333:role/Admin",
                "accountId": "111122223333",
                "userName": "Admin"
            },
            "attributes": {
                "creationDate": "2024-09-09T17:50:16Z",
                "mfaAuthenticated": "false"
            }
        },
        "invokedByDelegate": {
            "accountId": "444455556666"
        }
    },
    "eventTime": "2024-09-09T17:51:44Z",
    "eventSource": "iam.amazonaws.com",
    "eventName": "GetUserPolicy",
    "awsRegion": "us-east-1",
    "requestParameters": {
        "userName": "ExampleIAMUserName",
        "policyName": "ExamplePolicyName"
    },
    "eventType": "AwsApiCall",
    "recipientAccountId": "111122223333"
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-revoke-access.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-revoke-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-cloudtrail.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes revoking delegated access, and the borrowed CloudTrail event shows how actions in delegated sessions are logged.
- Adapted from the official docs: `accessKeyId` is shown as `[REDACTED:AWS_ACCESS_KEY]` instead of the access key ID example of the source page, to avoid a credential-like string in the reference.

## Related

- [access-management](./README.md)
- [Review Temporary delegation requests](./temporary-delegation-review-requests.md)
- [Notifications](./temporary-delegation-notifications.md)
- [IAM temporary delegation](./access-policies-temporary-delegation.md)
