---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_attach-policy.html
---

# Attach a policy to an IAM user group

## Signature / Usage

You can attach an [AWS managed policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#aws-managed-policies)—that is, a prewritten policy provided by AWS—to a user group, as explained in the following steps. To attach a customer managed policy—that is, a policy with custom permissions that you create—you must first create the policy. For information about creating customer managed policies, see [Define custom IAM permissions with customer managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html).

For more information about permissions and policies, see [Access management for AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_users-manage-group.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowAllUsersToListAllGroups",
            "Effect": "Allow",
            "Action": "iam:ListGroups",
            "Resource": "*"
        },
        {
            "Sid": "AllowAllUsersToViewAndManageThisGroup",
            "Effect": "Allow",
            "Action": "iam:*Group*",
            "Resource": "arn:aws:iam::*:group/{{AllUsers}}"
        },
        {
            "Sid": "LimitGroupManagementAccessToSpecificUsers",
            "Effect": "Deny",
            "Action": [
                "iam:AddUserToGroup",
                "iam:CreateGroup",
                "iam:RemoveUserFromGroup",
                "iam:DeleteGroup",
                "iam:AttachGroupPolicy",
                "iam:UpdateGroup",
                "iam:DetachGroupPolicy",
                "iam:DeleteGroupPolicy",
                "iam:PutGroupPolicy"
            ],
            "Resource": "arn:aws:iam::*:group/{{AllUsers}}",
            "Condition": {
                "StringNotEquals": {
                    "aws:username": [
                        "{{srodriguez}}",
                        "{{mjackson}}",
                        "{{adesai}}"
                    ]
                }
            }
        }
    ]
}
```

### To attach a policy to an IAM group

#### Console

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **User groups** and then choose the name of the group.

1. Choose the **Permissions** tab.

1. Choose **Add permissions** and then choose **Attach policies**.

1. The current policies attached to the user group are displayed in the **Current permissions policies** list. In the list of **Other permissions policies**, select the check box next to the names of the policies to attach. You can use the search box to filter the list of policies by type and policy name.

1. Select the policy you want to attach to your IAM group and choose **Attach policies**.

#### AWS CLI

Run the following command:
- [`aws iam attach-group-policy`](https://docs.aws.amazon.com/cli/latest/reference/iam/attach-group-policy.html)

#### API

Call the following operation:
- [`AttachGroupPolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AttachGroupPolicy.html)

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_attach-policy.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_attach-policy.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_users-manage-group.html (retrieved 2026-12-02): an identity-based policy that includes `iam:AttachGroupPolicy` and `iam:DetachGroupPolicy`; it is in the access-management category of this skill.
- `"Resource": "*"` for `iam:ListGroups` (and `iam:ListUsers` where present) is required because list actions do not support resource-level permissions (see `references/iam-actions/iam-1.md`); do not replace it with an ARN. Only the group actions on a group ARN can be narrowed to specific groups.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [identities](./README.md)
- [Create IAM groups](./id-groups-create.md)
- [Rename an IAM user group](./id-groups-manage-rename.md)
- [Delete an IAM group](./id-groups-manage-delete.md)
