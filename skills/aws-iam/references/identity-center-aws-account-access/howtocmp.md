---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocmp.html
---

# Use IAM policies in permission sets

## Signature / Usage

In [Create a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocreatepermissionset.html), you learned how to add policies, including customer managed policies and permissions boundaries, to a permission set. When you add customer managed policies and permissions to a permission set, IAM Identity Center doesn't create a policy in any AWS accounts. You must instead create those policies in advance in each account where you want to assign your permission set, and match them to the name and path specifications of your permission set. When you assign a permission set to an AWS account in your organization, IAM Identity Center creates an [AWS Identity and Access Management (IAM) role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) and attaches your [IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) to that role.

**Considerations**
- To use permission sets, you'll need to use an Organization instance of IAM Identity Center. For more information, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).
- Before you assign your permission set with IAM policies, you must prepare your member account. The name of an IAM policy in your member account must be a match to the name of the policy in your management account. IAM Identity Center fails to assign the permission set if the policy doesn't exist in your member account.

  > [!NOTE]
  > When a customer managed policy is attached to a permission set, the name of the policy is not case sensitive.
- The permissions that the policy grants do not have to be an exact match between accounts.

### Assign an IAM policy to a permission set

1. Create an IAM policy in each of the AWS accounts where you want to assign the permission set.

1. Assign permissions to the IAM policy. You can assign different permissions in different accounts. For a consistent experience, configure and maintain identical permissions in each policy. You can use automation resources like AWS CloudFormation StackSets to create copies of an IAM policy with the same name and permissions in each member account. For more information about CloudFormation StackSets, see [Working with AWS CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/what-is-cfnstacksets.html) in the *AWS CloudFormation User guide*.

1. Create a permission set in your management account and add your IAM policy under **Customer managed policies** or **Permissions boundary**. For more details about how to create a permission set, See [Create a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocreatepermissionset.html).

1. Add any inline policies, AWS managed policies, or additional IAM policies that you have prepared.

1. Create and assign your permission set.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocmp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocmp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/referencingpermissionsets.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed trust policy lets an `AdministratorAccess` permission set role assume an IAM role, which relates to the roles that IAM Identity Center creates from permission sets.
- Caution: the borrowed trust policy names the account root (`arn:aws:iam::111122223333:root`) as principal and an `AdministratorAccess` permission set role pattern with a trailing wildcard; it is an intentionally broad official example, so narrow the principal and the role pattern before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Create a permission set](./howtocreatepermissionset.md)
- [Custom permissions for AWS managed and customer managed policies](./permissionsetcustom.md)
