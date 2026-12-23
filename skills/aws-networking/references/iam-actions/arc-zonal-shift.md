---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html
---

# Amazon Application Recovery Controller - Zonal Shift IAM actions, resources and condition keys (`arc-zonal-shift`)

## Signature / Usage

Use `arc-zonal-shift:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `arc-zonal-shift` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-zonal.html (lines 82-98 of its Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-zonal.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [		
                   "arc-zonal-shift:ListManagedResources",
                   "arc-zonal-shift:GetManagedResource",
                   "arc-zonal-shift:ListZonalShifts",
                   "arc-zonal-shift:StartZonalShift",
                   "arc-zonal-shift:UpdateZonalShift",
                   "arc-zonal-shift:CancelZonalShift"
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
| `arc-zonal-shift:CancelPracticeRun` | Grants permission to cancel an active practice run | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:CancelZonalShift` | Grants permission to cancel an active zonal shift | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:CreatePracticeRunConfiguration` | Grants permission to create a practice run configuration | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:DeletePracticeRunConfiguration` | Grants permission to delete a practice run configuration | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:GetAutoshiftObserverNotificationStatus` | Grants permission to get autoshift observer notification status | Read | not listed | not listed |
| `arc-zonal-shift:GetManagedResource` | Grants permission to get information about a managed resource | Read | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:ListAutoshifts` | Grants permission to list active and completed autoshifts | List | not listed | not listed |
| `arc-zonal-shift:ListManagedResources` | Grants permission to list managed resources | List | not listed | not listed |
| `arc-zonal-shift:ListZonalShifts` | Grants permission to list zonal shifts | List | not listed | not listed |
| `arc-zonal-shift:StartPracticeRun` | Grants permission to start a practice run | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:StartZonalShift` | Grants permission to start a zonal shift | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:UpdateAutoshiftObserverNotificationStatus` | Grants permission to update autoshift observer notification status | Write | not listed | not listed |
| `arc-zonal-shift:UpdatePracticeRunConfiguration` | Grants permission to update a practice run configuration | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:UpdateZonalAutoshiftConfiguration` | Grants permission to update a zonal autoshift status | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `arc-zonal-shift:UpdateZonalShift` | Grants permission to update an existing zonal shift | Write | ALB\*, NLB\* | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `ALB` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/app/${LoadBalancerName}/${LoadBalancerId}` | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |
| `NLB` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/net/${LoadBalancerName}/${LoadBalancerId}` | `arc-zonal-shift:ResourceIdentifier`, `aws:ResourceTag/${TagKey}`, `elasticloadbalancing:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `arc-zonal-shift:ResourceIdentifier` | Filters access by the resource identifier of the managed resource | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the managed resource | String |
| `elasticloadbalancing:ResourceTag/${TagKey}` | Filters access by the tags associated with the managed resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelPracticeRun` | not listed | `arc-zonal-shift:CancelPracticeRun` |
| `CancelZonalShift` | not listed | `arc-zonal-shift:CancelZonalShift` |
| `CreatePracticeRunConfiguration` | not listed | `arc-zonal-shift:CreatePracticeRunConfiguration` |
| `DeletePracticeRunConfiguration` | not listed | `arc-zonal-shift:DeletePracticeRunConfiguration` |
| `GetAutoshiftObserverNotificationStatus` | not listed | `arc-zonal-shift:GetAutoshiftObserverNotificationStatus` |
| `GetManagedResource` | not listed | `arc-zonal-shift:GetManagedResource` |
| `ListAutoshifts` | not listed | `arc-zonal-shift:ListAutoshifts` |
| `ListManagedResources` | not listed | `arc-zonal-shift:ListManagedResources` |
| `ListZonalShifts` | not listed | `arc-zonal-shift:ListZonalShifts` |
| `StartPracticeRun` | not listed | `arc-zonal-shift:StartPracticeRun` |
| `StartZonalShift` | not listed | `arc-zonal-shift:StartZonalShift` |
| `UpdateAutoshiftObserverNotificationStatus` | not listed | `arc-zonal-shift:UpdateAutoshiftObserverNotificationStatus` |
| `UpdatePracticeRunConfiguration` | not listed | `arc-zonal-shift:UpdatePracticeRunConfiguration` |
| `UpdateZonalAutoshiftConfiguration` | not listed | `arc-zonal-shift:UpdateZonalAutoshiftConfiguration` |
| `UpdateZonalShift` | not listed | `arc-zonal-shift:UpdateZonalShift` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-zonal.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/r53recovery/latest/dg/security_iam_id-based-policy-examples-zonal.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
