---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice-svcs.html
---

# Amazon VPC Lattice Services IAM actions, resources and condition keys (`vpc-lattice-svcs`)

## Signature / Usage

Use `vpc-lattice-svcs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `vpc-lattice-svcs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.html (lines 340-356 of its Markdown twin https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowGammaAccess",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "vpc-lattice-svcs:Invoke",
      "Resource": "arn:aws:vpc-lattice:us-west-2:123456789012:service/svc-0124446789abcdef0/*",
      "Condition": {
        "StringEquals": {
          "aws:ResourceTag/Environment": "Gamma"
        }
      }
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `vpc-lattice-svcs:Connect` | Grants permission to connect to a VPC Lattice service | Write | TCP Service\* | `aws:ResourceTag/${TagKey}`, `vpc-lattice-svcs:Port`, `vpc-lattice-svcs:ServiceArn`, `vpc-lattice-svcs:ServiceNetworkArn`, `vpc-lattice-svcs:SourceVpc`, `vpc-lattice-svcs:SourceVpcOwnerAccount` |
| `vpc-lattice-svcs:Invoke` | Grants permission to invoke a VPC Lattice service | Write | Service\* | `aws:ResourceTag/${TagKey}`, `vpc-lattice-svcs:Port`, `vpc-lattice-svcs:RequestHeader/${HeaderName}`, `vpc-lattice-svcs:RequestMethod`, `vpc-lattice-svcs:RequestPath`, `vpc-lattice-svcs:RequestQueryString/${QueryStringKey}`, `vpc-lattice-svcs:ServiceArn`, `vpc-lattice-svcs:ServiceNetworkArn`, `vpc-lattice-svcs:SourceVpc`, `vpc-lattice-svcs:SourceVpcOwnerAccount` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Service` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:service/${ServiceId}/${RequestPath}` | `aws:ResourceTag/${TagKey}` |
| `TCP Service` | `arn:${Partition}:vpc-lattice:${Region}:${Account}:service/${ServiceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `vpc-lattice-svcs:Port` | Filters access by the destination port the request is made to | Numeric |
| `vpc-lattice-svcs:RequestHeader/${HeaderName}` | Filters access by a header name-value pair in the request headers | String |
| `vpc-lattice-svcs:RequestMethod` | Filters access by the method of the request | String |
| `vpc-lattice-svcs:RequestPath` | Filters access by the path portion of the request URL | String |
| `vpc-lattice-svcs:RequestQueryString/${QueryStringKey}` | Filters access by the query string key-value pairs in the request URL | ArrayOfString |
| `vpc-lattice-svcs:ServiceArn` | Filters access by the ARN of the service receiving the request | ARN |
| `vpc-lattice-svcs:ServiceNetworkArn` | Filters access by the ARN of the service network receiving the request | ARN |
| `vpc-lattice-svcs:SourceVpc` | Filters access by the VPC the request is made from | String |
| `vpc-lattice-svcs:SourceVpcOwnerAccount` | Filters access by the owning account of the VPC the request is made from | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_vpc-lattice-svcs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/vpc-lattice/latest/ug/auth-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
