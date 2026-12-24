---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore-auth.html
---

# AWS Identity Store Auth IAM actions, resources and condition keys (`identitystore-auth`)

## Signature / Usage

Use `identitystore-auth:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `identitystore-auth` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `identitystore-auth:BatchDeleteSession` | Grants permission to delete a batch of specified sessions | Write | not listed | not listed |
| `identitystore-auth:BatchGetSession` | Grants permission to return session attributes for a batch of specified sessions | Read | not listed | not listed |
| `identitystore-auth:ListSessions` | Grants permission to retrieve a list of active sessions for the specified user | List | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identitystore-auth.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS IAM Identity Center User Guide, the IAM Identity Center SCIM Implementation Developer Guide, the IAM Identity Center Application Setup Guide, the Identity Store API Reference, the IAM Identity Center OIDC API Reference, the IAM Identity Center API Reference and the IAM Identity Center Portal API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `identitystore-auth:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
