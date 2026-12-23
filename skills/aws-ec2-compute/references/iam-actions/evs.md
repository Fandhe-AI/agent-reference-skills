---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_evs.html
---

# Amazon Elastic VMware Service IAM actions, resources and condition keys (`evs`)

## Signature / Usage

Use `evs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `evs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/evs/latest/userguide/security-iam-id-based-policy-examples.html (lines 478-490 of its Markdown twin https://docs.aws.amazon.com/evs/latest/userguide/security-iam-id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "evs:Get*",
        "evs:List*"
      ],
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `evs:AssociateEipToVlan` | Grants permission to associate an Elastic IP address (EIP) with a public VLAN in an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:CreateEntitlement` | Grants permission to create an entitlement in an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:CreateEnvironment` | Grants permission to create an Amazon EVS environment | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `evs:CreateEnvironmentConnector` | Grants permission to create a connector in an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:CreateEnvironmentHost` | Grants permission to add host to an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:DeleteEntitlement` | Grants permission to delete an entitlement from an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:DeleteEnvironment` | Grants permission to delete an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:DeleteEnvironmentConnector` | Grants permission to delete a connector from an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:DeleteEnvironmentHost` | Grants permission to delete a host from an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:DisassociateEipFromVlan` | Grants permission to disassociate an Elastic IP address (EIP) from a public VLAN in an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:GetAccountSettings` | Grants permission to get EVS account settings | Read | not listed | not listed |
| `evs:GetDepotUrl` | Grants permission to get an Amazon EVS environment depot url | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:GetEnvironment` | Grants permission to get an Amazon EVS environment | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:GetVersions` | Grants permission to get versions provided for launch by Amazon EVS | Read | not listed | not listed |
| `evs:ListEnvironmentConnectors` | Grants permission to retrieve a list of connectors associated with an Amazon EVS environment | List | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:ListEnvironmentHosts` | Grants permission to retrieve a list of hosts associated with an Amazon EVS environment | List | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:ListEnvironmentVlans` | Grants permission to retrieve a list of Amazon EVS environment VLANs | List | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:ListEnvironments` | Grants permission to retrieve a list of Amazon EVS environments in an account | List | not listed | not listed |
| `evs:ListTagsForResource` | Grants permission to list the tags on a specified resource ARN | Read | environment | `aws:ResourceTag/${TagKey}` |
| `evs:ListVmEntitlements` | Grants permission to retrieve a list of entitlements associated with an Amazon EVS environment | List | environment\* | `aws:ResourceTag/${TagKey}` |
| `evs:PutAccountSettings` | Grants permission to get EVS account settings | Write | not listed | not listed |
| `evs:TagResource` | Grants permission to tag a specified resource ARN | Tagging, Write | environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `evs:UntagResource` | Grants permission to remove tags from a specified resource ARN | Tagging, Write | environment\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `evs:UpdateEnvironmentConnector` | Grants permission to update a connector in an Amazon EVS environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `environment` | `arn:${Partition}:evs:${Region}:${Account}:environment/${EnvironmentIdentifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateEipToVlan` | not listed | `evs:AssociateEipToVlan` |
| `CreateEntitlement` | not listed | `evs:CreateEntitlement` |
| `CreateEnvironment` | not listed | `evs:CreateEnvironment`, `evs:TagResource` |
| `CreateEnvironmentConnector` | not listed | `evs:CreateEnvironmentConnector` |
| `CreateEnvironmentHost` | not listed | `evs:CreateEnvironmentHost` |
| `DeleteEntitlement` | not listed | `evs:DeleteEntitlement` |
| `DeleteEnvironment` | not listed | `evs:DeleteEnvironment` |
| `DeleteEnvironmentConnector` | not listed | `evs:DeleteEnvironmentConnector` |
| `DeleteEnvironmentHost` | not listed | `evs:DeleteEnvironmentHost` |
| `DisassociateEipFromVlan` | not listed | `evs:DisassociateEipFromVlan` |
| `GetAccountSettings` | not listed | `evs:GetAccountSettings` |
| `GetDepotUrl` | not listed | `evs:GetDepotUrl` |
| `GetEnvironment` | not listed | `evs:GetEnvironment` |
| `GetVersions` | not listed | `evs:GetVersions` |
| `ListEnvironmentConnectors` | not listed | `evs:ListEnvironmentConnectors` |
| `ListEnvironmentHosts` | not listed | `evs:ListEnvironmentHosts` |
| `ListEnvironmentVlans` | not listed | `evs:ListEnvironmentVlans` |
| `ListEnvironments` | not listed | `evs:ListEnvironments` |
| `ListTagsForResource` | not listed | `evs:ListTagsForResource` |
| `ListVmEntitlements` | not listed | `evs:ListVmEntitlements` |
| `PutAccountSettings` | not listed | `evs:PutAccountSettings` |
| `TagResource` | not listed | `evs:TagResource` |
| `UntagResource` | not listed | `evs:UntagResource` |
| `UpdateEnvironmentConnector` | not listed | `evs:UpdateEnvironmentConnector` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_evs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/evs/latest/userguide/security-iam-id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/evs/latest/userguide/security-iam-id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
