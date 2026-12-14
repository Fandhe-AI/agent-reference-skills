# Inspector2 API (inspector2)

| Name | Description | Path |
|---|---|---|
| `AssociateMember` | Associates an Amazon Web Services account with an Amazon Inspector delegated administrator. | [operations-1.md](operations-1.md#associatemember) |
| `BatchAssociateCodeSecurityScanConfiguration` | Associates multiple code repositories with an Amazon Inspector code security scan configuration. | [operations-1.md](operations-1.md#batchassociatecodesecurityscanconfiguration) |
| `BatchDisassociateCodeSecurityScanConfiguration` | Disassociates multiple code repositories from an Amazon Inspector code security scan configuration. | [operations-1.md](operations-1.md#batchdisassociatecodesecurityscanconfiguration) |
| `BatchGetAccountStatus` | Retrieves the Amazon Inspector status of multiple Amazon Web Services accounts within your environment. | [operations-1.md](operations-1.md#batchgetaccountstatus) |
| `BatchGetCodeSnippet` | Retrieves code snippets from findings that Amazon Inspector detected code vulnerabilities in. | [operations-1.md](operations-1.md#batchgetcodesnippet) |
| `BatchGetFindingDetails` | Gets vulnerability details for findings. | [operations-1.md](operations-1.md#batchgetfindingdetails) |
| `BatchGetFreeTrialInfo` | Gets free trial status for multiple Amazon Web Services accounts. | [operations-1.md](operations-1.md#batchgetfreetrialinfo) |
| `BatchGetMemberEc2DeepInspectionStatus` | Retrieves Amazon Inspector deep inspection activation status of multiple member accounts within your organization. | [operations-1.md](operations-1.md#batchgetmemberec2deepinspectionstatus) |
| `BatchUpdateMemberEc2DeepInspectionStatus` | Activates or deactivates Amazon Inspector deep inspection for the provided member accounts in your organization. | [operations-1.md](operations-1.md#batchupdatememberec2deepinspectionstatus) |
| `CancelFindingsReport` | Cancels the given findings report. | [operations-1.md](operations-1.md#cancelfindingsreport) |
| `CancelSbomExport` | Cancels a software bill of materials (SBOM) report. | [operations-1.md](operations-1.md#cancelsbomexport) |
| `CreateCisScanConfiguration` | Creates a CIS scan configuration. | [operations-1.md](operations-1.md#createcisscanconfiguration) |
| `CreateCodeSecurityIntegration` | Creates a code security integration with a source code repository provider. | [operations-1.md](operations-1.md#createcodesecurityintegration) |
| `CreateCodeSecurityScanConfiguration` | Creates a scan configuration for code security scanning. | [operations-1.md](operations-1.md#createcodesecurityscanconfiguration) |
| `CreateConnector` | Creates a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning. | [operations-1.md](operations-1.md#createconnector) |
| `CreateFilter` | Creates a filter resource using specified filter criteria. | [operations-1.md](operations-1.md#createfilter) |
| `CreateFindingsReport` | Creates a finding report. | [operations-1.md](operations-1.md#createfindingsreport) |
| `CreateSbomExport` | Creates a software bill of materials (SBOM) report. | [operations-1.md](operations-1.md#createsbomexport) |
| `DeleteCisScanConfiguration` | Deletes a CIS scan configuration. | [operations-1.md](operations-1.md#deletecisscanconfiguration) |
| `DeleteCodeSecurityIntegration` | Deletes a code security integration. | [operations-1.md](operations-1.md#deletecodesecurityintegration) |
| `DeleteCodeSecurityScanConfiguration` | Deletes a code security scan configuration. | [operations-1.md](operations-1.md#deletecodesecurityscanconfiguration) |
| `DeleteConnector` | Deletes a connector from your account. | [operations-1.md](operations-1.md#deleteconnector) |
| `DeleteFilter` | Deletes a filter resource. | [operations-1.md](operations-1.md#deletefilter) |
| `DescribeOrganizationConfiguration` | Describe Amazon Inspector configuration settings for an Amazon Web Services organization. | [operations-1.md](operations-1.md#describeorganizationconfiguration) |
| `Disable` | Disables Amazon Inspector scans for one or more Amazon Web Services accounts. | [operations-1.md](operations-1.md#disable) |
| `DisableDelegatedAdminAccount` | Disables the Amazon Inspector delegated administrator for your organization. | [operations-1.md](operations-1.md#disabledelegatedadminaccount) |
| `DisassociateMember` | Disassociates a member account from an Amazon Inspector delegated administrator. | [operations-1.md](operations-1.md#disassociatemember) |
| `Enable` | Enables Amazon Inspector scans for one or more Amazon Web Services accounts. | [operations-1.md](operations-1.md#enable) |
| `EnableDelegatedAdminAccount` | Enables the Amazon Inspector delegated administrator for your Organizations organization. | [operations-1.md](operations-1.md#enabledelegatedadminaccount) |
| `GetCisScanReport` | Retrieves a CIS scan report. | [operations-1.md](operations-1.md#getcisscanreport) |
| `GetCisScanResultDetails` | Retrieves CIS scan result details. | [operations-1.md](operations-1.md#getcisscanresultdetails) |
| `GetClustersForImage` | Returns a list of clusters and metadata associated with an image. | [operations-1.md](operations-1.md#getclustersforimage) |
| `GetCodeSecurityIntegration` | Retrieves information about a code security integration. | [operations-1.md](operations-1.md#getcodesecurityintegration) |
| `GetCodeSecurityScan` | Retrieves information about a specific code security scan. | [operations-1.md](operations-1.md#getcodesecurityscan) |
| `GetCodeSecurityScanConfiguration` | Retrieves information about a code security scan configuration. | [operations-1.md](operations-1.md#getcodesecurityscanconfiguration) |
| `GetConfiguration` | Retrieves setting configurations for Amazon Inspector scans. | [operations-1.md](operations-1.md#getconfiguration) |
| `GetDelegatedAdminAccount` | Retrieves information about the Amazon Inspector delegated administrator for your organization. | [operations-1.md](operations-1.md#getdelegatedadminaccount) |
| `GetEc2DeepInspectionConfiguration` | Retrieves the activation status of Amazon Inspector deep inspection and custom paths associated with your account. | [operations-1.md](operations-1.md#getec2deepinspectionconfiguration) |
| `GetEncryptionKey` | Gets an encryption key. | [operations-1.md](operations-1.md#getencryptionkey) |
| `GetFindingsReportStatus` | Gets the status of a findings report. | [operations-1.md](operations-1.md#getfindingsreportstatus) |
| `GetMember` | Gets member information for your organization. | [operations-1.md](operations-1.md#getmember) |
| `GetOnDemandScanStatus` | Retrieves the status of a specific on-demand scan for a resource. | [operations-1.md](operations-1.md#getondemandscanstatus) |
| `GetSbomExport` | Gets details of a software bill of materials (SBOM) report. | [operations-1.md](operations-1.md#getsbomexport) |
| `ListAccountPermissions` | Lists the permissions an account has to configure Amazon Inspector. | [operations-1.md](operations-1.md#listaccountpermissions) |
| `ListCisScanConfigurations` | Lists CIS scan configurations. | [operations-1.md](operations-1.md#listcisscanconfigurations) |
| `ListCisScanResultsAggregatedByChecks` | Lists scan results aggregated by checks. | [operations-1.md](operations-1.md#listcisscanresultsaggregatedbychecks) |
| `ListCisScanResultsAggregatedByTargetResource` | Lists scan results aggregated by a target resource. | [operations-2.md](operations-2.md#listcisscanresultsaggregatedbytargetresource) |
| `ListCisScans` | Returns a CIS scan list. | [operations-2.md](operations-2.md#listcisscans) |
| `ListCodeSecurityIntegrations` | Lists all code security integrations in your account. | [operations-2.md](operations-2.md#listcodesecurityintegrations) |
| `ListCodeSecurityScanConfigurationAssociations` | Lists the associations between code repositories and Amazon Inspector code security scan configurations. | [operations-2.md](operations-2.md#listcodesecurityscanconfigurationassociations) |
| `ListCodeSecurityScanConfigurations` | Lists all code security scan configurations in your account. | [operations-2.md](operations-2.md#listcodesecurityscanconfigurations) |
| `ListConnectorScanConfigurations` | Lists scan configurations for Amazon Web Services Config connectors. | [operations-2.md](operations-2.md#listconnectorscanconfigurations) |
| `ListConnectors` | Lists connectors in your account. | [operations-2.md](operations-2.md#listconnectors) |
| `ListCoverage` | Lists coverage details for your environment. | [operations-2.md](operations-2.md#listcoverage) |
| `ListCoverageStatistics` | Lists Amazon Inspector coverage statistics for your environment. | [operations-2.md](operations-2.md#listcoveragestatistics) |
| `ListDelegatedAdminAccounts` | Lists information about the Amazon Inspector delegated administrator of your organization. | [operations-2.md](operations-2.md#listdelegatedadminaccounts) |
| `ListFilters` | Lists the filters associated with your account. | [operations-2.md](operations-2.md#listfilters) |
| `ListFindingAggregations` | Lists aggregated finding data for your environment based on specific criteria. | [operations-2.md](operations-2.md#listfindingaggregations) |
| `ListFindings` | Lists findings for your environment. | [operations-2.md](operations-2.md#listfindings) |
| `ListMembers` | List members associated with the Amazon Inspector delegated administrator for your organization. | [operations-2.md](operations-2.md#listmembers) |
| `ListOnDemandScans` | Lists the on-demand scans for a resource. | [operations-2.md](operations-2.md#listondemandscans) |
| `ListTagsForResource` | Lists all tags attached to a given resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListUsageTotals` | Lists the Amazon Inspector usage totals over the last 30 days. | [operations-2.md](operations-2.md#listusagetotals) |
| `ResetEncryptionKey` | Resets an encryption key. | [operations-2.md](operations-2.md#resetencryptionkey) |
| `SearchVulnerabilities` | Lists Amazon Inspector coverage details for a specific vulnerability. | [operations-2.md](operations-2.md#searchvulnerabilities) |
| `SendCisSessionHealth` | Sends a CIS session health. | [operations-2.md](operations-2.md#sendcissessionhealth) |
| `SendCisSessionTelemetry` | Sends a CIS session telemetry. | [operations-2.md](operations-2.md#sendcissessiontelemetry) |
| `StartCisSession` | Starts a CIS session. | [operations-2.md](operations-2.md#startcissession) |
| `StartCodeSecurityScan` | Initiates a code security scan on a specified repository. | [operations-2.md](operations-2.md#startcodesecurityscan) |
| `StartOnDemandScan` | Starts an on-demand scan of the specified resource, such as an Amazon Machine Image (AMI). | [operations-2.md](operations-2.md#startondemandscan) |
| `StopCisSession` | Stops a CIS session. | [operations-2.md](operations-2.md#stopcissession) |
| `TagResource` | Adds tags to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateCisScanConfiguration` | Updates a CIS scan configuration. | [operations-2.md](operations-2.md#updatecisscanconfiguration) |
| `UpdateCodeSecurityIntegration` | Updates an existing code security integration. | [operations-2.md](operations-2.md#updatecodesecurityintegration) |
| `UpdateCodeSecurityScanConfiguration` | Updates an existing code security scan configuration. | [operations-2.md](operations-2.md#updatecodesecurityscanconfiguration) |
| `UpdateConfiguration` | Updates the scan configuration for your Amazon Inspector account. | [operations-2.md](operations-2.md#updateconfiguration) |
| `UpdateConnector` | Updates the description or provider-specific configuration details of an existing connector. | [operations-2.md](operations-2.md#updateconnector) |
| `UpdateConnectorScanConfiguration` | Updates scan configuration settings for resources associated with an Amazon Web Services Config connector. | [operations-2.md](operations-2.md#updateconnectorscanconfiguration) |
| `UpdateEc2DeepInspectionConfiguration` | Activates, deactivates Amazon Inspector deep inspection, or updates custom paths for your account. | [operations-2.md](operations-2.md#updateec2deepinspectionconfiguration) |
| `UpdateEncryptionKey` | Updates an encryption key. | [operations-2.md](operations-2.md#updateencryptionkey) |
| `UpdateFilter` | Specifies the action that is to be applied to the findings that match the filter. | [operations-2.md](operations-2.md#updatefilter) |
| `UpdateOrgEc2DeepInspectionConfiguration` | Updates the Amazon Inspector deep inspection custom paths for your organization. | [operations-2.md](operations-2.md#updateorgec2deepinspectionconfiguration) |
| `UpdateOrganizationConfiguration` | Updates the configurations for your Amazon Inspector organization. | [operations-2.md](operations-2.md#updateorganizationconfiguration) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `inspector2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `inspector2`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `inspector2`. | [shapes-3.md](shapes-3.md) |
