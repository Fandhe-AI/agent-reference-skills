---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getsessiontoken.html
---

# Permissions for GetSessionToken

## Signature / Usage

The primary occasion for calling the `GetSessionToken` API operation or the `get-session-token` CLI command is when a user must be authenticated with multi-factor authentication (MFA). It is possible to write a policy that allows certain actions only when those actions are requested by a user who has been authenticated with MFA. In order to successfully pass the MFA authorization check, a user must first call `GetSessionToken` and include the optional `SerialNumber` and `TokenCode` parameters. If the user is successfully authenticated with an MFA device, the credentials returned by the `GetSessionToken` API operation include the MFA context. This context indicates that the user is authenticated with MFA and is authorized for API operations that require MFA authentication.

### Permissions required for GetSessionToken

No permissions are required for a user to get a session token. The purpose of the `GetSessionToken` operation is to authenticate the user using MFA. You cannot use policies to control authentication operations.

To grant permissions to perform most AWS operations, you add the action with the same name to a policy. For example, to create a user, you must use the `CreateUser` API operation, the `create-user` CLI command, or the AWS Management Console. To perform these operations, you must have a policy that allows you to access the `CreateUser` action.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "iam:CreateUser",
            "Resource": "*"
        }
    ]
}
```

You can include the `GetSessionToken` action in your policies, but it has no effect on a user's ability to perform the `GetSessionToken` operation.

### Permissions granted by GetSessionToken

If `GetSessionToken` is called with the credentials of an IAM user, the temporary security credentials have the same permissions as the IAM user. Similarly, if `GetSessionToken` is called with AWS account root user credentials, the temporary security credentials have root user permissions.

> [!NOTE]
> We recommend that you do not call `GetSessionToken` with root user credentials. Instead, follow our [best practices](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices-use-cases.html) and create IAM users with the permissions they need. Then use these IAM users for everyday interaction with AWS.

The temporary credentials that you get when you call `GetSessionToken` have the following capabilities and limitations:
- Corrected from the official docs: the credentials **cannot** be used with the federation single sign-on endpoint at `https://signin.aws.amazon.com/federation` to access the AWS Management Console. Use `AssumeRole` or `GetFederationToken` credentials for a custom identity broker. For more information, see [Enable custom identity broker access to the AWS console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-custom-url.html).
- Corrected from the official docs: you **cannot** use the credentials to call IAM or AWS STS API operations, with these exceptions: you can call IAM API operations if the credentials include MFA information, and you can call the AWS STS operations `AssumeRole`, `GetCallerIdentity`, `GetScopedCredentials`, `GetWebIdentityToken`, and `GetDelegatedAccessToken`. You **can** use them to call API operations for other AWS services.

Compare this API operation and its limitations and capability with the other API operations that create temporary security credentials at [Compare AWS STS credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html)

For more information about MFA-protected API access using `GetSessionToken`, see [Secure API access with MFA](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_configure-api-require.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getsessiontoken.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getsessiontoken.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source page says `GetSessionToken` credentials can sign in to the console through the federation endpoint and cannot call any IAM or STS API; this contradicts the AWS STS credential comparison (`id_credentials_sts-comparison.html`, footnote 6) and the `GetSessionToken` API reference, which allow the MFA-context IAM API calls and the listed STS operations and do not support console access.
- Caution: `sts:GetSessionToken` has no resource types in `references/iam-actions/sts.md`, so `"Resource": "*"` is required in the `Allow` statement; restrict through the principals the policy is attached to.

## Related

- [identities](./README.md)
- [Temporary security credentials in IAM](./id-credentials-temp.md)
- [Request temporary security credentials](./id-credentials-temp-request.md)
- [Permissions for AssumeRole, AssumeRoleWithSAML, and AssumeRoleWithWebIdentity](./id-credentials-temp-control-access-assumerole.md)
- [Monitor and control actions taken with assumed roles](./id-credentials-temp-control-access-monitor.md)
- [Permissions for GetFederationToken](./id-credentials-temp-control-access-getfederationtoken.md)
- [Permissions for GetScopedCredentials](./id-credentials-temp-control-access-getscopedcredentials.md)
- [Disabling permissions for temporary security credentials](./id-credentials-temp-control-access-disable-perms.md)
- [Granting permissions to create temporary security credentials](./id-credentials-temp-control-access-enable-create.md)
- [Granting permissions to use identity-enhanced console sessions](./id-credentials-temp-control-access-sts-setcontext.md)
