---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html
---

# AWS Security Hub IAM actions, resources and condition keys (`securityhub`)

## Signature / Usage

Use `securityhub:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `securityhub` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/securityhub/latest/userguide/sh_security_iam_id-based-policy-examples.html (lines 134-163 of its Markdown twin https://docs.aws.amazon.com/securityhub/latest/userguide/sh_security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "CreateAndUpdateAutomationRules",
            "Effect": "Allow",
            "Action": [
                "securityhub:CreateAutomationRuleV2"
            ],
            "Resource": "*"
        },
        {
            "Sid": "ViewAutomationRules",
            "Effect": "Allow",
            "Action": [
                "securityhub:ListAutomationRulesV2",
                "securityhub:GetAutomationRuleV2"
            ],
            "Resource": "*"
        },
        {
            "Sid": "DeleteAutomationRules",
            "Effect": "Allow",
            "Action": [
                "securityhub:DeleteAutomationRuleV2"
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
| `securityhub:AcceptAdministratorInvitation` | Grants permission to accept Security Hub invitations to become a member account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:AcceptInvitation` | Grants permission to accept Security Hub invitations to become a member account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchDeleteAutomationRules` | Grants permission to delete one or more automation rules in Security Hub | Write | automation-rule\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchDisableStandards` | Grants permission to disable standards in Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchEnableStandards` | Grants permission to enable standards in Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchGetAutomationRules` | Grants permission to retrieve a list of details for automation rules from Security Hub based on rule Amazon Resource Names (ARNs) | Read | automation-rule\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchGetConfigurationPolicyAssociations` | Grants permission to retrieve information about configuration policies associated with a specific list of member accounts and organizational units of the calling account's organization | Read | not listed | not listed |
| `securityhub:BatchGetSecurityControls` | Grants permission to get details about specific security controls identified by ID or ARN | Read | not listed | not listed |
| `securityhub:BatchGetStandardsControlAssociations` | Grants permission to get the enablement status of a batch of security controls in standards | Read | not listed | not listed |
| `securityhub:BatchImportFindings` | Grants permission to import findings into Security Hub from an integrated product | Write | product\* | `securityhub:TargetAccount` |
| `securityhub:BatchUpdateAutomationRules` | Grants permission to update one or more automation rules from Security Hub based on rule Amazon Resource Names (ARNs) and input parameters | Write | automation-rule\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchUpdateFindings` | Grants permission to update customer-controlled fields for a selected set of Security Hub findings | Write | hub, hubv2 | `aws:ResourceTag/${TagKey}`, `securityhub:ASFFSyntaxPath/${ASFFSyntaxPath}`, `securityhub:OCSFSyntaxPath/${OCSFSyntaxPath}` |
| `securityhub:BatchUpdateStandardsControlAssociations` | Grants permission to update the enablement status of a batch of security controls in standards | Write | not listed | not listed |
| `securityhub:CancelExportJobV2` | Grants permission to cancel an export job | Write | not listed | not listed |
| `securityhub:ConnectorRegistrationsV2` | Grants permission to complete the OAuth 2.0 authorization code flow based on input parameters | Write | not listed | not listed |
| `securityhub:CreateActionTarget` | Grants permission to create custom actions in Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:CreateAggregatorV2` | Grants permission to create an aggregatorV2, which configures data aggregation across Regions | Write | not listed | not listed |
| `securityhub:CreateAutomationRule` | Grants permission to create an automation rule based on input parameters | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:CreateAutomationRuleV2` | Grants permission to create an automation rule V2 based on input parameters | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:CreateConfigurationPolicy` | Grants permission to create a configuration policy to manage organization member settings in Security Hub | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:CreateConnector` | Grants permission to create a connector based on input parameters | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:CreateConnectorV2` | Grants permission to create a connector V2 based on input parameters | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:CreateFindingAggregator` | Grants permission to create a finding aggregator, which contains the cross-Region finding aggregation configuration | Write | not listed | not listed |
| `securityhub:CreateInsight` | Grants permission to create insights in Security Hub. Insights are collections of related findings | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:CreateMembers` | Grants permission to create member accounts in Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:CreateProviderDeployment` | Grants permission to create a provider deployment | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:CreateProviderTenant` | Grants permission to create a provider tenant | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:CreateTicketV2` | Grants permission to create ticket for a selected OCSF finding | Write | connectorv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeclineInvitations` | Grants permission to decline Security Hub invitations to become a member account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteActionTarget` | Grants permission to delete custom actions in Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteAggregatorV2` | Grants permission to delete an aggregatorV2, which configures data aggregation across Regions | Write | aggregatorv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteAutomationRuleV2` | Grants permission to delete an automation rule V2 in Security Hub | Write | automation-rulev2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteConfigurationPolicy` | Grants permission to delete an existing configuration policy | Write | configuration-policy\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteConnector` | Grants permission to delete a connector in Security Hub CSPM | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteConnectorV2` | Grants permission to delete a connector V2 in Security Hub | Write | connectorv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteFindingAggregator` | Grants permission to delete a finding aggregator, which disables finding aggregation across Regions | Write | finding-aggregator\* | not listed |
| `securityhub:DeleteInsight` | Grants permission to delete insights from Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteInvitations` | Grants permission to delete Security Hub invitations to become a member account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteMembers` | Grants permission to delete Security Hub member accounts | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteProviderDeployment` | Grants permission to delete a provider deployment | Write | provider-deployment\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DeleteProviderTenant` | Grants permission to delete a provider tenant | Write | provider-tenant\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DescribeActionTargets` | Grants permission to retrieve a list of custom actions using the API | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DescribeHub` | Grants permission to retrieve information about the hub resource in your account | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DescribeOrganizationConfiguration` | Grants permission to describe the organization configuration for Security Hub | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DescribeProducts` | Grants permission to retrieve information about the available Security Hub product integrations | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DescribeProductsV2` | Grants permission to retrieve information about the available Security Hub V2 product integrations | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:DescribeSecurityHubV2` | Grants permission to retrieve information about the hub V2 resource in your account | Read | not listed | not listed |
| `securityhub:DescribeStandards` | Grants permission to retrieve information about Security Hub standards | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DescribeStandardsControls` | Grants permission to retrieve information about Security Hub standards controls | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DisableImportFindingsForProduct` | Grants permission to disable the findings importing for a Security Hub integrated product | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DisableOrganizationAdminAccount` | Grants permission to remove the Security Hub administrator account for your organization | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DisableSecurityHub` | Grants permission to disable Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DisableSecurityHubFeatureV2` | Grants permission to disable a Security Hub V2 feature | Write | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:DisableSecurityHubV2` | Grants permission to disable Security Hub V2 | Write | not listed | not listed |
| `securityhub:DisassociateFromAdministratorAccount` | Grants permission to a Security Hub member account to disassociate from the associated administrator account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DisassociateFromMasterAccount` | Grants permission to a Security Hub member account to disassociate from the associated master account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:DisassociateMembers` | Grants permission to disassociate Security Hub member accounts from the associated administrator account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:EnableImportFindingsForProduct` | Grants permission to enable the findings importing for a Security Hub integrated product | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:EnableOrganizationAdminAccount` | Grants permission to designate a Security Hub administrator account for your organization | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:EnableSecurityHub` | Grants permission to enable Security Hub | Write | hub | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:EnableSecurityHubFeatureV2` | Grants permission to enable a Security Hub V2 feature | Write | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:EnableSecurityHubV2` | Grants permission to enable Security Hub V2 | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `securityhub:GenerateRecommendedPolicyV2` | Grants permission to generate policy recommendations for an OCSF finding | Write | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetAdministratorAccount` | Grants permission to retrieve details about the Security Hub administrator account | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetAggregatorV2` | Grants permission to retrieve details for an aggregatorV2, which configures data aggregation across Regions | Read | aggregatorv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetAutomationRuleV2` | Grants permission to retrieve details for an automation rule V2 from Security Hub based on rule Amazon Resource Name (ARN) | Read | automation-rulev2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetConfigurationPolicy` | Grants permission to get a complete overview of one configuration policy created by the calling account | Read | configuration-policy\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetConfigurationPolicyAssociation` | Grants permission to retrieve information about a configuration policy associated with a member account or organizational unit of the calling account's organization | Read | not listed | not listed |
| `securityhub:GetConnector` | Grants permission to retrieve details for a connector from Security Hub CSPM based on connector id | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetConnectorV2` | Grants permission to retrieve details for a connector V2 from Security Hub based on connector id | Read | connectorv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetEnabledStandards` | Grants permission to retrieve a list of the standards that are enabled in Security Hub | List | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetExportJobV2` | Grants permission to retrieve an export job | Read | not listed | not listed |
| `securityhub:GetFindingAggregator` | Grants permission to retrieve details for a finding aggregator, which configures finding aggregation across Regions | Read | finding-aggregator\* | not listed |
| `securityhub:GetFindingHistory` | Grants permission to retrieve a list of finding history from Security Hub | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetFindings` | Grants permission to retrieve a list of findings from Security Hub | Read | hub, hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetFindingsTrendsV2` | Grants permission to retrieve findings trends | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetInsightResults` | Grants permission to retrieve insight results from Security Hub | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetInsights` | Grants permission to retrieve Security Hub insights | List | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetInvitationsCount` | Grants permission to retrieve the count of Security Hub membership invitations sent to the account | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetMasterAccount` | Grants permission to retrieve details about the Security Hub master account | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetMembers` | Grants permission to retrieve the details of Security Hub member accounts | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetProviderDeployment` | Grants permission to retrieve details for a provider deployment | Read | provider-deployment\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetProviderTenant` | Grants permission to retrieve details for a provider tenant | Read | provider-tenant\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetRecommendedPolicyV2` | Grants permission to retrieve policy recommendations for an OCSF finding | Read | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetRemediationsV2` | Grants permission to retrieve a list of remediation targets and their metadata | Read | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetResourcesStatisticsV2` | Grants permission to retrieve aggregate statistics about resources | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetResourcesTrendsV2` | Grants permission to retrieve resources trends | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetResourcesV2` | Grants permission to retrieve a list of resources | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetSecurityControlDefinition` | Grants permission to get the definition details of a specific security control identified by ID | Read | not listed | not listed |
| `securityhub:GetSoftwareResourcesV2` | Grants permission to retrieve a list of resources that contain a software package | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetSoftwareStatisticsV2` | Grants permission to retrieve aggregate statistics about software packages | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetSoftwareV2` | Grants permission to retrieve a list of software packages found on resources | Read | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:InviteMembers` | Grants permission to invite other AWS accounts to become Security Hub member accounts | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListAggregatorsV2` | Grants permission to retrieve a list of aggregatorsV2, which configures data aggregation across Regions | List | not listed | not listed |
| `securityhub:ListAutomationRules` | Grants permission to retrieve a list of automation rules and their metadata for the calling account from Security Hub | List | not listed | not listed |
| `securityhub:ListAutomationRulesV2` | Grants permission to retrieve a list of automation rules V2 and their metadata for the calling account from Security Hub | List | not listed | not listed |
| `securityhub:ListConfigurationPolicies` | Grants permission to list the summaries of all configuration policies created by the calling account | List | not listed | not listed |
| `securityhub:ListConfigurationPolicyAssociations` | Grants permission to retrieve information about all configuration policies associationed with all member accounts and organizational units of the calling account's organization | List | not listed | not listed |
| `securityhub:ListConnectors` | Grants permission to retrieve a list of connectors and their metadata for the calling account from Security Hub CSPM | List | not listed | not listed |
| `securityhub:ListConnectorsV2` | Grants permission to retrieve a list of connectors V2 and their metadata for the calling account from Security Hub | List | not listed | not listed |
| `securityhub:ListEnabledProductsForImport` | Grants permission to retrieve the Security Hub integrated products that are currently enabled | List | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListExportJobsV2` | Grants permission to list export jobs | List | not listed | not listed |
| `securityhub:ListExposuresByRemediationV2` | Grants permission to retrieve a list of exposure findings associated with a remediation target | List | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListFindingAggregators` | Grants permission to retrieve a list of finding aggregators, which contain the cross-Region finding aggregation configuration | List | not listed | not listed |
| `securityhub:ListFreeTrialStatusesV2` | Grants permission to retrieve a list of Security Hub free trial statuses for an account or accounts in an organization | List | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListInvitations` | Grants permission to retrieve the Security Hub invitations sent to the account | List | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListMembers` | Grants permission to retrieve details about Security Hub member accounts associated with the administrator account | List | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListOrganizationAdminAccounts` | Grants permission to list the Security Hub administrator accounts for your organization | List | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListProviderDeployments` | Grants permission to retrieve a list of provider deployments and their metadata for the calling account | List | not listed | not listed |
| `securityhub:ListProviderTenants` | Grants permission to retrieve a list of provider tenants and their metadata for the calling account | List | not listed | not listed |
| `securityhub:ListSecurityControlDefinitions` | Grants permission to retrieve a list of security control definitions, which contain details for security controls in the current region | List | not listed | not listed |
| `securityhub:ListStandardsControlAssociations` | Grants permission to list the enablement status of a security control in standards | List | not listed | not listed |
| `securityhub:ListTagsForResource` | Grants permission to list of tags associated with a resource | Read | automation-rule, configuration-policy, hub, provider-deployment, provider-tenant | `aws:ResourceTag/${TagKey}` |
| `securityhub:PutProviderParameters` | Grants permission to submit provider parameters for a provider provisioning signal | Write | not listed | not listed |
| `securityhub:StartConfigurationPolicyAssociation` | Grants permission to associate a configuration policy with a member account or organizational unit in the calling account's organization | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:StartConfigurationPolicyDisassociation` | Grants permission to remove a configuration policy association from a member account or organizational unit in the calling account's organization | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:StartExportJobV2` | Grants permission to start an export job | Write | hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:StartProviderDeployment` | Grants permission to start a provider deployment | Write | provider-deployment\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:TagResource` | Grants permission to add tags to a Security Hub resource | Tagging, Write | aggregatorv2, automation-rule, automation-rulev2, configuration-policy, connector, connectorv2, hub, hubv2, provider-deployment, provider-tenant | `aws:ResourceTag/${TagKey}` |
| `securityhub:UntagResource` | Grants permission to remove tags from a Security Hub resource | Tagging, Write | aggregatorv2, automation-rule, automation-rulev2, configuration-policy, connector, connectorv2, hub, hubv2, provider-deployment, provider-tenant | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateActionTarget` | Grants permission to update custom actions in Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateAggregatorV2` | Grants permission to update an aggregatorV2, which configures data aggregation across Regions | Write | aggregatorv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateAutomationRuleV2` | Grants permission to update an automation rule V2 in Security Hub based on rule Amazon Resource Name (ARN) and input parameters | Write | automation-rulev2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateConfigurationPolicy` | Grants permission to update an existing configuration policy | Write | configuration-policy\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateConnector` | Grants permission to update a connector in Security Hub CSPM based on connector id and input parameters | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateConnectorV2` | Grants permission to update a connector V2 in Security Hub based on connector id and input parameters | Write | connectorv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateFindingAggregator` | Grants permission to update a finding aggregator, which contains the cross-Region finding aggregation configuration | Write | finding-aggregator\* | not listed |
| `securityhub:UpdateFindings` | Grants permission to update Security Hub findings | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateInsight` | Grants permission to update insights in Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateOrganizationConfiguration` | Grants permission to update the organization configuration for Security Hub | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateProviderDeployment` | Grants permission to update the configuration of a provider deployment | Write | provider-deployment\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateProviderTenant` | Grants permission to update a provider tenant | Write | provider-tenant\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateSecurityControl` | Grants permission to update properties of a specific security control identified by ID or ARN | Write | not listed | not listed |
| `securityhub:UpdateSecurityHubConfiguration` | Grants permission to update Security Hub configuration | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateSecurityHubV2` | Grants permission to update a Security Hub V2 resource configuration | Write | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:UpdateStandardsControl` | Grants permission to update Security Hub standards controls | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:AllowVendedLogDeliveryForResource` | Grants permission to log delivery for resources | Permissions management, Write | hub, hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchGetControlEvaluations` | Grants permission to get the enablement and compliance status of controls, the findings count for controls, and the overall security score for controls on the Security Hub console | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:BatchGetEnabledRegionsV2` | Grants permission to retrieve Security Hub enabled regions for accounts in an organization | Read | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetAdhocInsightResults` | Grants permission to retrieve aggregated statistical data about the findings | Read | hub, hubv2 | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetCSPMOrganizationsImportStatus` | Grants permission to retrieve the Security Hub CSPM Organizations Policy import status for an account | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetControlFindingSummary` | Grants permission to retrieve a security score and counts of finding and control statuses for a security standard | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetCoverageStatisticsV2` | Grants permission to retrieve Security Hub coverage statistics in an organization | Read | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetFreeTrialEndDate` | Grants permission to retrieve the end date for an account's free trial of Security Hub | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetFreeTrialUsage` | Grants permission to retrieve information about Security Hub usage during the free trial period | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetInsightFindingTrend` | Grants permission to retrieve an insight finding trend from Security Hub in order to generate a graph | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetUsage` | Grants permission to retrieve information about Security Hub usage by accounts | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:GetUsageV2` | Grants permission to retrieve information about Security Hub usage for an account | Read | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListAccountUsageV2` | Grants permission to retrieve a list of Security Hub usage for accounts in an organization | List | hubv2\* | `aws:ResourceTag/${TagKey}` |
| `securityhub:ListControlEvaluationSummaries` | Grants permission to retrieve a list of controls for a standard, including the control IDs, statuses and finding counts | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:PutCSPMOrganizationsImportStatus` | Grants permission to put the Security Hub CSPM Organizations Policy import status for an account | Write | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:SendFindingEvents` | Grants permission to use a custom action to send Security Hub findings to Amazon EventBridge | Read | hub | `aws:ResourceTag/${TagKey}` |
| `securityhub:SendInsightEvents` | Grants permission to use a custom action to send Security Hub insights to Amazon EventBridge | Read | hub | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `aggregatorv2` | `arn:${Partition}:securityhub:${Region}:${Account}:aggregatorv2/${AggregatorV2Id}` | `aws:ResourceTag/${TagKey}` |
| `automation-rule` | `arn:${Partition}:securityhub:${Region}:${Account}:automation-rule/${AutomationRuleId}` | `aws:ResourceTag/${TagKey}` |
| `automation-rulev2` | `arn:${Partition}:securityhub:${Region}:${Account}:automation-rulev2/${AutomationRuleV2Id}` | `aws:ResourceTag/${TagKey}` |
| `configuration-policy` | `arn:${Partition}:securityhub:${Region}:${Account}:configuration-policy/${ConfigurationPolicyId}` | `aws:ResourceTag/${TagKey}` |
| `connector` | `arn:${Partition}:securityhub:${Region}:${Account}:connector/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `connectorv2` | `arn:${Partition}:securityhub:${Region}:${Account}:connectorv2/${ConnectorV2Id}` | `aws:ResourceTag/${TagKey}` |
| `finding-aggregator` | `arn:${Partition}:securityhub:${Region}:${Account}:finding-aggregator/${FindingAggregatorId}` | not listed |
| `hub` | `arn:${Partition}:securityhub:${Region}:${Account}:hub/default` | `aws:ResourceTag/${TagKey}` |
| `hubv2` | `arn:${Partition}:securityhub:${Region}:${Account}:hubv2/${HubV2Id}` | `aws:ResourceTag/${TagKey}` |
| `product` | `arn:${Partition}:securityhub:${Region}:${Account}:product/${Company}/${ProductId}` | not listed |
| `provider-deployment` | `arn:${Partition}:securityhub:${Region}:${Account}:provider-deployment/${DeploymentId}` | `aws:ResourceTag/${TagKey}` |
| `provider-tenant` | `arn:${Partition}:securityhub:${Region}:${Account}:provider-tenant/${TenantId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by actions based on the presence of tag keys in the request | ArrayOfString |
| `securityhub:ASFFSyntaxPath/${ASFFSyntaxPath}` | Filters access by the specified fields and values in the request | String |
| `securityhub:OCSFSyntaxPath/${OCSFSyntaxPath}` | Filters access by the specified fields and values in the request | String |
| `securityhub:TargetAccount` | Filters access by the AwsAccountId field that is specified in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptAdministratorInvitation` | not listed | `securityhub:AcceptAdministratorInvitation` |
| `AcceptInvitation` | not listed | `securityhub:AcceptInvitation` |
| `BatchDeleteAutomationRules` | not listed | `securityhub:BatchDeleteAutomationRules` |
| `BatchDisableStandards` | not listed | `securityhub:BatchDisableStandards` |
| `BatchEnableStandards` | not listed | `securityhub:BatchEnableStandards` |
| `BatchGetAutomationRules` | not listed | `securityhub:BatchGetAutomationRules` |
| `BatchGetConfigurationPolicyAssociations` | not listed | `securityhub:BatchGetConfigurationPolicyAssociations` |
| `BatchGetSecurityControls` | not listed | `securityhub:BatchGetSecurityControls`, `securityhub:DescribeStandardsControls` |
| `BatchGetStandardsControlAssociations` | not listed | `securityhub:BatchGetStandardsControlAssociations`, `securityhub:DescribeStandardsControls` |
| `BatchImportFindings` | not listed | `securityhub:BatchImportFindings` |
| `BatchUpdateAutomationRules` | not listed | `securityhub:BatchUpdateAutomationRules` |
| `BatchUpdateFindings` | not listed | `securityhub:BatchUpdateFindings` |
| `BatchUpdateFindingsV2` | not listed | `securityhub:BatchUpdateFindings` |
| `BatchUpdateStandardsControlAssociations` | not listed | `securityhub:BatchUpdateStandardsControlAssociations`, `securityhub:UpdateStandardsControl` |
| `CancelExportJobV2` | not listed | `securityhub:CancelExportJobV2` |
| `CreateActionTarget` | not listed | `securityhub:CreateActionTarget` |
| `CreateAggregatorV2` | not listed | `securityhub:CreateAggregatorV2`, `securityhub:TagResource` |
| `CreateAutomationRule` | not listed | `securityhub:CreateAutomationRule`, `securityhub:TagResource` |
| `CreateAutomationRuleV2` | not listed | `securityhub:CreateAutomationRuleV2`, `securityhub:TagResource` |
| `CreateConfigurationPolicy` | not listed | `securityhub:CreateConfigurationPolicy`, `securityhub:TagResource` |
| `CreateConnector` | not listed | `securityhub:CreateConnector`, `securityhub:TagResource` |
| `CreateConnectorV2` | not listed | `securityhub:CreateConnectorV2`, `securityhub:TagResource` |
| `CreateFindingAggregator` | not listed | `securityhub:CreateFindingAggregator` |
| `CreateInsight` | not listed | `securityhub:CreateInsight` |
| `CreateMembers` | not listed | `securityhub:CreateMembers` |
| `CreateTicketV2` | not listed | `securityhub:CreateTicketV2` |
| `DeclineInvitations` | not listed | `securityhub:DeclineInvitations` |
| `DeleteActionTarget` | not listed | `securityhub:DeleteActionTarget` |
| `DeleteAggregatorV2` | not listed | `securityhub:DeleteAggregatorV2` |
| `DeleteAutomationRuleV2` | not listed | `securityhub:DeleteAutomationRuleV2` |
| `DeleteConfigurationPolicy` | not listed | `securityhub:DeleteConfigurationPolicy` |
| `DeleteConnector` | not listed | `securityhub:DeleteConnector` |
| `DeleteConnectorV2` | not listed | `securityhub:DeleteConnectorV2` |
| `DeleteFindingAggregator` | not listed | `securityhub:DeleteFindingAggregator` |
| `DeleteInsight` | not listed | `securityhub:DeleteInsight` |
| `DeleteInvitations` | not listed | `securityhub:DeleteInvitations` |
| `DeleteMembers` | not listed | `securityhub:DeleteMembers` |
| `DeleteProviderDeployment` | not listed | `securityhub:DeleteProviderDeployment` |
| `DeleteProviderTenant` | not listed | `securityhub:DeleteProviderTenant` |
| `DescribeActionTargets` | not listed | `securityhub:DescribeActionTargets` |
| `DescribeHub` | not listed | `securityhub:DescribeHub` |
| `DescribeOrganizationConfiguration` | not listed | `securityhub:DescribeOrganizationConfiguration` |
| `DescribeProducts` | not listed | `securityhub:DescribeProducts` |
| `DescribeProductsV2` | not listed | `securityhub:DescribeProductsV2` |
| `DescribeSecurityHubV2` | not listed | `securityhub:DescribeSecurityHubV2` |
| `DescribeStandards` | not listed | `securityhub:DescribeStandards` |
| `DescribeStandardsControls` | not listed | `securityhub:DescribeStandardsControls` |
| `DisableImportFindingsForProduct` | not listed | `securityhub:DisableImportFindingsForProduct` |
| `DisableOrganizationAdminAccount` | not listed | `securityhub:DisableOrganizationAdminAccount` |
| `DisableSecurityHub` | not listed | `securityhub:DisableSecurityHub` |
| `DisableSecurityHubFeatureV2` | not listed | `securityhub:DisableSecurityHubFeatureV2` |
| `DisableSecurityHubV2` | not listed | `securityhub:DisableSecurityHubV2` |
| `DisassociateFromAdministratorAccount` | not listed | `securityhub:DisassociateFromAdministratorAccount` |
| `DisassociateFromMasterAccount` | not listed | `securityhub:DisassociateFromMasterAccount` |
| `DisassociateMembers` | not listed | `securityhub:DisassociateMembers` |
| `EnableImportFindingsForProduct` | not listed | `securityhub:EnableImportFindingsForProduct` |
| `EnableOrganizationAdminAccount` | not listed | `securityhub:EnableOrganizationAdminAccount` |
| `EnableSecurityHub` | not listed | `securityhub:EnableSecurityHub`, `securityhub:TagResource` |
| `EnableSecurityHubFeatureV2` | not listed | `securityhub:EnableSecurityHubFeatureV2` |
| `EnableSecurityHubV2` | not listed | `securityhub:EnableSecurityHubV2`, `securityhub:TagResource` |
| `GenerateRecommendedPolicyV2` | not listed | `securityhub:GenerateRecommendedPolicyV2` |
| `GetAdministratorAccount` | not listed | `securityhub:GetAdministratorAccount` |
| `GetAggregatorV2` | not listed | `securityhub:GetAggregatorV2` |
| `GetAutomationRuleV2` | not listed | `securityhub:GetAutomationRuleV2` |
| `GetConfigurationPolicy` | not listed | `securityhub:GetConfigurationPolicy` |
| `GetConfigurationPolicyAssociation` | not listed | `securityhub:GetConfigurationPolicyAssociation` |
| `GetConnector` | not listed | `securityhub:GetConnector` |
| `GetConnectorV2` | not listed | `securityhub:GetConnectorV2` |
| `GetEnabledStandards` | not listed | `securityhub:GetEnabledStandards` |
| `GetExportJobV2` | not listed | `securityhub:GetExportJobV2` |
| `GetFindingAggregator` | not listed | `securityhub:GetFindingAggregator` |
| `GetFindingHistory` | not listed | `securityhub:GetFindingHistory` |
| `GetFindingStatisticsV2` | not listed | `securityhub:GetAdhocInsightResults` |
| `GetFindings` | not listed | `securityhub:GetFindings` |
| `GetFindingsTrendsV2` | not listed | `securityhub:GetFindingsTrendsV2` |
| `GetFindingsV2` | not listed | `securityhub:GetFindings` |
| `GetInsightResults` | not listed | `securityhub:GetInsightResults` |
| `GetInsights` | not listed | `securityhub:GetInsights` |
| `GetInvitationsCount` | not listed | `securityhub:GetInvitationsCount` |
| `GetMasterAccount` | not listed | `securityhub:GetMasterAccount` |
| `GetMembers` | not listed | `securityhub:GetMembers` |
| `GetProviderDeployment` | not listed | `securityhub:GetProviderDeployment` |
| `GetProviderTenant` | not listed | `securityhub:GetProviderTenant` |
| `GetRecommendedPolicyV2` | not listed | `securityhub:GetRecommendedPolicyV2` |
| `GetRemediationsV2` | not listed | `securityhub:GetRemediationsV2` |
| `GetResourcesStatisticsV2` | not listed | `securityhub:GetResourcesStatisticsV2` |
| `GetResourcesTrendsV2` | not listed | `securityhub:GetResourcesTrendsV2` |
| `GetResourcesV2` | not listed | `securityhub:GetResourcesV2` |
| `GetSecurityControlDefinition` | not listed | `securityhub:GetSecurityControlDefinition` |
| `GetSoftwareResourcesV2` | not listed | `securityhub:GetSoftwareResourcesV2` |
| `GetSoftwareStatisticsV2` | not listed | `securityhub:GetSoftwareStatisticsV2` |
| `GetSoftwareV2` | not listed | `securityhub:GetSoftwareV2` |
| `InviteMembers` | not listed | `securityhub:InviteMembers` |
| `ListAggregatorsV2` | not listed | `securityhub:ListAggregatorsV2` |
| `ListAutomationRules` | not listed | `securityhub:ListAutomationRules` |
| `ListAutomationRulesV2` | not listed | `securityhub:ListAutomationRulesV2` |
| `ListConfigurationPolicies` | not listed | `securityhub:ListConfigurationPolicies` |
| `ListConfigurationPolicyAssociations` | not listed | `securityhub:ListConfigurationPolicyAssociations` |
| `ListConnectors` | not listed | `securityhub:ListConnectors` |
| `ListConnectorsV2` | not listed | `securityhub:ListConnectorsV2` |
| `ListEnabledProductsForImport` | not listed | `securityhub:ListEnabledProductsForImport` |
| `ListExportJobsV2` | not listed | `securityhub:ListExportJobsV2` |
| `ListExposuresByRemediationV2` | not listed | `securityhub:ListExposuresByRemediationV2` |
| `ListFindingAggregators` | not listed | `securityhub:ListFindingAggregators` |
| `ListFreeTrialStatusesV2` | not listed | `securityhub:ListFreeTrialStatusesV2` |
| `ListInvitations` | not listed | `securityhub:ListInvitations` |
| `ListMembers` | not listed | `securityhub:ListMembers` |
| `ListOrganizationAdminAccounts` | not listed | `securityhub:ListOrganizationAdminAccounts` |
| `ListProviderDeployments` | not listed | `securityhub:ListProviderDeployments` |
| `ListProviderTenants` | not listed | `securityhub:ListProviderTenants` |
| `ListSecurityControlDefinitions` | not listed | `securityhub:ListSecurityControlDefinitions` |
| `ListStandardsControlAssociations` | not listed | `securityhub:DescribeStandardsControls`, `securityhub:ListStandardsControlAssociations` |
| `ListTagsForResource` | not listed | `securityhub:ListTagsForResource` |
| `PutProviderParameters` | not listed | `securityhub:PutProviderParameters` |
| `StartConfigurationPolicyAssociation` | not listed | `securityhub:StartConfigurationPolicyAssociation` |
| `StartConfigurationPolicyDisassociation` | not listed | `securityhub:StartConfigurationPolicyDisassociation` |
| `StartExportJobV2` | not listed | `securityhub:GetFindings`, `securityhub:StartExportJobV2` |
| `StartProviderDeployment` | not listed | `securityhub:StartProviderDeployment` |
| `TagResource` | not listed | `securityhub:TagResource` |
| `UntagResource` | not listed | `securityhub:UntagResource` |
| `UpdateActionTarget` | not listed | `securityhub:UpdateActionTarget` |
| `UpdateAggregatorV2` | not listed | `securityhub:UpdateAggregatorV2` |
| `UpdateAutomationRuleV2` | not listed | `securityhub:UpdateAutomationRuleV2` |
| `UpdateConfigurationPolicy` | not listed | `securityhub:UpdateConfigurationPolicy` |
| `UpdateConnector` | not listed | `securityhub:UpdateConnector` |
| `UpdateConnectorV2` | not listed | `securityhub:UpdateConnectorV2` |
| `UpdateFindingAggregator` | not listed | `securityhub:UpdateFindingAggregator` |
| `UpdateFindings` | not listed | `securityhub:UpdateFindings` |
| `UpdateInsight` | not listed | `securityhub:UpdateInsight` |
| `UpdateOrganizationConfiguration` | not listed | `securityhub:UpdateOrganizationConfiguration` |
| `UpdateProviderDeployment` | not listed | `securityhub:UpdateProviderDeployment` |
| `UpdateProviderTenant` | not listed | `securityhub:UpdateProviderTenant` |
| `UpdateSecurityControl` | not listed | `securityhub:UpdateSecurityControl`, `securityhub:UpdateStandardsControl` |
| `UpdateSecurityHubConfiguration` | not listed | `securityhub:UpdateSecurityHubConfiguration` |
| `UpdateSecurityHubV2` | not listed | `securityhub:UpdateSecurityHubV2` |
| `UpdateStandardsControl` | not listed | `securityhub:UpdateStandardsControl` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/securityhub/latest/userguide/sh_security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/securityhub/latest/userguide/sh_security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 136 entries for this prefix (the rows of "API operations and the actions they authorize"). For 2 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
