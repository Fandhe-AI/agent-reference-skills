---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-api.html
---

# Create IAM policies (AWS API)

## Signature / Usage

A [policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) is an entity that, when attached to an identity or resource, defines their permissions. You can use the AWS API to create *customer managed policies* in IAM. Customer managed policies are standalone policies that you administer in your own AWS account. As a [best practice](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), we recommend that you use IAM Access Analyzer to validate your IAM policies to ensure secure and functional permissions. By [validating your policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html) you can address any errors or recommendations before you attach the policies to identities (users, groups, and roles) in your AWS account.

The number and size of IAM resources in an AWS account are limited. For more information, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

### Creating IAM policies (AWS API)

You can create an IAM customer managed policy or an inline policy using the AWS API.

**To create a customer managed policy (AWS API)**  
Call the following operation:
- [CreatePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreatePolicy.html)

**To create an inline policy for an IAM identity (group, user, or role) (AWS API)**  
Call one of the following operations:
- [PutGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutGroupPolicy.html)
- [PutRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePolicy.html)
- [PutUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutUserPolicy.html)

> [!NOTE]
> You can't use IAM to embed an inline policy for a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)*.

**To validate a customer managed policy (AWS API)**  
Call the following IAM Access Analyzer operation:
- [ValidatePolicy](https://docs.aws.amazon.com/access-analyzer/latest/APIReference/API_ValidatePolicy.html)

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "FirstStatement",
      "Effect": "Allow",
      "Action": ["iam:ChangePassword"],
      "Resource": "*"
    },
    {
      "Sid": "SecondStatement",
      "Effect": "Allow",
      "Action": "s3:ListAllMyBuckets",
      "Resource": "*"
    },
    {
      "Sid": "ThirdStatement",
      "Effect": "Allow",
      "Action": [
        "s3:List*",
        "s3:Get*"
      ],
      "Resource": [
        "arn:aws:s3:::amzn-s3-demo-bucket-confidential-data",
        "arn:aws:s3:::amzn-s3-demo-bucket-confidential-data/*"
      ],
      "Condition": {"Bool": {"aws:MultiFactorAuthPresent": "true"}}
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-api.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-api.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; an identity-based policy document of the kind created on this page. It uses `"Resource": "*"` in two statements and is an illustration, not a recommended policy.

## Related

- [access-management](./README.md)
- [Manage IAM policies](./access-policies-manage.md)
- [Create IAM policies (console)](./access-policies-create-console.md)
- [Create IAM policies (AWS CLI)](./access-policies-create-cli.md)
- [Managed policies and inline policies](./access-policies-managed-vs-inline.md)
