---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_guardduty.html
---

# Amazon GuardDuty IAM actions, resources and condition keys (`guardduty`)

## Signature / Usage

Use `guardduty:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `guardduty` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/guardduty/latest/ug/security_iam_id-based-policy-examples.html (lines 99-126 of its Markdown twin https://docs.aws.amazon.com/guardduty/latest/ug/security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "guardduty:ListMembers",
                "guardduty:GetMembers",
                "guardduty:ListInvitations",
                "guardduty:ListDetectors",
                "guardduty:GetDetector",
                "guardduty:ListFindings",
                "guardduty:GetFindings",
                "guardduty:ListIPSets",
                "guardduty:GetIPSet",
                "guardduty:ListThreatIntelSets",
                "guardduty:GetThreatIntelSet",
                "guardduty:GetMasterAccount",
                "guardduty:GetInvitationsCount",
                "guardduty:GetFindingsStatistics",
                "guardduty:DescribeMalwareScans",
                "guardduty:UpdateMalwareScanSettings",
                "guardduty:GetMalwareScanSettings"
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
| `guardduty:AcceptAdministratorInvitation` | Grants permission to accept invitations to become a GuardDuty member account | Write | not listed | not listed |
| `guardduty:AcceptInvitation` | Grants permission to accept invitations to become a GuardDuty member account | Write | not listed | not listed |
| `guardduty:ArchiveFindings` | Grants permission to archive GuardDuty findings | Write | not listed | not listed |
| `guardduty:CreateCustomDetectionRuleAssociation` | Grants permission to create a GuardDuty custom detection rule association | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateCustomDetectionRuleOrgConfiguration` | Grants permission to create the organization configuration for a GuardDuty custom detection rule | Write | not listed | not listed |
| `guardduty:CreateDetector` | Grants permission to create a detector | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateFilter` | Grants permission to create GuardDuty filters. A filters defines finding attributes and conditions used to filter findings | Write | filter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateIPSet` | Grants permission to create an IPSet | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateInvestigation` | Grants permission to create a GuardDuty investigation | Write | not listed | not listed |
| `guardduty:CreateMalwareProtectionPlan` | Grants permission to create a new Malware Protection plan | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateMembers` | Grants permission to create GuardDuty member accounts, where the account used to create a member becomes the GuardDuty administrator account | Write | not listed | not listed |
| `guardduty:CreatePublishingDestination` | Grants permission to create a publishing destination | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateSampleFindings` | Grants permission to create sample findings | Write | not listed | not listed |
| `guardduty:CreateThreatEntitySet` | Grants permission to create GuardDuty ThreatEntitySets, where a ThreatEntitySet consists of known malicious IP addresses and/or domains used by GuardDuty to generate findings | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateThreatIntelSet` | Grants permission to create GuardDuty ThreatIntelSets, where a ThreatIntelSet consists of known malicious IP addresses used by GuardDuty to generate findings | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:CreateTrustedEntitySet` | Grants permission to create a TrustedEntitySet | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:DeclineInvitations` | Grants permission to decline invitations to become a GuardDuty member account | Write | not listed | not listed |
| `guardduty:DeleteCustomDetectionRuleAssociation` | Grants permission to delete a GuardDuty custom detection rule association | Write | customdetectionruleassociation\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteCustomDetectionRuleOrgConfiguration` | Grants permission to delete the organization configuration for a GuardDuty custom detection rule | Write | not listed | not listed |
| `guardduty:DeleteDetector` | Grants permission to delete GuardDuty detectors | Write | detector\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteFilter` | Grants permission to delete GuardDuty filters | Write | filter\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteIPSet` | Grants permission to delete GuardDuty IPSets | Write | ipset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteInvitations` | Grants permission to delete invitations to become a GuardDuty member account | Write | not listed | not listed |
| `guardduty:DeleteMalwareProtectionPlan` | Grants permission to delete a Malware Protection plan | Write | malwareprotectionplan\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteMembers` | Grants permission to delete GuardDuty member accounts | Write | not listed | not listed |
| `guardduty:DeletePublishingDestination` | Grants permission to delete a publishing destination | Write | publishingDestination\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteThreatEntitySet` | Grants permission to delete GuardDuty ThreatEntitySets | Write | threatentityset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteThreatIntelSet` | Grants permission to delete GuardDuty ThreatIntelSets | Write | threatintelset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DeleteTrustedEntitySet` | Grants permission to delete GuardDuty TrustedEntitySets | Write | trustedentityset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DescribeMalwareScans` | Grants permission to retrieve details about malware scans | Read | not listed | not listed |
| `guardduty:DescribeOrganizationConfiguration` | Grants permission to retrieve details about the delegated administrator associated with a GuardDuty detector | Read | not listed | not listed |
| `guardduty:DescribePublishingDestination` | Grants permission to retrieve details about a publishing destination | Read | publishingDestination\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:DisableOrganizationAdminAccount` | Grants permission to disable the organization delegated administrator for GuardDuty | Write | not listed | not listed |
| `guardduty:DisassociateFromAdministratorAccount` | Grants permission to disassociate a GuardDuty member account from its GuardDuty administrator account | Write | not listed | not listed |
| `guardduty:DisassociateFromMasterAccount` | Grants permission to disassociate a GuardDuty member account from its GuardDuty administrator account | Write | not listed | not listed |
| `guardduty:DisassociateMembers` | Grants permission to disassociate GuardDuty member accounts from their administrator GuardDuty account | Write | not listed | not listed |
| `guardduty:EnableOrganizationAdminAccount` | Grants permission to enable an organization delegated administrator for GuardDuty | Write | not listed | not listed |
| `guardduty:GetAdministratorAccount` | Grants permission to retrieve details of the GuardDuty administrator account associated with a member account | Read | not listed | not listed |
| `guardduty:GetCoverageStatistics` | Grants permission to list Amazon GuardDuty coverage statistics for the specified GuardDuty account in a Region | Read | detector\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetCustomDetectionRule` | Grants permission to retrieve a GuardDuty custom detection rule | Read | not listed | not listed |
| `guardduty:GetCustomDetectionRuleAssociation` | Grants permission to retrieve a GuardDuty custom detection rule association | Read | customdetectionruleassociation\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetCustomDetectionRuleOrgConfiguration` | Grants permission to retrieve the organization configuration for a GuardDuty custom detection rule | Read | not listed | not listed |
| `guardduty:GetDetector` | Grants permission to retrieve GuardDuty detectors | Read | detector\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetFilter` | Grants permission to retrieve GuardDuty filters | Read | filter\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetFindings` | Grants permission to retrieve GuardDuty findings | Read | not listed | not listed |
| `guardduty:GetFindingsStatistics` | Grants permission to retrieve a list of GuardDuty finding statistics | Read | not listed | not listed |
| `guardduty:GetIPSet` | Grants permission to retrieve GuardDuty IPSets | Read | ipset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetInvestigation` | Grants permission to retrieve a GuardDuty investigation | Read | not listed | not listed |
| `guardduty:GetInvitationsCount` | Grants permission to retrieve the count of all GuardDuty invitations sent to a specified account, which does not include the accepted invitation | Read | not listed | not listed |
| `guardduty:GetMalwareProtectionPlan` | Grants permission to retrieve a Malware Protection plan details | Read | malwareprotectionplan\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetMalwareScan` | Grants permission to retrieve a malware scan's details | Read | not listed | not listed |
| `guardduty:GetMalwareScanSettings` | Grants permission to retrieve the malware scan settings | Read | not listed | not listed |
| `guardduty:GetMasterAccount` | Grants permission to retrieve details of the GuardDuty administrator account associated with a member account | Read | not listed | not listed |
| `guardduty:GetMemberDetectors` | Grants permission to describe which data sources are enabled for member accounts detectors | Read | not listed | not listed |
| `guardduty:GetMembers` | Grants permission to retrieve the member accounts associated with an administrator account | Read | not listed | not listed |
| `guardduty:GetOrganizationStatistics` | Grants permission to retrieve GuardDuty protection plan coverage statistics for member accounts in a Region | Read | not listed | not listed |
| `guardduty:GetRemainingFreeTrialDays` | Grants permission to provide the number of days left for each data source used in the free trial period | Read | not listed | not listed |
| `guardduty:GetThreatEntitySet` | Grants permission to retrieve GuardDuty ThreatEntitySets | Read | threatentityset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetThreatIntelSet` | Grants permission to retrieve GuardDuty ThreatIntelSets | Read | threatintelset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetTrustedEntitySet` | Grants permission to retrieve GuardDuty TrustedEntitySets | Read | trustedentityset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:GetUsageStatistics` | Grants permission to list Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID | Read | not listed | not listed |
| `guardduty:InviteMembers` | Grants permission to invite other AWS accounts to enable GuardDuty and become GuardDuty member accounts | Write | not listed | not listed |
| `guardduty:ListCoverage` | Grants permission to list all the resource details for a given account in a Region | List | detector\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:ListCustomDetectionRuleAssociations` | Grants permission to retrieve a list of GuardDuty custom detection rule associations | List | not listed | not listed |
| `guardduty:ListCustomDetectionRuleOrgConfigurations` | Grants permission to retrieve a list of organization configurations for GuardDuty custom detection rules | List | not listed | not listed |
| `guardduty:ListCustomDetectionRules` | Grants permission to retrieve a list of GuardDuty custom detection rules | List | not listed | not listed |
| `guardduty:ListDetectors` | Grants permission to retrieve a list of GuardDuty detectors | List | not listed | not listed |
| `guardduty:ListFilters` | Grants permission to retrieve a list of GuardDuty filters | List | not listed | not listed |
| `guardduty:ListFindings` | Grants permission to retrieve a list of GuardDuty findings | List | not listed | not listed |
| `guardduty:ListIPSets` | Grants permission to retrieve a list of GuardDuty IPSets | List | not listed | not listed |
| `guardduty:ListInvestigationRecords` | Grants permission to retrieve the records of a GuardDuty investigation | Read | not listed | not listed |
| `guardduty:ListInvestigations` | Grants permission to retrieve a list of GuardDuty investigations | List | not listed | not listed |
| `guardduty:ListInvitations` | Grants permission to retrieve a list of all of the GuardDuty membership invitations that were sent to an AWS account | List | not listed | not listed |
| `guardduty:ListMalwareProtectionPlans` | Grants permission to retrieve a list of Malware Protection plans | List | not listed | not listed |
| `guardduty:ListMalwareScans` | Grants permission to retrieve a list of malware scans | List | not listed | not listed |
| `guardduty:ListMembers` | Grants permission to retrieve a list of GuardDuty member accounts associated with an administrator account | List | not listed | not listed |
| `guardduty:ListOrganizationAdminAccounts` | Grants permission to list details about the organization delegated administrator for GuardDuty | List | not listed | not listed |
| `guardduty:ListPublishingDestinations` | Grants permission to retrieve a list of publishing destinations | List | not listed | not listed |
| `guardduty:ListTagsForResource` | Grants permission to retrieve a list of tags associated with a GuardDuty resource | Read | customdetectionruleassociation, detector, filter, ipset, malwareprotectionplan, publishingDestination, threatentityset, threatintelset, trustedentityset | `aws:ResourceTag/${TagKey}` |
| `guardduty:ListThreatEntitySets` | Grants permission to retrieve a list of GuardDuty ThreatEntitySets | List | not listed | not listed |
| `guardduty:ListThreatIntelSets` | Grants permission to retrieve a list of GuardDuty ThreatIntelSets | List | not listed | not listed |
| `guardduty:ListTrustedEntitySets` | Grants permission to retrieve a list of GuardDuty TrustedEntitySets | List | not listed | not listed |
| `guardduty:SendObjectMalwareScan` | Grants permission to initiate a new object malware scan | Write | not listed | not listed |
| `guardduty:SendSecurityTelemetry` | Grants permission to send security telemetry for a specific GuardDuty account in a Region | Write | not listed | not listed |
| `guardduty:StartMalwareScan` | Grants permission to initiate a new malware scan | Write | not listed | not listed |
| `guardduty:StartMonitoringMembers` | Grants permission to a GuardDuty administrator account to monitor findings from GuardDuty member accounts | Write | not listed | not listed |
| `guardduty:StopMonitoringMembers` | Grants permission to disable monitoring findings from member accounts | Write | not listed | not listed |
| `guardduty:TagResource` | Grants permission to add tags to a GuardDuty resource | Tagging, Write | customdetectionruleassociation, detector, filter, ipset, malwareprotectionplan, publishingDestination, threatentityset, threatintelset, trustedentityset | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:UnarchiveFindings` | Grants permission to unarchive GuardDuty findings | Write | not listed | not listed |
| `guardduty:UntagResource` | Grants permission to remove tags from a GuardDuty resource | Tagging, Write | customdetectionruleassociation, detector, filter, ipset, malwareprotectionplan, publishingDestination, threatentityset, threatintelset, trustedentityset | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `guardduty:UpdateCustomDetectionRuleAssociation` | Grants permission to update a GuardDuty custom detection rule association | Write | customdetectionruleassociation\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateCustomDetectionRuleOrgConfiguration` | Grants permission to update the organization configuration for a GuardDuty custom detection rule | Write | not listed | not listed |
| `guardduty:UpdateDetector` | Grants permission to update GuardDuty detectors | Write | detector\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateFilter` | Grants permission to updates GuardDuty filters | Write | filter\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateFindingsFeedback` | Grants permission to update findings feedback to mark GuardDuty findings as useful or not useful | Write | not listed | not listed |
| `guardduty:UpdateIPSet` | Grants permission to update GuardDuty IPSets | Write | ipset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateMalwareProtectionPlan` | Grants permission to update the Malware Protection plan | Write | malwareprotectionplan\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateMalwareScanSettings` | Grants permission to update the malware scan settings | Write | not listed | not listed |
| `guardduty:UpdateMemberDetectors` | Grants permission to update which data sources are enabled for member accounts detectors | Write | not listed | not listed |
| `guardduty:UpdateOrganizationConfiguration` | Grants permission to update the delegated administrator configuration associated with a GuardDuty detector | Write | not listed | not listed |
| `guardduty:UpdatePublishingDestination` | Grants permission to update a publishing destination | Write | publishingDestination\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateThreatEntitySet` | Grants permission to update GuardDuty ThreatEntitySets | Write | threatentityset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateThreatIntelSet` | Grants permission to updates the GuardDuty ThreatIntelSets | Write | threatintelset\* | `aws:ResourceTag/${TagKey}` |
| `guardduty:UpdateTrustedEntitySet` | Grants permission to update GuardDuty TrustedEntitySets | Write | trustedentityset\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `customdetectionrule` | `arn:${Partition}:guardduty::aws:detection-rule/custom/${RuleId}` | not listed |
| `customdetectionruleassociation` | `arn:${Partition}:guardduty:${Region}:${Account}:detection-rule/custom/${RuleId}/association/${AssociationId}` | `aws:ResourceTag/${TagKey}` |
| `detector` | `arn:${Partition}:guardduty:${Region}:${Account}:detector/${DetectorId}` | `aws:ResourceTag/${TagKey}` |
| `filter` | `arn:${Partition}:guardduty:${Region}:${Account}:detector/${DetectorId}/filter/${FilterName}` | `aws:ResourceTag/${TagKey}` |
| `ipset` | `arn:${Partition}:guardduty:${Region}:${Account}:detector/${DetectorId}/ipset/${IPSetId}` | `aws:ResourceTag/${TagKey}` |
| `malwareprotectionplan` | `arn:${Partition}:guardduty:${Region}:${Account}:malware-protection-plan/${MalwareProtectionPlanId}` | `aws:ResourceTag/${TagKey}` |
| `publishingDestination` | `arn:${Partition}:guardduty:${Region}:${Account}:detector/${DetectorId}/publishingdestination/${PublishingDestinationId}` | `aws:ResourceTag/${TagKey}` |
| `threatentityset` | `arn:${Partition}:guardduty:${Region}:${Account}:detector/${DetectorId}/threatentityset/${ThreatEntitySetId}` | `aws:ResourceTag/${TagKey}` |
| `threatintelset` | `arn:${Partition}:guardduty:${Region}:${Account}:detector/${DetectorId}/threatintelset/${ThreatIntelSetId}` | `aws:ResourceTag/${TagKey}` |
| `trustedentityset` | `arn:${Partition}:guardduty:${Region}:${Account}:detector/${DetectorId}/trustedentityset/${TrustedEntitySetId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptAdministratorInvitation` | not listed | `guardduty:AcceptAdministratorInvitation` |
| `AcceptInvitation` | not listed | `guardduty:AcceptInvitation` |
| `ArchiveFindings` | not listed | `guardduty:ArchiveFindings` |
| `CreateCustomDetectionRuleAssociation` | not listed | `guardduty:CreateCustomDetectionRuleAssociation`, `guardduty:TagResource` |
| `CreateCustomDetectionRuleOrgConfiguration` | not listed | `guardduty:CreateCustomDetectionRuleOrgConfiguration` |
| `CreateDetector` | not listed | `guardduty:CreateDetector`, `guardduty:TagResource` |
| `CreateFilter` | not listed | `guardduty:CreateFilter`, `guardduty:TagResource` |
| `CreateIPSet` | not listed | `guardduty:CreateIPSet`, `guardduty:TagResource` |
| `CreateInvestigation` | not listed | `guardduty:CreateInvestigation` |
| `CreateMalwareProtectionPlan` | not listed | `guardduty:CreateMalwareProtectionPlan`, `guardduty:TagResource`, `iam:PassRole` |
| `CreateMembers` | not listed | `guardduty:CreateMembers` |
| `CreatePublishingDestination` | not listed | `guardduty:CreatePublishingDestination`, `guardduty:TagResource` |
| `CreateSampleFindings` | not listed | `guardduty:CreateSampleFindings` |
| `CreateThreatEntitySet` | not listed | `guardduty:CreateThreatEntitySet`, `guardduty:TagResource` |
| `CreateThreatIntelSet` | not listed | `guardduty:CreateThreatIntelSet`, `guardduty:TagResource` |
| `CreateTrustedEntitySet` | not listed | `guardduty:CreateTrustedEntitySet`, `guardduty:TagResource` |
| `DeclineInvitations` | not listed | `guardduty:DeclineInvitations` |
| `DeleteCustomDetectionRuleAssociation` | not listed | `guardduty:DeleteCustomDetectionRuleAssociation` |
| `DeleteCustomDetectionRuleOrgConfiguration` | not listed | `guardduty:DeleteCustomDetectionRuleOrgConfiguration` |
| `DeleteDetector` | not listed | `guardduty:DeleteDetector` |
| `DeleteFilter` | not listed | `guardduty:DeleteFilter` |
| `DeleteIPSet` | not listed | `guardduty:DeleteIPSet` |
| `DeleteInvitations` | not listed | `guardduty:DeleteInvitations` |
| `DeleteMalwareProtectionPlan` | not listed | `guardduty:DeleteMalwareProtectionPlan` |
| `DeleteMembers` | not listed | `guardduty:DeleteMembers` |
| `DeletePublishingDestination` | not listed | `guardduty:DeletePublishingDestination` |
| `DeleteThreatEntitySet` | not listed | `guardduty:DeleteThreatEntitySet` |
| `DeleteThreatIntelSet` | not listed | `guardduty:DeleteThreatIntelSet` |
| `DeleteTrustedEntitySet` | not listed | `guardduty:DeleteTrustedEntitySet` |
| `DescribeMalwareScans` | not listed | `guardduty:DescribeMalwareScans` |
| `DescribeOrganizationConfiguration` | not listed | `guardduty:DescribeOrganizationConfiguration` |
| `DescribePublishingDestination` | not listed | `guardduty:DescribePublishingDestination` |
| `DisableOrganizationAdminAccount` | not listed | `guardduty:DisableOrganizationAdminAccount` |
| `DisassociateFromAdministratorAccount` | not listed | `guardduty:DisassociateFromAdministratorAccount` |
| `DisassociateFromMasterAccount` | not listed | `guardduty:DisassociateFromMasterAccount` |
| `DisassociateMembers` | not listed | `guardduty:DisassociateMembers` |
| `EnableOrganizationAdminAccount` | not listed | `guardduty:EnableOrganizationAdminAccount` |
| `GetAdministratorAccount` | not listed | `guardduty:GetAdministratorAccount` |
| `GetCoverageStatistics` | not listed | `guardduty:GetCoverageStatistics` |
| `GetCustomDetectionRule` | not listed | `guardduty:GetCustomDetectionRule` |
| `GetCustomDetectionRuleAssociation` | not listed | `guardduty:GetCustomDetectionRuleAssociation` |
| `GetCustomDetectionRuleOrgConfiguration` | not listed | `guardduty:GetCustomDetectionRuleOrgConfiguration` |
| `GetDetector` | not listed | `guardduty:GetDetector` |
| `GetFilter` | not listed | `guardduty:GetFilter` |
| `GetFindings` | not listed | `guardduty:GetFindings` |
| `GetFindingsStatistics` | not listed | `guardduty:GetFindingsStatistics` |
| `GetIPSet` | not listed | `guardduty:GetIPSet` |
| `GetInvestigation` | not listed | `guardduty:GetInvestigation` |
| `GetInvitationsCount` | not listed | `guardduty:GetInvitationsCount` |
| `GetMalwareProtectionPlan` | not listed | `guardduty:GetMalwareProtectionPlan` |
| `GetMalwareScan` | not listed | `guardduty:GetMalwareScan` |
| `GetMalwareScanSettings` | not listed | `guardduty:GetMalwareScanSettings` |
| `GetMasterAccount` | not listed | `guardduty:GetMasterAccount` |
| `GetMemberDetectors` | not listed | `guardduty:GetMemberDetectors` |
| `GetMembers` | not listed | `guardduty:GetMembers` |
| `GetOrganizationStatistics` | not listed | `guardduty:GetOrganizationStatistics` |
| `GetRemainingFreeTrialDays` | not listed | `guardduty:GetRemainingFreeTrialDays` |
| `GetThreatEntitySet` | not listed | `guardduty:GetThreatEntitySet` |
| `GetThreatIntelSet` | not listed | `guardduty:GetThreatIntelSet` |
| `GetTrustedEntitySet` | not listed | `guardduty:GetTrustedEntitySet` |
| `GetUsageStatistics` | not listed | `guardduty:GetUsageStatistics` |
| `InviteMembers` | not listed | `guardduty:InviteMembers` |
| `ListCoverage` | not listed | `guardduty:ListCoverage` |
| `ListCustomDetectionRuleAssociations` | not listed | `guardduty:ListCustomDetectionRuleAssociations` |
| `ListCustomDetectionRuleOrgConfigurations` | not listed | `guardduty:ListCustomDetectionRuleOrgConfigurations` |
| `ListCustomDetectionRules` | not listed | `guardduty:ListCustomDetectionRules` |
| `ListDetectors` | not listed | `guardduty:ListDetectors` |
| `ListFilters` | not listed | `guardduty:ListFilters` |
| `ListFindings` | not listed | `guardduty:ListFindings` |
| `ListIPSets` | not listed | `guardduty:ListIPSets` |
| `ListInvestigationRecords` | not listed | `guardduty:ListInvestigationRecords` |
| `ListInvestigations` | not listed | `guardduty:ListInvestigations` |
| `ListInvitations` | not listed | `guardduty:ListInvitations` |
| `ListMalwareProtectionPlans` | not listed | `guardduty:ListMalwareProtectionPlans` |
| `ListMalwareScans` | not listed | `guardduty:ListMalwareScans` |
| `ListMembers` | not listed | `guardduty:ListMembers` |
| `ListOrganizationAdminAccounts` | not listed | `guardduty:ListOrganizationAdminAccounts` |
| `ListPublishingDestinations` | not listed | `guardduty:ListPublishingDestinations` |
| `ListTagsForResource` | not listed | `guardduty:ListTagsForResource` |
| `ListThreatEntitySets` | not listed | `guardduty:ListThreatEntitySets` |
| `ListThreatIntelSets` | not listed | `guardduty:ListThreatIntelSets` |
| `ListTrustedEntitySets` | not listed | `guardduty:ListTrustedEntitySets` |
| `SendObjectMalwareScan` | not listed | `guardduty:SendObjectMalwareScan` |
| `StartMalwareScan` | not listed | `guardduty:StartMalwareScan`, `iam:PassRole` |
| `StartMonitoringMembers` | not listed | `guardduty:StartMonitoringMembers` |
| `StopMonitoringMembers` | not listed | `guardduty:StopMonitoringMembers` |
| `TagResource` | not listed | `guardduty:TagResource` |
| `UnarchiveFindings` | not listed | `guardduty:UnarchiveFindings` |
| `UntagResource` | not listed | `guardduty:UntagResource` |
| `UpdateCustomDetectionRuleAssociation` | not listed | `guardduty:UpdateCustomDetectionRuleAssociation` |
| `UpdateCustomDetectionRuleOrgConfiguration` | not listed | `guardduty:UpdateCustomDetectionRuleOrgConfiguration` |
| `UpdateDetector` | not listed | `guardduty:UpdateDetector` |
| `UpdateFilter` | not listed | `guardduty:UpdateFilter` |
| `UpdateFindingsFeedback` | not listed | `guardduty:UpdateFindingsFeedback` |
| `UpdateIPSet` | not listed | `guardduty:UpdateIPSet` |
| `UpdateMalwareProtectionPlan` | not listed | `guardduty:UpdateMalwareProtectionPlan`, `iam:PassRole` |
| `UpdateMalwareScanSettings` | not listed | `guardduty:UpdateMalwareScanSettings` |
| `UpdateMemberDetectors` | not listed | `guardduty:UpdateMemberDetectors` |
| `UpdateOrganizationConfiguration` | not listed | `guardduty:UpdateOrganizationConfiguration` |
| `UpdatePublishingDestination` | not listed | `guardduty:UpdatePublishingDestination` |
| `UpdateThreatEntitySet` | not listed | `guardduty:UpdateThreatEntitySet` |
| `UpdateThreatIntelSet` | not listed | `guardduty:UpdateThreatIntelSet` |
| `UpdateTrustedEntitySet` | not listed | `guardduty:UpdateTrustedEntitySet` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_guardduty.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/guardduty/latest/ug/security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/guardduty/latest/ug/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
