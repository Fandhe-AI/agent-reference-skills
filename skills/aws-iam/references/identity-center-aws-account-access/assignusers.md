---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.html
---

# Assign user or group access to AWS accounts

## Signature / Usage

Use the following procedure to assign single sign-on access to users and groups in your connected directory and use permission sets to determine their level of access.

To check existing user and group access, see [View and change a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoviewandchangepermissionset.html).

> [!NOTE]
> To simplify administration of access permissions, we recommended that you assign access directly to groups rather than to individual users. With groups you can grant or deny permissions to groups of users rather than having to apply those permissions to each individual. If a user moves to a different organization, you simply move that user to a different group and they automatically receive the permissions that are needed for the new organization.

**To assign user or group access to AWS accounts**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

   > [!NOTE]
   > Make sure that the IAM Identity Center console is using the Region where your AWS Managed Microsoft AD directory is located before you move to the next step.

1. In the navigation pane, under **Multi-account permissions**, choose **AWS accounts**.

1. On the **AWS accounts** page, a tree view list of your organization displays. Select the checkbox next to the AWS account to which you want to assign access. If you are setting up administrative access for IAM Identity Center, select the checkbox next to the management account .

   > [!NOTE]
   > You can select up to 10 AWS accounts at a time per permission set when you assign single sign-on access to users and groups. To assign more than 10 AWS accounts to the same set of users and groups, repeat this procedure as required for the additional accounts. When prompted, select the same users, groups, and permission set.

1. Choose **Assign users or groups**.

1. For **Step 1: Select users and groups**, on the **Assign users and groups to "{{AWS-account-name}}"** page, do the following:

   1. On the **Users** tab, select one or more users to whom to grant single sign-on access.

      To filter the results, start typing the name of the user that you want in the search box.

   1. On the **Groups **tab, select one or more groups to which to grant single sign-on access.

      To filter the results, start typing the name of the group that you want in the search box.

   1. To display the users and groups that you selected, choose the sideways triangle next to **Selected users and groups**.

   1. After you confirm that the correct users and groups are selected, choose **Next**.

1. For **Step 2: Select permission sets**, on the **Assign permission sets to "{{AWS-account-name}}"** page, do the following:

   1. Select one or more permission sets. If required, you can create and select new permission sets.
      - To select one or more existing permission sets, under **Permission sets**, select the permission sets that you want to apply to the users and groups that you selected in the previous step.
      - To create one or more new permission sets, choose **Create permission set**, and follow the steps in [Create a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocreatepermissionset.html). After you create the permission sets that you want to apply, in the IAM Identity Center console, return to **AWS accounts** and follow the instructions until you reach **Step 2: Select permission sets**. When you reach this step, select the new permission sets that you created, and proceed to the next step in this procedure.

   1. After you confirm that the correct permission sets are selected, choose **Next**.

1. For **Step 3: Review and Submit**, on the **Review and submit assignments to "{{AWS-account-name}}"** page, do the following:

   1. Review the selected users, groups, and permission sets.

   1. After you confirm that the correct users, groups, and permission sets are selected, choose **Submit**.

**Considerations**

- The user and group assignment process might take a few minutes to complete. Leave this page open until the process successfully completes.

  > [!NOTE]
  > You might need to grant users or groups permissions to operate in the AWS Organizations management account. Because it is a highly privileged account, additional security restrictions require you to have the [IAMFullAccess](https://console.aws.amazon.com/iam/home#policies/arn:aws:iam::aws:policy/IAMFullAccess) policy or equivalent permissions before you can set this up. These additional security restrictions are not required for any of the member accounts in your AWS organization.

1. If either of the following applies, follow the steps in [Prompt users for MFA](https://docs.aws.amazon.com/singlesignon/latest/userguide/mfa-getting-started.html) to enable MFA for IAM Identity Center:
   - You're using the default Identity Center directory as your identity source.
   - You're using an AWS Managed Microsoft AD directory or a self-managed directory in Active Directory as your identity source and you are not using RADIUS MFA with AWS Directory Service.

     > [!NOTE]
     > If you are using an external identity provider, note that the external IdP, not IAM Identity Center, manages MFA settings. MFA in IAM Identity Center is not supported for use by external IdPs.

When you set up account access for the administrative user, IAM Identity Center creates a corresponding IAM role. This role, which is controlled by IAM Identity Center, is created in the relevant AWS account, and the policies specified in the permission set are attached to the role.

Alternatively, you can use [AWS CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_SSO.html) to create and assign permission sets and assign users to those permission sets. Users can then [sign in to the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosignin.html) or use [AWS Command Line Interface (AWS CLI)](https://docs.aws.amazon.com/singlesignon/latest/userguide/integrating-aws-cli.html) commands.

> [!NOTE]
> This topic covers assigning access using permission sets. To assign existing IAM roles to IAM Identity Center users and groups — with the full IAM role feature set — see [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html) in the *IAM User Guide*.

### Remove user and group access to an AWS account

Use this procedure to remove single sign-on access to an AWS account for one or more users and groups in your connected directory. Alternatively, you can use the [delete-account-assignment](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/delete-account-assignment.html) AWS CLI.

> [!NOTE]
> When you need to deprovision IAM Identity Center users or groups, you should first [remove any assignments of permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoremovepermissionset.html) from your users and groups before deleting the users and groups.

**To remove user and group access to an AWS account**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. In the navigation pane, under **Multi-account permissions**, choose **AWS accounts**.

1. On the **AWS accounts** page, a tree view list of your organization appears. Select the name of the AWS account that contains the users and groups for whom you want to remove single sign-on access.

1. On the **Overview** page for the AWS account, under **Assigned users and groups**, select the name of one or more users or groups, and choose **Remove access**.

1. In the **Remove access** dialog box, confirm that the names of the users or groups are correct, and choose **Remove access**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "sso:AttachManagedPolicyToPermissionSet",
                "sso:CreateAccountAssignment",
                "sso:CreatePermissionSet",
                "sso:DeleteAccountAssignment",
                "sso:DeleteInlinePolicyFromPermissionSet",
                "sso:DeletePermissionSet",
                "sso:DetachManagedPolicyFromPermissionSet",
                "sso:ProvisionPermissionSet",
                "sso:PutInlinePolicyToPermissionSet",
                "sso:UpdatePermissionSet"
            ],
            "Resource": "*"
        },
        {
            "Sid": "IAMListPermissions",
            "Effect": "Allow",
            "Action": [
                "iam:ListRoles",
                "iam:ListPolicies"
            ],
            "Resource": "*"
        },
        {
            "Sid": "AccessToSSOProvisionedRoles",
            "Effect": "Allow",
            "Action": [
                "iam:AttachRolePolicy",
                "iam:CreateRole",
                "iam:DeleteRole",
                "iam:DeleteRolePolicy",
                "iam:DetachRolePolicy",
                "iam:GetRole",
                "iam:ListAttachedRolePolicies",
                "iam:ListRolePolicies",
                "iam:PutRolePolicy",
                "iam:UpdateRole",
                "iam:UpdateRoleDescription"
            ],
            "Resource": "arn:aws:iam::*:role/aws-reserved/sso.amazonaws.com/*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "iam:GetSAMLProvider"
            ],
            "Resource": "arn:aws:iam::*:saml-provider/AWSSSO_*_DO_NOT_DELETE"
        }
    ]
}
```

## Notes

<!-- markdownlint-disable-file MD037 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoremoveaccess.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoremoveaccess.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Remove user and group access to an AWS account" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy ("Allow a user to manage permissions to AWS accounts in IAM Identity Center") allows the permission set and account assignment actions (for example `sso:CreatePermissionSet`, `sso:UpdatePermissionSet`, `sso:CreateAccountAssignment`), which relates to this page.
- Caution: the borrowed policy allows the listed `sso:` and `iam:List*` actions on `"Resource": "*"`; it is an intentionally broad official example, so narrow the actions and resources to what the administrator needs before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Configure access to AWS accounts](./manage-your-accounts.md)
- [Create a permission set](./howtocreatepermissionset.md)
- [View and change a permission set](./howtoviewandchangepermissionset.md)
