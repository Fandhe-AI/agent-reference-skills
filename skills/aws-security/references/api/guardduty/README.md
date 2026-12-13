# Amazon GuardDuty API (guardduty)

| Name | Description | Path |
|---|---|---|
| `AcceptAdministratorInvitation` | Accepts the invitation to be a member account and get monitored by a GuardDuty administrator account that sent the ... | [operations-1.md](operations-1.md#acceptadministratorinvitation) |
| `AcceptInvitation` | Accepts the invitation to be monitored by a GuardDuty administrator account. | [operations-1.md](operations-1.md#acceptinvitation) |
| `ArchiveFindings` | Archives GuardDuty findings that are specified by the list of finding IDs. | [operations-1.md](operations-1.md#archivefindings) |
| `CreateCustomDetectionRuleAssociation` | Enables a custom detection rule for your account by creating an association. | [operations-1.md](operations-1.md#createcustomdetectionruleassociation) |
| `CreateCustomDetectionRuleOrgConfiguration` | Creates an organization-level configuration that enables a custom detection rule across your organization. | [operations-1.md](operations-1.md#createcustomdetectionruleorgconfiguration) |
| `CreateDetector` | Creates a single GuardDuty detector. | [operations-1.md](operations-1.md#createdetector) |
| `CreateFilter` | Creates a filter using the specified finding criteria. | [operations-1.md](operations-1.md#createfilter) |
| `CreateIPSet` | Creates a new IPSet, which is called a trusted IP list in the console user interface. | [operations-1.md](operations-1.md#createipset) |
| `CreateInvestigation` | This API is currently available as a preview. | [operations-1.md](operations-1.md#createinvestigation) |
| `CreateMalwareProtectionPlan` | Creates a new Malware Protection plan for the protected resource. | [operations-1.md](operations-1.md#createmalwareprotectionplan) |
| `CreateMembers` | Creates member accounts of the current Amazon Web Services account by specifying a list of Amazon Web Services account ... | [operations-1.md](operations-1.md#createmembers) |
| `CreatePublishingDestination` | Creates a publishing destination where you can export your GuardDuty findings. | [operations-1.md](operations-1.md#createpublishingdestination) |
| `CreateSampleFindings` | Generates sample findings of types specified by the list of finding types. | [operations-1.md](operations-1.md#createsamplefindings) |
| `CreateThreatEntitySet` | Creates a new threat entity set. | [operations-1.md](operations-1.md#createthreatentityset) |
| `CreateThreatIntelSet` | Creates a new ThreatIntelSet. | [operations-1.md](operations-1.md#createthreatintelset) |
| `CreateTrustedEntitySet` | Creates a new trusted entity set. | [operations-1.md](operations-1.md#createtrustedentityset) |
| `DeclineInvitations` | Declines invitations sent to the current member account by Amazon Web Services accounts specified by their account IDs. | [operations-1.md](operations-1.md#declineinvitations) |
| `DeleteCustomDetectionRuleAssociation` | Disables a custom detection rule by deleting its association. | [operations-1.md](operations-1.md#deletecustomdetectionruleassociation) |
| `DeleteCustomDetectionRuleOrgConfiguration` | Deletes the organization-level configuration for a custom detection rule. | [operations-1.md](operations-1.md#deletecustomdetectionruleorgconfiguration) |
| `DeleteDetector` | Deletes an Amazon GuardDuty detector that is specified by the detector ID. | [operations-1.md](operations-1.md#deletedetector) |
| `DeleteFilter` | Deletes the filter specified by the filter name. | [operations-1.md](operations-1.md#deletefilter) |
| `DeleteIPSet` | Deletes the IPSet specified by the `ipSetId`. | [operations-1.md](operations-1.md#deleteipset) |
| `DeleteInvitations` | Deletes invitations sent to the current member account by Amazon Web Services accounts specified by their account IDs. | [operations-1.md](operations-1.md#deleteinvitations) |
| `DeleteMalwareProtectionPlan` | Deletes the Malware Protection plan ID associated with the Malware Protection plan resource. | [operations-1.md](operations-1.md#deletemalwareprotectionplan) |
| `DeleteMembers` | Deletes GuardDuty member accounts (to the current GuardDuty administrator account) specified by the account IDs. | [operations-1.md](operations-1.md#deletemembers) |
| `DeletePublishingDestination` | Deletes the publishing definition with the specified `destinationId`. | [operations-1.md](operations-1.md#deletepublishingdestination) |
| `DeleteThreatEntitySet` | Deletes the threat entity set that is associated with the specified `threatEntitySetId`. | [operations-1.md](operations-1.md#deletethreatentityset) |
| `DeleteThreatIntelSet` | Deletes the ThreatIntelSet specified by the ThreatIntelSet ID. | [operations-1.md](operations-1.md#deletethreatintelset) |
| `DeleteTrustedEntitySet` | Deletes the trusted entity set that is associated with the specified `trustedEntitySetId`. | [operations-1.md](operations-1.md#deletetrustedentityset) |
| `DescribeMalwareScans` | Returns a list of malware scans. | [operations-1.md](operations-1.md#describemalwarescans) |
| `DescribeOrganizationConfiguration` | Returns information about the account selected as the delegated administrator for GuardDuty. | [operations-1.md](operations-1.md#describeorganizationconfiguration) |
| `DescribePublishingDestination` | Returns information about the publishing destination specified by the provided `destinationId`. | [operations-1.md](operations-1.md#describepublishingdestination) |
| `DisableOrganizationAdminAccount` | Removes the existing GuardDuty delegated administrator of the organization. | [operations-1.md](operations-1.md#disableorganizationadminaccount) |
| `DisassociateFromAdministratorAccount` | Disassociates the current GuardDuty member account from its administrator account. | [operations-1.md](operations-1.md#disassociatefromadministratoraccount) |
| `DisassociateFromMasterAccount` | Disassociates the current GuardDuty member account from its administrator account. | [operations-1.md](operations-1.md#disassociatefrommasteraccount) |
| `DisassociateMembers` | Disassociates GuardDuty member accounts (from the current administrator account) specified by the account IDs. | [operations-1.md](operations-1.md#disassociatemembers) |
| `EnableOrganizationAdminAccount` | Designates an Amazon Web Services account within the organization as your GuardDuty delegated administrator. | [operations-1.md](operations-1.md#enableorganizationadminaccount) |
| `GetAdministratorAccount` | Provides the details of the GuardDuty administrator account associated with the current GuardDuty member account. | [operations-1.md](operations-1.md#getadministratoraccount) |
| `GetCoverageStatistics` | Retrieves aggregated statistics for your account. | [operations-1.md](operations-1.md#getcoveragestatistics) |
| `GetCustomDetectionRule` | Returns details for a custom detection rule in GuardDuty, including its detection logic. | [operations-1.md](operations-1.md#getcustomdetectionrule) |
| `GetCustomDetectionRuleAssociation` | Returns details for a custom detection rule association. | [operations-1.md](operations-1.md#getcustomdetectionruleassociation) |
| `GetCustomDetectionRuleOrgConfiguration` | Returns the organization-level configuration for a custom detection rule. | [operations-1.md](operations-1.md#getcustomdetectionruleorgconfiguration) |
| `GetDetector` | Retrieves a GuardDuty detector specified by the detectorId. | [operations-1.md](operations-1.md#getdetector) |
| `GetFilter` | Returns the details of the filter specified by the filter name. | [operations-1.md](operations-1.md#getfilter) |
| `GetFindings` | Describes Amazon GuardDuty findings specified by finding IDs. | [operations-1.md](operations-1.md#getfindings) |
| `GetFindingsStatistics` | Lists GuardDuty findings statistics for the specified detector ID. | [operations-1.md](operations-1.md#getfindingsstatistics) |
| `GetIPSet` | Retrieves the IPSet specified by the `ipSetId`. | [operations-1.md](operations-1.md#getipset) |
| `GetInvestigation` | This API is currently available as a preview. | [operations-1.md](operations-1.md#getinvestigation) |
| `GetInvitationsCount` | Returns the count of all GuardDuty membership invitations that were sent to the current member account except the ... | [operations-1.md](operations-1.md#getinvitationscount) |
| `GetMalwareProtectionPlan` | Retrieves the Malware Protection plan details associated with a Malware Protection plan ID. | [operations-1.md](operations-1.md#getmalwareprotectionplan) |
| `GetMalwareScan` | Retrieves the detailed information for a specific malware scan. | [operations-1.md](operations-1.md#getmalwarescan) |
| `GetMalwareScanSettings` | Returns the details of the malware scan settings. | [operations-1.md](operations-1.md#getmalwarescansettings) |
| `GetMasterAccount` | Provides the details for the GuardDuty administrator account associated with the current GuardDuty member account. | [operations-1.md](operations-1.md#getmasteraccount) |
| `GetMemberDetectors` | Describes which data sources are enabled for the member account's detector. | [operations-1.md](operations-1.md#getmemberdetectors) |
| `GetMembers` | Retrieves GuardDuty member accounts (of the current GuardDuty administrator account) specified by the account IDs. | [operations-1.md](operations-1.md#getmembers) |
| `GetOrganizationStatistics` | Retrieves how many active member accounts have each feature enabled within GuardDuty. | [operations-1.md](operations-1.md#getorganizationstatistics) |
| `GetRemainingFreeTrialDays` | Provides the number of days left for each data source used in the free trial period. | [operations-1.md](operations-1.md#getremainingfreetrialdays) |
| `GetThreatEntitySet` | Retrieves the threat entity set associated with the specified `threatEntitySetId`. | [operations-1.md](operations-1.md#getthreatentityset) |
| `GetThreatIntelSet` | Retrieves the ThreatIntelSet that is specified by the ThreatIntelSet ID. | [operations-1.md](operations-1.md#getthreatintelset) |
| `GetTrustedEntitySet` | Retrieves the trusted entity set associated with the specified `trustedEntitySetId`. | [operations-2.md](operations-2.md#gettrustedentityset) |
| `GetUsageStatistics` | Lists Amazon GuardDuty usage statistics over the last 30 days for the specified detector ID. | [operations-2.md](operations-2.md#getusagestatistics) |
| `InviteMembers` | Invites Amazon Web Services accounts to become members of an organization administered by the Amazon Web Services ... | [operations-2.md](operations-2.md#invitemembers) |
| `ListCoverage` | Lists coverage details for your GuardDuty account. | [operations-2.md](operations-2.md#listcoverage) |
| `ListCustomDetectionRuleAssociations` | Returns all custom detection rule associations for your account. | [operations-2.md](operations-2.md#listcustomdetectionruleassociations) |
| `ListCustomDetectionRuleOrgConfigurations` | Returns all organization-level configurations for custom detection rules. | [operations-2.md](operations-2.md#listcustomdetectionruleorgconfigurations) |
| `ListCustomDetectionRules` | Returns all available custom detection rules in GuardDuty. | [operations-2.md](operations-2.md#listcustomdetectionrules) |
| `ListDetectors` | Lists detectorIds of all the existing Amazon GuardDuty detector resources. | [operations-2.md](operations-2.md#listdetectors) |
| `ListFilters` | Returns a paginated list of the current filters. | [operations-2.md](operations-2.md#listfilters) |
| `ListFindings` | Lists GuardDuty findings for the specified detector ID. | [operations-2.md](operations-2.md#listfindings) |
| `ListIPSets` | Lists the IPSets of the GuardDuty service specified by the detector ID. | [operations-2.md](operations-2.md#listipsets) |
| `ListInvestigationRecords` | This API is currently available as a preview. | [operations-2.md](operations-2.md#listinvestigationrecords) |
| `ListInvestigations` | This API is currently available as a preview. | [operations-2.md](operations-2.md#listinvestigations) |
| `ListInvitations` | Lists all GuardDuty membership invitations that were sent to the current Amazon Web Services account. | [operations-2.md](operations-2.md#listinvitations) |
| `ListMalwareProtectionPlans` | Lists the Malware Protection plan IDs associated with the protected resources in your Amazon Web Services account. | [operations-2.md](operations-2.md#listmalwareprotectionplans) |
| `ListMalwareScans` | Returns a list of malware scans. | [operations-2.md](operations-2.md#listmalwarescans) |
| `ListMembers` | Lists details about all member accounts for the current GuardDuty administrator account. | [operations-2.md](operations-2.md#listmembers) |
| `ListOrganizationAdminAccounts` | Lists the accounts designated as GuardDuty delegated administrators. | [operations-2.md](operations-2.md#listorganizationadminaccounts) |
| `ListPublishingDestinations` | Returns a list of publishing destinations associated with the specified `detectorId`. | [operations-2.md](operations-2.md#listpublishingdestinations) |
| `ListTagsForResource` | Lists tags for a resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListThreatEntitySets` | Lists the threat entity sets associated with the specified GuardDuty detector ID. | [operations-2.md](operations-2.md#listthreatentitysets) |
| `ListThreatIntelSets` | Lists the ThreatIntelSets of the GuardDuty service specified by the detector ID. | [operations-2.md](operations-2.md#listthreatintelsets) |
| `ListTrustedEntitySets` | Lists the trusted entity sets associated with the specified GuardDuty detector ID. | [operations-2.md](operations-2.md#listtrustedentitysets) |
| `SendObjectMalwareScan` | Initiates a malware scan for a specific S3 object. | [operations-2.md](operations-2.md#sendobjectmalwarescan) |
| `StartMalwareScan` | Initiates the malware scan. | [operations-2.md](operations-2.md#startmalwarescan) |
| `StartMonitoringMembers` | Turns on GuardDuty monitoring of the specified member accounts. | [operations-2.md](operations-2.md#startmonitoringmembers) |
| `StopMonitoringMembers` | Stops GuardDuty monitoring for the specified member accounts. | [operations-2.md](operations-2.md#stopmonitoringmembers) |
| `TagResource` | Adds tags to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UnarchiveFindings` | Unarchives GuardDuty findings specified by the `findingIds`. | [operations-2.md](operations-2.md#unarchivefindings) |
| `UntagResource` | Removes tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateCustomDetectionRuleAssociation` | Updates the mode of an existing custom detection rule association. | [operations-2.md](operations-2.md#updatecustomdetectionruleassociation) |
| `UpdateCustomDetectionRuleOrgConfiguration` | Updates the organization-level configuration for a custom detection rule, including the mode and include/exclude ... | [operations-2.md](operations-2.md#updatecustomdetectionruleorgconfiguration) |
| `UpdateDetector` | Updates the GuardDuty detector specified by the detector ID. | [operations-2.md](operations-2.md#updatedetector) |
| `UpdateFilter` | Updates the filter specified by the filter name. | [operations-2.md](operations-2.md#updatefilter) |
| `UpdateFindingsFeedback` | Marks the specified GuardDuty findings as useful or not useful. | [operations-2.md](operations-2.md#updatefindingsfeedback) |
| `UpdateIPSet` | Updates the IPSet specified by the IPSet ID. | [operations-2.md](operations-2.md#updateipset) |
| `UpdateMalwareProtectionPlan` | Updates an existing Malware Protection plan resource. | [operations-2.md](operations-2.md#updatemalwareprotectionplan) |
| `UpdateMalwareScanSettings` | Updates the malware scan settings. | [operations-2.md](operations-2.md#updatemalwarescansettings) |
| `UpdateMemberDetectors` | Contains information on member accounts to be updated. | [operations-2.md](operations-2.md#updatememberdetectors) |
| `UpdateOrganizationConfiguration` | Configures the delegated administrator account with the provided values. | [operations-2.md](operations-2.md#updateorganizationconfiguration) |
| `UpdatePublishingDestination` | Updates information about the publishing destination specified by the `destinationId`. | [operations-2.md](operations-2.md#updatepublishingdestination) |
| `UpdateThreatEntitySet` | Updates the threat entity set associated with the specified `threatEntitySetId`. | [operations-2.md](operations-2.md#updatethreatentityset) |
| `UpdateThreatIntelSet` | Updates the ThreatIntelSet specified by the ThreatIntelSet ID. | [operations-2.md](operations-2.md#updatethreatintelset) |
| `UpdateTrustedEntitySet` | Updates the trusted entity set associated with the specified `trustedEntitySetId`. | [operations-2.md](operations-2.md#updatetrustedentityset) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `guardduty`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `guardduty`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `guardduty`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `guardduty`. | [shapes-4.md](shapes-4.md) |
| Data types (shapes-5) | Structures, unions, enums and errors referenced by the operations of `guardduty`. | [shapes-5.md](shapes-5.md) |
