---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_auditmanager.html
---

# AWS Audit Manager IAM actions, resources and condition keys (`auditmanager`)

## Signature / Usage

Use `auditmanager:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `auditmanager` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/audit-manager/latest/userguide/security_iam_id-based-policy-examples.html (lines 408-421 of its Markdown twin https://docs.aws.amazon.com/audit-manager/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AuditManagerAccess",
            "Effect": "Allow",
            "Action": [
                "auditmanager:Get*",
                "auditmanager:List*"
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
| `auditmanager:AssociateAssessmentReportEvidenceFolder` | Grants permission to associate an evidence folder with an assessment report in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:BatchAssociateAssessmentReportEvidence` | Grants permission to associate a list of evidence to an assessment report in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:BatchCreateDelegationByAssessment` | Grants permission to create delegations for an assessment in AWS Audit Manager | Write | assessment\*, assessmentControlSet\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:BatchDeleteDelegationByAssessment` | Grants permission to delete delegations for an assessment in AWS Audit Manager | Write | assessment\*, assessmentControlSet\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:BatchDisassociateAssessmentReportEvidence` | Grants permission to disassociate a list of evidence from an assessment report in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:BatchImportEvidenceToAssessmentControl` | Grants permission to import a list of evidence to an assessment control in AWS Audit Manager | Write | assessmentControlSet\* | not listed |
| `auditmanager:CreateAssessment` | Grants permission to create an assessment to be used with AWS Audit Manager | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:CreateAssessmentFramework` | Grants permission to create a framework for use in AWS Audit Manager | Write | assessmentFramework\*, control\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:CreateAssessmentReport` | Grants permission to create an assessment report in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:CreateControl` | Grants permission to create a control to be used in AWS Audit Manager | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:DeleteAssessment` | Grants permission to delete an assessment in AWS Audit Manager | Write | assessment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:DeleteAssessmentFramework` | Grants permission to delete an assessment framework in AWS Audit Manager | Write | assessmentFramework\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:DeleteAssessmentFrameworkShare` | Grants permission to delete a share request for a custom framework in AWS Audit Manager | Write | not listed | not listed |
| `auditmanager:DeleteAssessmentReport` | Grants permission to delete an assessment report in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:DeleteControl` | Grants permission to delete a control in AWS Audit Manager | Write | control\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:DeregisterAccount` | Grants permission to deregister an account in AWS Audit Manager | Write | not listed | not listed |
| `auditmanager:DeregisterOrganizationAdminAccount` | Grants permission to deregister the delegated administrator account for AWS Audit Manager | Write | not listed | not listed |
| `auditmanager:DisassociateAssessmentReportEvidenceFolder` | Grants permission to disassociate an evidence folder from an assessment report in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:GetAccountStatus` | Grants permission to get the status of an account in AWS Audit Manager | Read | not listed | not listed |
| `auditmanager:GetAssessment` | Grants permission to get an assessment created in AWS Audit Manager | Read | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:GetAssessmentFramework` | Grants permission to get an assessment framework in AWS Audit Manager | Read | assessmentFramework\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:GetAssessmentReportUrl` | Grants permission to get the URL for an assessment report in AWS Audit Manager | Read | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:GetChangeLogs` | Grants permission to get changelogs for an assessment in AWS Audit Manager | Read | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:GetControl` | Grants permission to get a control in AWS Audit Manager | Read | control\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:GetDelegations` | Grants permission to get all delegations in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:GetEvidence` | Grants permission to get evidence from AWS Audit Manager | Read | assessmentControlSet\* | not listed |
| `auditmanager:GetEvidenceByEvidenceFolder` | Grants permission to get all the evidence from an evidence folder in AWS Audit Manager | Read | assessmentControlSet\* | not listed |
| `auditmanager:GetEvidenceFileUploadUrl` | Grants permission to get a presigned Amazon S3 URL that can be used to upload a file as manual evidence | Read | not listed | not listed |
| `auditmanager:GetEvidenceFolder` | Grants permission to get the evidence folder from AWS Audit Manager | Read | assessmentControlSet\* | not listed |
| `auditmanager:GetEvidenceFoldersByAssessment` | Grants permission to get the evidence folders from an assessment in AWS Audit Manager | Read | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:GetEvidenceFoldersByAssessmentControl` | Grants permission to get the evidence folders from an assessment control in AWS Audit Manager | Read | assessmentControlSet\* | not listed |
| `auditmanager:GetInsights` | Grants permission to get analytics data for all active assessments | Read | not listed | not listed |
| `auditmanager:GetInsightsByAssessment` | Grants permission to get analytics data for a specific active assessment | Read | not listed | not listed |
| `auditmanager:GetOrganizationAdminAccount` | Grants permission to get the delegated administrator account in AWS Audit Manager | Read | not listed | not listed |
| `auditmanager:GetServicesInScope` | Grants permission to get the services in scope for an assessment in AWS Audit Manager | Read | not listed | not listed |
| `auditmanager:GetSettings` | Grants permission to get all settings configured in AWS Audit Manager | Read | not listed | not listed |
| `auditmanager:ListAssessmentControlInsightsByControlDomain` | Grants permission to list analytics data for controls in a specific control domain and active assessment | List | not listed | not listed |
| `auditmanager:ListAssessmentFrameworkShareRequests` | Grants permission to list all sent or received share requests for custom frameworks in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:ListAssessmentFrameworks` | Grants permission to list all assessment frameworks in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:ListAssessmentReports` | Grants permission to list all assessment reports in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:ListAssessments` | Grants permission to list all assessments in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:ListControlDomainInsights` | Grants permission to list analytics data for control domains across all active assessments | List | not listed | not listed |
| `auditmanager:ListControlDomainInsightsByAssessment` | Grants permission to list analytics data for control domains in a specific active assessment | List | not listed | not listed |
| `auditmanager:ListControlInsightsByControlDomain` | Grants permission to list analytics data for controls in a specific control domain across all active assessments | List | not listed | not listed |
| `auditmanager:ListControls` | Grants permission to list all controls in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:ListKeywordsForDataSource` | Grants permission to list all the data source keywords in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:ListNotifications` | Grants permission to list all notifications in AWS Audit Manager | List | not listed | not listed |
| `auditmanager:ListTagsForResource` | Grants permission to list tags for an AWS Audit Manager resource | Read | assessment, control | `aws:ResourceTag/${TagKey}` |
| `auditmanager:RegisterAccount` | Grants permission to register an account in AWS Audit Manager | Write | not listed | not listed |
| `auditmanager:RegisterOrganizationAdminAccount` | Grants permission to register an account within the organization as the delegated administrator for AWS Audit Manager | Write | not listed | not listed |
| `auditmanager:StartAssessmentFrameworkShare` | Grants permission to create a share request for a custom framework in AWS Audit Manager | Write | assessmentFramework\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:TagResource` | Grants permission to tag an AWS Audit Manager resource | Tagging, Write | assessment, assessmentFramework, control | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:UntagResource` | Grants permission to untag an AWS Audit Manager resource | Tagging, Write | assessment, assessmentFramework, control | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `auditmanager:UpdateAssessment` | Grants permission to update an assessment in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:UpdateAssessmentControl` | Grants permission to update an assessment control in AWS Audit Manager | Write | assessmentControlSet\* | not listed |
| `auditmanager:UpdateAssessmentControlSetStatus` | Grants permission to update the status of an assessment control set in AWS Audit Manager | Write | assessmentControlSet\* | not listed |
| `auditmanager:UpdateAssessmentFramework` | Grants permission to update an assessment framework in AWS Audit Manager | Write | assessmentFramework\*, control\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:UpdateAssessmentFrameworkShare` | Grants permission to update a share request for a custom framework in AWS Audit Manager | Write | assessmentFramework\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:UpdateAssessmentStatus` | Grants permission to update the status of an assessment in AWS Audit Manager | Write | assessment\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:UpdateControl` | Grants permission to update a control in AWS Audit Manager | Write | control\* | `aws:ResourceTag/${TagKey}` |
| `auditmanager:UpdateSettings` | Grants permission to update settings in AWS Audit Manager | Write | not listed | not listed |
| `auditmanager:ValidateAssessmentReportIntegrity` | Grants permission to validate the integrity of an assessment report in AWS Audit Manager | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `assessment` | `arn:${Partition}:auditmanager:${Region}:${Account}:assessment/${AssessmentId}` | `aws:ResourceTag/${TagKey}` |
| `assessmentControlSet` | `arn:${Partition}:auditmanager:${Region}:${Account}:assessment/${AssessmentId}/controlSet/${ControlSetId}` | not listed |
| `assessmentFramework` | `arn:${Partition}:auditmanager:${Region}:${Account}:assessmentFramework/${AssessmentFrameworkId}` | `aws:ResourceTag/${TagKey}` |
| `control` | `arn:${Partition}:auditmanager:${Region}:${Account}:control/${ControlId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateAssessmentReportEvidenceFolder` | not listed | `auditmanager:AssociateAssessmentReportEvidenceFolder` |
| `BatchAssociateAssessmentReportEvidence` | not listed | `auditmanager:BatchAssociateAssessmentReportEvidence` |
| `BatchCreateDelegationByAssessment` | not listed | `auditmanager:BatchCreateDelegationByAssessment` |
| `BatchDeleteDelegationByAssessment` | not listed | `auditmanager:BatchDeleteDelegationByAssessment` |
| `BatchDisassociateAssessmentReportEvidence` | not listed | `auditmanager:BatchDisassociateAssessmentReportEvidence` |
| `BatchImportEvidenceToAssessmentControl` | not listed | `auditmanager:BatchImportEvidenceToAssessmentControl` |
| `CreateAssessment` | not listed | `auditmanager:CreateAssessment`, `auditmanager:TagResource` |
| `CreateAssessmentFramework` | not listed | `auditmanager:CreateAssessmentFramework`, `auditmanager:TagResource` |
| `CreateAssessmentReport` | not listed | `auditmanager:CreateAssessmentReport` |
| `CreateControl` | not listed | `auditmanager:CreateControl`, `auditmanager:TagResource` |
| `DeleteAssessment` | not listed | `auditmanager:DeleteAssessment` |
| `DeleteAssessmentFramework` | not listed | `auditmanager:DeleteAssessmentFramework` |
| `DeleteAssessmentFrameworkShare` | not listed | `auditmanager:DeleteAssessmentFrameworkShare` |
| `DeleteAssessmentReport` | not listed | `auditmanager:DeleteAssessmentReport` |
| `DeleteControl` | not listed | `auditmanager:DeleteControl` |
| `DeregisterAccount` | not listed | `auditmanager:DeregisterAccount` |
| `DeregisterOrganizationAdminAccount` | not listed | `auditmanager:DeregisterOrganizationAdminAccount` |
| `DisassociateAssessmentReportEvidenceFolder` | not listed | `auditmanager:DisassociateAssessmentReportEvidenceFolder` |
| `GetAccountStatus` | not listed | `auditmanager:GetAccountStatus` |
| `GetAssessment` | not listed | `auditmanager:GetAssessment` |
| `GetAssessmentFramework` | not listed | `auditmanager:GetAssessmentFramework` |
| `GetAssessmentReportUrl` | not listed | `auditmanager:GetAssessmentReportUrl` |
| `GetChangeLogs` | not listed | `auditmanager:GetChangeLogs` |
| `GetControl` | not listed | `auditmanager:GetControl` |
| `GetDelegations` | not listed | `auditmanager:GetDelegations` |
| `GetEvidence` | not listed | `auditmanager:GetEvidence` |
| `GetEvidenceByEvidenceFolder` | not listed | `auditmanager:GetEvidenceByEvidenceFolder` |
| `GetEvidenceFileUploadUrl` | not listed | `auditmanager:GetEvidenceFileUploadUrl` |
| `GetEvidenceFolder` | not listed | `auditmanager:GetEvidenceFolder` |
| `GetEvidenceFoldersByAssessment` | not listed | `auditmanager:GetEvidenceFoldersByAssessment` |
| `GetEvidenceFoldersByAssessmentControl` | not listed | `auditmanager:GetEvidenceFoldersByAssessmentControl` |
| `GetInsights` | not listed | `auditmanager:GetInsights` |
| `GetInsightsByAssessment` | not listed | `auditmanager:GetInsightsByAssessment` |
| `GetOrganizationAdminAccount` | not listed | `auditmanager:GetOrganizationAdminAccount` |
| `GetServicesInScope` | not listed | `auditmanager:GetServicesInScope` |
| `GetSettings` | not listed | `auditmanager:GetSettings` |
| `ListAssessmentControlInsightsByControlDomain` | not listed | `auditmanager:ListAssessmentControlInsightsByControlDomain` |
| `ListAssessmentFrameworkShareRequests` | not listed | `auditmanager:ListAssessmentFrameworkShareRequests` |
| `ListAssessmentFrameworks` | not listed | `auditmanager:ListAssessmentFrameworks` |
| `ListAssessmentReports` | not listed | `auditmanager:ListAssessmentReports` |
| `ListAssessments` | not listed | `auditmanager:ListAssessments` |
| `ListControlDomainInsights` | not listed | `auditmanager:ListControlDomainInsights` |
| `ListControlDomainInsightsByAssessment` | not listed | `auditmanager:ListControlDomainInsightsByAssessment` |
| `ListControlInsightsByControlDomain` | not listed | `auditmanager:ListControlInsightsByControlDomain` |
| `ListControls` | not listed | `auditmanager:ListControls` |
| `ListKeywordsForDataSource` | not listed | `auditmanager:ListKeywordsForDataSource` |
| `ListNotifications` | not listed | `auditmanager:ListNotifications` |
| `ListTagsForResource` | not listed | `auditmanager:ListTagsForResource` |
| `RegisterAccount` | not listed | `auditmanager:RegisterAccount` |
| `RegisterOrganizationAdminAccount` | not listed | `auditmanager:RegisterOrganizationAdminAccount` |
| `StartAssessmentFrameworkShare` | not listed | `auditmanager:StartAssessmentFrameworkShare` |
| `TagResource` | not listed | `auditmanager:TagResource` |
| `UntagResource` | not listed | `auditmanager:UntagResource` |
| `UpdateAssessment` | not listed | `auditmanager:UpdateAssessment` |
| `UpdateAssessmentControl` | not listed | `auditmanager:UpdateAssessmentControl` |
| `UpdateAssessmentControlSetStatus` | not listed | `auditmanager:UpdateAssessmentControlSetStatus` |
| `UpdateAssessmentFramework` | not listed | `auditmanager:UpdateAssessmentFramework` |
| `UpdateAssessmentFrameworkShare` | not listed | `auditmanager:UpdateAssessmentFrameworkShare` |
| `UpdateAssessmentStatus` | not listed | `auditmanager:UpdateAssessmentStatus` |
| `UpdateControl` | not listed | `auditmanager:UpdateControl` |
| `UpdateSettings` | not listed | `auditmanager:UpdateSettings` |
| `ValidateAssessmentReportIntegrity` | not listed | `auditmanager:ValidateAssessmentReportIntegrity` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_auditmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/audit-manager/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/audit-manager/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
