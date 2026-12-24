---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront-keyvaluestore.html
---

# Amazon CloudFront KeyValueStore IAM actions, resources and condition keys (`cloudfront-keyvaluestore`)

## Signature / Usage

Use `cloudfront-keyvaluestore:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudfront-keyvaluestore` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudfront-keyvaluestore:DeleteKey` | Grants permission to delete the key value pair specified by the key | Write | key-value-store\* | not listed |
| `cloudfront-keyvaluestore:DescribeKeyValueStore` | Grants permission to return metadata information about Key Value Store | Read | key-value-store\* | not listed |
| `cloudfront-keyvaluestore:GetKey` | Grants permission to return a key value pair | Read | key-value-store\* | not listed |
| `cloudfront-keyvaluestore:ListKeys` | Grants permission to returns a list of key value pairs | List | key-value-store\* | not listed |
| `cloudfront-keyvaluestore:PutKey` | Grants permission to create a new key value pair or replace the value of an existing key | Write | key-value-store\* | not listed |
| `cloudfront-keyvaluestore:UpdateKeys` | Grants permission to put or delete multiple key value pairs in a single, all-or-nothing operation | Write | key-value-store\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `key-value-store` | `arn:${Partition}:cloudfront::${Account}:key-value-store/${ResourceId}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteKey` | not listed | `cloudfront-keyvaluestore:DeleteKey` |
| `DescribeKeyValueStore` | not listed | `cloudfront-keyvaluestore:DescribeKeyValueStore` |
| `GetKey` | not listed | `cloudfront-keyvaluestore:GetKey` |
| `ListKeys` | not listed | `cloudfront-keyvaluestore:ListKeys` |
| `PutKey` | not listed | `cloudfront-keyvaluestore:PutKey` |
| `UpdateKeys` | not listed | `cloudfront-keyvaluestore:UpdateKeys` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront-keyvaluestore.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the Amazon CloudFront Developer Guide and the Amazon CloudFront API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `cloudfront-keyvaluestore:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
