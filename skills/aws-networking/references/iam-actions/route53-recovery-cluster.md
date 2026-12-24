---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-cluster.html
---

# Amazon Route 53 Recovery Cluster IAM actions, resources and condition keys (`route53-recovery-cluster`)

## Signature / Usage

Use `route53-recovery-cluster:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `route53-recovery-cluster` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.html (lines 157-182 of its Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "route53-recovery-cluster:GetRoutingControlState",
                "route53-recovery-cluster:ListRoutingControls"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "route53-recovery-cluster:UpdateRoutingControlStates",
                "route53-recovery-cluster:UpdateRoutingControlState"
            ],
            "Resource": "*",
            "Condition": {
                "Bool": {
                    "route53-recovery-cluster:AllowSafetyRulesOverrides": "false"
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
| `route53-recovery-cluster:GetRoutingControlState` | Grants permission to get a routing control state | Read | routingcontrol\* | not listed |
| `route53-recovery-cluster:ListRoutingControls` | Grants permission to list routing controls | Read | not listed | not listed |
| `route53-recovery-cluster:UpdateRoutingControlState` | Grants permission to update a routing control state | Write | routingcontrol\* | `route53-recovery-cluster:AllowSafetyRulesOverrides` |
| `route53-recovery-cluster:UpdateRoutingControlStates` | Grants permission to update a batch of routing control states | Write | routingcontrol\* | `route53-recovery-cluster:AllowSafetyRulesOverrides` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `routingcontrol` | `arn:${Partition}:route53-recovery-control::${Account}:controlpanel/${ControlPanelId}/routingcontrol/${RoutingControlId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `route53-recovery-cluster:AllowSafetyRulesOverrides` | Override safety rules to allow routing control state updates | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetRoutingControlState` | not listed | `route53-recovery-cluster:GetRoutingControlState` |
| `ListRoutingControls` | not listed | `route53-recovery-cluster:ListRoutingControls` |
| `UpdateRoutingControlState` | not listed | `route53-recovery-cluster:UpdateRoutingControlState` |
| `UpdateRoutingControlStates` | not listed | `route53-recovery-cluster:UpdateRoutingControlStates` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-cluster.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-routing.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
