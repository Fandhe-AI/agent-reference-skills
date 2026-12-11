---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_list.html
---

# View IAM users

## Signature / Usage

You can list the IAM users in your AWS account or in a specific IAM group, and list all the IAM groups that a user is in. For information about the permissions that you need in order to list users, see [Permissions required to access IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_permissions-required.html).

### To list all the IAM users in your account

#### Console

1. Follow the sign-in procedure appropriate to your user type as described in the topic [How to sign in to AWS](https://docs.aws.amazon.com/signin/latest/userguide/how-to-sign-in.html) in the *AWS Sign-In User Guide*.

1. On the **IAM Console Home** page, in the left navigation pane, enter your query in the **Search IAM** text box.

1. In the navigation pane, choose **Users**.

The console displays the IAM users in your AWS account.

#### AWS CLI

Run the following command:
- [`aws iam list-users`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-users.html)

#### API

Call the following operation:
- [`ListUsers`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListUsers.html)

### To list the IAM users in an IAM group

#### Console

1. Follow the sign-in procedure appropriate to your user type as described in the topic [How to sign in to AWS](https://docs.aws.amazon.com/signin/latest/userguide/how-to-sign-in.html) in the *AWS Sign-In User Guide*.

1. On the **IAM Console Home** page, in the left navigation pane, enter your query in the **Search IAM** text box.

1. In the navigation pane, choose **User groups**.

1. Choose the name of the user group.

The IAM users that are members of the group are listed on the **Users** tab.

#### AWS CLI

Run the following command:
- [`aws iam get-group`](https://docs.aws.amazon.com/cli/latest/reference/iam/get-group.html)

#### API

Call the following operation:
- [`GetGroup`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetGroup.html)

### To list all the IAM groups that a user is in

#### Console

1. Follow the sign-in procedure appropriate to your user type as described in the topic [How to sign in to AWS](https://docs.aws.amazon.com/signin/latest/userguide/how-to-sign-in.html) in the *AWS Sign-In User Guide*.

1. On the **IAM Console Home** page, in the left navigation pane, enter your query in the **Search IAM** text box.

1. In the navigation pane, choose **Users**.

1. In the **Users** list, choose the name of the IAM user.

1. Select the **Groups** tab to display the list of groups that include the current user.

#### AWS CLI

Run the following command:
- [`aws iam list-groups-for-user`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-groups-for-user.html)

#### API

Call the following operation:
- [`ListGroupsForUser`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListGroupsForUser.html)

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_rename.html

```
arn:aws:iam::111122223333:user/division_abc/subdivision_xyz/Richard
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_list.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_list.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_rename.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page covers listing and managing IAM users, and the borrowed fence is an IAM user ARN that includes a path.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [identities](./README.md)
- [Create an IAM user in your AWS account](./id-users-create.md)
- [Rename an IAM user](./id-users-rename.md)
