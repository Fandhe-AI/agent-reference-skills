---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtodeletepermissionset.html
---

# Delete permission sets in IAM Identity Center

## Signature / Usage

Before you can delete a permission set from IAM Identity Center, you should [remove](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoremovepermissionset.html) it from all AWS accounts that use the permission set. To check existing user and group access, see [View and change a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoviewandchangepermissionset.html).

**Considerations**
- To use permission sets, you'll need to use an Organization instance of IAM Identity Center. For more information, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).
- If you want to revoke an active permission set session, see [View and end active sessions for your workforce users](https://docs.aws.amazon.com/singlesignon/latest/userguide/end-active-sessions.html).
- You should remove permission sets and applications assignments from users or groups you want to delete before deleting them. Otherwise, you'll have unassigned and unused permission sets and applications in IAM Identity Center.

Use the following procedure to delete one or more permission sets so that they can no longer be used by any AWS account in the organization.

> [!IMPORTANT]
> All users and groups that have been assigned this permission set, regardless of what AWS account is using it, will no longer be able to sign in. To check existing user and group access, see [View and change a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoviewandchangepermissionset.html).

**To delete a permission set from an AWS account**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Under **Multi-account permissions**, choose **Permission sets**.

1. Select the permission set that you want to delete, and then choose **Delete**.

1. In the **Delete permission set** dialog box, type the name of the permission set to confirm deletion, and then choose **Delete**. The name is case-sensitive.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/referencingpermissionsets.html

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::111122223333:root"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "ArnLike": {
          "aws:PrincipalArn": "arn:aws:iam::111122223333:role/aws-reserved/sso.amazonaws.com/eu-west-2/AWSReservedSSO_AdministratorAccess_*"
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtodeletepermissionset.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/howtodeletepermissionset.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/referencingpermissionsets.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed trust policy lets an `AdministratorAccess` permission set role assume an IAM role, which relates to the roles that IAM Identity Center creates from permission sets.
- Caution: the borrowed trust policy names the account root (`arn:aws:iam::111122223333:root`) as principal and an `AdministratorAccess` permission set role pattern with a trailing wildcard; it is an intentionally broad official example, so narrow the principal and the role pattern before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Create, manage, and delete permission sets](./permissionsets.md)
- [Remove permission sets in IAM Identity Center](./howtoremovepermissionset.md)
- [View and change a permission set](./howtoviewandchangepermissionset.md)
