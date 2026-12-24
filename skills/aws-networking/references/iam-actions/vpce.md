---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpce.html
---

# AWS PrivateLink IAM actions, resources and condition keys (`vpce`)

## Signature / Usage

Use `vpce:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `vpce` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `vpce:AllowMultiRegion` | Grants permission to manage multi-region VPC endpoints and VPC endpoint service configurations | Write | vpc-endpoint, vpc-endpoint-service | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `vpc-endpoint` | `arn:${Partition}:ec2:${Region}:${Account}:vpc-endpoint/${VpcEndpointId}` | not listed |
| `vpc-endpoint-service` | `arn:${Partition}:ec2:${Region}:${Account}:vpc-endpoint-service/${VpcEndpointServiceId}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpce.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS PrivateLink guide and the Amazon VPC User Guide (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `vpce:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
