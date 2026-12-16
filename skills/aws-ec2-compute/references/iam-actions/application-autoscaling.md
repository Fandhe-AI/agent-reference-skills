---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html
---

# AWS Application Auto Scaling IAM actions, resources and condition keys (`application-autoscaling`)

## Signature / Usage

Use `application-autoscaling:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `application-autoscaling` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `application-autoscaling:DeleteScalingPolicy` | Grants permission to delete a scaling policy | Write | ScalableTarget\* | `application-autoscaling:scalable-dimension`, `application-autoscaling:service-namespace`, `aws:ResourceTag/${TagKey}` |
| `application-autoscaling:DeleteScheduledAction` | Grants permission to delete a scheduled action | Write | ScalableTarget\* | `application-autoscaling:scalable-dimension`, `application-autoscaling:service-namespace`, `aws:ResourceTag/${TagKey}` |
| `application-autoscaling:DeregisterScalableTarget` | Grants permission to deregister a scalable target | Write | ScalableTarget\* | `application-autoscaling:scalable-dimension`, `application-autoscaling:service-namespace`, `aws:ResourceTag/${TagKey}` |
| `application-autoscaling:DescribeScalableTargets` | Grants permission to describe one or more scalable targets in the specified namespace | Read | not listed | not listed |
| `application-autoscaling:DescribeScalingActivities` | Grants permission to describe a set of scaling activities or all scaling activities in the specified namespace | Read | not listed | not listed |
| `application-autoscaling:DescribeScalingPolicies` | Grants permission to describe a set of scaling policies or all scaling policies in the specified namespace | Read | not listed | not listed |
| `application-autoscaling:DescribeScheduledActions` | Grants permission to describe a set of scheduled actions or all scheduled actions in the specified namespace | Read | not listed | not listed |
| `application-autoscaling:GetPredictiveScalingForecast` | Grants permission to retrieve the forecast data for a predictive scaling policy | List | not listed | not listed |
| `application-autoscaling:ListTagsForResource` | Grants permission to list tags for a scalable target | Read | ScalableTarget\* | `aws:ResourceTag/${TagKey}` |
| `application-autoscaling:PutScalingPolicy` | Grants permission to create and update a scaling policy for a scalable target | Write | ScalableTarget\* | `application-autoscaling:scalable-dimension`, `application-autoscaling:service-namespace`, `aws:ResourceTag/${TagKey}` |
| `application-autoscaling:PutScheduledAction` | Grants permission to create and update a scheduled action for a scalable target | Write | ScalableTarget\* | `application-autoscaling:scalable-dimension`, `application-autoscaling:service-namespace`, `aws:ResourceTag/${TagKey}` |
| `application-autoscaling:RegisterScalableTarget` | Grants permission to register AWS or custom resources as scalable targets with Application Auto Scaling and to update configuration parameters used to manage a scalable target | Write | ScalableTarget\* | `application-autoscaling:scalable-dimension`, `application-autoscaling:service-namespace`, `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `application-autoscaling:TagResource` | Grants permission to tag a scalable target | Tagging, Write | ScalableTarget\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `application-autoscaling:UntagResource` | Grants permission to remove tags from a scalable target | Tagging, Write | ScalableTarget\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `ScalableTarget` | `arn:${Partition}:application-autoscaling:${Region}:${Account}:scalable-target/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `application-autoscaling:scalable-dimension` | Filters access by the scalable dimension that is passed in the request | String |
| `application-autoscaling:service-namespace` | Filters access by the service namespace that is passed in the request | String |
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DeleteScalingPolicy` | not listed | `application-autoscaling:DeleteScalingPolicy` |
| `DeleteScheduledAction` | not listed | `application-autoscaling:DeleteScheduledAction` |
| `DeregisterScalableTarget` | not listed | `application-autoscaling:DeregisterScalableTarget` |
| `DescribeScalableTargets` | not listed | `application-autoscaling:DescribeScalableTargets` |
| `DescribeScalingActivities` | not listed | `application-autoscaling:DescribeScalingActivities` |
| `DescribeScalingPolicies` | not listed | `application-autoscaling:DescribeScalingPolicies` |
| `DescribeScheduledActions` | not listed | `application-autoscaling:DescribeScheduledActions` |
| `GetPredictiveScalingForecast` | not listed | `application-autoscaling:GetPredictiveScalingForecast` |
| `ListTagsForResource` | not listed | `application-autoscaling:ListTagsForResource` |
| `PutScalingPolicy` | not listed | `application-autoscaling:PutScalingPolicy` |
| `PutScheduledAction` | not listed | `application-autoscaling:PutScheduledAction` |
| `RegisterScalableTarget` | not listed | `application-autoscaling:RegisterScalableTarget`, `application-autoscaling:TagResource`, `iam:PassRole` |
| `TagResource` | not listed | `application-autoscaling:TagResource` |
| `UntagResource` | not listed | `application-autoscaling:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `application-autoscaling:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
