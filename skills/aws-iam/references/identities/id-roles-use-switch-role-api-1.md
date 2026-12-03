---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.html
---

# Switch to an IAM role (AWS API) (part 1 of 6)

## Signature / Usage

A *role* specifies a set of permissions that you can use to access AWS resources. In that sense, it is similar to an [IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html). A principal (person or application) assumes a role to receive temporary permissions to carry out required tasks and interact with AWS resources. The role can be in your own account or any other AWS account. For more information about roles, their benefits, and how to create and configure them, see [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html), and [IAM role creation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create.html). To learn about the different methods that you can use to assume a role, see [Methods to assume a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage-assume.html).

> [!IMPORTANT]
> The permissions of your IAM user and any roles that you assume are not cumulative. Only one set of permissions is active at a time. When you assume a role, you temporarily give up your previous user or role permissions and work with the permissions that are assigned to the role. When you exit the role, your original permissions are automatically restored.

To assume a role, an application calls the AWS STS [`AssumeRole`](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) API operation and passes the ARN of the role to use. The operation creates a new session with temporary credentials. This session has the same permissions as the identity-based policies for that role. 

When you call [`AssumeRole`](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html), you can optionally pass inline or managed [session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session). Session policies are advanced policies that you pass as a parameter when you programmatically create a temporary credential session for a role or federated user session. You can pass a single JSON inline session policy document using the `Policy` parameter. You can use the `PolicyArns` parameter to specify up to 10 managed session policies. The resulting session's permissions are the intersection of the entity's identity-based policies and the session policies. Session policies are useful when you need to give the role's temporary credentials to someone else. They can use the role's temporary credentials in subsequent AWS API calls to access resources in the account that owns the role. You cannot use session policies to grant more permissions than those allowed by the identity-based policy. To learn more about how AWS determines the effective permissions of a role, see [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html). 

You can call `AssumeRole` when you are signed in as an IAM user, or as an [externally authenticated user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html) ([SAML](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html) or [OIDC](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html)) already using a role. You can also use [*role chaining*](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html#iam-term-role-chaining), which is using a role to assume a second role. You cannot assume a role when you are signed in as the AWS account root user.

By default, your role session lasts for one hour. When you assume this role using the AWS STS [`AssumeRole*`](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) API operations, you can specify a value for the `DurationSeconds` parameter. This value can range from 900 seconds (15 minutes) up to the maximum session duration setting for the role. To learn how to view the maximum value for your role, see [Update the maximum session duration for a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-settings.html#id_roles_update-session-duration). 

If you use role chaining, your session is limited to a maximum of one hour. If you then use the `DurationSeconds` parameter to provide a value greater than one hour, the operation fails.

> [!NOTE]
> For security purposes, administrators can [review AWS CloudTrail logs](https://docs.aws.amazon.com/IAM/latest/UserGuide/cloudtrail-integration.html#cloudtrail-integration_signin-tempcreds) to learn who performed an action in AWS. Your administrator might require that you specify a source identity or a role session name when you assume the role. For more information, see [`sts:SourceIdentity`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_sourceidentity) and [`sts:RoleSessionName`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html#ck_rolesessionname).

The following code examples show how to create a user and assume a role.

> [!WARNING]
> To avoid security risks, don't use IAM users for authentication when developing purpose-built software or working with real data. Instead, use federation with an identity provider such as [AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html).

- Create a user with no permissions.
- Create a role that grants permission to list Amazon S3 buckets for the account.
- Add a policy to let the user assume the role.
- Assume the role and list S3 buckets using temporary credentials, then clean up resources.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_permissions-to-switch.html

```json
{
    "Version":"2012-10-17",
    "Statement": {
        "Effect": "Allow",
        "Action": "sts:AssumeRole",
        "Resource": "arn:aws:iam::{{111122223333}}:role/Test*"
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-api.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Dropped languages: .NET, C++, Go, Java, Kotlin, PHP, Ruby (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Parts 3 and 4 of this page (source lines 1964-3278: the C++ and Go tabs) are not written: every line in them is out of the language scope (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_permissions-to-switch.html (retrieved 2026-12-02): this part of the source page holds only the introduction (its code examples are in the .NET tab and in the tabs of the other languages), so a snippet from a related page of this skill is borrowed; it is the policy that grants the `sts:AssumeRole` permission that the calling identity needs.
- The source page has a figure (`role_passed_policy_permissions.png`) after the session policy paragraph; it is not reproduced here.
- The code examples in the source page create an IAM user and long-term access keys; the Warning above says not to use IAM users for authentication when developing purpose-built software or working with real data.

## Related

- [identities](./README.md)
- [id-roles-use-switch-role-api-2](./id-roles-use-switch-role-api-2.md)
- [id-roles-use-switch-role-api-5](./id-roles-use-switch-role-api-5.md)
- [id-roles-use-switch-role-api-6](./id-roles-use-switch-role-api-6.md)
- [id-roles-use-switch-role-console](./id-roles-use-switch-role-console.md)
- [id-roles-use-switch-role-cli](./id-roles-use-switch-role-cli.md)
- [id-roles-use-permissions-to-switch](./id-roles-use-permissions-to-switch.md)
- [id-roles-manage-assume](./id-roles-manage-assume.md)
