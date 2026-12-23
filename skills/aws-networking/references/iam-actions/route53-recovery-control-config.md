---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-control-config.html
---

# Amazon Route 53 Recovery Controls IAM actions, resources and condition keys (`route53-recovery-control-config`)

## Signature / Usage

Use `route53-recovery-control-config:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53-recovery-control-config` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.html (lines 106-140 of its Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [		
                   "route53-recovery-control-config:CreateCluster",
                   "route53-recovery-control-config:CreateControlPanel",
                   "route53-recovery-control-config:CreateRoutingControl",
                   "route53-recovery-control-config:CreateSafetyRule",
                   "route53-recovery-control-config:DeleteCluster",
                   "route53-recovery-control-config:DeleteControlPanel",
                   "route53-recovery-control-config:DeleteRoutingControl",
                   "route53-recovery-control-config:DeleteSafetyRule",
                   "route53-recovery-control-config:DescribeCluster",
                   "route53-recovery-control-config:DescribeControlPanel",
                   "route53-recovery-control-config:DescribeSafetyRule",
                   "route53-recovery-control-config:DescribeRoutingControl",
                   "route53-recovery-control-config:GetResourcePolicy",
                   "route53-recovery-control-config:ListAssociatedRoute53HealthChecks",
                   "route53-recovery-control-config:ListClusters",
                   "route53-recovery-control-config:ListControlPanels",
                   "route53-recovery-control-config:ListRoutingControls",
                   "route53-recovery-control-config:ListSafetyRules",
                   "route53-recovery-control-config:ListTagsForResource",
                   "route53-recovery-control-config:UpdateControlPanel",
                   "route53-recovery-control-config:UpdateRoutingControl",
                   "route53-recovery-control-config:UpdateSafetyRule",
                   "route53-recovery-control-config:TagResource",
                   "route53-recovery-control-config:UntagResource"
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
| `route53-recovery-control-config:CreateCluster` | Grants permission to create a cluster | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-control-config:CreateControlPanel` | Grants permission to create a control panel | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-control-config:CreateRoutingControl` | Grants permission to create a routing control | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:CreateSafetyRule` | Grants permission to create a safety rule | Write | cluster\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-control-config:DeleteCluster` | Grants permission to delete a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:DeleteControlPanel` | Grants permission to delete a control panel | Write | controlpanel\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:DeleteRoutingControl` | Grants permission to delete a routing control | Write | routingcontrol\* | not listed |
| `route53-recovery-control-config:DeleteSafetyRule` | Grants permission to delete a safety rule | Write | safetyrule\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:DescribeCluster` | Grants permission to describe a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:DescribeControlPanel` | Grants permission to describe a control panel | Read | controlpanel\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:DescribeRoutingControl` | Grants permission to describe a routing control | Read | routingcontrol\* | not listed |
| `route53-recovery-control-config:DescribeSafetyRule` | Grants permission to describe a safety rule | Read | safetyrule\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:GetResourcePolicy` | Grants permission to get the resource policy of a cluster | Read | cluster\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:ListAssociatedRoute53HealthChecks` | Grants permission to list associated Route 53 health checks | List | routingcontrol\* | not listed |
| `route53-recovery-control-config:ListClusters` | Grants permission to list clusters | Read | not listed | not listed |
| `route53-recovery-control-config:ListControlPanels` | Grants permission to list control panels | Read | not listed | not listed |
| `route53-recovery-control-config:ListRoutingControls` | Grants permission to list routing controls | Read | controlpanel\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:ListSafetyRules` | Grants permission to list safety rules | Read | controlpanel\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:ListTagsForResource` | Grants permission to list tags for a resource | Read | cluster, controlpanel, safetyrule | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:TagResource` | Grants permission to tag a resource | Tagging, Write | cluster, controlpanel, safetyrule | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-control-config:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | cluster, controlpanel, safetyrule | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `route53-recovery-control-config:UpdateCluster` | Grants permission to update a cluster | Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:UpdateControlPanel` | Grants permission to update a cluster | Write | controlpanel\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:UpdateRoutingControl` | Grants permission to update a routing control | Write | routingcontrol\* | not listed |
| `route53-recovery-control-config:UpdateSafetyRule` | Grants permission to update a safety rule | Write | safetyrule\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:DeleteResourcePolicy` | Grants permission to delete the RAM access control policy for a cluster | Permissions management, Write | cluster\* | `aws:ResourceTag/${TagKey}` |
| `route53-recovery-control-config:PutResourcePolicy` | Grants permission to define the RAM access control policy for a cluster | Permissions management, Write | cluster\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:route53-recovery-control::${Account}:cluster/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `controlpanel` | `arn:${Partition}:route53-recovery-control::${Account}:controlpanel/${ControlPanelId}` | `aws:ResourceTag/${TagKey}` |
| `routingcontrol` | `arn:${Partition}:route53-recovery-control::${Account}:controlpanel/${ControlPanelId}/routingcontrol/${RoutingControlId}` | not listed |
| `safetyrule` | `arn:${Partition}:route53-recovery-control::${Account}:controlpanel/${ControlPanelId}/safetyrule/${SafetyRuleId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCluster` | not listed | `route53-recovery-control-config:CreateCluster`, `route53-recovery-control-config:TagResource` |
| `CreateControlPanel` | not listed | `route53-recovery-control-config:CreateControlPanel`, `route53-recovery-control-config:TagResource` |
| `CreateRoutingControl` | not listed | `route53-recovery-control-config:CreateRoutingControl` |
| `CreateSafetyRule` | not listed | `route53-recovery-control-config:CreateSafetyRule`, `route53-recovery-control-config:TagResource` |
| `DeleteCluster` | not listed | `route53-recovery-control-config:DeleteCluster` |
| `DeleteControlPanel` | not listed | `route53-recovery-control-config:DeleteControlPanel` |
| `DeleteRoutingControl` | not listed | `route53-recovery-control-config:DeleteRoutingControl` |
| `DeleteSafetyRule` | not listed | `route53-recovery-control-config:DeleteSafetyRule` |
| `DescribeCluster` | not listed | `route53-recovery-control-config:DescribeCluster` |
| `DescribeControlPanel` | not listed | `route53-recovery-control-config:DescribeControlPanel` |
| `DescribeRoutingControl` | not listed | `route53-recovery-control-config:DescribeRoutingControl` |
| `DescribeSafetyRule` | not listed | `route53-recovery-control-config:DescribeSafetyRule` |
| `GetResourcePolicy` | not listed | `route53-recovery-control-config:GetResourcePolicy` |
| `ListAssociatedRoute53HealthChecks` | not listed | `route53-recovery-control-config:ListAssociatedRoute53HealthChecks` |
| `ListClusters` | not listed | `route53-recovery-control-config:ListClusters` |
| `ListControlPanels` | not listed | `route53-recovery-control-config:ListControlPanels` |
| `ListRoutingControls` | not listed | `route53-recovery-control-config:ListRoutingControls` |
| `ListSafetyRules` | not listed | `route53-recovery-control-config:ListSafetyRules` |
| `ListTagsForResource` | not listed | `route53-recovery-control-config:ListTagsForResource` |
| `TagResource` | not listed | `route53-recovery-control-config:TagResource` |
| `UntagResource` | not listed | `route53-recovery-control-config:UntagResource` |
| `UpdateCluster` | not listed | `route53-recovery-control-config:UpdateCluster` |
| `UpdateControlPanel` | not listed | `route53-recovery-control-config:UpdateControlPanel` |
| `UpdateRoutingControl` | not listed | `route53-recovery-control-config:UpdateRoutingControl` |
| `UpdateSafetyRule` | not listed | `route53-recovery-control-config:UpdateSafetyRule` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-control-config.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
