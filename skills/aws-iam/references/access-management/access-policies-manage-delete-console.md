---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete-console.html
---

# Delete IAM policies (console)

## Signature / Usage

### Delete IAM policies

You can delete IAM policies using the AWS Management Console, the AWS Command Line Interface (AWS CLI), or the AWS API.

> [!NOTE]
> Deletion of IAM policies is permanent. After the policy is deleted it cannot be recovered.

For more information about IAM policy structure and syntax, see [Policies and permissions in AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) and the [IAM JSON policy element reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html).

For more information about the difference between managed and inline policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html).

The number and size of IAM resources in an AWS account are limited. For more information, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

### Delete IAM policies (console)

You can use the AWS Management Console to delete *customer managed policies* and *inline policies* in IAM. The number and size of IAM resources in an AWS account are limited. For more information, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

### Prerequisites

Before you delete a policy, you should review its recent service-level activity. This is important because you don't want to remove access from a principal (person or application) who is using it. For more information about viewing last accessed information, see [Refine permissions in AWS using last accessed information](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html).

### Deleting IAM policies (console)

You might need to delete a customer managed policy when it becomes obsolete or no longer aligns with your organization's security requirements and access control needs. By deleting unnecessary policies, you reduce potential security risks associated with outdated or unused policies. You can delete a customer managed policy to remove it from your AWS account. You cannot delete AWS managed policies.

#### Console

**To delete a customer managed policy**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Policies**.

1. Select the radio button next to the customer managed policy to delete. You can use the search box to filter the list of policies.

1. Choose **Actions**, and then choose **Delete**.

1. Follow the instructions to confirm that you want to delete the policy, and then choose **Delete**.

### Deleting inline policies (console)

You might need to delete an inline policy when the specific permissions it grants are no longer required for the IAM user, group, or role to which it's directly attached. Deleting unnecessary inline policies helps reduce the risk of unintended access, especially since inline policies can't be reused or shared across multiple identities like managed policies can. You can delete an inline policy to remove it from your AWS account. You cannot delete AWS managed policies.

#### Console

**To delete an inline policy for an IAM user, group, or role**

1. In the navigation pane, choose **User groups**, **Users**, or **Roles**.

1. Choose the name of the user group, user, or role with the policy that you want to delete. Then choose the **Permissions** tab.

1. Select the checkboxes next to the policies to delete and choose **Remove**. Then, in the confirmation dialog, confirm the removal and deletion of the policy.
   - To delete an inline policy in **Users** or **Roles**, choose **Remove** to confirm the deletion.
   - If you are deleting a single inline policy in **User groups**, type the name of the policy and choose **Delete**. If you are deleting multiple inline policies in **User groups**, type the number of policies you are deleting followed by **inline policies** and choose **Delete**. For example, if you are deleting three inline policies, type **3 inline policies**.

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

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete-console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Delete IAM policies" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_controlling.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; an identity-based policy that allows `iam:DeletePolicy` and `iam:DeletePolicyVersion` (together with the other managed policy actions), which controls who can delete a customer managed policy or one of its versions.
- Caution: the borrowed policy uses `"Resource": "*"`, which covers every policy in the account; it is an intentionally broad official example, so limit `Resource` to the policy ARN you intend to manage before using it outside a sandbox account.
- Caution: deleting an IAM policy is permanent and the source says it cannot be recovered; run the procedures only on the policy you intend to delete.

## Related

- [access-management](./README.md)
- [Manage IAM policies](./access-policies-manage.md)
- [Delete IAM policies (AWS CLI)](./access-policies-manage-delete-cli.md)
- [Delete IAM policies (AWS API)](./access-policies-manage-delete-api.md)
- [Managed policies and inline policies](./access-policies-managed-vs-inline.md)
- [Reviewing last accessed information for your AWS account](../getting-started/getting-started-reduce-permissions-last-accessed.md)
- [Refine permissions in AWS using last accessed information](./access-policies-last-accessed.md)
