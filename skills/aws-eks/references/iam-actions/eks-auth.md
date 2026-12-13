---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks-auth.html
---

# Amazon EKS Auth IAM actions, resources and condition keys (`eks-auth`)

## Signature / Usage

Use `eks-auth:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `eks-auth` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `eks-auth:AssumeRoleForPodIdentity` | Grants permission to exchange a Kubernetes service account token for temporary AWS credentials | Read | cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:eks:${Region}:${Account}:cluster/${ClusterName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssumeRoleForPodIdentity` | not listed | `eks-auth:AssumeRoleForPodIdentity` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks-auth.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `eks-auth:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
