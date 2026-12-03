---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-cli.html
---

# Create IAM policies (AWS CLI)

## Signature / Usage

A [policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) is an entity that, when attached to an identity or resource, defines their permissions. You can use the AWS CLI to create *customer managed policies* in IAM. Customer managed policies are standalone policies that you administer in your own AWS account. As a [best practice](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), we recommend that you use IAM Access Analyzer to validate your IAM policies to ensure secure and functional permissions. By [validating your policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html) you can address any errors or recommendations before you attach the policies to identities (users, groups, and roles) in your AWS account.

The number and size of IAM resources in an AWS account are limited. For more information, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

### Creating IAM policies (AWS CLI)

You can create an IAM customer managed policy or an inline policy using the AWS Command Line Interface (AWS CLI).

**To create a customer managed policy (AWS CLI)**  
Use the following command:
- [create-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/create-policy.html)

**To create an inline policy for an IAM identity (group, user or role) (AWS CLI)**  
Use one of the following commands:
- [put-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/put-group-policy.html)
- [put-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/put-role-policy.html)
- [put-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/put-user-policy.html)

> [!NOTE]
> You can't use IAM to embed an inline policy for a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)*.

**To validate a customer managed policy (AWS CLI)**  
Use the following IAM Access Analyzer command:
- [validate-policy](https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/validate-policy.html)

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

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-cli.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-cli.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; an identity-based policy document of the kind created on this page. It uses `"Resource": "*"` in two statements and is an illustration, not a recommended policy.

## Related

- [access-management](./README.md)
- [Manage IAM policies](./access-policies-manage.md)
- [Create IAM policies (console)](./access-policies-create-console.md)
- [Create IAM policies (AWS API)](./access-policies-create-api.md)
- [Managed policies and inline policies](./access-policies-managed-vs-inline.md)
