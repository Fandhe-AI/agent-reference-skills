---
source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html
---

# AWS Amplify identity-based policy examples

## Signature / Usage

By default, IAM users and roles don’t have permission to create or modify AWS Amplify resources. They also can’t perform tasks using the AWS Management Console, AWS CLI, or AWS API. An IAM administrator must create IAM policies that grant users and roles permission to perform specific API operations on the specified resources they need. The administrator must then attach those policies to the IAM users or groups that require those permissions.

To learn how to create an IAM identity-based policy using these example JSON policy documents, see [Creating policies on the JSON tab](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create.html#access_policies_create-json-editor) in the *IAM User Guide*.

### Policy best practices

Identity-based policies determine whether someone can create, access, or delete AWS Amplify resources in your account. These actions can incur costs for your AWS account. When you create or edit identity-based policies, follow these guidelines and recommendations:
- **Get started with AWS managed policies and move toward least-privilege permissions** – To get started granting permissions to your users and workloads, use the AWS managed policies that grant permissions for many common use cases. They are available in your AWS account. We recommend that you reduce permissions further by defining AWS customer managed policies that are specific to your use cases. For more information, see [AWS managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#aws-managed-policies) or [AWS managed policies for job functions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_job-functions.html) in the *IAM User Guide*.
- **Apply least-privilege permissions** – When you set permissions with IAM policies, grant only the permissions required to perform a task. You do this by defining the actions that can be taken on specific resources under specific conditions, also known as *least-privilege permissions*. For more information about using IAM to apply permissions, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *IAM User Guide*.
- **Use conditions in IAM policies to further restrict access** – You can add a condition to your policies to limit access to actions and resources. For example, you can write a policy condition to specify that all requests must be sent using SSL. You can also use conditions to grant access to service actions if they are used through a specific AWS service, such as CloudFormation. For more information, see [IAM JSON policy elements: condition](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html) in the *IAM User Guide*.
- **Use IAM Access Analyzer to validate your IAM policies to ensure secure and functional permissions** – IAM Access Analyzer validates new and existing policies so that the policies adhere to the IAM policy language (JSON) and IAM best practices. IAM Access Analyzer provides more than 100 policy checks and actionable recommendations to help you author secure and functional policies. For more information, see [IAM Access Analyzer policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-validation.html) in the *IAM User Guide*.
- **Require multi-factor authentication (MFA)** – If you have a scenario that requires IAM users or root users in your account, turn on MFA for additional security. To require MFA when API operations are called, add MFA conditions to your policies. For more information, see [Configuring MFA-protected API access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_configure-api-require.html) in the *IAM User Guide*.

### Using the AWS Amplify console

To access the AWS Amplify console, you must have a minimum set of permissions. These permissions must allow you to list and view details about the AWS Amplify resources in your AWS account. If you create an identity-based policy that is more restrictive than the minimum required permissions, the console won’t function as intended for entities (users or roles) with that policy.

To ensure that those entities can still use the AWS Amplify console, attach a permissions policy that grants the `amplify:*` and `amplifygen3:*` actions, along with the supporting permissions for the AWS services that Amplify uses. For the full policy and steps to create it, see [Give your account permissions](https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html#setup-permissions).

You don’t need to allow minimum console permissions for users that are making calls only to the AWS CLI or the AWS API. Instead, allow access to only the actions that match the API operation that you’re trying to perform.

### Allow users to view their own permissions

This example shows how you might create a policy that allows IAM users to view the inline and managed policies that are attached to their user identity. This policy includes permissions to complete this action on the console or programmatically using the AWS CLI or AWS API.

```
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ViewOwnUserInfo",
            "Effect": "Allow",
            "Action": [
                "iam:GetUserPolicy",
                "iam:ListGroupsForUser",
                "iam:ListAttachedUserPolicies",
                "iam:ListUserPolicies",
                "iam:GetUser"
            ],
            "Resource": ["arn:aws:iam::*:user/${aws:username}"]
        },
        {
            "Sid": "NavigateInConsole",
            "Effect": "Allow",
            "Action": [
                "iam:GetGroupPolicy",
                "iam:GetPolicyVersion",
                "iam:GetPolicy",
                "iam:ListAttachedGroupPolicies",
                "iam:ListGroupPolicies",
                "iam:ListPolicyVersions",
                "iam:ListPolicies",
                "iam:ListUsers"
            ],
            "Resource": "*"
        }
    ]
}
```

### Give your account permissions

Create an AWS Identity and Access Management (IAM) policy with the permissions that Amplify needs, and attach it to your IAM user or role.

#### Create a permissions policy in the IAM console

To create the policy in the IAM console, complete the following steps:

1. Sign in to the IAM console at https://console.aws.amazon.com/iam.

1. In the left navigation pane, choose **Policies**.

1. Choose **Create policy**.

1. Choose the **JSON** tab and paste the following policy document:

   Adapted (not in the official docs): removed `bedrock:Converse` and `bedrock:ConverseStream`, which are API operations rather than IAM actions, and added `wafv2:PutPermissionPolicy`, which adding a custom firewall requires.

   ```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": [
           "amplify:*",
           "amplifygen3:*",
           "amplifygen3:Connect",
           "signin:CreateOAuth2Token",
           "ecr:GetAuthorizationToken",
           "ecr:BatchGetImage",
           "ecr:GetDownloadUrlForLayer",
           "signer:GetRevocationStatus",
           "logs:GetLogEvents",
           "logs:FilterLogEvents",
           "logs:GetQueryResults",
           "logs:DescribeLogGroups",
           "logs:DescribeLogStreams",
           "logs:StartQuery",
           "logs:StopQuery",
           "logs:PutRetentionPolicy",
           "logs:DeleteRetentionPolicy",
           "cloudwatch:GetMetricData",
           "cloudwatch:ListMetrics",
           "cloudwatch:PutMetricAlarm",
           "iam:GetPolicy",
           "iam:ListRoles",
           "iam:PassRole",
           "iam:GetRole",
           "iam:CreateRole",
           "iam:AttachRolePolicy",
           "iam:ListAttachedRolePolicies",
           "s3:ListBucket",
           "s3:CreateBucket",
           "s3:PutBucketPublicAccessBlock",
           "s3:PutEncryptionConfiguration",
           "s3:GetBucketPolicy",
           "s3:PutBucketPolicy",
           "sts:GetCallerIdentity",
           "sts:AssumeRole",
           "tag:GetTagKeys",
           "tag:GetTagValues",
           "dsql:CreateCluster",
           "dsql:ListClusters",
           "dsql:GetCluster",
           "dsql:DbConnect",
           "dsql:DbConnectAdmin",
           "wafv2:AssociateWebACL",
           "wafv2:CreateIPSet",
           "wafv2:CreateWebACL",
           "wafv2:DeleteIPSet",
           "wafv2:DeleteWebACL",
           "wafv2:DisassociateWebACL",
           "wafv2:GetIPSet",
           "wafv2:GetLoggingConfiguration",
           "wafv2:GetPermissionPolicy",
           "wafv2:GetSampledRequests",
           "wafv2:GetWebACL",
           "wafv2:ListTagsForResource",
           "wafv2:ListWebACLs",
           "wafv2:PutPermissionPolicy",
           "wafv2:UpdateIPSet",
           "wafv2:UpdateWebACL",
           "bedrock:ListFoundationModels",
           "bedrock:GetFoundationModel",
           "bedrock:ListInferenceProfiles",
           "bedrock:GetInferenceProfile",
           "bedrock:InvokeModel",
           "bedrock:InvokeModelWithResponseStream",
           "bedrock:CountTokens",
           "bedrock:PutUseCaseForModelAccess",
           "bedrock:GetUseCaseForModelAccess",
           "route53:ListHostedZones",
           "ec2:DescribeVpcs",
           "ec2:DescribeSubnets",
           "ec2:DescribeSecurityGroups"
         ],
         "Resource": "*"
       }
     ]
   }
   ```

   The policy includes the following actions for backends:
   - `amplifygen3:Connect` – Lets server code manage users with your AWS credentials, and lets the `aws amplifygen3 db` commands connect to a branch through the Postgres endpoint.
   - `signin:CreateOAuth2Token` – Lets the `aws amplifygen3 db` and `aws amplifygen3 backend seed` commands get the AWS Sign-In access token that they connect with.
   - `ecr:GetAuthorizationToken`, `ecr:BatchGetImage`, and `ecr:GetDownloadUrlForLayer` – `aws amplifygen3 local run` downloads the backend image from Amazon ECR Public without signing in. These actions are needed only when the CLI falls back to the private copy of the image.
   - `signer:GetRevocationStatus` – Lets the CLI check that the backend image release isn’t revoked. An image version that you pin with `--image-version` doesn’t run without it.

1. Choose **Next**.

1. For **Policy name**, enter `AmplifyGen3ServiceAccess`.

1. Choose **Create policy**.

1. Attach the policy to your IAM user or role.

#### Create a permissions policy using the CLI

To create the policy with the AWS CLI, complete the following steps:

1. Save the policy document from the preceding procedure as `amplifygen3-policy.json`.

1. Run the following AWS CLI command to create the policy:

   ```bash
   aws iam create-policy \
     --policy-name AmplifyGen3ServiceAccess \
     --policy-document file://amplifygen3-policy.json
   ```

1. Attach the policy to the IAM identity that you use with Amplify. Replace `account-id` with your 12-digit AWS account ID.

   If you sign in as an IAM user, run the following AWS CLI command. Replace `user-name` with your IAM user name.

   ```bash
   aws iam attach-user-policy \
     --user-name user-name \
     --policy-arn arn:aws:iam::account-id:policy/AmplifyGen3ServiceAccess
   ```

   If you sign in with a role, such as through federation with `aws login` or through AWS IAM Identity Center with `aws sso login`, run the following AWS CLI command, replacing `role-name` with the name of the role:

   ```bash
   aws iam attach-role-policy \
     --role-name role-name \
     --policy-arn arn:aws:iam::account-id:policy/AmplifyGen3ServiceAccess
   ```

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Omitted: the **Topics** link list of the source page.
- Corrected from the official docs: the source says "bedrock:Converse" and "bedrock:ConverseStream" in the policy document; https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html and https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html (retrieved 2026-12-24) show that these operations require the `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` actions, which the policy already grants, and https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonbedrock.html (retrieved 2026-12-24) lists no `bedrock:Converse` or `bedrock:ConverseStream` action.
- Corrected from the official docs: the source says "wafv2:GetPermissionPolicy" without "wafv2:PutPermissionPolicy" in the policy document; https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app-firewall-custom.html (retrieved 2026-12-24) lists `wafv2:PutPermissionPolicy` among the permissions for "Add a custom firewall to your app".
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links, including in-page links, are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Identity and access management for AWS Amplify](./security-iam.md)
- [How AWS Amplify works with IAM](./security_iam_service-with-iam.md)
- [AWS managed policies for AWS Amplify](./security-iam-awsmanpol.md)
