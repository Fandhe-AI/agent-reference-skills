# AWS SecurityHub API (securityhub)

| Name | Description | Path |
|---|---|---|
| `DeleteActionTarget` | Deletes a custom action target from Security Hub CSPM. | [operations-2.md](operations-2.md#deleteactiontarget) |
| `DeleteAggregatorV2` | Deletes the Aggregator V2. | [operations-2.md](operations-2.md#deleteaggregatorv2) |
| `DeleteAutomationRuleV2` | Deletes a V2 automation rule. | [operations-2.md](operations-2.md#deleteautomationrulev2) |
| `DeleteConfigurationPolicy` | Deletes a configuration policy. | [operations-2.md](operations-2.md#deleteconfigurationpolicy) |
| `DeleteConnector` | Deletes a CSPM connector. | [operations-2.md](operations-2.md#deleteconnector) |
| `DeleteConnectorV2` | Grants permission to delete a connectorV2. | [operations-2.md](operations-2.md#deleteconnectorv2) |
| `DeleteFindingAggregator` | Deletes a finding aggregator. | [operations-2.md](operations-2.md#deletefindingaggregator) |
| `DeleteInsight` | Deletes the insight specified by the `InsightArn`. | [operations-2.md](operations-2.md#deleteinsight) |
| `DeleteInvitations` | Deletes invitations to become a Security Hub CSPM member account. | [operations-2.md](operations-2.md#deleteinvitations) |
| `DeleteMembers` | Deletes the specified member accounts from Security Hub CSPM. | [operations-2.md](operations-2.md#deletemembers) |
| `DescribeActionTargets` | Returns a list of the custom action targets in Security Hub CSPM in your account. | [operations-2.md](operations-2.md#describeactiontargets) |
| `DescribeHub` | Returns details about the Hub resource in your account, including the `HubArn` and the time when you enabled Security ... | [operations-2.md](operations-2.md#describehub) |
| `DescribeOrganizationConfiguration` | Returns information about the way your organization is configured in Security Hub CSPM. | [operations-2.md](operations-2.md#describeorganizationconfiguration) |
| `DescribeProducts` | Returns information about product integrations in Security Hub CSPM. | [operations-2.md](operations-2.md#describeproducts) |
| `DescribeProductsV2` | Gets information about the product integration. | [operations-2.md](operations-2.md#describeproductsv2) |
| `DescribeSecurityHubV2` | Returns details about the service resource in your account. | [operations-2.md](operations-2.md#describesecurityhubv2) |
| `DescribeStandards` | Returns a list of the available standards in Security Hub CSPM. | [operations-2.md](operations-2.md#describestandards) |
| `DescribeStandardsControls` | Returns a list of security standards controls. | [operations-2.md](operations-2.md#describestandardscontrols) |
| `DisableImportFindingsForProduct` | Disables the integration of the specified product with Security Hub CSPM. | [operations-2.md](operations-2.md#disableimportfindingsforproduct) |
| `DisableOrganizationAdminAccount` | Disables a Security Hub CSPM administrator account. | [operations-2.md](operations-2.md#disableorganizationadminaccount) |
| `DisableSecurityHub` | Disables Security Hub CSPM in your account only in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#disablesecurityhub) |
| `DisableSecurityHubFeatureV2` | Disables an opt-in feature for the calling account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#disablesecurityhubfeaturev2) |
| `DisableSecurityHubV2` | Disable the service for the current Amazon Web Services Region or specified Amazon Web Services Region. | [operations-2.md](operations-2.md#disablesecurityhubv2) |
| `DisassociateFromAdministratorAccount` | Disassociates the current Security Hub CSPM member account from the associated administrator account. | [operations-2.md](operations-2.md#disassociatefromadministratoraccount) |
| `DisassociateFromMasterAccount` | This method is deprecated. | [operations-2.md](operations-2.md#disassociatefrommasteraccount) |
| `DisassociateMembers` | Disassociates the specified member accounts from the associated administrator account. | [operations-2.md](operations-2.md#disassociatemembers) |
| `EnableImportFindingsForProduct` | Enables the integration of a partner product with Security Hub CSPM. | [operations-2.md](operations-2.md#enableimportfindingsforproduct) |
| `EnableOrganizationAdminAccount` | Designates the Security Hub CSPM administrator account for an organization. | [operations-2.md](operations-2.md#enableorganizationadminaccount) |
| `EnableSecurityHub` | Enables Security Hub CSPM for your account in the current Region or the Region you specify in the request. | [operations-2.md](operations-2.md#enablesecurityhub) |
| `EnableSecurityHubFeatureV2` | Enables an opt-in feature for the calling account in the current Amazon Web Services Region. | [operations-2.md](operations-2.md#enablesecurityhubfeaturev2) |
| `EnableSecurityHubV2` | Enables the service in account for the current Amazon Web Services Region or specified Amazon Web Services Region. | [operations-2.md](operations-2.md#enablesecurityhubv2) |
| `GenerateRecommendedPolicyV2` | Begins the recommended policy generation to remediate a Security Hub finding. | [operations-2.md](operations-2.md#generaterecommendedpolicyv2) |
| `GetAdministratorAccount` | Provides the details for the Security Hub CSPM administrator account for the current member account. | [operations-2.md](operations-2.md#getadministratoraccount) |
| `GetAggregatorV2` | Returns the configuration of the specified Aggregator V2. | [operations-2.md](operations-2.md#getaggregatorv2) |
| `GetAutomationRuleV2` | Returns an automation rule for the V2 service. | [operations-2.md](operations-2.md#getautomationrulev2) |
| `GetConfigurationPolicy` | Provides information about a configuration policy. | [operations-2.md](operations-2.md#getconfigurationpolicy) |
| `GetConfigurationPolicyAssociation` | Returns the association between a configuration and a target account, organizational unit, or the root. | [operations-2.md](operations-2.md#getconfigurationpolicyassociation) |
| `GetConnector` | Retrieves details for a CSPM connector based on the connector ID. | [operations-2.md](operations-2.md#getconnector) |
| `GetConnectorV2` | Grants permission to retrieve details for a connectorV2 based on connector id. | [operations-2.md](operations-2.md#getconnectorv2) |
| `GetEnabledStandards` | Returns a list of the standards that are currently enabled. | [operations-2.md](operations-2.md#getenabledstandards) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-4.md](shapes-4.md) |
| Data types (shapes-5) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-5.md](shapes-5.md) |
| Data types (shapes-6) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-6.md](shapes-6.md) |
| Data types (shapes-7) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-7.md](shapes-7.md) |
| Data types (shapes-8) | Structures, unions, enums and errors referenced by the operations of `securityhub`. | [shapes-8.md](shapes-8.md) |
