---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2.html
---

# Amazon Inspector2 IAM actions, resources and condition keys (`inspector2`)

## Signature / Usage

Use `inspector2:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `inspector2` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/inspector/latest/user/security_iam_id-based-policy-examples.html (lines 90-115 of its Markdown twin https://docs.aws.amazon.com/inspector/latest/user/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "inspector2:Describe*",
                "inspector2:Get*",
                "inspector2:BatchGet*",
                "inspector2:List*"
            ],
            "Resource": "*"
        },
        {
            "Effect": "Allow",
            "Action": [
                "organizations:ListDelegatedAdministrators",
                "organizations:ListAWSServiceAccessForOrganization",
                "organizations:DescribeOrganizationalUnit",
                "organizations:DescribeAccount",
                "organizations:DescribeOrganization"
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
| `inspector2:AssociateMember` | Grants permission to associate an account with an Amazon Inspector administrator account | Write | not listed | not listed |
| `inspector2:BatchAssociateCodeSecurityScanConfiguration` | Grants permission to associate multiple code repositories with an Amazon Inspector code security scan configuration | Write | not listed | not listed |
| `inspector2:BatchDisassociateCodeSecurityScanConfiguration` | Grants permission to disassociate multiple code repositories from an Amazon Inspector code security scan configuration | Write | not listed | not listed |
| `inspector2:BatchGetAccountStatus` | Grants permission to retrieve information about Amazon Inspector accounts for an account | Read | not listed | not listed |
| `inspector2:BatchGetCodeSnippet` | Grants permission to retrieve code snippet information about one or more code vulnerability findings | Read | not listed | not listed |
| `inspector2:BatchGetFindingDetails` | Grants permission to let a customer get enhanced vulnerability intelligence details for findings | Read | not listed | not listed |
| `inspector2:BatchGetFreeTrialInfo` | Grants permission to retrieve free trial period eligibility about Amazon Inspector accounts for an account | Read | not listed | not listed |
| `inspector2:BatchGetMemberEc2DeepInspectionStatus` | Grants permission to delegated administrator to retrieve ec2 deep inspection status of member accounts | Read | not listed | not listed |
| `inspector2:BatchUpdateMemberEc2DeepInspectionStatus` | Grants permission to update ec2 deep inspection status by delegated administrator for its associated member accounts | Write | not listed | not listed |
| `inspector2:CancelFindingsReport` | Grants permission to cancel the generation of a findings report | Write | not listed | not listed |
| `inspector2:CancelSbomExport` | Grants permission to cancel the generation of an SBOM report | Write | not listed | not listed |
| `inspector2:CreateCisScanConfiguration` | Grants permission to create and define the settings for a CIS scan configuration | Write | CIS Scan Configuration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:CreateCodeSecurityIntegration` | Grants permission to create a code security integration with a source code repository provider | Write | Code Security Integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:CreateCodeSecurityScanConfiguration` | Grants permission to create a scan configuration for code security scanning | Write | Code Security Scan Configuration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:CreateConnector` | Grants permission to create a connector to scan resources from a third-party cloud provider | Write | Connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:CreateFilter` | Grants permission to create and define the settings for a findings filter | Write | Filter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:CreateFindingsReport` | Grants permission to request the generation of a findings report | Write | not listed | `inspector2:ExpectedBucketOwner` |
| `inspector2:CreateSbomExport` | Grants permission to request the generation of an SBOM report | Write | not listed | `inspector2:ExpectedBucketOwner` |
| `inspector2:DeleteCisScanConfiguration` | Grants permission to delete a CIS scan configuration | Write | CIS Scan Configuration\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:DeleteCodeSecurityIntegration` | Grants permission to delete a code security integration | Write | Code Security Integration\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:DeleteCodeSecurityScanConfiguration` | Grants permission to delete a code security scan configuration | Write | Code Security Scan Configuration\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:DeleteConnector` | Grants permission to delete a connector configured for scanning resources from a third-party cloud provider | Write | Connector\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:DeleteFilter` | Grants permission to delete a findings filter | Write | Filter\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:DescribeOrganizationConfiguration` | Grants permission to retrieve information about the Amazon Inspector configuration settings for an AWS organization | Read | not listed | not listed |
| `inspector2:Disable` | Grants permission to disable an Amazon Inspector account | Write | not listed | not listed |
| `inspector2:DisableDelegatedAdminAccount` | Grants permission to disable an account as the delegated Amazon Inspector administrator account for an AWS organization | Write | not listed | not listed |
| `inspector2:DisassociateMember` | Grants permission to an Amazon Inspector administrator account to disassociate from an Inspector member account | Write | not listed | not listed |
| `inspector2:Enable` | Grants permission to enable and specify the configuration settings for a new Amazon Inspector account | Write | not listed | not listed |
| `inspector2:EnableDelegatedAdminAccount` | Grants permission to enable an account as the delegated Amazon Inspector administrator account for an AWS organization | Write | not listed | not listed |
| `inspector2:GetCisScanReport` | Grants permission to retrieve a report containing information about completed CIS scans | Read | not listed | not listed |
| `inspector2:GetCisScanResultDetails` | Grants permission to retrieve information about all details pertaining to one CIS scan and one targeted resource | List | not listed | not listed |
| `inspector2:GetClustersForImage` | Grants permission to get cluster information for a given a continuously scanned amazon Ecr image | Read | not listed | not listed |
| `inspector2:GetCodeSecurityIntegration` | Grants permission to retrieve information about a code security integration | Read | not listed | not listed |
| `inspector2:GetCodeSecurityScan` | Grants permission to retrieve information about a specific code security scan | Read | not listed | not listed |
| `inspector2:GetCodeSecurityScanConfiguration` | Grants permission to retrieve information about a code security scan configuration | Read | not listed | not listed |
| `inspector2:GetConfiguration` | Grants permission to retrieve information about the Amazon Inspector configuration settings for an AWS account | Read | not listed | not listed |
| `inspector2:GetDelegatedAdminAccount` | Grants permission to retrieve information about the Amazon Inspector administrator account for an account | Read | not listed | not listed |
| `inspector2:GetEc2DeepInspectionConfiguration` | Grants permission to retrieve ec2 deep inspection configuration for standalone accounts, delegated administrator and member account | Read | not listed | not listed |
| `inspector2:GetEncryptionKey` | Grants permission to retrieve information about the KMS key used to encrypt code snippets with | Read | not listed | not listed |
| `inspector2:GetFindingsReportStatus` | Grants permission to retrieve status for a requested findings report | Read | not listed | not listed |
| `inspector2:GetMember` | Grants permission to retrieve information about an account that's associated with an Amazon Inspector administrator account | Read | not listed | not listed |
| `inspector2:GetOnDemandScanStatus` | Grants permission to retrieve the status of an on-demand scan for a specified resource | Read | not listed | not listed |
| `inspector2:GetSbomExport` | Grants permission to retrieve a requested SBOM report | Read | not listed | not listed |
| `inspector2:ListAccountPermissions` | Grants permission to retrieve feature configuration permissions associated with an Amazon Inspector account within an organization | List | not listed | not listed |
| `inspector2:ListCisScanConfigurations` | Grants permission to retrieve information about all CIS scan configurations | List | not listed | not listed |
| `inspector2:ListCisScanResultsAggregatedByChecks` | Grants permission to retrieve information about all checks pertaining to one CIS scan | List | not listed | not listed |
| `inspector2:ListCisScanResultsAggregatedByTargetResource` | Grants permission to retrieve information about all resources pertaining to one CIS scan | List | not listed | not listed |
| `inspector2:ListCisScans` | Grants permission to retrieve information about completed CIS scans | List | not listed | not listed |
| `inspector2:ListCodeSecurityIntegrations` | Grants permission to list all code security integrations in your account | List | not listed | not listed |
| `inspector2:ListCodeSecurityScanConfigurationAssociations` | Grants permission to list the associations between code repositories and Amazon Inspector code security scan configurations | List | not listed | not listed |
| `inspector2:ListCodeSecurityScanConfigurations` | Grants permission to list all code security scan configurations in your account | List | not listed | not listed |
| `inspector2:ListConnectorScanConfigurations` | Grants permission to list scan configurations for connectors | List | not listed | not listed |
| `inspector2:ListConnectors` | Grants permission to list connectors configured for scanning resources from third-party cloud providers | List | not listed | not listed |
| `inspector2:ListCoverage` | Grants permission to retrieve the types of statistics Amazon Inspector can generate for resources Inspector monitors | List | not listed | not listed |
| `inspector2:ListCoverageStatistics` | Grants permission to retrieve statistical data and other information about the resources Amazon Inspector monitors | List | not listed | not listed |
| `inspector2:ListDelegatedAdminAccounts` | Grants permission to retrieve information about the delegated Amazon Inspector administrator account for an AWS organization | List | not listed | not listed |
| `inspector2:ListFilters` | Grants permission to retrieve information about all findings filters | List | not listed | not listed |
| `inspector2:ListFindingAggregations` | Grants permission to retrieve statistical data and other information about Amazon Inspector findings | List | not listed | not listed |
| `inspector2:ListFindings` | Grants permission to retrieve a subset of information about one or more findings | List | not listed | not listed |
| `inspector2:ListMembers` | Grants permission to retrieve information about the Amazon Inspector member accounts that are associated with an Inspector administrator account | List | not listed | not listed |
| `inspector2:ListOnDemandScans` | Grants permission to retrieve information about on-demand scans for a specified resource | List | not listed | not listed |
| `inspector2:ListTagsForResource` | Grants permission to retrieve the tags for an Amazon Inspector resource | Read | not listed | not listed |
| `inspector2:ListUsageTotals` | Grants permission to retrieve aggregated usage data for an account | List | not listed | not listed |
| `inspector2:ResetEncryptionKey` | Grants permission to let a customer reset to use an Amazon-owned KMS key to encrypt code snippets with | Write | not listed | not listed |
| `inspector2:SearchVulnerabilities` | Grants permission to list Amazon Inspector coverage details for a specific vulnerability | Read | not listed | not listed |
| `inspector2:SendCisSessionHealth` | Grants permission to send CIS health for a CIS scan | Write | not listed | not listed |
| `inspector2:SendCisSessionTelemetry` | Grants permission to send CIS telemetry for a CIS scan | Write | not listed | not listed |
| `inspector2:StartCisSession` | Grants permission to start a CIS scan session | Write | not listed | not listed |
| `inspector2:StartCodeSecurityScan` | Grants permission to initiate a code security scan on a specified repository | Write | not listed | not listed |
| `inspector2:StartOnDemandScan` | Grants permission to initiate an on-demand scan on a specified resource | Write | not listed | not listed |
| `inspector2:StopCisSession` | Grants permission to stop a CIS scan session | Write | not listed | not listed |
| `inspector2:TagResource` | Grants permission to add or update the tags for an Amazon Inspector resource | Tagging, Write | CIS Scan Configuration, Code Security Integration, Code Security Scan Configuration, Connector, Filter | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:UntagResource` | Grants permission to remove tags from an Amazon Inspector resource | Tagging, Write | CIS Scan Configuration, Code Security Integration, Code Security Scan Configuration, Connector, Filter | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:UpdateCisScanConfiguration` | Grants permission to update the settings for a CIS scan configuration | Write | CIS Scan Configuration\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:UpdateCodeSecurityIntegration` | Grants permission to update an existing code security integration | Write | Code Security Integration\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:UpdateCodeSecurityScanConfiguration` | Grants permission to update an existing code security scan configuration | Write | Code Security Scan Configuration\* | `aws:ResourceTag/${TagKey}` |
| `inspector2:UpdateConfiguration` | Grants permission to update information about the Amazon Inspector configuration settings for an AWS account | Write | not listed | not listed |
| `inspector2:UpdateConnector` | Grants permission to update a connector configured for scanning resources from a third-party cloud provider | Write | Connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:UpdateConnectorScanConfiguration` | Grants permission to update scan configuration settings for resources associated with a connector | Write | not listed | not listed |
| `inspector2:UpdateEc2DeepInspectionConfiguration` | Grants permission to update ec2 deep inspection configuration by delegated administrator, member and standalone account | Write | not listed | not listed |
| `inspector2:UpdateEncryptionKey` | Grants permission to let a customer use a KMS key to encrypt code snippets with | Write | not listed | not listed |
| `inspector2:UpdateFilter` | Grants permission to update the settings for a findings filter | Write | Filter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `inspector2:UpdateOrgEc2DeepInspectionConfiguration` | Grants permission to update ec2 deep inspection configuration by delegated administrator for its associated member accounts | Write | not listed | not listed |
| `inspector2:UpdateOrganizationConfiguration` | Grants permission to update Amazon Inspector configuration settings for an AWS organization | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `CIS Scan Configuration` | `arn:${Partition}:inspector2:${Region}:${Account}:owner/${OwnerId}/cis-configuration/${CISScanConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `Code Security Integration` | `arn:${Partition}:inspector2:${Region}:${Account}:codesecurity-integration/${CodeSecurityIntegrationId}` | `aws:ResourceTag/${TagKey}` |
| `Code Security Scan Configuration` | `arn:${Partition}:inspector2:${Region}:${Account}:owner/${OwnerId}/codesecurity-configuration/${CodeSecurityScanConfigurationId}` | `aws:ResourceTag/${TagKey}` |
| `Connector` | `arn:${Partition}:inspector2:${Region}:${Account}:connector/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `Filter` | `arn:${Partition}:inspector2:${Region}:${Account}:owner/${OwnerId}/filter/${FilterId}` | `aws:ResourceTag/${TagKey}` |
| `Finding` | `arn:${Partition}:inspector2:${Region}:${Account}:finding/${FindingId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `inspector2:ExpectedBucketOwner` | Filters access by the AWS account ID that must own the destination S3 bucket when requesting a findings report or SBOM export | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateMember` | not listed | `inspector2:AssociateMember` |
| `BatchAssociateCodeSecurityScanConfiguration` | not listed | `inspector2:BatchAssociateCodeSecurityScanConfiguration` |
| `BatchDisassociateCodeSecurityScanConfiguration` | not listed | `inspector2:BatchDisassociateCodeSecurityScanConfiguration` |
| `BatchGetAccountStatus` | not listed | `inspector2:BatchGetAccountStatus` |
| `BatchGetCodeSnippet` | not listed | `inspector2:BatchGetCodeSnippet` |
| `BatchGetFindingDetails` | not listed | `inspector2:BatchGetFindingDetails` |
| `BatchGetFreeTrialInfo` | not listed | `inspector2:BatchGetFreeTrialInfo` |
| `BatchGetMemberEc2DeepInspectionStatus` | not listed | `inspector2:BatchGetMemberEc2DeepInspectionStatus` |
| `BatchUpdateMemberEc2DeepInspectionStatus` | not listed | `inspector2:BatchUpdateMemberEc2DeepInspectionStatus` |
| `CancelFindingsReport` | not listed | `inspector2:CancelFindingsReport` |
| `CancelSbomExport` | not listed | `inspector2:CancelSbomExport` |
| `CreateCisScanConfiguration` | not listed | `inspector2:CreateCisScanConfiguration`, `inspector2:TagResource` |
| `CreateCodeSecurityIntegration` | not listed | `inspector2:CreateCodeSecurityIntegration`, `inspector2:TagResource` |
| `CreateCodeSecurityScanConfiguration` | not listed | `inspector2:CreateCodeSecurityScanConfiguration`, `inspector2:TagResource` |
| `CreateConnector` | not listed | `inspector2:CreateConnector`, `inspector2:TagResource` |
| `CreateFilter` | not listed | `inspector2:CreateFilter`, `inspector2:TagResource` |
| `CreateFindingsReport` | not listed | `inspector2:CreateFindingsReport` |
| `CreateSbomExport` | not listed | `inspector2:CreateSbomExport` |
| `DeleteCisScanConfiguration` | not listed | `inspector2:DeleteCisScanConfiguration` |
| `DeleteCodeSecurityIntegration` | not listed | `inspector2:DeleteCodeSecurityIntegration` |
| `DeleteCodeSecurityScanConfiguration` | not listed | `inspector2:DeleteCodeSecurityScanConfiguration` |
| `DeleteConnector` | not listed | `inspector2:DeleteConnector` |
| `DeleteFilter` | not listed | `inspector2:DeleteFilter` |
| `DescribeOrganizationConfiguration` | not listed | `inspector2:DescribeOrganizationConfiguration` |
| `Disable` | not listed | `inspector2:Disable` |
| `DisableDelegatedAdminAccount` | not listed | `inspector2:DisableDelegatedAdminAccount` |
| `DisassociateMember` | not listed | `inspector2:DisassociateMember` |
| `Enable` | not listed | `inspector2:Enable` |
| `EnableDelegatedAdminAccount` | not listed | `inspector2:EnableDelegatedAdminAccount` |
| `GetCisScanReport` | not listed | `inspector2:GetCisScanReport` |
| `GetCisScanResultDetails` | not listed | `inspector2:GetCisScanResultDetails` |
| `GetClustersForImage` | not listed | `inspector2:GetClustersForImage` |
| `GetCodeSecurityIntegration` | not listed | `inspector2:GetCodeSecurityIntegration` |
| `GetCodeSecurityScan` | not listed | `inspector2:GetCodeSecurityScan` |
| `GetCodeSecurityScanConfiguration` | not listed | `inspector2:GetCodeSecurityScanConfiguration` |
| `GetConfiguration` | not listed | `inspector2:GetConfiguration` |
| `GetDelegatedAdminAccount` | not listed | `inspector2:GetDelegatedAdminAccount` |
| `GetEc2DeepInspectionConfiguration` | not listed | `inspector2:GetEc2DeepInspectionConfiguration` |
| `GetEncryptionKey` | not listed | `inspector2:GetEncryptionKey` |
| `GetFindingsReportStatus` | not listed | `inspector2:GetFindingsReportStatus` |
| `GetMember` | not listed | `inspector2:GetMember` |
| `GetOnDemandScanStatus` | not listed | `inspector2:GetOnDemandScanStatus` |
| `GetSbomExport` | not listed | `inspector2:GetSbomExport` |
| `ListAccountPermissions` | not listed | `inspector2:ListAccountPermissions` |
| `ListCisScanConfigurations` | not listed | `inspector2:ListCisScanConfigurations` |
| `ListCisScanResultsAggregatedByChecks` | not listed | `inspector2:ListCisScanResultsAggregatedByChecks` |
| `ListCisScanResultsAggregatedByTargetResource` | not listed | `inspector2:ListCisScanResultsAggregatedByTargetResource` |
| `ListCisScans` | not listed | `inspector2:ListCisScans` |
| `ListCodeSecurityIntegrations` | not listed | `inspector2:ListCodeSecurityIntegrations` |
| `ListCodeSecurityScanConfigurationAssociations` | not listed | `inspector2:ListCodeSecurityScanConfigurationAssociations` |
| `ListCodeSecurityScanConfigurations` | not listed | `inspector2:ListCodeSecurityScanConfigurations` |
| `ListConnectorScanConfigurations` | not listed | `inspector2:ListConnectorScanConfigurations` |
| `ListConnectors` | not listed | `inspector2:ListConnectors` |
| `ListCoverage` | not listed | `inspector2:ListCoverage` |
| `ListCoverageStatistics` | not listed | `inspector2:ListCoverageStatistics` |
| `ListDelegatedAdminAccounts` | not listed | `inspector2:ListDelegatedAdminAccounts` |
| `ListFilters` | not listed | `inspector2:ListFilters` |
| `ListFindingAggregations` | not listed | `inspector2:ListFindingAggregations` |
| `ListFindings` | not listed | `inspector2:ListFindings` |
| `ListMembers` | not listed | `inspector2:ListMembers` |
| `ListOnDemandScans` | not listed | `inspector2:ListOnDemandScans` |
| `ListTagsForResource` | not listed | `inspector2:ListTagsForResource` |
| `ListUsageTotals` | not listed | `inspector2:ListUsageTotals` |
| `ResetEncryptionKey` | not listed | `inspector2:ResetEncryptionKey` |
| `SearchVulnerabilities` | not listed | `inspector2:SearchVulnerabilities` |
| `SendCisSessionHealth` | not listed | `inspector2:SendCisSessionHealth` |
| `SendCisSessionTelemetry` | not listed | `inspector2:SendCisSessionTelemetry` |
| `StartCisSession` | not listed | `inspector2:StartCisSession` |
| `StartCodeSecurityScan` | not listed | `inspector2:StartCodeSecurityScan` |
| `StartOnDemandScan` | not listed | `inspector2:StartOnDemandScan` |
| `StopCisSession` | not listed | `inspector2:StopCisSession` |
| `TagResource` | not listed | `inspector2:TagResource` |
| `UntagResource` | not listed | `inspector2:UntagResource` |
| `UpdateCisScanConfiguration` | not listed | `inspector2:UpdateCisScanConfiguration` |
| `UpdateCodeSecurityIntegration` | not listed | `inspector2:UpdateCodeSecurityIntegration` |
| `UpdateCodeSecurityScanConfiguration` | not listed | `inspector2:UpdateCodeSecurityScanConfiguration` |
| `UpdateConfiguration` | not listed | `inspector2:UpdateConfiguration` |
| `UpdateConnector` | not listed | `inspector2:UpdateConnector` |
| `UpdateConnectorScanConfiguration` | not listed | `inspector2:UpdateConnectorScanConfiguration` |
| `UpdateEc2DeepInspectionConfiguration` | not listed | `inspector2:UpdateEc2DeepInspectionConfiguration` |
| `UpdateEncryptionKey` | not listed | `inspector2:UpdateEncryptionKey` |
| `UpdateFilter` | not listed | `inspector2:UpdateFilter` |
| `UpdateOrgEc2DeepInspectionConfiguration` | not listed | `inspector2:UpdateOrgEc2DeepInspectionConfiguration` |
| `UpdateOrganizationConfiguration` | not listed | `inspector2:UpdateOrganizationConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/inspector/latest/user/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/inspector/latest/user/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
