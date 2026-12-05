---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtodelegatessoaccess.html
---

# Delegate who can assign single sign-on access to users and groups in the management account

## Signature / Usage

Assigning single sign-on access to the management account using the IAM Identity Center console is a privileged action. By default, only an AWS account root user or a user who has the **AWSSSOMasterAccountAdministrator** and **IAMFullAccess** AWS managed policies attached, can assign single sign-on access to the management account. The **AWSSSOMasterAccountAdministrator** and **IAMFullAccess** policies manage single sign-on access to the management account within an AWS Organizations organization.

Alternatively, you can use AWS CLI to create, attach policies to, and assign permission sets. The following lists the commands for each step:
- To create a permission set: [create-permission-set](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/create-permission-set.html)
- To attach AWS Managed Policy to a permission set: [attach-managed-policy-to-permission-set](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/attach-managed-policy-to-permission-set.html)
- To attach customer managed policy to a permission set: [attach-customer-managed-policy-to-permission-set](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/attach-customer-managed-policy-reference-to-permission-set.html)
- To assign a permission set to a principal: [create-account-assignment](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/create-account-assignment.html)

Use the following steps to delegate permissions to manage single sign-on access to users and groups in your directory.

**To grant permissions to manage single sign-on access to users and groups in your directory**

1. Sign in to the IAM Identity Center console as a root user of the management account or with another user who has administrator permissions to the management account.

1. Follow the steps in [Create a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocreatepermissionset.html) to create a permission set, and then do the following:

   1. On the **Create new permission set** page, select the **Create a custom permission set** check box, and then choose **Next: Details**.

   1. On the **Create new permission set page**, specify a name for the custom permission set and optionally, a description. If required, modify the session duration and specify a relay state URL.

      > [!NOTE]
      > For the relay state URL, you must specify a URL that is in the AWS Management Console. For example:  
      > **https://console.aws.amazon.com/ec2/**  
      > For more information, see [Set relay state for quick access to the AWS Management Console](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtopermrelaystate.html).

   1. Under **What policies do you want to include in your permission set?**, select the **Attach AWS managed policies** check box.

   1. In the list of IAM policies, choose both the **AWSSSOMasterAccountAdministrator** and **IAMFullAccess** AWS managed policies. These policies grant permissions to any user and groups who are assigned access to this permission set in the future.

   1. Choose **Next: Tags**.

   1. Under **Add tags (optional)**, specify values for **Key** and **Value (optional)**, and then choose **Next: Review**. For more information about tags, see [Tagging AWS IAM Identity Center resources](https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging.html).

   1. Review the selections you made, and then choose **Create**.

1. Follow the steps in [Assign user or group access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.html) to assign the appropriate users and groups to the permission set that you just created.

1. Communicate the following to the assigned users: When they sign in to the AWS access portal and choose the **Accounts** tab, they must choose the appropriate role name to be authenticated with the permissions that you just delegated.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtodelegatessoaccess.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/howtodelegatessoaccess.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy ("Allow a user to manage permissions to AWS accounts in IAM Identity Center") allows the permission set and account assignment actions (for example `sso:CreatePermissionSet`, `sso:UpdatePermissionSet`, `sso:CreateAccountAssignment`), which relates to this page.
- Caution: the borrowed policy allows the listed `sso:` and `iam:List*` actions on `"Resource": "*"`; it is an intentionally broad official example, so narrow the actions and resources to what the administrator needs before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Assign user or group access to AWS accounts](./assignusers.md)
- [Create a permission set](./howtocreatepermissionset.md)
- [Create, manage, and delete permission sets](./permissionsets.md)
