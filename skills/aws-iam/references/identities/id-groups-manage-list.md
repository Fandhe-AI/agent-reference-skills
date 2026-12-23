---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_list.html
---

# View IAM groups

## Signature / Usage

You can list all the IAM groups in your account, list the users in a user group, and list the IAM groups a user belongs to. If you use the CLI or API, you can list all the IAM groups with a particular path prefix.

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

### Console

To list all IAM groups in your account:
- In the navigation pane , choose **User groups**.

To list the IAM users in a specific IAM group:
- In the navigation pane, choose **User groups**. Then choose the name of the group to open the group details page. Review the **Users** tab to see the group membership.

To list all the IAM groups that a user is in:
- In the navigation pane, choose **Users**. Then choose the user name to open the user details page. Choose the **Groups** tab to see a list of the groups to which the user belongs.

### AWS CLI

To list all IAM groups in your account:
- [aws iam list-groups](https://docs.aws.amazon.com/cli/latest/reference/iam/list-groups.html)

To list the users in a specific IAM group:
- [aws iam get-group](https://docs.aws.amazon.com/cli/latest/reference/iam/get-group.html)

To list all the IAM groups that a user is in:
- [aws iam list-groups-for-user](https://docs.aws.amazon.com/cli/latest/reference/iam/list-groups-for-user.html)

### API

To list all IAM groups in your account:
- [ListGroups](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListGroups.html)

To list the users in a specific IAM group:
- [GetGroup](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetGroup.html)

To list all the IAM groups that a user is in:
- [ListGroupsForUser](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListGroupsForUser.html)

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_list.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_groups_manage_list.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_manage-group-membership.html (retrieved 2026-12-02): a policy that includes `iam:ListGroups` and `iam:GetGroup`, the actions used to view groups; it is in the access-management category of this skill.
- The `"Resource": "*"` in the example policy is required: `iam:ListGroups` and `iam:ListUsers` do not support resource-level permissions (see `references/iam-actions/iam-1.md`, where the resource type is not listed), so do not replace it with an ARN. Narrow only the actions that support resource ARNs.

## Related

- [identities](./README.md)
- [Create IAM groups](./id-groups-create.md)
- [Edit users in IAM groups](./id-groups-manage-add-remove-users.md)
