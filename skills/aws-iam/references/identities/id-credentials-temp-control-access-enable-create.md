---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_enable-create.html
---

# Granting permissions to create temporary security credentials

## Signature / Usage

By default, IAM users do not have permission to create temporary security credentials for AWS STS federated user sessions and roles. You must use a policy to provide your users with these permissions. Although you can grant permissions directly to a user, we strongly recommend that you grant permissions to a group. This makes management of the permissions much easier. When someone no longer needs to perform the tasks associated with the permissions, you simply remove them from the group. If someone else needs to perform that task, add them to the group to grant the permissions.

To grant an IAM group permission to create temporary security credentials for AWS STS federated user sessions or roles, you attach a policy that grants one or more of the following privileges:
- For IAM users or roles that assume an IAM role with AWS credentials, grant access to AWS STS `AssumeRole`. For OIDC federated principals, the role trust policy must allow `sts:AssumeRoleWithWebIdentity`; for SAML federated principals, it must allow `sts:AssumeRoleWithSAML`.
- For AWS STS federated users that don't need a role, grant access to AWS STS `GetFederationToken`.
- For principals that need to scope down the permissions of a session they already hold, grant access to AWS STS `GetScopedCredentials`.

 For more information about the differences between the `AssumeRole` and `GetFederationToken` API operations, see [Request temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html).

IAM users can also call [`GetSessionToken`](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetSessionToken.html) to create temporary security credentials. No permissions are required for a user to call `GetSessionToken`. The purpose of this operation is to authenticate the user using MFA. You cannot use policies to control authentication. This means that you cannot prevent IAM users from calling `GetSessionToken` to create temporary credentials.

**Example policy that grants permission to assume a role**
The following example policy grants permission to call `AssumeRole` for the `UpdateApp` role in AWS account `123123123123`. When `AssumeRole` is used, the user (or application) that creates the security credentials on behalf of a federated user cannot delegate any permissions that are not already specified in the role permission policy.

Adapted (not in the official docs): the role name in `Resource` matches the `UpdateApp` role named in the text.

```json
{
  "Version":"2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "sts:AssumeRole",
    "Resource": "arn:aws:iam::123123123123:role/UpdateApp"
  }]
}
```

**Example policy that grants permission to create temporary security credentials for a federated user**
The following example policy grants permission to access `GetFederationToken`.

```json
{
  "Version":"2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "sts:GetFederationToken",
    "Resource": "*"
  }]
}
```

> [!IMPORTANT]
> When you give IAM users permission to create temporary security credentials for AWS STS federated users with `GetFederationToken`, be aware that this permits those users to delegate their own permissions. For more information about delegating permissions across IAM users and AWS accounts, see [Examples of policies for delegating access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_policy-examples.html). For more information about controlling permissions in temporary security credentials, see [Permissions for temporary security credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access.html).

**Example policy that grants a user limited permission to create temporary security credentials for federated users**
When you let an IAM user call `GetFederationToken`, it is a best practice to restrict the permissions that the IAM user can delegate. For example, the following policy shows how to let an IAM user create temporary security credentials only for AWS STS federated users whose names start with *Manager*.

```json
{
  "Version":"2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": "sts:GetFederationToken",
    "Resource": ["arn:aws:sts::123456789012:federated-user/Manager*"]
  }]
}
```

Unlike `AssumeRole`, `GetScopedCredentials` does not require a trust policy on a target role, because there is no target role. The caller is scoping down its own existing credentials. The only permission required is the `sts:GetScopedCredentials` action on the caller's own identity-based policy or an identity-based policy attached to the role whose session the caller holds.

**Example policy that grants permission to create scoped down credentials from an existing session**
The following sample policy grants permission to call `GetScopedCredentials`. Because `GetScopedCredentials` operates on the caller's own session (there is no separate resource ARN), the resource is specified as `"*"`.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "sts:GetScopedCredentials",
            "Resource": "*"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_enable-create.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_enable-create.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "For OIDC and SAML federated principals to access an IAM role, grant access to AWS STS `AssumeRole`."; those flows use `AssumeRoleWithWebIdentity` / `AssumeRoleWithSAML` allowed in the role trust policy, so the first bullet distinguishes the paths.
- Adapted from the official docs: the source example uses `role/UpdateAPP` while its text names the `UpdateApp` role; role names in ARNs are case-sensitive, so the example uses `UpdateApp`.
- Caution: the `Allow` statements that use `"Resource": "*"` for `sts:GetFederationToken` and `sts:GetScopedCredentials` are official examples; `sts:GetScopedCredentials` has no resource types in `references/iam-actions/sts.md`, so `*` is required for it, while the other examples are intentionally broad and should be narrowed before use outside a sandbox account.

## Related

- [identities](./README.md)
- [Temporary security credentials in IAM](./id-credentials-temp.md)
- [Request temporary security credentials](./id-credentials-temp-request.md)
- [Permissions for AssumeRole, AssumeRoleWithSAML, and AssumeRoleWithWebIdentity](./id-credentials-temp-control-access-assumerole.md)
- [Monitor and control actions taken with assumed roles](./id-credentials-temp-control-access-monitor.md)
- [Permissions for GetFederationToken](./id-credentials-temp-control-access-getfederationtoken.md)
- [Permissions for GetSessionToken](./id-credentials-temp-control-access-getsessiontoken.md)
- [Permissions for GetScopedCredentials](./id-credentials-temp-control-access-getscopedcredentials.md)
- [Disabling permissions for temporary security credentials](./id-credentials-temp-control-access-disable-perms.md)
- [Granting permissions to use identity-enhanced console sessions](./id-credentials-temp-control-access-sts-setcontext.md)
