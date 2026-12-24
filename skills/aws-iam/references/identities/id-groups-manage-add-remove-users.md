---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_add-remove-users.html
---

# Edit users in IAM groups

## Signature / Usage

Use IAM groups to apply the same permissions policies across multiple users at once. You can then add users to or remove users from an IAM group. This is useful as people enter and leave your organization.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_manage-group-membership.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ViewGroups",
            "Effect": "Allow",
            "Action": [
                "iam:ListGroups",
                "iam:ListUsers",
                "iam:GetUser",
                "iam:ListGroupsForUser"
            ],
            "Resource": "*"
        },
        {
            "Sid": "ViewEditThisGroup",
            "Effect": "Allow",
            "Action": [
                "iam:AddUserToGroup",
                "iam:RemoveUserFromGroup",
                "iam:GetGroup"
            ],
            "Resource": "arn:aws:iam::*:group/{{MarketingTeam}}"
        }
    ]
}
```

### Review policy access

Before you remove a group, use the group details page to review the members (IAM users) of the group, the policies attached to the group on the **Permissions** tab and review recent service-level activity using the **Last Accessed** tab. This helps prevent unintentionally removing access from a principal (person or application) who is using it. For more information about viewing last accessed information, see [Refine permissions in AWS using last accessed information](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html).

### Add an IAM user to an IAM group

#### Console

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **User groups** and then choose the name of the group.

1. Choose the **Users** tab and then choose **Add users**. Select the check box next to the users you want to add.

1. Choose **Add users**.

#### AWS CLI

Run the following command:
- [`aws iam add-user-to-group`](https://docs.aws.amazon.com/cli/latest/reference/iam/add-user-to-group.html)

#### API

Call the following operation:
- [`AddUserToGroup`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AddUserToGroup.html)

### Remove an IAM user from an IAM group

#### Console

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **User groups** and then choose the name of the group.

1. Choose the **Users** tab. Select the check box next to the users you want to remove and then choose **Remove users**.

#### AWS CLI

Run the following command:
- [`aws iam remove-user-from-group`](https://docs.aws.amazon.com/cli/latest/reference/iam/remove-user-from-group.html)

#### API

Call the following operation:
- [`RemoveUserFromGroup`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_RemoveUserFromGroup.html)

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_add-remove-users.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_add-remove-users.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_manage-group-membership.html (retrieved 2026-12-02): a policy that allows `iam:AddUserToGroup` and `iam:RemoveUserFromGroup`; it is in the access-management category of this skill.
- The `"Resource": "*"` in the example policy is required: `iam:ListGroups` and `iam:ListUsers` do not support resource-level permissions (see `references/iam-actions/iam-1.md`, where the resource type is not listed), so do not replace it with an ARN. Narrow only the actions that support resource ARNs.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [identities](./README.md)
- [Create IAM groups](./id-groups-create.md)
- [View IAM groups](./id-groups-manage-list.md)
- [Attach a policy to an IAM user group](./id-groups-manage-attach-policy.md)
