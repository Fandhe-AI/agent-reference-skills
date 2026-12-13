---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewaymanagementapi.html
---

# Amazon API Gateway IAM actions, resources and condition keys (`execute-api`)

## Signature / Usage

Use `execute-api:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `execute-api` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `execute-api:InvalidateCache` | Grants permission to invalidate API cache upon a client request | Write | execute-api-general\* | `execute-api:viaDomainArn` |
| `execute-api:Invoke` | Grants permission to invoke an API upon a client request | Write | execute-api-domain, execute-api-general | `execute-api:viaDomainArn` |
| `execute-api:ManageConnections` | Grants permission to access the Websocket @connections Route | Write | execute-api-general\* | `execute-api:viaDomainArn` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `execute-api-domain` | `arn:${Partition}:execute-api:${Region}:${Account}:/domainnames/${DomainName}\+${DomainIdentifier}` | not listed |
| `execute-api-general` | `arn:${Partition}:execute-api:${Region}:${Account}:${ApiId}/${Stage}/${Method}/${ApiSpecificResourcePath}` | `execute-api:viaDomainArn` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `execute-api:viaDomainArn` | Filters access by the DomainName ARN the API is called from | ARN |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewaymanagementapi.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `execute-api:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
