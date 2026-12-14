---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-websearch.html
---

# Amazon Bedrock Web Search IAM actions, resources and condition keys (`bedrock-websearch`)

## Signature / Usage

Use `bedrock-websearch:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bedrock-websearch` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/bedrock/latest/userguide/security-web-search.html (lines 143-153 of its Markdown twin https://docs.aws.amazon.com/bedrock/latest/userguide/security-web-search.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyAllWebSearch",
      "Effect": "Deny",
      "Action": "bedrock-websearch:*",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `bedrock-websearch:InvokeFetch` | Grants permission to invoke web fetch tools | Read | tool\* | not listed |
| `bedrock-websearch:InvokeSearch` | Grants permission to invoke web search tools | Read | tool\* | not listed |
| `bedrock-websearch:ExternalWebAccess` | Grants permission to retrieve content from external web sites outside the AWS boundary | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `tool` | `arn:${Partition}:bedrock-websearch:${Region}:aws:tool/${ToolName}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-websearch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/bedrock/latest/userguide/security-web-search.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/bedrock/latest/userguide/security-web-search.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
