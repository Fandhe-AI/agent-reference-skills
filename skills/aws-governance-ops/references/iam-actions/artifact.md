---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_artifact.html
---

# AWS Artifact IAM actions, resources and condition keys (`artifact`)

## Signature / Usage

Use `artifact:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `artifact` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/artifact/latest/ug/example-iam-policies.html (lines 131-142 of its Markdown twin https://docs.aws.amazon.com/artifact/latest/ug/example-iam-policies.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "artifact:ListReports"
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
| `artifact:AcceptAgreement` | Grants permission to accept an AWS agreement that has not yet been accepted by the customer account | Write | agreement\* | not listed |
| `artifact:AcceptNdaForAgreement` | Grants permission to accept the terms of an NDA Document for a given agreement resource | Write | agreement\* | not listed |
| `artifact:CreateComplianceInquiry` | Grants permission to create a compliance inquiry | Write | compliance-inquiry\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `artifact:ExportComplianceInquiry` | Grants permission to export a compliance inquiry | Read | compliance-inquiry\* | `aws:ResourceTag/${TagKey}` |
| `artifact:GetAccountSettings` | Grants permission to get the account settings for Artifact | Read | not listed | not listed |
| `artifact:GetAgreement` | Grants permission to get an AWS agreement that has not yet been accepted by the customer account | Read | agreement\* | not listed |
| `artifact:GetComplianceInquiryMetadata` | Grants permission to get metadata associated with a compliance inquiry | Read | compliance-inquiry\* | `aws:ResourceTag/${TagKey}` |
| `artifact:GetCustomerAgreement` | Grants permission to get an AWS agreement that has been accepted by the customer account | Read | customer-agreement\* | not listed |
| `artifact:GetNdaForAgreement` | Grants permission to retrieve the NDA Document for a given agreement resource | Read | agreement\* | not listed |
| `artifact:GetReport` | Grants permission to download a report | Read | report\* | `artifact:ReportCategory`, `artifact:ReportSeries` |
| `artifact:GetReportMetadata` | Grants permission to download metadata associated with a report | Read | report\* | `artifact:ReportCategory`, `artifact:ReportSeries` |
| `artifact:GetTermForReport` | Grants permission to download a term associated with a report | Read | report\* | `artifact:ReportCategory`, `artifact:ReportSeries` |
| `artifact:ListAgreements` | Grants permission to list AWS agreements | List | not listed | not listed |
| `artifact:ListComplianceInquiries` | Grants permission to list compliance inquiries submitted by the customer account | List | not listed | not listed |
| `artifact:ListComplianceInquiryQueries` | Grants permission to list queries for a compliance inquiry | List | compliance-inquiry\* | `aws:ResourceTag/${TagKey}` |
| `artifact:ListCustomerAgreements` | Grants permission to list customer-agreement resources that have been accepted by the customer account | List | not listed | not listed |
| `artifact:ListReportVersions` | Grants permission to list report versions in your account | List | not listed | not listed |
| `artifact:ListReports` | Grants permission to list reports in your account | List | not listed | not listed |
| `artifact:ListTagsForResource` | Grants permission to list all tags on an AWS Artifact resource | Read | compliance-inquiry\* | `aws:ResourceTag/${TagKey}` |
| `artifact:PutAccountSettings` | Grants permission to put account settings for Artifact | Write | not listed | not listed |
| `artifact:PutComplianceInquiryFeedback` | Grants permission to submit feedback on a compliance inquiry response | Write | compliance-inquiry\* | `aws:ResourceTag/${TagKey}` |
| `artifact:TagResource` | Grants permission to associate a set of tags with an AWS Artifact resource | Tagging, Write | compliance-inquiry\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `artifact:TerminateAgreement` | Grants permission to terminate a customer agreement that was previously accepted by the customer account | Write | customer-agreement\* | not listed |
| `artifact:UntagResource` | Grants permission to remove the association of tags from an AWS Artifact resource | Tagging, Write | compliance-inquiry\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `agreement` | `arn:${Partition}:artifact:::agreement/*` | not listed |
| `compliance-inquiry` | `arn:${Partition}:artifact:${Region}:${Account}:compliance-inquiry/*` | `aws:ResourceTag/${TagKey}` |
| `customer-agreement` | `arn:${Partition}:artifact::${Account}:customer-agreement/*` | not listed |
| `report` | `arn:${Partition}:artifact:${Region}::report/${ReportId}:${Version}` | `artifact:ReportCategory`, `artifact:ReportSeries` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `artifact:ReportCategory` | Filters access by which category reports are associated with | String |
| `artifact:ReportSeries` | Filters access by which series reports are associated with | String |
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateComplianceInquiry` | not listed | `artifact:CreateComplianceInquiry`, `artifact:TagResource` |
| `ExportComplianceInquiry` | not listed | `artifact:ExportComplianceInquiry` |
| `GetAccountSettings` | not listed | `artifact:GetAccountSettings` |
| `GetComplianceInquiryMetadata` | not listed | `artifact:GetComplianceInquiryMetadata` |
| `GetReport` | not listed | `artifact:GetReport` |
| `GetReportMetadata` | not listed | `artifact:GetReportMetadata` |
| `GetTermForReport` | not listed | `artifact:GetTermForReport` |
| `ListComplianceInquiries` | not listed | `artifact:ListComplianceInquiries` |
| `ListComplianceInquiryQueries` | not listed | `artifact:ListComplianceInquiryQueries` |
| `ListCustomerAgreements` | not listed | `artifact:ListCustomerAgreements` |
| `ListReportVersions` | not listed | `artifact:ListReportVersions` |
| `ListReports` | not listed | `artifact:ListReports` |
| `ListTagsForResource` | not listed | `artifact:ListTagsForResource` |
| `PutAccountSettings` | not listed | `artifact:PutAccountSettings` |
| `PutComplianceInquiryFeedback` | not listed | `artifact:PutComplianceInquiryFeedback` |
| `TagResource` | not listed | `artifact:TagResource` |
| `UntagResource` | not listed | `artifact:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_artifact.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/artifact/latest/ug/example-iam-policies.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/artifact/latest/ug/example-iam-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
