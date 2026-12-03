---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html
---

# Adding and removing IAM identity permissions

## Signature / Usage

You use policies to define the permissions for an identity (user, user group, or role). You can add and remove permissions by attaching and detaching IAM policies for an identity using the AWS Management Console, the AWS Command Line Interface (AWS CLI), or the AWS API. You can also use policies to set [permissions boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) for only entities (users or roles) that are using the same methods. Permissions boundaries are an advanced AWS feature that control the maximum permissions that an entity can have.

### Terminology

When you associate permissions policies with identities (IAM users, IAM groups, and IAM roles), terminology and procedures vary depending on whether you are working with a managed or inline policy:
- **Attach** – Used with managed policies. You attach a managed policy to an identity (a user, user group, or role). Attaching a policy applies the permissions in the policy to the identity.
- **Detach** – Used with managed policies. You detach a managed policy from an IAM identity (a user, user group, or role). Detaching a policy removes its permissions from the identity.
- **Embed** – Used with inline policies. You embed an inline policy in an identity (a user, user group, or role). Embedding a policy applies the permissions in the policy to the identity. Because an inline policy is stored in the identity, it is embedded rather than attached, though the results are similar.

  > [!NOTE]
  > You can embed an inline policy for a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)* only in the service that depends on the role. See the [AWS documentation](https://docs.aws.amazon.com/) for your service to see whether it supports this feature.

- **Delete** – Used with inline policies. You delete an inline policy from an IAM identity (a user, user group, or role). Deleting a policy removes its permissions from the identity.

  > [!NOTE]
  > You can delete an inline policy for a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)* only in the service that depends on the role. See the [AWS documentation](https://docs.aws.amazon.com/) for your service to see whether it supports this feature.

You can use the console, AWS CLI, or AWS API to perform any of these actions.

#### More information
- For more information about the difference between managed and inline policies, see [Managed policies and inline policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html).
- For more information about permissions boundaries, see [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html).
- For general information about IAM policies, see [Policies and permissions in AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html).
- For information about validating IAM policies, see [IAM policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html).
- The number and size of IAM resources in an AWS account are limited. For more information, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

### View identity activity

Before you change the permissions for an identity (user, user group, or role), you should review their recent service-level activity. This is important because you don't want to remove access from a principal (person or application) who is using it. For more information about viewing last accessed information, see [Refine permissions in AWS using last accessed information](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_last-accessed.html).

### Adding IAM identity permissions (console)

You can use the AWS Management Console to add permissions to an identity (user, user group, or role). To do this, attach managed policies that control permissions, or specify a policy that serves as a [permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html). You can also embed an inline policy.

**To use a managed policy as a permissions policy for an identity (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Policies**.

1. In the list of policies, select the radio button next to the name of the policy to attach. You can use the search box to filter the list of policies.

1. Choose **Actions**, and then choose **Attach**.

1. Select one or more identities to attach the policy to. You can use the search box to filter the list of principal entities. After selecting the identities, choose **Attach policy**.

**To use a managed policy to set a permissions boundary (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Policies**.

1. In the list of policies, choose the name of the policy to set. You can use the search box to filter the list of policies.

1. On the policy details page, choose the **Entities attached** tab, and then, if necessary, open the **Attached as a permissions boundaries** section and choose **Set this policy as a permissions boundary**.

1. Select one or more users or roles on which to use the policy for a permissions boundary. You can use the search box to filter the list of principal entities. After selecting the principals, choose **Set permissions boundary**.

**To embed an inline policy for a user or role (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Users** or **Roles**.

1. In the list, choose the name of the user or role to embed a policy in.

1. Choose the **Permissions** tab.

1. Choose **Add permissions** and then choose **Create inline policy**.

   > [!NOTE]
   > You cannot embed an inline policy in a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)* in IAM. Because the linked service defines whether you can modify the permissions of the role, you might be able to add additional policies from the service console, API, or AWS CLI. To view the service-linked role documentation for a service, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html) and choose **Yes** in the **Service-Linked Role** column for your service.

1. Choose from the following methods to view the steps required to create your policy:
   - [Importing existing managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html#access_policies_create-copy) – You can import a managed policy within your account and then edit the policy to customize it to your specific requirements. A managed policy can be an AWS managed policy or a customer managed policy that you created previously.
   - [Creating policies with the visual editor](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html#access_policies_create-visual-editor) – You can construct a new policy from scratch in the visual editor. If you use the visual editor, you do not have to understand JSON syntax.
   - [Creating policies using the JSON editor](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html#access_policies_create-json-editor) – In the **JSON** editor option, you can use JSON syntax to create a policy. You can type a new JSON policy document or paste an [example policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.html).

1. After you create an inline policy, it is automatically embedded in your user or role.

**To embed an inline policy for a user group (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **User groups**.

1. In the list, choose the name of the user group to embed a policy in.

1. Choose the **Permissions** tab, choose **Add permissions**, and then choose **Create inline policy**.

1. Do one of the following:
   - Choose the **Visual** option to create the policy. For more information, see [Creating policies with the visual editor](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html#access_policies_create-visual-editor).
   - Choose the **JSON** option to create the policy. For more information, see [Creating policies using the JSON editor](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html#access_policies_create-json-editor).

1. When you are satisfied with the policy, choose **Create policy**.

**To change the permissions boundary for one or more entities (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Policies**.

1. In the list of policies, choose the name of the policy to set. You can use the search box to filter the list of policies.

1. On the policy details page, choose the **Entities attached** tab, and then, if necessary, open the **Attached as a permissions boundary** section. Select the checkbox next to the users or roles whose boundaries you want to change and then choose **Change**.

1. Select a new policy to use for a permissions boundary. You can use the search box to filter the list of policies. After selecting the policy, choose **Set permissions boundary**.

### Removing IAM identity permissions (console)

You can use the AWS Management Console to remove permissions from an identity (user, user group, or role). To do this, detach managed policies that control permissions. You can also delete an inline policy.

**To detach a managed policy used as a permissions policy (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Policies**.

1. In the list of policies, select the radio button next to the name of the policy to detach. You can use the search box to filter the list of policies.

1. Choose **Actions**, and then choose **Detach**.

1. Select the identities to detach the policy from. You can use the search box to filter the list of identities. After selecting the identities, choose **Detach policy**.

Adapted (not in the official docs): removing a permissions boundary does not reduce permissions. A boundary only caps the permissions that identity-based policies can grant, so removing it can expand the effective permissions of the user or role (for example, a role whose boundary limited an `AdministratorAccess` policy). Review the attached permissions policies before removing a boundary.

**To remove a permissions boundary (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Policies**.

1. In the list of policies, choose the name of the policy to set. You can use the search box to filter the list of policies.

1. On the policy summary page, choose the **Entities attached** tab, and then, if necessary, open the **Attached as a permissions boundary** section and choose the entities to remove the permissions boundary from. Then choose **Remove boundary**.

1. Confirm that you want to remove the boundary and choose **Remove boundary**.

**To delete an inline policy (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **User groups**, **Users**, or **Roles**.

1. In the list, choose the name of the user group, user, or role that has the policy you want to remove.

1. Choose the **Permissions** tab.

1. Select the checkbox next to the policy and choose **Remove**.

1. Choose **Remove** in the confirmation box.

### Adding IAM policies (AWS CLI)

You can use the AWS CLI to add permissions to an identity (user, user group, or role). To do this, attach managed policies that control permissions, or specify a policy that serves as a [permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html). You can also embed an inline policy.

**To use a managed policy as a permissions policy for an entity (AWS CLI)**

1. (Optional) To view information about a managed policy, run the following commands:
   - To list managed policies: [aws iam list-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-policies.html)
   - To retrieve detailed information about a managed policy: [get-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-policy.html)

1. To attach a managed policy to an identity (user, user group, or role), use one of the following commands:
   - [aws iam attach-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/attach-user-policy.html)
   - [aws iam attach-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/attach-group-policy.html)
   - [aws iam attach-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/attach-role-policy.html)

**To use a managed policy to set a permissions boundary (AWS CLI)**

1. (Optional) To view information about a managed policy, run the following commands:
   - To list managed policies: [aws iam list-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-policies.html)
   - To retrieve detailed information about a managed policy: [aws iam get-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-policy.html)

1. To use a managed policy to set the permissions boundary for an entity (user or role), use one of the following commands:
   - [aws iam put-user-permissions-boundary](https://docs.aws.amazon.com/cli/latest/reference/iam/put-user-permissions-boundary.html)
   - [aws iam put-role-permissions-boundary](https://docs.aws.amazon.com/cli/latest/reference/iam/put-role-permissions-boundary.html)

**To embed an inline policy (AWS CLI)**  
To embed an inline policy to an identity (user, user group, or role that is not a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)*), use one of the following commands:
- [aws iam put-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/put-user-policy.html)
- [aws iam put-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/put-group-policy.html)
- [aws iam put-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/put-role-policy.html)

### Removing IAM policies (AWS CLI)

You can use the AWS CLI to detach managed policies that control permissions. You can also delete an inline policy.

**To detach a managed policy used as a permissions policy (AWS CLI)**

1. (Optional) To view information about a policy, run the following commands:
   - To list managed policies: [aws iam list-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-policies.html)
   - To retrieve detailed information about a managed policy: [aws iam get-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-policy.html)

1. (Optional) To find out about the relationships between the policies and identities, run the following commands:
   - To list the identities (IAM users, IAM groups, and IAM roles) to which a managed policy is attached:
     - [aws iam list-entities-for-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/list-entities-for-policy.html)
   - To list the managed policies attached to an identity (a user, user group, or role), use one of the following commands:
     - [aws iam list-attached-user-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-user-policies.html)
     - [aws iam list-attached-group-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-group-policies.html)
     - [aws iam list-attached-role-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-attached-role-policies.html)

1. To detach a managed policy from an identity (user, user group, or role), use one of the following commands:
   - [aws iam detach-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/detach-user-policy.html)
   - [aws iam detach-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/detach-group-policy.html)
   - [aws iam detach-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/detach-role-policy.html)

Adapted (not in the official docs): removing a permissions boundary does not reduce permissions. A boundary only caps the permissions that identity-based policies can grant, so removing it can expand the effective permissions of the user or role (for example, a role whose boundary limited an `AdministratorAccess` policy). Review the attached permissions policies before removing a boundary.

**To remove a permissions boundary (AWS CLI)**

1. (Optional) To view which managed policy is currently used to set the permissions boundary for a user or role, run the following commands:
   - [aws iam get-user](https://docs.aws.amazon.com/cli/latest/reference/iam/get-user.html)
   - [aws iam get-role](https://docs.aws.amazon.com/cli/latest/reference/iam/get-role.html)

1. (Optional) To view the users or roles on which a managed policy is used for a permissions boundary, run the following command:
   - [aws iam list-entities-for-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/list-entities-for-policy.html)

1. (Optional) To view information about a managed policy, run the following commands:
   - To list managed policies: [aws iam list-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-policies.html)
   - To retrieve detailed information about a managed policy: [aws iam get-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-policy.html)

1. To remove a permissions boundary from a user or role, use one of the following commands:
   - [aws iam delete-user-permissions-boundary](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-user-permissions-boundary.html)
   - [aws iam delete-role-permissions-boundary](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-role-permissions-boundary.html)

**To delete an inline policy (AWS CLI)**

1. (Optional) To list all inline policies that are attached to an identity (user, user group, role), use one of the following commands:
   - [aws iam list-user-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-user-policies.html)
   - [aws iam list-group-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-group-policies.html)
   - [aws iam list-role-policies](https://docs.aws.amazon.com/cli/latest/reference/iam/list-role-policies.html)

1. (Optional) To retrieve an inline policy document that is embedded in an identity (user, user group, or role), use one of the following commands:
   - [aws iam get-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-user-policy.html)
   - [aws iam get-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-group-policy.html)
   - [aws iam get-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/get-role-policy.html)

1. To delete an inline policy from an identity (user, user group, or role that is not a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)*), use one of the following commands:
   - [aws iam delete-user-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-user-policy.html)
   - [aws iam delete-group-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-group-policy.html)
   - [aws iam delete-role-policy](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-role-policy.html)

### Adding IAM policies (AWS API)

You can use the AWS API to attach managed policies that control permissions or specify a policy that serves as a [permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html). You can also embed an inline policy.

**To use a managed policy as a permissions policy for an entity (AWS API)**

1. (Optional) To view information about a policy, call the following operations:
   - To list managed policies: [ListPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicies.html)
   - To retrieve detailed information about a managed policy: [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html)

1. To attach a managed policy to an identity (user, user group, or role), call one of the following operations:
   - [AttachUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AttachUserPolicy.html)
   - [AttachGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AttachGroupPolicy.html)
   - [AttachRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AttachRolePolicy.html)

**To use a managed policy to set a permissions boundary (AWS API)**

1. (Optional) To view information about a managed policy, call the following operations:
   - To list managed policies: [ListPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicies.html)
   - To retrieve detailed information about a managed policy: [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html)

1. To use a managed policy to set the permissions boundary for an entity (user or role), call one of the following operations:
   - [PutUserPermissionsBoundary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutUserPermissionsBoundary.html)
   - [PutRolePermissionsBoundary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePermissionsBoundary.html)

**To embed an inline policy (AWS API)**  
To embed an inline policy in an identity (user, user group, or role that is not a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)*), call one of the following operations:
- [PutUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutUserPolicy.html)
- [PutGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutGroupPolicy.html)
- [PutRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePolicy.html)

### Removing IAM policies (AWS API)

You can use the AWS API to detach managed policies that control permissions. You can also delete an inline policy.

**To detach a managed policy used as a permissions policy (AWS API)**

1. (Optional) To view information about a policy, call the following operations:
   - To list managed policies: [ListPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicies.html)
   - To retrieve detailed information about a managed policy: [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html)

1. (Optional) To find out about the relationships between the policies and identities, call the following operations:
   - To list the identities (IAM users, IAM groups, and IAM roles) to which a managed policy is attached:
     - [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html)
   - To list the managed policies attached to an identity (a user, user group, or role), call one of the following operations:
     - [ListAttachedUserPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedUserPolicies.html)
     - [ListAttachedGroupPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedGroupPolicies.html)
     - [ListAttachedRolePolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAttachedRolePolicies.html)

1. To detach a managed policy from an identity (user, user group, or role), call one of the following operations:
   - [DetachUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachUserPolicy.html)
   - [DetachGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachGroupPolicy.html)
   - [DetachRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DetachRolePolicy.html)

Adapted (not in the official docs): removing a permissions boundary does not reduce permissions. A boundary only caps the permissions that identity-based policies can grant, so removing it can expand the effective permissions of the user or role (for example, a role whose boundary limited an `AdministratorAccess` policy). Review the attached permissions policies before removing a boundary.

**To remove a permissions boundary (AWS API)**

1. (Optional) To view which managed policy is currently used to set the permissions boundary for a user or role, call the following operations:
   - [GetUser](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUser.html)
   - [GetRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRole.html)

1. (Optional) To view the users or roles on which a managed policy is used for a permissions boundary, call the following operation:
   - [ListEntitiesForPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListEntitiesForPolicy.html)

1. (Optional) To view information about a managed policy, call the following operations:
   - To list managed policies: [ListPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListPolicies.html)
   - To retrieve detailed information about a managed policy: [GetPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetPolicy.html)

1. To remove a permissions boundary from a user or role, call one of the following operations:
   - [DeleteUserPermissionsBoundary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteUserPermissionsBoundary.html)
   - [DeleteRolePermissionsBoundary](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteRolePermissionsBoundary.html)

**To delete an inline policy (AWS API)**

1. (Optional) To list all inline policies that are attached to an identity (user, user group, role), call one of the following operations:
   - [ListUserPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListUserPolicies.html)
   - [ListGroupPolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListGroupPolicies.html)
   - [ListRolePolicies](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListRolePolicies.html)

1. (Optional) To retrieve an inline policy document that is embedded in an identity (user, user group, or role), call one of the following operations:
   - [GetUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetUserPolicy.html)
   - [GetGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetGroupPolicy.html)
   - [GetRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRolePolicy.html)

1. To delete an inline policy from an identity (user, user group, or role that is not a *[service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-service-linked-role)*), call one of the following operations:
   - [DeleteUserPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteUserPolicy.html)
   - [DeleteGroupPolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteGroupPolicy.html)
   - [DeleteRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteRolePolicy.html)

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_controlling.html

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": [
            "iam:AttachGroupPolicy",
            "iam:AttachRolePolicy"
        ],
        "Resource": [
            "arn:aws:iam::{{111122223333}}:group/TEAM-A/*",
            "arn:aws:iam::{{111122223333}}:role/TEAM-A/*"
        ],
        "Condition": {
            "ArnLike": {
                "iam:PolicyARN": "arn:aws:iam::{{111122223333}}:policy/TEAM-A/*"
            }
        }
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_controlling.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; an identity-based policy that allows `iam:AttachGroupPolicy` and `iam:AttachRolePolicy`, restricted to groups and roles under the `TEAM-A` path. The `Resource` restricts the attachment targets, and the `ArnLike` condition on `iam:PolicyARN` limits which managed policies can be attached to policies under the `TEAM-A` path.
- Corrected from the official docs: the source says "detach managed policies that control permissions, or remove a policy that serves as a [permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)."; [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) (retrieved 2026-12-04) shows that a boundary only sets the maximum permissions, so removing it does not remove permissions; the console and AWS CLI introductions to "Removing IAM policies" drop the boundary clause.
- Corrected from the official docs: the source says "detach managed policies that control permissions or remove a policy that serves as a [permissions boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html)."; [Permissions boundaries for IAM entities](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html) (retrieved 2026-12-04) shows the same for the AWS API introduction to "Removing IAM policies", which drops the boundary clause.
- Caution: removing a permissions boundary (the "remove a permissions boundary" procedures) does not reduce permissions. A boundary is the maximum permissions an entity can have, so deleting it lifts that limit and can expand effective permissions (for example, a role whose boundary restricts an attached `AdministratorAccess` policy gains full administrator access). To reduce permissions, detach managed policies or delete inline policies instead; see the intersection contract in [Permissions boundaries for IAM entities](./access-policies-boundaries.md).
- Corrected from the official docs: the source says "[aws iam delete-user-permissions-boundary](https://docs.aws.amazon.com/cli/latest/reference/iam/detach-user-policy.html)"; the link text names `delete-user-permissions-boundary`, and its AWS CLI reference (https://docs.aws.amazon.com/cli/latest/reference/iam/delete-user-permissions-boundary.html, retrieved 2026-12-04) "Deletes the permissions boundary for the specified IAM user", so the link points to that page instead of `detach-user-policy`.

## Related

- [access-management](./README.md)
- [Manage IAM policies](./access-policies-manage.md)
- [Managed policies and inline policies](./access-policies-managed-vs-inline.md)
- [Convert an inline policy to a managed policy](./access-policies-convert-inline-to-managed.md)
- [Permissions boundaries for IAM entities](./access-policies-boundaries.md)
- [Versioning IAM policies](./access-policies-managed-versioning.md)
