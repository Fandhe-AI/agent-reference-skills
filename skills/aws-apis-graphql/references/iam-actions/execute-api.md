---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewaymanagementapi.html
---

# Amazon API Gateway IAM actions, resources and condition keys (`execute-api`)

## Signature / Usage

Use `execute-api:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `execute-api` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-request.html (lines 281-292 of its Markdown twin https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-request.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "execute-api:Invoke"
            ],
            "Resource": "arn:aws:execute-api:*:*:*"
        }
    ]
}
```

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
| `execute-api-domain` | `arn:${Partition}:execute-api:${Region}:${Account}:/domainnames/${DomainName}+${DomainIdentifier}` | not listed |
| `execute-api-general` | `arn:${Partition}:execute-api:${Region}:${Account}:${ApiId}/${Stage}/${Method}/${ApiSpecificResourcePath}` | `execute-api:viaDomainArn` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `execute-api:viaDomainArn` | Filters access by the DomainName ARN the API is called from | ARN |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewaymanagementapi.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-request.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-method-settings-method-request.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
