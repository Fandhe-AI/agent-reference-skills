---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html
---

# AWS Auto Scaling IAM actions, resources and condition keys (`autoscaling-plans`)

## Signature / Usage

Use `autoscaling-plans:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `autoscaling-plans` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/autoscaling/plans/userguide/security_iam_id-based-policy-examples.html (lines 39-54 of its Markdown twin https://docs.aws.amazon.com/autoscaling/plans/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
              "autoscaling-plans:*",
              "cloudwatch:PutMetricAlarm",
              "cloudwatch:DeleteAlarms",
              "cloudwatch:DescribeAlarms",
              "cloudformation:ListStackResources"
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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_autoscaling-plans.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/autoscaling/plans/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/autoscaling/plans/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/autoscaling/plans/userguide/security_iam_id-based-policy-examples.html): it allows `autoscaling-plans:*` on `*`, that is, every action of the service on every resource. List only the actions you need and, for actions that support resource types (see the actions table), narrow `Resource`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
