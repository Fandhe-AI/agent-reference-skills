---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sso-oidc.html
---

# AWS IAM Identity Center OIDC service IAM actions, resources and condition keys (`sso-oauth`)

## Signature / Usage

Use `sso-oauth:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sso-oauth` from the Service Authorization Reference.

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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sso-oidc.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except for the correction below. "not listed" means the documentation has no value.
- Corrected from the source: the Service Authorization Reference maps `sso-oauth:CreateTokenWithIAM` to `CreateToken` (`POST /token`, client-secret authentication). That action belongs to `CreateTokenWithIAM` (`POST /token?aws_iam=t`, SigV4 authentication), so `CreateToken` is shown as `not listed`, consistent with `references/api/sso-oidc/operations-1.md` and SKILL.md.
- No policy example: none of the searched AWS documentation pages (3 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `sso-oauth:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
