---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html
---

# Create, manage, and delete permission sets

## Signature / Usage

Permission sets define the level of access that users and groups have to an AWS account. Permission sets are stored in IAM Identity Center and can be provisioned to one or more AWS accounts. You can assign more than one permission set to a user. For more information about permission sets and how they are used in IAM Identity Center, see [Manage AWS accounts with permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html).

> [!NOTE]
> You can search and sort permission sets by name in the IAM Identity Center console.

Keep the following considerations in mind when creating permissions sets:
- **Organization instance**

  To use permission sets, you'll need to use an Organization instance of IAM Identity Center. For more information, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).
- **Start with a predefined permission set**

  With a predefined permission set, which uses [predefined permissions](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetpredefined.html), you choose a single AWS managed policy from a list of available policies. Each policy grants a specific level of access to AWS services and resources or permissions for a common job function. For information about each of these policies, see [AWS managed policies for job functions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_job-functions.html). After you have collected usage data you can refine the permission set to be more restrictive.
- **Limit management session duration to reasonable work periods**

  When users federate into their AWS account and use the AWS Management Console or the AWS Command Line Interface (AWS CLI), IAM Identity Center uses the session duration setting on the permission set to control the duration of the session. When the user session reaches the session duration they are signed out of the console and asked to sign in again. As a security best practice, we recommend that you do not set the session duration length longer than is needed to perform the role. By default, the value for **Session duration** is one hour. You can specify a maximum value of 12 hours. For more information, see [Set session duration for AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosessionduration.html).
- **Limit workforce user portal session duration**

  Workforce users use portal sessions to choose roles and access applications. By default, the value for **Maximum session duration**, which determines the length of time that a workforce user can be signed in to the AWS access portal before they must re-authenticate, is eight hours. You can specify a maximum value of 90 days. For more information, see [Configure the session duration in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-user-session.html).
- **Use the role that provides least-privilege permissions **

  Each permission set that you create and assign to your user appears as an available role in the AWS access portal. When you sign in to the portal as that user, choose the role that corresponds to the most restrictive permission set that you can use to perform tasks in the account, rather than `AdministratorAccess`. Test your permission sets to verify they provide the necessary access before sending the user invitation.

> [!NOTE]
> You can also use [AWS CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/AWS_SSO.html) to create and assign permission sets and assign users to those permission sets.

### Delegate permission set administration

IAM Identity Center enables you to delegate management of permission sets and assignments in accounts by creating [IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) that reference the [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of IAM Identity Center resources. For example, you can create policies that enable different administrators to manage assignments in specified accounts for permission sets with specific tags.

> [!NOTE]
> To use permission sets, you'll need to use an Organization instance of IAM Identity Center. For more information, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).

You can use either of the following methods to create these types of policies.
- (Recommended) Create [permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html) in IAM Identity Center, each with a different policy, and assign the permission sets to different users or groups. This enables you to manage administrative permissions for users who sign in using your chosen [IAM Identity Center identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source.html).
- Create custom policies in IAM, and then attach them to IAM roles that your administrators assume. For information about roles, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) to get their assigned IAM Identity Center administrative permissions.

> [!IMPORTANT]
> IAM Identity Center resource ARNs are case sensitive.

The following shows the proper case for referencing the IAM Identity Center permission set and account resource types.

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

## Options / Props

### Delegate permission set administration

| Resource Types | ARN | Context Keys |
| --- | --- | --- |
| PermissionSet | arn:${Partition}:sso:::permissionSet/${InstanceId}/${PermissionSetId} | aws:ResourceTag/${TagKey} |
| Account | arn:${Partition}:sso:::account/${AccountId} | Not Applicable |

## Notes

<!-- markdownlint-disable-file MD037 -->

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetdelegation.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetdelegation.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Delegate permission set administration" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-id-policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed policy ("Allow a user to manage permissions to AWS accounts in IAM Identity Center") allows the permission set and account assignment actions (for example `sso:CreatePermissionSet`, `sso:UpdatePermissionSet`, `sso:CreateAccountAssignment`), which relates to this page.
- Caution: the borrowed policy allows the listed `sso:` and `iam:List*` actions on `"Resource": "*"`; it is an intentionally broad official example, so narrow the actions and resources to what the administrator needs before real use.

## Related

- [identity-center-aws-account-access](./README.md)
- [Manage AWS accounts with permission sets](./permissionsetsconcept.md)
- [Create a permission set](./howtocreatepermissionset.md)
- [View and change a permission set](./howtoviewandchangepermissionset.md)
