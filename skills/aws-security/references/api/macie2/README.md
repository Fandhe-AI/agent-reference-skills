# Amazon Macie 2 API (macie2)

| Name | Description | Path |
|---|---|---|
| `AcceptInvitation` | Accepts an Amazon Macie membership invitation that was received from a specific account. | [operations-1.md](operations-1.md#acceptinvitation) |
| `BatchGetCustomDataIdentifiers` | Retrieves information about one or more custom data identifiers. | [operations-1.md](operations-1.md#batchgetcustomdataidentifiers) |
| `BatchUpdateAutomatedDiscoveryAccounts` | Changes the status of automated sensitive data discovery for one or more accounts. | [operations-1.md](operations-1.md#batchupdateautomateddiscoveryaccounts) |
| `CreateAllowList` | Creates and defines the settings for an allow list. | [operations-1.md](operations-1.md#createallowlist) |
| `CreateClassificationJob` | Creates and defines the settings for a classification job. | [operations-1.md](operations-1.md#createclassificationjob) |
| `CreateCustomDataIdentifier` | Creates and defines the criteria and other settings for a custom data identifier. | [operations-1.md](operations-1.md#createcustomdataidentifier) |
| `CreateFindingsFilter` | Creates and defines the criteria and other settings for a findings filter. | [operations-1.md](operations-1.md#createfindingsfilter) |
| `CreateInvitations` | Sends an Amazon Macie membership invitation to one or more accounts. | [operations-1.md](operations-1.md#createinvitations) |
| `CreateMember` | Associates an account with an Amazon Macie administrator account. | [operations-1.md](operations-1.md#createmember) |
| `CreateSampleFindings` | Creates sample findings. | [operations-1.md](operations-1.md#createsamplefindings) |
| `DeclineInvitations` | Declines Amazon Macie membership invitations that were received from specific accounts. | [operations-1.md](operations-1.md#declineinvitations) |
| `DeleteAllowList` | Deletes an allow list. | [operations-1.md](operations-1.md#deleteallowlist) |
| `DeleteCustomDataIdentifier` | Soft deletes a custom data identifier. | [operations-1.md](operations-1.md#deletecustomdataidentifier) |
| `DeleteFindingsFilter` | Deletes a findings filter. | [operations-1.md](operations-1.md#deletefindingsfilter) |
| `DeleteInvitations` | Deletes Amazon Macie membership invitations that were received from specific accounts. | [operations-1.md](operations-1.md#deleteinvitations) |
| `DeleteMember` | Deletes the association between an Amazon Macie administrator account and an account. | [operations-1.md](operations-1.md#deletemember) |
| `DescribeBuckets` | Retrieves (queries) statistical data and other information about one or more S3 buckets that Amazon Macie monitors and ... | [operations-1.md](operations-1.md#describebuckets) |
| `DescribeClassificationJob` | Retrieves the status and settings for a classification job. | [operations-1.md](operations-1.md#describeclassificationjob) |
| `DescribeOrganizationConfiguration` | Retrieves the Amazon Macie configuration settings for an organization in Organizations. | [operations-1.md](operations-1.md#describeorganizationconfiguration) |
| `DisableMacie` | Disables Amazon Macie and deletes all settings and resources for a Macie account. | [operations-1.md](operations-1.md#disablemacie) |
| `DisableOrganizationAdminAccount` | Disables an account as the delegated Amazon Macie administrator account for an organization in Organizations. | [operations-1.md](operations-1.md#disableorganizationadminaccount) |
| `DisassociateFromAdministratorAccount` | Disassociates a member account from its Amazon Macie administrator account. | [operations-1.md](operations-1.md#disassociatefromadministratoraccount) |
| `DisassociateFromMasterAccount` | (Deprecated) Disassociates a member account from its Amazon Macie administrator account. | [operations-1.md](operations-1.md#disassociatefrommasteraccount) |
| `DisassociateMember` | Disassociates an Amazon Macie administrator account from a member account. | [operations-1.md](operations-1.md#disassociatemember) |
| `EnableMacie` | Enables Amazon Macie and specifies the configuration settings for a Macie account. | [operations-1.md](operations-1.md#enablemacie) |
| `EnableOrganizationAdminAccount` | Designates an account as the delegated Amazon Macie administrator account for an organization in Organizations. | [operations-1.md](operations-1.md#enableorganizationadminaccount) |
| `GetAdministratorAccount` | Retrieves information about the Amazon Macie administrator account for an account. | [operations-1.md](operations-1.md#getadministratoraccount) |
| `GetAllowList` | Retrieves the settings and status of an allow list. | [operations-1.md](operations-1.md#getallowlist) |
| `GetAutomatedDiscoveryConfiguration` | Retrieves the configuration settings and status of automated sensitive data discovery for an organization or standalone ... | [operations-1.md](operations-1.md#getautomateddiscoveryconfiguration) |
| `GetBucketStatistics` | Retrieves (queries) aggregated statistical data about all the S3 buckets that Amazon Macie monitors and analyzes for an ... | [operations-1.md](operations-1.md#getbucketstatistics) |
| `GetClassificationExportConfiguration` | Retrieves the configuration settings for storing data classification results. | [operations-1.md](operations-1.md#getclassificationexportconfiguration) |
| `GetClassificationScope` | Retrieves the classification scope settings for an account. | [operations-1.md](operations-1.md#getclassificationscope) |
| `GetCustomDataIdentifier` | Retrieves the criteria and other settings for a custom data identifier. | [operations-1.md](operations-1.md#getcustomdataidentifier) |
| `GetFindingStatistics` | Retrieves (queries) aggregated statistical data about findings. | [operations-1.md](operations-1.md#getfindingstatistics) |
| `GetFindings` | Retrieves the details of one or more findings. | [operations-1.md](operations-1.md#getfindings) |
| `GetFindingsFilter` | Retrieves the criteria and other settings for a findings filter. | [operations-1.md](operations-1.md#getfindingsfilter) |
| `GetFindingsPublicationConfiguration` | Retrieves the configuration settings for publishing findings to Security Hub. | [operations-1.md](operations-1.md#getfindingspublicationconfiguration) |
| `GetInvitationsCount` | Retrieves the count of Amazon Macie membership invitations that were received by an account. | [operations-1.md](operations-1.md#getinvitationscount) |
| `GetMacieSession` | Retrieves the status and configuration settings for an Amazon Macie account. | [operations-1.md](operations-1.md#getmaciesession) |
| `GetMasterAccount` | (Deprecated) Retrieves information about the Amazon Macie administrator account for an account. | [operations-1.md](operations-1.md#getmasteraccount) |
| `GetMember` | Retrieves information about an account that's associated with an Amazon Macie administrator account. | [operations-1.md](operations-1.md#getmember) |
| `GetResourceProfile` | Retrieves (queries) sensitive data discovery statistics and the sensitivity score for an S3 bucket. | [operations-1.md](operations-1.md#getresourceprofile) |
| `GetRevealConfiguration` | Retrieves the status and configuration settings for retrieving occurrences of sensitive data reported by findings. | [operations-1.md](operations-1.md#getrevealconfiguration) |
| `GetSensitiveDataOccurrences` | Retrieves occurrences of sensitive data reported by a finding. | [operations-1.md](operations-1.md#getsensitivedataoccurrences) |
| `GetSensitiveDataOccurrencesAvailability` | Checks whether occurrences of sensitive data can be retrieved for a finding. | [operations-1.md](operations-1.md#getsensitivedataoccurrencesavailability) |
| `GetSensitivityInspectionTemplate` | Retrieves the settings for the sensitivity inspection template for an account. | [operations-1.md](operations-1.md#getsensitivityinspectiontemplate) |
| `GetUsageStatistics` | Retrieves (queries) quotas and aggregated usage data for one or more accounts. | [operations-1.md](operations-1.md#getusagestatistics) |
| `GetUsageTotals` | Retrieves (queries) aggregated usage data for an account. | [operations-1.md](operations-1.md#getusagetotals) |
| `ListAllowLists` | Retrieves a subset of information about all the allow lists for an account. | [operations-1.md](operations-1.md#listallowlists) |
| `ListAutomatedDiscoveryAccounts` | Retrieves the status of automated sensitive data discovery for one or more accounts. | [operations-1.md](operations-1.md#listautomateddiscoveryaccounts) |
| `ListClassificationJobs` | Retrieves a subset of information about one or more classification jobs. | [operations-1.md](operations-1.md#listclassificationjobs) |
| `ListClassificationScopes` | Retrieves a subset of information about the classification scope for an account. | [operations-1.md](operations-1.md#listclassificationscopes) |
| `ListCustomDataIdentifiers` | Retrieves a subset of information about the custom data identifiers for an account. | [operations-1.md](operations-1.md#listcustomdataidentifiers) |
| `ListFindings` | Retrieves a subset of information about one or more findings. | [operations-1.md](operations-1.md#listfindings) |
| `ListFindingsFilters` | Retrieves a subset of information about all the findings filters for an account. | [operations-1.md](operations-1.md#listfindingsfilters) |
| `ListInvitations` | Retrieves information about Amazon Macie membership invitations that were received by an account. | [operations-1.md](operations-1.md#listinvitations) |
| `ListManagedDataIdentifiers` | Retrieves information about all the managed data identifiers that Amazon Macie currently provides. | [operations-1.md](operations-1.md#listmanageddataidentifiers) |
| `ListMembers` | Retrieves information about the accounts that are associated with an Amazon Macie administrator account. | [operations-1.md](operations-1.md#listmembers) |
| `ListOrganizationAdminAccounts` | Retrieves information about the delegated Amazon Macie administrator account for an organization in Organizations. | [operations-1.md](operations-1.md#listorganizationadminaccounts) |
| `ListResourceProfileArtifacts` | Retrieves information about objects that Amazon Macie selected from an S3 bucket for automated sensitive data discovery. | [operations-1.md](operations-1.md#listresourceprofileartifacts) |
| `ListResourceProfileDetections` | Retrieves information about the types and amount of sensitive data that Amazon Macie found in an S3 bucket. | [operations-2.md](operations-2.md#listresourceprofiledetections) |
| `ListSensitivityInspectionTemplates` | Retrieves a subset of information about the sensitivity inspection template for an account. | [operations-2.md](operations-2.md#listsensitivityinspectiontemplates) |
| `ListTagsForResource` | Retrieves the tags (keys and values) that are associated with an Amazon Macie resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `PutClassificationExportConfiguration` | Adds or updates the configuration settings for storing data classification results. | [operations-2.md](operations-2.md#putclassificationexportconfiguration) |
| `PutFindingsPublicationConfiguration` | Updates the configuration settings for publishing findings to Security Hub. | [operations-2.md](operations-2.md#putfindingspublicationconfiguration) |
| `SearchResources` | Retrieves (queries) statistical data and other information about Amazon Web Services resources that Amazon Macie ... | [operations-2.md](operations-2.md#searchresources) |
| `TagResource` | Adds or updates one or more tags (keys and values) that are associated with an Amazon Macie resource. | [operations-2.md](operations-2.md#tagresource) |
| `TestCustomDataIdentifier` | Tests criteria for a custom data identifier. | [operations-2.md](operations-2.md#testcustomdataidentifier) |
| `UntagResource` | Removes one or more tags (keys and values) from an Amazon Macie resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAllowList` | Updates the settings for an allow list. | [operations-2.md](operations-2.md#updateallowlist) |
| `UpdateAutomatedDiscoveryConfiguration` | Changes the configuration settings and status of automated sensitive data discovery for an organization or standalone ... | [operations-2.md](operations-2.md#updateautomateddiscoveryconfiguration) |
| `UpdateClassificationJob` | Changes the status of a classification job. | [operations-2.md](operations-2.md#updateclassificationjob) |
| `UpdateClassificationScope` | Updates the classification scope settings for an account. | [operations-2.md](operations-2.md#updateclassificationscope) |
| `UpdateFindingsFilter` | Updates the criteria and other settings for a findings filter. | [operations-2.md](operations-2.md#updatefindingsfilter) |
| `UpdateMacieSession` | Suspends or re-enables Amazon Macie, or updates the configuration settings for a Macie account. | [operations-2.md](operations-2.md#updatemaciesession) |
| `UpdateMemberSession` | Enables an Amazon Macie administrator to suspend or re-enable Macie for a member account. | [operations-2.md](operations-2.md#updatemembersession) |
| `UpdateOrganizationConfiguration` | Updates the Amazon Macie configuration settings for an organization in Organizations. | [operations-2.md](operations-2.md#updateorganizationconfiguration) |
| `UpdateResourceProfile` | Updates the sensitivity score for an S3 bucket. | [operations-2.md](operations-2.md#updateresourceprofile) |
| `UpdateResourceProfileDetections` | Updates the sensitivity scoring settings for an S3 bucket. | [operations-2.md](operations-2.md#updateresourceprofiledetections) |
| `UpdateRevealConfiguration` | Updates the status and configuration settings for retrieving occurrences of sensitive data reported by findings. | [operations-2.md](operations-2.md#updaterevealconfiguration) |
| `UpdateSensitivityInspectionTemplate` | Updates the settings for the sensitivity inspection template for an account. | [operations-2.md](operations-2.md#updatesensitivityinspectiontemplate) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `macie2`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `macie2`. | [shapes-2.md](shapes-2.md) |
