---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete-cli.html
---

# Delete IAM policies (AWS CLI)

## Signature / Usage

You can use the AWS Command Line Interface (AWS CLI) to delete *customer managed policies* and *inline policies* in IAM. The number and size of IAM resources in an AWS account are limited. For more information, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

> [!NOTE]
> Deletion of IAM policies is permanent. After the policy is deleted it cannot be recovered.

For more information about IAM policy structure and syntax, see [Policies and permissions in AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) and the [IAM JSON policy element reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html).

For more information about the difference between managed and inline policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html).

### Prerequisites

Before you delete a policy, you should review its recent service-level activity. This is important because you don't want to remove access from a principal (person or application) who is using it. For more information about viewing last accessed information, see [Refine permissions in AWS using last accessed information](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html).

### Deleting customer managed policies (AWS CLI)

You can delete a customer managed policy from the AWS Command Line Interface.

**To delete a customer managed policy (AWS CLI)**

1. (Optional) To view information about a policy, run the following commands:
   - To list managed policies: [list-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-policies.html)
   - To retrieve detailed information about a managed policy: [get-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-policy.html)

1. (Optional) To find out about the relationships between the policies and identities, run the following commands:
   - To list the identities (IAM users, IAM groups, and IAM roles) to which a managed policy is attached, run the following command:
     - [list-entities-for-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/list-entities-for-policy.html)
   - To list the managed policies attached to an identity (a user, user group, or role), run one of the following commands:
     - [list-attached-user-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-user-policies.html)
     - [list-attached-group-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-group-policies.html)
     - [list-attached-role-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-role-policies.html)

1. To delete a customer managed policy, run the following command:
   - [delete-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-policy.html)

### Deleting inline policies (AWS CLI)

You can delete an inline policy from the AWS CLI.

**To delete an inline policy (AWS CLI)**

1. (Optional) To list all inline policies that are attached to an identity (user, user group, role), use one of the following commands:
   - [aws iam list-user-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-user-policies.html)
   - [aws iam list-group-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-group-policies.html)
   - [aws iam list-role-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-role-policies.html)

1. (Optional) To retrieve an inline policy document that is embedded in an identity (user, user group, or role), use one of the following commands:
   - [aws iam get-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-user-policy.html)
   - [aws iam get-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-group-policy.html)
   - [aws iam get-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-role-policy.html)

1. To delete an inline policy from an identity (user, user group, or role that is not a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)*), use one of the following commands:
   - [aws iam delete-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-user-policy.html)
   - [aws iam delete-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-group-policy.html)
   - [aws iam delete-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-role-policy.html)

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_controlling.html

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": [
      "iam:CreatePolicy",
      "iam:CreatePolicyVersion",
      "iam:DeletePolicy",
      "iam:DeletePolicyVersion",
      "iam:GetPolicy",
      "iam:GetPolicyVersion",
      "iam:ListPolicies",
      "iam:ListPolicyVersions",
      "iam:SetDefaultPolicyVersion"
    ],
    "Resource": "*"
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete-cli.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete-cli.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_controlling.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; an identity-based policy that allows `iam:DeletePolicy` and `iam:DeletePolicyVersion` (together with the other managed policy actions), which controls who can delete a customer managed policy or one of its versions.
- Caution: the borrowed policy uses `"Resource": "*"`, which covers every policy in the account; it is an intentionally broad official example, so limit `Resource` to the policy ARN you intend to manage before using it outside a sandbox account.
- Caution: deleting an IAM policy is permanent and the source says it cannot be recovered; run the procedures only on the policy you intend to delete.
- Source inconsistency: the source procedure lists the policy and then calls `delete-policy` only, but the `DeletePolicy` API reference of this skill (generated from the aws/api-models-aws Smithy model, see [IAM API operations](../api/iam/operations-1.md)) states that before you can delete a managed policy you must first detach it from all users, groups, and roles it is attached to, and that the policy's other versions must be deleted (deleting the policy deletes its default version); detach the policy (see [Adding and removing IAM identity permissions](./access-policies-manage-attach-detach.md)) and delete its non-default versions before running it.

## Related

- [access-management](./README.md)
- [Manage IAM policies](./access-policies-manage.md)
- [Delete IAM policies (console)](./access-policies-manage-delete-console.md)
- [Delete IAM policies (AWS API)](./access-policies-manage-delete-api.md)
- [Adding and removing IAM identity permissions](./access-policies-manage-attach-detach.md)
- [Managed policies and inline policies](./access-policies-managed-vs-inline.md)
