---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html
---

# Example policies for administering IAM resources

## Signature / Usage

Following are examples of IAM policies that allow users to perform tasks associated with managing IAM users, groups, and credentials. This includes policies that permit users manage their own passwords, access keys, and multi-factor authentication (MFA) devices.

For examples of policies that let users perform tasks with other AWS services, like Amazon S3, Amazon EC2, and DynamoDB, see [Example IAM identity-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.html).

**Topics**
- [Allow a user to list the account's groups, users, policies, and more for reporting purposes](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html#iampolicy-example-userlistall)
- [Allow a user to manage a group's membership](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html#iampolicy-example-usermanagegroups)
- [Allow a user to manage IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html#creds-policies-users)
- [Allow users to set account password policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html#creds-policies-set-password-policy)
- [Allow users to generate and retrieve IAM credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html#iampolicy-generate-credential-report)
- [Allow all IAM actions (admin access)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html#creds-policies-all-iam)

### Allow a user to list the account's groups, users, policies, and more for reporting purposes

The following policy allows the user to call any IAM action that starts with the string `Get` or `List`, and to generate reports. To view the example policy, see [IAM: Allows read-only access to the IAM console](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_read-only-console.html).

### Allow a user to manage a group's membership

The following policy allows the user to update the membership of the group called *MarketingGroup*. To view the example policy, see [IAM: Allows managing a group's membership programmatically and in the console](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_manage-group-membership.html).

### Allow a user to manage IAM users

The following policy allows a user to perform all the tasks associated with managing IAM users but not to perform actions on other entities, such as creating groups or policies. Allowed actions include these:
- Creating the user (the [`CreateUser`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateUser.html) action).
- Deleting the user. This task requires permissions to perform all of the following actions: [`DeleteSigningCertificate`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteSigningCertificate.html), [`DeleteLoginProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteLoginProfile.html), [`RemoveUserFromGroup`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_RemoveUserFromGroup.html), and [`DeleteUser`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteUser.html).
- Listing users in the account and in groups (the [`GetUser`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUser.html), [`ListUsers`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListUsers.html) and [`ListGroupsForUser`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListGroupsForUser.html) actions).
- Listing and removing policies for the user (the [`ListUserPolicies`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListUserPolicies.html), [`ListAttachedUserPolicies`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedUserPolicies.html), [`DetachUserPolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachUserPolicy.html), [`DeleteUserPolicy`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteUserPolicy.html) actions)
- Renaming or changing the path for the user (the [`UpdateUser`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateUser.html) action). The `Resource` element must include an ARN that covers both the source path and the target path. For more information on paths, see [Friendly names and paths](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-friendly-names).

Adapted (not in the official docs): `iam:DeleteSigningCertificate`, `iam:DeleteLoginProfile`, `iam:DeleteAccessKey`, `iam:DeactivateMFADevice`, `iam:DeleteVirtualMFADevice`, `iam:DeleteSSHPublicKey` and `iam:DeleteServiceSpecificCredential` are added to the first statement, because deleting a user requires removing these items first and the source policy omits them.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowUsersToPerformUserActions",
            "Effect": "Allow",
            "Action": [
                "iam:ListPolicies",
                "iam:GetPolicy",
                "iam:UpdateUser",
                "iam:AttachUserPolicy",
                "iam:ListEntitiesForPolicy",
                "iam:DeleteUserPolicy",
                "iam:DeleteUser",
                "iam:DeleteSigningCertificate",
                "iam:DeleteLoginProfile",
                "iam:DeleteAccessKey",
                "iam:DeactivateMFADevice",
                "iam:DeleteVirtualMFADevice",
                "iam:DeleteSSHPublicKey",
                "iam:DeleteServiceSpecificCredential",
                "iam:ListUserPolicies",
                "iam:CreateUser",
                "iam:RemoveUserFromGroup",
                "iam:AddUserToGroup",
                "iam:GetUserPolicy",
                "iam:ListGroupsForUser",
                "iam:PutUserPolicy",
                "iam:ListAttachedUserPolicies",
                "iam:ListUsers",
                "iam:GetUser",
                "iam:DetachUserPolicy"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AllowUsersToSeeStatsOnIAMConsoleDashboard",
            "Effect": "Allow",
            "Action": [
                "iam:GetAccount*",
                "iam:ListAccount*"
            ],
            "Resource": "*"
        }
    ]
}
```

A number of the permissions included in the preceding policy allow the user to perform tasks in the AWS Management Console. Users who perform user-related tasks from the [AWS CLI](http://aws.amazon.com/cli/), the [AWS SDKs](http://aws.amazon.com/tools/), or the IAM HTTP query API only might not need certain permissions. For example, if users already know the ARN of policies to detach from a user, they do not need the `iam:ListAttachedUserPolicies` permission. The exact list of permissions that a user requires depends on the tasks that the user must perform while managing other users.

The following permissions in the policy allow access to user tasks via the AWS Management Console:
- `iam:GetAccount*`
- `iam:ListAccount*`

### Allow users to set account password policy

You might give some users permissions to get and update the [password policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords_account-policy.html) of your AWS account. To view the example policy, see [IAM: Allows setting the account password requirements programmatically and in the console](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_set-account-pass-policy.html).

### Allow users to generate and retrieve IAM credential reports

You can give users permission to generate and download a report that lists all users in your AWS account. The report also lists the status of various user credentials, including passwords, access keys, MFA devices, and signing certificates. For more information about credential reports, see [Generate credential reports for your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_getting-report.html). To view the example policy, see [IAM: Generate and retrieve IAM credential reports](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-credential-report.html).

### Allow all IAM actions (admin access)

You might give some users administrative permissions to perform all actions in IAM, including managing passwords, access keys, MFA devices, and user certificates. The following example policy grants these permissions.

> [!WARNING]
> When you give a user full access to IAM, there is no limit to the permissions that user can grant to him/herself or others. The user can create new IAM entities (users or roles) and grant those entities full access to all resources in your AWS account. When you give a user full access to IAM, you are effectively giving them full access to all resources in your AWS account. This includes access to delete all resources. You should grant these permissions to only trusted administrators, and you should enforce multi-factor authentication (MFA) for these administrators.

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": "iam:*",
    "Resource": "*"
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_delegate-permissions_examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the examples are intentionally broad: `"iam:*"` on `"Resource": "*"` grants full IAM access (see the warning in the page), and the user-management actions use `"Resource": "*"`; grant them only to trusted administrators, enforce MFA for them, and narrow the actions and resources where possible.
- Adapted from the official docs: the in-page links of the topic list are written as absolute URLs of this page (explicit anchors such as `#creds-policies-users` of the source that this page's headings do not have).

- Corrected from the official docs: the source policy omits `iam:DeleteSigningCertificate` and `iam:DeleteLoginProfile`, which the text lists as required for deleting a user. Per the DeleteUser API page (`aws-iam` `references/api/iam/operations-1.md`), the user's password, access keys, signing certificate, SSH public key, Git (service-specific) credentials, MFA device, inline policies, attached managed policies and group memberships must be removed first or the deletion fails, so `iam:DeleteAccessKey`, `iam:DeactivateMFADevice`, `iam:DeleteVirtualMFADevice`, `iam:DeleteSSHPublicKey` and `iam:DeleteServiceSpecificCredential` are also added in the example above (`iam:DeleteUserPolicy`, `iam:DetachUserPolicy` and `iam:RemoveUserFromGroup` were already present).

## Related

- [access-management](./README.md)
- [Permissions required to access IAM resources](./access-permissions-required.md)
