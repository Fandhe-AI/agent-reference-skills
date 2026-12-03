---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/resource_examples_iam_policies_resource_account.html
---

# AWS: Deny access to resources outside your account except AWS managed IAM policies

## Signature / Usage

Using `aws:ResourceAccount` in your identity-based policies can impact the user or the role's ability to utilize some services that require interaction with resources in accounts owned by a service.

You can create a policy with an exception to allow for AWS managed IAM policies. A service-managed account outside of your AWS Organizations owns Managed IAM Policies. There are four IAM actions that list and retrieve AWS-managed policies. Use these actions in the [`NotAction`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.html) element of the statement. `AllowAccessToResourcesInSpecificAccountsAndSpecificService1` in the policy.

### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AllowAccessToResourcesInSpecificAccountsAndSpecificService1",
      "Effect": "Deny",
      "NotAction": [
        "iam:GetPolicy",
        "iam:GetPolicyVersion",
        "iam:ListEntitiesForPolicy",
        "iam:ListPolicies"
      ],
      "Resource": "*",
      "Condition": {
        "StringNotEquals": {
          "aws:ResourceAccount": [
            "111122223333"
          ]
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/resource_examples_iam_policies_resource_account.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/resource_examples_iam_policies_resource_account.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `Deny` statement uses `NotAction` and `"Resource": "*"`, limited only by its `Condition`; it is an intentionally broad official example, so check the condition and the identities it is attached to before real use.
- Note: the last sentence of the source intro is a fragment ("`AllowAccessToResourcesInSpecificAccountsAndSpecificService1` in the policy."); it names the `Sid` of the statement that holds the `NotAction` exception.

## Related

- [access-management](./README.md)
- [AWS: Deny access to Amazon S3 resources outside your account except AWS Data Exchange](./reference-policies-examples-resource-account-data-exch.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
