---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html
---

# Deny user access with Service Control Policies

## Signature / Usage

To immediately deny access to make authorized API calls when an IAM Identity Center user's access is disabled or the user is deleted, you can:

1. [Add or update](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoviewandchangepermissionset.html) the [inline policy](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetcustom.html#permissionsetsinlineconcept) of the permission set(s) (or IAM role policy when using [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html)) assigned to the user by adding an explicit `Deny` effect for all actions on all resources.

1. Specify the `aws:userid` or `identitystore:userid` condition key.

Alternatively, you can use a [Service Control Policy](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps.html) to deny the user's access across all member accounts in your organization.

**Example SCP to deny access**
This denial policy blocks all AWS actions for a specific user, regardless of other permissions they might have been granted elsewhere. This policy overrides any `Allow` policies.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept-revoke-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Caution: the SCP is a `Deny` statement with `"Action": "*"` and `"Resource": "*"` whose scope is set only by its `Condition` on one user; it is an intentionally broad official example, so replace the `{{...}}` placeholder with the target user and check the identities it applies to before real use.

## Related

- [identity-center-workforce-access](./README.md)
- [Understanding authentication sessions in IAM Identity Center](./authconcept.md)
- [Disable user access to AWS accounts and applications in IAM Identity Center](./disableuser.md)
- [View and end active sessions for your workforce users](./end-active-sessions.md)
