---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html
---

# AWS Auto Scaling IAM actions, resources and condition keys (`autoscaling-plans`)

## Signature / Usage

Use `autoscaling-plans:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `autoscaling-plans` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `autoscaling-plans:CreateScalingPlan` | Creates a scaling plan. | Write | not listed | not listed |
| `autoscaling-plans:DeleteScalingPlan` | Deletes the specified scaling plan. | Write | not listed | not listed |
| `autoscaling-plans:DescribeScalingPlanResources` | Describes the scalable resources in the specified scaling plan. | Read | not listed | not listed |
| `autoscaling-plans:DescribeScalingPlans` | Describes the specified scaling plans or all of your scaling plans. | Read | not listed | not listed |
| `autoscaling-plans:GetScalingPlanResourceForecastData` | Retrieves the forecast data for a scalable resource. | Read | not listed | not listed |
| `autoscaling-plans:UpdateScalingPlan` | Updates a scaling plan. | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateScalingPlan` | not listed | `autoscaling-plans:CreateScalingPlan` |
| `DeleteScalingPlan` | not listed | `autoscaling-plans:DeleteScalingPlan` |
| `DescribeScalingPlanResources` | not listed | `autoscaling-plans:DescribeScalingPlanResources` |
| `DescribeScalingPlans` | not listed | `autoscaling-plans:DescribeScalingPlans` |
| `GetScalingPlanResourceForecastData` | not listed | `autoscaling-plans:GetScalingPlanResourceForecastData` |
| `UpdateScalingPlan` | not listed | `autoscaling-plans:UpdateScalingPlan` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `autoscaling-plans:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
