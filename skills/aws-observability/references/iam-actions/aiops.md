---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aiops.html
---

# Amazon AI Operations IAM actions, resources and condition keys (`aiops`)

## Signature / Usage

Use `aiops:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `aiops` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html (lines 47-72 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "IncidentReportOperations",
            "Effect": "Allow",
            "Action": [
                "aiops:GetInvestigation",
                "aiops:ListInvestigationEvents",
                "aiops:GetInvestigationEvent",

                "aiops:CreateReport",
                "aiops:UpdateReport", 
                "aiops:GetReport",

                "aiops:PutFact",
                "aiops:ListFacts",
                "aiops:GetFact",
                "aiops:GetFactVersions"
            ],
            "Resource": [
                "arn:aws:aiops:*:*:investigation-group/*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `aiops:CreateInvestigation` | Grants permission to create a new investigation in the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:CreateInvestigationEvent` | Grants permission to create a new investigation event in the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:CreateInvestigationGroup` | Grants permission to create a new investigation group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aiops:CreateInvestigationResource` | Grants permission to create an investigation resource in the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:CreateReport` | Grants permission to create a new report in the specified investigation | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:DeleteInvestigation` | Grants permission to delete an investigation in the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:DeleteInvestigationGroup` | Grants permission to delete the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:DeleteInvestigationGroupPolicy` | Grants permission to delete the investigation group policy attached to an investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GenerateReport` | Grants permission to generate a report in the specified investigation report | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetEphemeralInvestigationResults` | Grants permission to run and retrieve ephemeral investigation results | List | not listed | not listed |
| `aiops:GetFact` | Grants permission to retrieve a fact in the specified investigation report | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetFactVersions` | Grants permission to retrieve all versions of a fact token in the specified investigation report | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetInvestigation` | Grants permission to retrieve an investigation in the specified investigation group | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetInvestigationEvent` | Grants permission to retrieve an investigation event in the specified investigation group | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetInvestigationGroup` | Grants permission to retrieve the specified investigation group | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetInvestigationGroupPolicy` | Grants permission to retrieve the investigation group policy attached to an investigation group | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetInvestigationResource` | Grants permission to retrieve an investigation resource in the specified investigation group | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:GetReport` | Grants permission to retrieve a report in the specified investigation | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:ListFacts` | Grants permission to list all facts in the specified investigation report | List | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:ListInvestigationEvents` | Grants permission to list all investigation events in the specified investigation group | List | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:ListInvestigationGroups` | Grants permission to list all investigation groups in the AWS account making the request | List | not listed | not listed |
| `aiops:ListInvestigations` | Grants permission to list all investigations that are in the specified investigation group | List | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:ListReports` | Grants permission to list all reports in the specified investigation | List | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:ListTagsForResource` | Grants permission to list the tags for the specified resource | List | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:PutFact` | Grants permission to create or update a new fact in the specified investigation report | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:PutInvestigationGroupPolicy` | Grants permission to create/update the investigation group policy attached to an investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:TagResource` | Grants permission to add or update the specified tags for the specified resource | Tagging, Write | investigation-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aiops:UntagResource` | Grants permission to remove the specified tags from the specified resource | Tagging, Write | investigation-group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `aiops:UpdateInvestigation` | Grants permission to update an investigation in the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:UpdateInvestigationEvent` | Grants permission to update an investigation event in the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:UpdateInvestigationGroup` | Grants permission to update the specified investigation group | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:UpdateReport` | Grants permission to update a report in the specified investigation | Write | investigation-group\* | `aws:ResourceTag/${TagKey}` |
| `aiops:ValidateInvestigationGroup` | Grants permission to validate the specified investigation group | Read | investigation-group\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `investigation-group` | `arn:${Partition}:aiops:${Region}:${Account}:investigation-group/${InvestigationGroupId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateInvestigationGroup` | not listed | `aiops:CreateInvestigationGroup`, `aiops:TagResource`, `iam:PassRole` |
| `DeleteInvestigationGroup` | not listed | `aiops:DeleteInvestigationGroup` |
| `DeleteInvestigationGroupPolicy` | not listed | `aiops:DeleteInvestigationGroupPolicy` |
| `GetInvestigationGroup` | not listed | `aiops:GetInvestigationGroup` |
| `GetInvestigationGroupPolicy` | not listed | `aiops:GetInvestigationGroupPolicy` |
| `ListInvestigationGroups` | not listed | `aiops:ListInvestigationGroups` |
| `ListTagsForResource` | not listed | `aiops:ListTagsForResource` |
| `PutInvestigationGroupPolicy` | not listed | `aiops:PutInvestigationGroupPolicy` |
| `TagResource` | not listed | `aiops:TagResource` |
| `UntagResource` | not listed | `aiops:UntagResource` |
| `UpdateInvestigationGroup` | not listed | `aiops:UpdateInvestigationGroup`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_aiops.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Investigations-Security.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
