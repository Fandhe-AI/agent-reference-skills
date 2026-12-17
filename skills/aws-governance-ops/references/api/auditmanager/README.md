# AWS Audit Manager API (auditmanager)

| Name | Description | Path |
|---|---|---|
| `AssociateAssessmentReportEvidenceFolder` | Associates an evidence folder to an assessment report in an Audit Manager assessment. | [operations-1.md](operations-1.md#associateassessmentreportevidencefolder) |
| `BatchAssociateAssessmentReportEvidence` | Associates a list of evidence to an assessment report in an Audit Manager assessment. | [operations-1.md](operations-1.md#batchassociateassessmentreportevidence) |
| `BatchCreateDelegationByAssessment` | Creates a batch of delegations for an assessment in Audit Manager. | [operations-1.md](operations-1.md#batchcreatedelegationbyassessment) |
| `BatchDeleteDelegationByAssessment` | Deletes a batch of delegations for an assessment in Audit Manager. | [operations-1.md](operations-1.md#batchdeletedelegationbyassessment) |
| `BatchDisassociateAssessmentReportEvidence` | Disassociates a list of evidence from an assessment report in Audit Manager. | [operations-1.md](operations-1.md#batchdisassociateassessmentreportevidence) |
| `BatchImportEvidenceToAssessmentControl` | Adds one or more pieces of evidence to a control in an Audit Manager assessment. | [operations-1.md](operations-1.md#batchimportevidencetoassessmentcontrol) |
| `CreateAssessment` | Creates an assessment in Audit Manager. | [operations-1.md](operations-1.md#createassessment) |
| `CreateAssessmentFramework` | Creates a custom framework in Audit Manager. | [operations-1.md](operations-1.md#createassessmentframework) |
| `CreateAssessmentReport` | Creates an assessment report for the specified assessment. | [operations-1.md](operations-1.md#createassessmentreport) |
| `CreateControl` | Creates a new custom control in Audit Manager. | [operations-1.md](operations-1.md#createcontrol) |
| `DeleteAssessment` | Deletes an assessment in Audit Manager. | [operations-1.md](operations-1.md#deleteassessment) |
| `DeleteAssessmentFramework` | Deletes a custom framework in Audit Manager. | [operations-1.md](operations-1.md#deleteassessmentframework) |
| `DeleteAssessmentFrameworkShare` | Deletes a share request for a custom framework in Audit Manager. | [operations-1.md](operations-1.md#deleteassessmentframeworkshare) |
| `DeleteAssessmentReport` | Deletes an assessment report in Audit Manager. | [operations-1.md](operations-1.md#deleteassessmentreport) |
| `DeleteControl` | Deletes a custom control in Audit Manager. | [operations-1.md](operations-1.md#deletecontrol) |
| `DeregisterAccount` | Deregisters an account in Audit Manager. | [operations-1.md](operations-1.md#deregisteraccount) |
| `DeregisterOrganizationAdminAccount` | Removes the specified Amazon Web Services account as a delegated administrator for Audit Manager. | [operations-1.md](operations-1.md#deregisterorganizationadminaccount) |
| `DisassociateAssessmentReportEvidenceFolder` | Disassociates an evidence folder from the specified assessment report in Audit Manager. | [operations-1.md](operations-1.md#disassociateassessmentreportevidencefolder) |
| `GetAccountStatus` | Gets the registration status of an account in Audit Manager. | [operations-1.md](operations-1.md#getaccountstatus) |
| `GetAssessment` | Gets information about a specified assessment. | [operations-1.md](operations-1.md#getassessment) |
| `GetAssessmentFramework` | Gets information about a specified framework. | [operations-1.md](operations-1.md#getassessmentframework) |
| `GetAssessmentReportUrl` | Gets the URL of an assessment report in Audit Manager. | [operations-1.md](operations-1.md#getassessmentreporturl) |
| `GetChangeLogs` | Gets a list of changelogs from Audit Manager. | [operations-1.md](operations-1.md#getchangelogs) |
| `GetControl` | Gets information about a specified control. | [operations-1.md](operations-1.md#getcontrol) |
| `GetDelegations` | Gets a list of delegations from an audit owner to a delegate. | [operations-1.md](operations-1.md#getdelegations) |
| `GetEvidence` | Gets information about a specified evidence item. | [operations-1.md](operations-1.md#getevidence) |
| `GetEvidenceByEvidenceFolder` | Gets all evidence from a specified evidence folder in Audit Manager. | [operations-1.md](operations-1.md#getevidencebyevidencefolder) |
| `GetEvidenceFileUploadUrl` | Creates a presigned Amazon S3 URL that can be used to upload a file as manual evidence. | [operations-1.md](operations-1.md#getevidencefileuploadurl) |
| `GetEvidenceFolder` | Gets an evidence folder from a specified assessment in Audit Manager. | [operations-1.md](operations-1.md#getevidencefolder) |
| `GetEvidenceFoldersByAssessment` | Gets the evidence folders from a specified assessment in Audit Manager. | [operations-1.md](operations-1.md#getevidencefoldersbyassessment) |
| `GetEvidenceFoldersByAssessmentControl` | Gets a list of evidence folders that are associated with a specified control in an Audit Manager assessment. | [operations-1.md](operations-1.md#getevidencefoldersbyassessmentcontrol) |
| `GetInsights` | Gets the latest analytics data for all your current active assessments. | [operations-1.md](operations-1.md#getinsights) |
| `GetInsightsByAssessment` | Gets the latest analytics data for a specific active assessment. | [operations-1.md](operations-1.md#getinsightsbyassessment) |
| `GetOrganizationAdminAccount` | Gets the name of the delegated Amazon Web Services administrator account for a specified organization. | [operations-1.md](operations-1.md#getorganizationadminaccount) |
| `GetServicesInScope` | Gets a list of the Amazon Web Services services from which Audit Manager can collect evidence. | [operations-1.md](operations-1.md#getservicesinscope) |
| `GetSettings` | Gets the settings for a specified Amazon Web Services account. | [operations-1.md](operations-1.md#getsettings) |
| `ListAssessmentControlInsightsByControlDomain` | Lists the latest analytics data for controls within a specific control domain and a specific active assessment. | [operations-1.md](operations-1.md#listassessmentcontrolinsightsbycontroldomain) |
| `ListAssessmentFrameworkShareRequests` | Returns a list of sent or received share requests for custom frameworks in Audit Manager. | [operations-1.md](operations-1.md#listassessmentframeworksharerequests) |
| `ListAssessmentFrameworks` | Returns a list of the frameworks that are available in the Audit Manager framework library. | [operations-1.md](operations-1.md#listassessmentframeworks) |
| `ListAssessmentReports` | Returns a list of assessment reports created in Audit Manager. | [operations-1.md](operations-1.md#listassessmentreports) |
| `ListAssessments` | Returns a list of current and past assessments from Audit Manager. | [operations-1.md](operations-1.md#listassessments) |
| `ListControlDomainInsights` | Lists the latest analytics data for control domains across all of your active assessments. | [operations-1.md](operations-1.md#listcontroldomaininsights) |
| `ListControlDomainInsightsByAssessment` | Lists analytics data for control domains within a specified active assessment. | [operations-1.md](operations-1.md#listcontroldomaininsightsbyassessment) |
| `ListControlInsightsByControlDomain` | Lists the latest analytics data for controls within a specific control domain across all active assessments. | [operations-1.md](operations-1.md#listcontrolinsightsbycontroldomain) |
| `ListControls` | Returns a list of controls from Audit Manager. | [operations-1.md](operations-1.md#listcontrols) |
| `ListKeywordsForDataSource` | Returns a list of keywords that are pre-mapped to the specified control data source. | [operations-1.md](operations-1.md#listkeywordsfordatasource) |
| `ListNotifications` | Returns a list of all Audit Manager notifications. | [operations-1.md](operations-1.md#listnotifications) |
| `ListTagsForResource` | Returns a list of tags for the specified resource in Audit Manager. | [operations-1.md](operations-1.md#listtagsforresource) |
| `RegisterAccount` | Enables Audit Manager for the specified Amazon Web Services account. | [operations-1.md](operations-1.md#registeraccount) |
| `RegisterOrganizationAdminAccount` | Enables an Amazon Web Services account within the organization as the delegated administrator for Audit Manager. | [operations-1.md](operations-1.md#registerorganizationadminaccount) |
| `StartAssessmentFrameworkShare` | Creates a share request for a custom framework in Audit Manager. | [operations-1.md](operations-1.md#startassessmentframeworkshare) |
| `TagResource` | Tags the specified resource in Audit Manager. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a tag from a resource in Audit Manager. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateAssessment` | Edits an Audit Manager assessment. | [operations-1.md](operations-1.md#updateassessment) |
| `UpdateAssessmentControl` | Updates a control within an assessment in Audit Manager. | [operations-1.md](operations-1.md#updateassessmentcontrol) |
| `UpdateAssessmentControlSetStatus` | Updates the status of a control set in an Audit Manager assessment. | [operations-1.md](operations-1.md#updateassessmentcontrolsetstatus) |
| `UpdateAssessmentFramework` | Updates a custom framework in Audit Manager. | [operations-1.md](operations-1.md#updateassessmentframework) |
| `UpdateAssessmentFrameworkShare` | Updates a share request for a custom framework in Audit Manager. | [operations-1.md](operations-1.md#updateassessmentframeworkshare) |
| `UpdateAssessmentStatus` | Updates the status of an assessment in Audit Manager. | [operations-1.md](operations-1.md#updateassessmentstatus) |
| `UpdateControl` | Updates a custom control in Audit Manager. | [operations-1.md](operations-1.md#updatecontrol) |
| `UpdateSettings` | Updates Audit Manager settings for the current account. | [operations-2.md](operations-2.md#updatesettings) |
| `ValidateAssessmentReportIntegrity` | Validates the integrity of an assessment report in Audit Manager. | [operations-2.md](operations-2.md#validateassessmentreportintegrity) |
| Data types | Structures, unions, enums and errors referenced by the operations of `auditmanager`. | [shapes-1.md](shapes-1.md) |
