---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html
---

# Create roles automatically with role manager

## Signature / Usage

Many AWS services depend on IAM roles to perform actions on your behalf. IAM role manager is an optional account setting that automatically provisions such roles, so you don't have to set them up yourself. Role manager is designed to help you get started building with AWS services without additional manual IAM configuration.

Role manager is available in select AWS service consoles, listed in [AWS service consoles that support role manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html#id_roles_create_role-manager_supported-services) on this page.

### How role manager works

When role manager is enabled, it provides roles appropriate to the service and the resource as part of the relevant console workflow. Supported service consoles will indicate when role manager is available. No additional action is required to accept the role that role manager provides. For example, when you create an AWS Lambda function in the console, Lambda uses role manager to create the function's execution role by default. To use a different role, choose an existing role or manually create a new one.

Role manager works by applying a role template, a definition of a role's trust policy and permissions for a service and use case. To learn more about the template that each service uses, see [Overview of role templates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-template.html). A template for a defined task grants only the actions that task needs. A template for open-ended work, such as running your own code, grants broad access to AWS APIs so you can build without granting access to each service yourself.

IAM roles created by role manager behave like any other role you create. You can view, edit, or delete them. Each role also records the role template it came from, so you can identify the roles that role manager created. AWS CloudTrail logs when role manager creates roles so you can audit when and how each role was created. Role manager role creation appears in CloudTrail as the AcquireRole event. 

### Prerequisites

Enabling role manager requires the `iam:PutAccountProperties` and `iam:CreateServiceLinkedRole` permissions. Disabling role manager requires the `iam:PutAccountProperties` permission. Viewing the current setting requires the `iam:GetAccountProperties` permission. The AWS managed policy `IAMFullAccess` includes all of these permissions. For all the permissions that role manager requires, see [Manage access to role manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_enable-use.html).

### How to enable and disable role manager

You can enable or disable role manager using the AWS Management Console, AWS CLI, or AWS API. Role manager is controlled by the account-level property `RoleManager/Enabled`, which you set using the `PutAccountProperties` API. A value of `true` enables role manager; `false` disables it.

> [!NOTE]
> For most AWS accounts, role manager is disabled by default. But if you created your account using our new AWS experience, role manager is enabled by default and cannot be disabled until you activate advanced features. For more information, see [Activate advanced AWS features](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html).

#### To enable or disable role manager (console)

Role manager may be enabled or disabled on the **Account settings** page in the IAM console. That page also shows whether role manager is enabled for the account.

1. Sign in to the AWS Management Console and open the IAM console.

1. In the navigation pane, choose **Account settings**.

1. In the **role manager** section, choose **Enable** or **Disable**.

Roles created by role manager are not deleted when you disable role manager.

When you disable role manager, AWS provides your account with a no-cost unused access analyzer in IAM Access Analyzer for 120 days, once per account. For more information, see [No-cost unused access analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_least-privilege.html#id_roles_create_role-manager_least-privilege_no-cost).

#### To enable or disable role manager (AWS CLI)

Set the `RoleManager/Enabled` property to `true` to enable role manager, or `false` to disable it.
- To enable role manager, run `put-account-properties`:

  ```
  aws iam put-account-properties --properties RoleManager/Enabled=true
  ```
- To disable role manager, run `put-account-properties`:

  ```
  aws iam put-account-properties --properties RoleManager/Enabled=false
  ```
- To view whether role manager is enabled for the account, run `get-account-properties`:

  ```
  aws iam get-account-properties
  ```

#### To enable or disable role manager (AWS API)
- To enable or disable role manager, call [PutAccountProperties](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutAccountProperties.html) with the `RoleManager/Enabled` property set to `true` or `false`.
- To view the current setting, call [GetAccountProperties](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountProperties.html).

For more information, see [PutAccountProperties](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutAccountProperties.html) and [GetAccountProperties](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetAccountProperties.html) in the *IAM API Reference*.

### AWS service consoles that support role manager

Role manager supports role creation for the following AWS service consoles:
- AWS Backup
- Amazon Bedrock
- AWS CloudFormation
- Amazon CloudWatch
- Amazon Cognito
- Amazon EKS
- AWS Elastic Beanstalk
- Amazon EventBridge
- AWS Glue
- AWS Lambda
- Amazon RDS
- Amazon SageMaker Unified Studio
- AWS Secrets Manager
- AWS Step Functions

AWS will continue adding service support over time. To learn more about the role template that each service uses, see [Overview of role templates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-template.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-01)

## Related

- [identities](./README.md)
- [id-roles-create-role-template](./id-roles-create-role-template.md)
- [id-roles-create-role-manager-enable-use](./id-roles-create-role-manager-enable-use.md)
