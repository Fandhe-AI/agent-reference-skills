---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_macie2.html
---

# Amazon Macie IAM actions, resources and condition keys (`macie2`)

## Signature / Usage

Use `macie2:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `macie2` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/macie/latest/user/security_iam_id-based-policy-examples.html (lines 208-222 of its Markdown twin https://docs.aws.amazon.com/macie/latest/user/security_iam_id-based-policy-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ReviewFindings",
            "Effect": "Allow",
            "Action": [
                "macie2:GetFindings",
                "macie2:GetFindingStatistics",
                "macie2:ListFindings"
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
| `macie2:AcceptInvitation` | Grants permission to accept an Amazon Macie membership invitation | Write | not listed | not listed |
| `macie2:BatchGetCustomDataIdentifiers` | Grants permission to retrieve information about one or more custom data identifiers | Read | CustomDataIdentifier\* | `aws:ResourceTag/${TagKey}` |
| `macie2:BatchUpdateAutomatedDiscoveryAccounts` | Grants permission to an Amazon Macie administrator to change the status of automated sensitive data discovery for one or more accounts in their organization | Write | not listed | not listed |
| `macie2:CreateAllowList` | Grants permission to create and define the settings for an allow list | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `macie2:CreateClassificationJob` | Grants permission to create and define the settings for a sensitive data discovery job | Write | ClassificationJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:CreateCustomDataIdentifier` | Grants permission to create and define the settings for a custom data identifier | Write | CustomDataIdentifier\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:CreateFindingsFilter` | Grants permission to create and define the settings for a findings filter | Write | FindingsFilter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:CreateInvitations` | Grants permission to send an Amazon Macie membership invitation | Write | not listed | not listed |
| `macie2:CreateMember` | Grants permission to associate an account with an Amazon Macie administrator account | Write | Member\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:CreateSampleFindings` | Grants permission to create sample findings | Write | not listed | not listed |
| `macie2:DeclineInvitations` | Grants permission to decline Amazon Macie membership invitations | Write | not listed | not listed |
| `macie2:DeleteAllowList` | Grants permission to delete an allow list | Write | AllowList\* | `aws:ResourceTag/${TagKey}` |
| `macie2:DeleteCustomDataIdentifier` | Grants permission to delete a custom data identifier | Write | CustomDataIdentifier\* | `aws:ResourceTag/${TagKey}` |
| `macie2:DeleteFindingsFilter` | Grants permission to delete a findings filter | Write | FindingsFilter\* | `aws:ResourceTag/${TagKey}` |
| `macie2:DeleteInvitations` | Grants permission to delete Amazon Macie membership invitations | Write | not listed | not listed |
| `macie2:DeleteMember` | Grants permission to delete the association between an Amazon Macie administrator account and an account | Write | Member\* | `aws:ResourceTag/${TagKey}` |
| `macie2:DescribeBuckets` | Grants permission to retrieve statistical data and other information about S3 buckets that Amazon Macie monitors and analyzes | Read | not listed | not listed |
| `macie2:DescribeClassificationJob` | Grants permission to retrieve information about the status and settings for a sensitive data discovery job | Read | ClassificationJob\* | `aws:ResourceTag/${TagKey}` |
| `macie2:DescribeOrganizationConfiguration` | Grants permission to retrieve information about the Amazon Macie configuration settings for an AWS organization | Read | not listed | not listed |
| `macie2:DisableMacie` | Grants permission to disable an Amazon Macie account, which also deletes Macie resources for the account | Write | not listed | not listed |
| `macie2:DisableOrganizationAdminAccount` | Grants permission to disable an account as the delegated Amazon Macie administrator account for an AWS organization | Write | not listed | not listed |
| `macie2:DisassociateFromAdministratorAccount` | Grants permission to an Amazon Macie member account to disassociate from its Macie administrator account | Write | not listed | not listed |
| `macie2:DisassociateFromMasterAccount` | Grants permission to an Amazon Macie member account to disassociate from its Macie administrator account | Write | not listed | not listed |
| `macie2:DisassociateMember` | Grants permission to an Amazon Macie administrator account to disassociate from a Macie member account | Write | Member\* | `aws:ResourceTag/${TagKey}` |
| `macie2:EnableMacie` | Grants permission to enable and specify the configuration settings for a new Amazon Macie account | Write | not listed | not listed |
| `macie2:EnableOrganizationAdminAccount` | Grants permission to enable an account as the delegated Amazon Macie administrator account for an AWS organization | Write | not listed | not listed |
| `macie2:GetAdministratorAccount` | Grants permission to retrieve information about the Amazon Macie administrator account for an account | Read | not listed | not listed |
| `macie2:GetAllowList` | Grants permission to retrieve the settings and status of an allow list | Read | AllowList\* | `aws:ResourceTag/${TagKey}` |
| `macie2:GetAutomatedDiscoveryConfiguration` | Grants permission to retrieve the configuration settings and status of automated sensitive data discovery for an Amazon Macie administrator account, organization, or standalone account | Read | not listed | not listed |
| `macie2:GetBucketStatistics` | Grants permission to retrieve aggregated statistical data for all the S3 buckets that Amazon Macie monitors and analyzes | Read | not listed | not listed |
| `macie2:GetClassificationExportConfiguration` | Grants permission to retrieve the settings for exporting sensitive data discovery results | Read | not listed | not listed |
| `macie2:GetClassificationScope` | Grants permission to retrieve the classification scope settings for an account | Read | not listed | not listed |
| `macie2:GetCustomDataIdentifier` | Grants permission to retrieve information about the settings for a custom data identifier | Read | CustomDataIdentifier\* | `aws:ResourceTag/${TagKey}` |
| `macie2:GetFindingStatistics` | Grants permission to retrieve aggregated statistical data about findings | Read | not listed | not listed |
| `macie2:GetFindings` | Grants permission to retrieve the details of one or more findings | Read | not listed | not listed |
| `macie2:GetFindingsFilter` | Grants permission to retrieve information about the settings for a findings filter | Read | FindingsFilter\* | `aws:ResourceTag/${TagKey}` |
| `macie2:GetFindingsPublicationConfiguration` | Grants permission to retrieve the configuration settings for publishing findings to AWS Security Hub | Read | not listed | not listed |
| `macie2:GetInvitationsCount` | Grants permission to retrieve the count of Amazon Macie membership invitations that were received by an account | Read | not listed | not listed |
| `macie2:GetMacieSession` | Grants permission to retrieve information about the status and configuration settings for an Amazon Macie account | Read | not listed | not listed |
| `macie2:GetMasterAccount` | Grants permission to retrieve information about the Amazon Macie administrator account for an account | Read | not listed | not listed |
| `macie2:GetMember` | Grants permission to retrieve information about an account that's associated with an Amazon Macie administrator account | Read | Member\* | `aws:ResourceTag/${TagKey}` |
| `macie2:GetResourceProfile` | Grants permission to retrieve sensitive data discovery statistics and the sensitivity score for an S3 bucket | Read | not listed | not listed |
| `macie2:GetRevealConfiguration` | Grants permission to retrieve the status and configuration settings for retrieving occurrences of sensitive data reported by findings | Read | not listed | not listed |
| `macie2:GetSensitiveDataOccurrences` | Grants permission to retrieve occurrences of sensitive data reported by a finding | Read | not listed | not listed |
| `macie2:GetSensitiveDataOccurrencesAvailability` | Grants permission to check whether occurrences of sensitive data can be retrieved for a finding | Read | not listed | not listed |
| `macie2:GetSensitivityInspectionTemplate` | Grants permission to retrieve the sensitivity inspection template settings for an account | Read | not listed | not listed |
| `macie2:GetUsageStatistics` | Grants permission to retrieve quotas and aggregated usage data for one or more accounts | Read | not listed | not listed |
| `macie2:GetUsageTotals` | Grants permission to retrieve aggregated usage data for an account | Read | not listed | not listed |
| `macie2:ListAllowLists` | Grants permission to retrieve a subset of information about all the allow lists for an account | List | not listed | not listed |
| `macie2:ListAutomatedDiscoveryAccounts` | Grants permission to retrieve the status of automated sensitive data discovery for an account | List | not listed | not listed |
| `macie2:ListClassificationJobs` | Grants permission to retrieve a subset of information about the status and settings for one or more sensitive data discovery jobs | List | not listed | not listed |
| `macie2:ListClassificationScopes` | Grants permission to retrieve a subset of information about the classification scope for an account | List | not listed | not listed |
| `macie2:ListCustomDataIdentifiers` | Grants permission to retrieve information about all custom data identifiers | List | not listed | not listed |
| `macie2:ListFindings` | Grants permission to retrieve a subset of information about one or more findings | List | not listed | not listed |
| `macie2:ListFindingsFilters` | Grants permission to retrieve information about all findings filters | List | not listed | not listed |
| `macie2:ListInvitations` | Grants permission to retrieve information about all the Amazon Macie membership invitations that were received by an account | List | not listed | not listed |
| `macie2:ListManagedDataIdentifiers` | Grants permission to retrieve information about managed data identifiers | List | not listed | not listed |
| `macie2:ListMembers` | Grants permission to retrieve information about the Amazon Macie member accounts that are associated with a Macie administrator account | List | not listed | not listed |
| `macie2:ListOrganizationAdminAccounts` | Grants permission to retrieve information about the delegated Amazon Macie administrator account for an AWS organization | List | not listed | not listed |
| `macie2:ListResourceProfileArtifacts` | Grants permission to retrieve information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data discovery | List | not listed | not listed |
| `macie2:ListResourceProfileDetections` | Grants permission to retrieve information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket | List | not listed | not listed |
| `macie2:ListSensitivityInspectionTemplates` | Grants permission to retrieve a subset of information about the sensitivity inspection template for an account | List | not listed | not listed |
| `macie2:ListTagsForResource` | Grants permission to retrieve the tags for an Amazon Macie resource | Read | AllowList, ClassificationJob, CustomDataIdentifier, FindingsFilter, Member | `aws:ResourceTag/${TagKey}` |
| `macie2:PutClassificationExportConfiguration` | Grants permission to create or update the settings for storing sensitive data discovery results | Write | not listed | not listed |
| `macie2:PutFindingsPublicationConfiguration` | Grants permission to update the configuration settings for publishing findings to AWS Security Hub | Write | not listed | not listed |
| `macie2:SearchResources` | Grants permission to retrieve statistical data and other information about AWS resources that Amazon Macie monitors and analyzes | Read | not listed | not listed |
| `macie2:TagResource` | Grants permission to add or update the tags for an Amazon Macie resource | Tagging, Write | AllowList, ClassificationJob, CustomDataIdentifier, FindingsFilter, Member | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:TestCustomDataIdentifier` | Grants permission to test a custom data identifier | Write | not listed | not listed |
| `macie2:UntagResource` | Grants permission to remove tags from an Amazon Macie resource | Tagging, Write | AllowList, ClassificationJob, CustomDataIdentifier, FindingsFilter, Member | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:UpdateAllowList` | Grants permission to update the settings for an allow list | Write | AllowList\* | `aws:ResourceTag/${TagKey}` |
| `macie2:UpdateAutomatedDiscoveryConfiguration` | Grants permission to change the status of automated sensitive data discovery for an Amazon Macie administrator account, organization, or standalone account | Write | not listed | not listed |
| `macie2:UpdateClassificationJob` | Grants permission to change the status of a sensitive data discovery job | Write | ClassificationJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:UpdateClassificationScope` | Grants permission to update the classification scope settings for an account | Write | not listed | not listed |
| `macie2:UpdateFindingsFilter` | Grants permission to update the settings for a findings filter | Write | FindingsFilter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `macie2:UpdateMacieSession` | Grants permission to an Amazon Macie administrator account to suspend or re-enable Macie for a member account | Write | not listed | not listed |
| `macie2:UpdateMemberSession` | Grants permission to an Amazon Macie administrator account to suspend or re-enable a Macie member account | Write | not listed | not listed |
| `macie2:UpdateOrganizationConfiguration` | Grants permission to update Amazon Macie configuration settings for an AWS organization | Write | not listed | not listed |
| `macie2:UpdateResourceProfile` | Grants permission to update the sensitivity score for an S3 bucket | Write | not listed | not listed |
| `macie2:UpdateResourceProfileDetections` | Grants permission to update the sensitivity scoring settings for an S3 bucket | Write | not listed | not listed |
| `macie2:UpdateRevealConfiguration` | Grants permission to update the status and configuration settings for retrieving occurrences of sensitive data reported by findings | Write | not listed | not listed |
| `macie2:UpdateSensitivityInspectionTemplate` | Grants permission to update the sensitivity inspection template settings for an account | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `AllowList` | `arn:${Partition}:macie2:${Region}:${Account}:allow-list/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `ClassificationJob` | `arn:${Partition}:macie2:${Region}:${Account}:classification-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `CustomDataIdentifier` | `arn:${Partition}:macie2:${Region}:${Account}:custom-data-identifier/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `FindingsFilter` | `arn:${Partition}:macie2:${Region}:${Account}:findings-filter/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Member` | `arn:${Partition}:macie2:${Region}:${Account}:member/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptInvitation` | not listed | `macie2:AcceptInvitation` |
| `BatchGetCustomDataIdentifiers` | not listed | `macie2:BatchGetCustomDataIdentifiers` |
| `BatchUpdateAutomatedDiscoveryAccounts` | not listed | `macie2:BatchUpdateAutomatedDiscoveryAccounts` |
| `CreateAllowList` | not listed | `macie2:CreateAllowList`, `macie2:TagResource` |
| `CreateClassificationJob` | not listed | `macie2:CreateClassificationJob`, `macie2:TagResource` |
| `CreateCustomDataIdentifier` | not listed | `macie2:CreateCustomDataIdentifier`, `macie2:TagResource` |
| `CreateFindingsFilter` | not listed | `macie2:CreateFindingsFilter`, `macie2:TagResource` |
| `CreateInvitations` | not listed | `macie2:CreateInvitations` |
| `CreateMember` | not listed | `macie2:CreateMember`, `macie2:TagResource` |
| `CreateSampleFindings` | not listed | `macie2:CreateSampleFindings` |
| `DeclineInvitations` | not listed | `macie2:DeclineInvitations` |
| `DeleteAllowList` | not listed | `macie2:DeleteAllowList` |
| `DeleteCustomDataIdentifier` | not listed | `macie2:DeleteCustomDataIdentifier` |
| `DeleteFindingsFilter` | not listed | `macie2:DeleteFindingsFilter` |
| `DeleteInvitations` | not listed | `macie2:DeleteInvitations` |
| `DeleteMember` | not listed | `macie2:DeleteMember` |
| `DescribeBuckets` | not listed | `macie2:DescribeBuckets` |
| `DescribeClassificationJob` | not listed | `macie2:DescribeClassificationJob` |
| `DescribeOrganizationConfiguration` | not listed | `macie2:DescribeOrganizationConfiguration` |
| `DisableMacie` | not listed | `macie2:DisableMacie` |
| `DisableOrganizationAdminAccount` | not listed | `macie2:DisableOrganizationAdminAccount` |
| `DisassociateFromAdministratorAccount` | not listed | `macie2:DisassociateFromAdministratorAccount` |
| `DisassociateFromMasterAccount` | not listed | `macie2:DisassociateFromMasterAccount` |
| `DisassociateMember` | not listed | `macie2:DisassociateMember` |
| `EnableMacie` | not listed | `macie2:EnableMacie` |
| `EnableOrganizationAdminAccount` | not listed | `macie2:EnableOrganizationAdminAccount` |
| `GetAdministratorAccount` | not listed | `macie2:GetAdministratorAccount` |
| `GetAllowList` | not listed | `macie2:GetAllowList` |
| `GetAutomatedDiscoveryConfiguration` | not listed | `macie2:GetAutomatedDiscoveryConfiguration` |
| `GetBucketStatistics` | not listed | `macie2:GetBucketStatistics` |
| `GetClassificationExportConfiguration` | not listed | `macie2:GetClassificationExportConfiguration` |
| `GetClassificationScope` | not listed | `macie2:GetClassificationScope` |
| `GetCustomDataIdentifier` | not listed | `macie2:GetCustomDataIdentifier` |
| `GetFindingStatistics` | not listed | `macie2:GetFindingStatistics` |
| `GetFindings` | not listed | `macie2:GetFindings` |
| `GetFindingsFilter` | not listed | `macie2:GetFindingsFilter` |
| `GetFindingsPublicationConfiguration` | not listed | `macie2:GetFindingsPublicationConfiguration` |
| `GetInvitationsCount` | not listed | `macie2:GetInvitationsCount` |
| `GetMacieSession` | not listed | `macie2:GetMacieSession` |
| `GetMasterAccount` | not listed | `macie2:GetMasterAccount` |
| `GetMember` | not listed | `macie2:GetMember` |
| `GetResourceProfile` | not listed | `macie2:GetResourceProfile` |
| `GetRevealConfiguration` | not listed | `macie2:GetRevealConfiguration` |
| `GetSensitiveDataOccurrences` | not listed | `macie2:GetSensitiveDataOccurrences` |
| `GetSensitiveDataOccurrencesAvailability` | not listed | `macie2:GetSensitiveDataOccurrencesAvailability` |
| `GetSensitivityInspectionTemplate` | not listed | `macie2:GetSensitivityInspectionTemplate` |
| `GetUsageStatistics` | not listed | `macie2:GetUsageStatistics` |
| `GetUsageTotals` | not listed | `macie2:GetUsageTotals` |
| `ListAllowLists` | not listed | `macie2:ListAllowLists` |
| `ListAutomatedDiscoveryAccounts` | not listed | `macie2:ListAutomatedDiscoveryAccounts` |
| `ListClassificationJobs` | not listed | `macie2:ListClassificationJobs` |
| `ListClassificationScopes` | not listed | `macie2:ListClassificationScopes` |
| `ListCustomDataIdentifiers` | not listed | `macie2:ListCustomDataIdentifiers` |
| `ListFindings` | not listed | `macie2:ListFindings` |
| `ListFindingsFilters` | not listed | `macie2:ListFindingsFilters` |
| `ListInvitations` | not listed | `macie2:ListInvitations` |
| `ListManagedDataIdentifiers` | not listed | `macie2:ListManagedDataIdentifiers` |
| `ListMembers` | not listed | `macie2:ListMembers` |
| `ListOrganizationAdminAccounts` | not listed | `macie2:ListOrganizationAdminAccounts` |
| `ListResourceProfileArtifacts` | not listed | `macie2:ListResourceProfileArtifacts` |
| `ListResourceProfileDetections` | not listed | `macie2:ListResourceProfileDetections` |
| `ListSensitivityInspectionTemplates` | not listed | `macie2:ListSensitivityInspectionTemplates` |
| `ListTagsForResource` | not listed | `macie2:ListTagsForResource` |
| `PutClassificationExportConfiguration` | not listed | `macie2:PutClassificationExportConfiguration` |
| `PutFindingsPublicationConfiguration` | not listed | `macie2:PutFindingsPublicationConfiguration` |
| `SearchResources` | not listed | `macie2:SearchResources` |
| `TagResource` | not listed | `macie2:TagResource` |
| `TestCustomDataIdentifier` | not listed | `macie2:TestCustomDataIdentifier` |
| `UntagResource` | not listed | `macie2:UntagResource` |
| `UpdateAllowList` | not listed | `macie2:UpdateAllowList` |
| `UpdateAutomatedDiscoveryConfiguration` | not listed | `macie2:UpdateAutomatedDiscoveryConfiguration` |
| `UpdateClassificationJob` | not listed | `macie2:UpdateClassificationJob` |
| `UpdateClassificationScope` | not listed | `macie2:UpdateClassificationScope` |
| `UpdateFindingsFilter` | not listed | `macie2:UpdateFindingsFilter` |
| `UpdateMacieSession` | not listed | `macie2:UpdateMacieSession` |
| `UpdateMemberSession` | not listed | `macie2:UpdateMemberSession` |
| `UpdateOrganizationConfiguration` | not listed | `macie2:UpdateOrganizationConfiguration` |
| `UpdateResourceProfile` | not listed | `macie2:UpdateResourceProfile` |
| `UpdateResourceProfileDetections` | not listed | `macie2:UpdateResourceProfileDetections` |
| `UpdateRevealConfiguration` | not listed | `macie2:UpdateRevealConfiguration`, `iam:PassRole` |
| `UpdateSensitivityInspectionTemplate` | not listed | `macie2:UpdateSensitivityInspectionTemplate` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_macie2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/macie/latest/user/security_iam_id-based-policy-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/macie/latest/user/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
