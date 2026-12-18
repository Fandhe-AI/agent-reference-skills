---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-transformation.html
---

# AWS Application Transformation Service IAM actions, resources and condition keys (`application-transformation`)

## Signature / Usage

Use `application-transformation:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `application-transformation` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `application-transformation:GetContainerization` | Grants permission to get the details of all Containerization jobs | Read | not listed | not listed |
| `application-transformation:GetDeployment` | Grants permission to get the details of all Deployment jobs | Read | not listed | not listed |
| `application-transformation:GetGroupingAssessment` | Grants permission to Get the details of a Grouping Assessment Operation | Read | not listed | not listed |
| `application-transformation:GetPortingCompatibilityAssessment` | Grants permission to Get Porting Compatibility Operation | Read | not listed | not listed |
| `application-transformation:GetPortingRecommendationAssessment` | Grants permission to Get the details of a Porting Recommendation Assessment Operation | Read | not listed | not listed |
| `application-transformation:GetRuntimeAssessment` | Grants permission to Get the details of a Runtime Assessment Operation | Read | not listed | not listed |
| `application-transformation:PutLogData` | Grants permission to Push Logs (Intended for Clients Only) | Write | not listed | not listed |
| `application-transformation:PutMetricData` | Grants permission to Push Metrics Data (Intended for Clients Only) | Write | not listed | not listed |
| `application-transformation:StartContainerization` | Grants permission to start a Containerization job | Write | not listed | not listed |
| `application-transformation:StartDeployment` | Grants permission to start a Deployment job | Write | not listed | not listed |
| `application-transformation:StartGroupingAssessment` | Grants permission to Start a Grouping Assessment Operation | Write | not listed | not listed |
| `application-transformation:StartPortingCompatibilityAssessment` | Grants permission to Start Porting Compatibility Operation | Write | not listed | not listed |
| `application-transformation:StartPortingRecommendationAssessment` | Grants permission to Start the Porting Recommendation Assessment Operation | Write | not listed | not listed |
| `application-transformation:StartRuntimeAssessment` | Grants permission to Start a Runtime Assessment Operation | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-transformation.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `application-transformation:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
