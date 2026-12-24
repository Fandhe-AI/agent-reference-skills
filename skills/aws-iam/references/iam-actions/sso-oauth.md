---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sso-oidc.html
---

# AWS IAM Identity Center OIDC service IAM actions, resources and condition keys (`sso-oauth`)

## Signature / Usage

Use `sso-oauth:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sso-oauth` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-resource-based-policies.html (lines 50-63 of its Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-resource-based-policies.md, retrieved 2026-12-01, verbatim except for the line numbers removed as noted below: a resource-based policy example, not an identity-based policy, from the service's own documentation):

Adapted (not in the official docs): the Markdown twin numbers the 14 lines of this policy; only the line numbers are removed.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "AllowRoleToCreateTokens",
            "Effect": "Allow",
            "Principal": {
                "AWS": "arn:aws:iam::111122223333:role/ExampleAppClientRole"
            },
            "Action": "sso-oauth:CreateTokenWithIAM",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sso-oauth:CreateTokenWithIAM` | Grants permission to create and return OAuth 2.0 access tokens and refresh tokens for authorized client applications. These tokens might contain defined scopes that specify permissions such as `read:profile` or `write:data` | Write | Application\* | not listed |
| `sso-oauth:IntrospectTokenWithIAM` | Grants permission to validate and retrieve information about active OAuth 2.0 access tokens and refresh tokens, including their associated scopes and permissions. This permission is used only by AWS managed applications and is not documented in the IAM Identity Center OIDC API Reference | Write | Application\* | not listed |
| `sso-oauth:RevokeTokenWithIAM` | Grants permission to revoke OAuth 2.0 access tokens and refresh tokens, invalidating them before their normal expiration. This permission is used only by AWS managed applications and is not documented in the IAM Identity Center OIDC API Reference | Write | Application\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Application` | `arn:${Partition}:sso::${AccountId}:application/${InstanceId}/${ApplicationId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateToken` | not listed | not listed |
| `CreateTokenWithIAM` | not listed | `sso-oauth:CreateTokenWithIAM` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sso-oidc.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-resource-based-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/iam-auth-access-using-resource-based-policies.md). The policy example in Signature / Usage (a resource-based policy example, not an identity-based policy) is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 50-63 the Markdown twin starts each line of the policy example with a line number (for example `1.`); only the line numbers were removed.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the "API operations defined by" entry of the reference lists same-named operations of several APIs under one item. For the rows of `CreateToken` (SDK client not listed), the entry lists actions whose own entries in the actions table link to an operation of another API. Those actions are left out of these rows, the other actions of the entry are kept, and actions whose entries in the actions table link to this API's operation are added (the same mapping as the API reference pages generated from the service models). "not listed" in these rows means that no action remains.

## Related

- [README](README.md)
