# Amazon GuardDuty API (guardduty)

| Name | Description | Path |
|---|---|---|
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
