---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetpredefined.html
---

# Predefined permissions for AWS managed policies

## Signature / Usage

You can create a predefined permission set with AWS managed policies.

When you create a permission set with predefined permissions, you choose one policy from a list of AWS managed policies. Within the available policies, you can choose from **Common permission policies** and **Job function policies**.

**Common permission policies**
Choose from a list of AWS managed policies that make it possible to access resources in your entire AWS account. You can add one of the following policies:
- AdministratorAccess
- PowerUserAccess
- ReadOnlyAccess
- ViewOnlyAccess

**Job function policies**
Choose from a list of AWS managed policies that make it possible to access resources in your AWS account that might be relevant to a job within your organization. You can add one of the following policies:
- Billing
- DataScientist
- DatabaseAdministrator
- NetworkAdministrator
- SecurityAudit
- SupportUser
- SystemAdministrator

For detailed descriptions of the available common permission policies and job function policies, see [AWS managed policies for job functions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_job-functions.html) in the *AWS Identity and Access Management user guide*.

For instructions on how to create a permission set, see [Create, manage, and delete permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html).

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetpredefined.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetpredefined.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/referencingpermissionsets.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed trust policy lets an `AdministratorAccess` permission set role assume an IAM role, which relates to the roles that IAM Identity Center creates from permission sets.
- Caution: the borrowed trust policy names the account root (`arn:aws:iam::111122223333:root`) as principal and an `AdministratorAccess` permission set role pattern with a trailing wildcard; it is an intentionally broad official example, so narrow the principal and the role pattern before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Manage AWS accounts with permission sets](./permissionsetsconcept.md)
- [Custom permissions for AWS managed and customer managed policies](./permissionsetcustom.md)
- [Create, manage, and delete permission sets](./permissionsets.md)
