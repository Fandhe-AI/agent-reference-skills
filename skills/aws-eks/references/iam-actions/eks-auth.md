---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks-auth.html
---

# Amazon EKS Auth IAM actions, resources and condition keys (`eks-auth`)

## Signature / Usage

Use `eks-auth:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `eks-auth` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/eks/latest/userguide/pod-id-agent-setup.html (lines 34-45 of its Markdown twin https://docs.aws.amazon.com/eks/latest/userguide/pod-id-agent-setup.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
  {
      "Version":"2012-10-17",
      "Statement": [
          {
              "Effect": "Allow",
              "Action": [
                  "eks-auth:AssumeRoleForPodIdentity"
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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eks-auth.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/eks/latest/userguide/pod-id-agent-setup.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/eks/latest/userguide/pod-id-agent-setup.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
