---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sustainability.html
---

# AWS Sustainability IAM actions, resources and condition keys (`sustainability`)

## Signature / Usage

Use `sustainability:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sustainability` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/sustainability/latest/userguide/security_iam_service-with-iam.html (lines 75-78 of its Markdown twin https://docs.aws.amazon.com/sustainability/latest/userguide/security_iam_service-with-iam.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a fragment, only the `Action` element of a policy and not a complete policy, from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```text
"Action": [
   "sustainability:GetEstimatedCarbonEmissions",
   "sustainability:GetEstimatedCarbonEmissionsDimensionValues"
]
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sustainability:GetCarbonFootprintSummary` | Grants permission to access carbon footprint data from AWS Data Exports | Read | not listed | not listed |
| `sustainability:GetEstimatedCarbonEmissions` | Grants permission to view estimated carbon emission values based on customer grouping and filtering parameters | Read | not listed | not listed |
| `sustainability:GetEstimatedCarbonEmissionsDimensionValues` | Grants permission to view the possible dimension values available for the estimated carbon emission values | Read | not listed | not listed |
| `sustainability:GetEstimatedWaterAllocation` | Grants permission to view estimated water allocation values based on customer grouping and filtering parameters | Read | not listed | not listed |
| `sustainability:GetEstimatedWaterAllocationDimensionValues` | Grants permission to view the possible dimension values available for the estimated water allocation values | Read | not listed | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `GetEstimatedCarbonEmissions` | not listed | `sustainability:GetEstimatedCarbonEmissions` |
| `GetEstimatedCarbonEmissionsDimensionValues` | not listed | `sustainability:GetEstimatedCarbonEmissionsDimensionValues` |
| `GetEstimatedWaterAllocation` | not listed | `sustainability:GetEstimatedWaterAllocation` |
| `GetEstimatedWaterAllocationDimensionValues` | not listed | `sustainability:GetEstimatedWaterAllocationDimensionValues` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sustainability.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sustainability/latest/userguide/security_iam_service-with-iam.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/sustainability/latest/userguide/security_iam_service-with-iam.md). The policy example in Signature / Usage (a fragment, only the `Action` element of a policy and not a complete policy) is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 75-78 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{GetEstimatedCarbonEmissions}}`); only the braces were removed, leaving the values unchanged.
- No complete policy example: the example above (https://docs.aws.amazon.com/sustainability/latest/userguide/security_iam_service-with-iam.html) is only the `Action` element. No page of the AWS Sustainability User Guide and the AWS Sustainability API Reference (all pages searched, retrieved 2026-12-24) contains a complete JSON policy example whose `Action` or `NotAction` names `sustainability:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
