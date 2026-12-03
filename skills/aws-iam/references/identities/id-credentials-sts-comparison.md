---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html
---

# Compare AWS STS credentials

## Signature / Usage

The following table compares features of the API operations in AWS STS that return temporary security credentials. To learn about the different methods you can use to request temporary security credentials by assuming a role, see [Methods to assume a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage-assume.html). To learn about the different AWS STS API operations that allow you to pass session tags, see [Pass session tags in AWS STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html).

> [!NOTE]
> You can send AWS STS API calls either to a global endpoint or to one of the Regional endpoints. If you choose an endpoint closer to you, you can reduce latency and improve the performance of your API calls. You also can choose to direct your calls to an alternative Regional endpoint if you can no longer communicate with the original endpoint. If you are using one of the various AWS SDKs, then use that SDK method to specify a Region before you make the API call. If you manually construct HTTP API requests, then you must direct the request to the correct endpoint yourself. For more information, see the [AWS STS section of *Regions and Endpoints*](https://docs.aws.amazon.com/general/latest/gr/rande.html#sts_region) and [Manage AWS STS in an AWS Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_enable-regions.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html

```http
https://sts.amazonaws.com/
?Version=2011-06-15
&Action=GetSessionToken
&DurationSeconds=1800
&AUTHPARAMS
```

## Options / Props

### Compare AWS STS credentials

|  **AWS STS API**  |  **Who can call**  |  **Credential lifetime (min \| max \| default)**  |  **MFA support**¹  |  **Session policy support**²  |  **Restrictions on resulting temporary credentials**  |
| --- | --- | --- | --- | --- | --- |
|  [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html)  | IAM user or IAM role with existing temporary security credentials  | 15 m \| Maximum session duration setting³ \| 1 hr  | Yes  | Yes | Cannot call `GetFederationToken` or `GetSessionToken`. |
|  [AssumeRoleWithSAML](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithSAML.html)  | Any user; caller must pass a SAML authentication response that indicates authentication from a known identity provider | 15 m \| Maximum session duration setting³ \| 1 hr  | No | Yes | Cannot call `GetFederationToken` or `GetSessionToken`. |
|  [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html)  | Any user; caller must pass an OIDC compliant JWT token that indicates authentication from a known identity provider | 15 m \| Maximum session duration setting³ \| 1 hr  | No | Yes | Cannot call `GetFederationToken` or `GetSessionToken`. |
| [GetFederationToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetFederationToken.html) | IAM user or AWS account root user | IAM user: 15 m \| 36 hr \| 12 hr<br />Root user: 15 m \| 1 hr \| 1 hr | No  | Yes  | Cannot call IAM operations using the AWS CLI or AWS API. This limitation does not apply to console sessions.<br />Cannot call AWS STS operations except `GetCallerIdentity`,⁴ `GetDelegatedAccessToken`, and `GetScopedCredentials`.<br />SSO to console is allowed.⁵ |
| [GetSessionToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetSessionToken.html) | IAM user or AWS account root user | IAM user: 15 m \| 36 hr \| 12 hr<br />Root user: 15 m \| 1 hr \| 1 hr | Yes  | No  | Cannot call IAM API operations unless MFA information is included with the request.<br />Cannot call AWS STS API operations except `AssumeRole`, `GetCallerIdentity`, `GetDelegatedAccessToken`, `GetScopedCredentials`, and `GetWebIdentityToken`.<br />SSO to console is not allowed.⁶ |
|  [GetScopedCredentials](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetScopedCredentials.html)⁷  | IAM role with existing temporary security credentials. IAM user can also call this API by either calling GetFederationToken or GetSessionToken first to obtain temporary security credentials | 1 s \| Remaining lifetime of calling session \| Remaining lifetime of calling session | No | No⁸ | Cannot call `GetFederationToken` or `GetSessionToken`. Not supported with some AWS services.⁹ |

 ¹ **MFA support**. You can include information about a multi-factor authentication (MFA) device when you call the AssumeRole and GetSessionToken API operations. This ensures that the temporary security credentials that result from the API call can be used only by users who are authenticated with an MFA device. For more information, see [Secure API access with MFA](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_configure-api-require.html).

 ² **Session policy support**. Session policies are policies that you pass as a parameter when you programmatically create a temporary session for a role or AWS STS federated user session. This policy limits the permissions from the role or user's identity-based policy that are assigned to the session. The resulting session's permissions are the intersection of the entity's identity-based policies and the session policies. Session policies cannot be used to grant more permissions than those allowed by the identity-based policy of the role that is being assumed. For more information about role session permissions, see [Session policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_session).

³ **Maximum session duration setting**. Use the `DurationSeconds` parameter to specify the duration of your role session from 900 seconds (15 minutes) up to the maximum session duration setting for the role. To learn how to view the maximum value for your role, see [Update the maximum session duration for a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-settings.html#id_roles_update-session-duration).

⁴ **GetCallerIdentity**. No permissions are required to perform this operation. If an administrator adds a policy to your IAM user or role that explicitly denies access to the `sts:GetCallerIdentity` action, you can still perform this operation. Permissions are not required because the same information is returned when an IAM user or role is denied access. To view an example response, see [I am not authorized to perform: iam:DeleteVirtualMFADevice](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot.html#troubleshoot_general_access-denied-delete-mfa).

⁵ **Single sign-on (SSO) to the console**. To support SSO, AWS lets you call a federation endpoint (`https://signin.aws.amazon.com/federation`) and pass temporary security credentials. The endpoint returns a token that you can use to construct a URL that signs a user directly into the console without requiring a password. For more information, see [Enabling SAML 2.0 federated principals to access the AWS Management Console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-saml.html) and [How to Enable Cross-Account Access to the AWS Management Console](https://aws.amazon.com/blogs/security/how-to-enable-cross-account-access-to-the-aws-management-console) in the AWS Security Blog.

⁶ After you retrieve your temporary credentials, you can't access the AWS Management Console by passing the credentials to the federation single sign-on endpoint. For more information, see [Enable custom identity broker access to the AWS console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-custom-url.html).

⁷ The credentials returned by `GetScopedCredentials` keep the same principal ARN, role session name, and session tags as the calling session. Each scope down policy is added as a separate layer that intersects with the calling session's existing permissions and with any earlier scope down policies. It does not replace them. This means that permissions can only be further restricted, never expanded.

⁸ `GetScopedCredentials` does not accept session policies. Instead, you can pass a scope down policy, which is an inline policy that limits the permissions of the resulting credentials. Scope down policies behave differently from session policies in some cases. For more information, see [Scope down policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html#policies_scope-down) and [Permissions for GetScopedCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html).

⁹ Some AWS services do not support credentials returned by `GetScopedCredentials`. For more information, see [Services not supported by GetScopedCredentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_getscopedcredentials.html#id_credentials_temp_control-access_getscopedcredentials_unsupported-services).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_sts-comparison.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html (retrieved 2026-12-02): GetSessionToken is one of the AWS STS operations that the compared table covers.

## Related

- [identities](./README.md)
- [Temporary security credentials in IAM](./id-credentials-temp.md)
- [Service bearer tokens](./id-credentials-bearer.md)
- [Request temporary security credentials](./id-credentials-temp-request.md)
- [Use temporary credentials with AWS resources](./id-credentials-temp-use-resources.md)
