---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sustainability.html
---

# AWS Sustainability IAM actions, resources and condition keys (`sustainability`)

## Signature / Usage

Use `sustainability:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sustainability` from the Service Authorization Reference.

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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sustainability.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `sustainability:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
