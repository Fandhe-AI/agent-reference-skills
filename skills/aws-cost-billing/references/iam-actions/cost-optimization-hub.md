---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html
---

# AWS Cost Optimization Hub IAM actions, resources and condition keys (`cost-optimization-hub`)

## Signature / Usage

Use `cost-optimization-hub:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cost-optimization-hub` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.html (lines 492-505 of its Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "CostOptimizationRecommendationAccess",
            "Effect": "Allow",
            "Action":  [
                "cost-optimization-hub:ListEnrollmentStatuses",
                "cost-optimization-hub:ListRecommendations"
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
| `cost-optimization-hub:GetPreferences` | Grants permission to get preferences | Read | not listed | not listed |
| `cost-optimization-hub:GetRecommendation` | Grants permission to get resource configuration and estimated cost impact for a recommendation | Read | not listed | not listed |
| `cost-optimization-hub:ListEfficiencyMetrics` | Grants permission to list efficiency metric scores by group | List | not listed | not listed |
| `cost-optimization-hub:ListEnrollmentStatuses` | Grants permission to list enrollment statuses for the specified account or all members under a management account | List | not listed | not listed |
| `cost-optimization-hub:ListRecommendationSummaries` | Grants permission to list recommendation summaries by group | List | not listed | not listed |
| `cost-optimization-hub:ListRecommendations` | Grants permission to list summary view of recommendations | List | not listed | not listed |
| `cost-optimization-hub:UpdateEnrollmentStatus` | Grants permission to update the enrollment status | Write | not listed | not listed |
| `cost-optimization-hub:UpdatePreferences` | Grants permission to update preferences | Write | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetPreferences` | not listed | `cost-optimization-hub:GetPreferences` |
| `GetRecommendation` | not listed | `cost-optimization-hub:GetRecommendation` |
| `ListEfficiencyMetrics` | not listed | `cost-optimization-hub:ListEfficiencyMetrics` |
| `ListEnrollmentStatuses` | not listed | `cost-optimization-hub:ListEnrollmentStatuses` |
| `ListRecommendationSummaries` | not listed | `cost-optimization-hub:ListRecommendationSummaries` |
| `ListRecommendations` | not listed | `cost-optimization-hub:ListRecommendations` |
| `UpdateEnrollmentStatus` | not listed | `cost-optimization-hub:UpdateEnrollmentStatus` |
| `UpdatePreferences` | not listed | `cost-optimization-hub:UpdatePreferences` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/cost-management/latest/userguide/billing-permissions-ref.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
