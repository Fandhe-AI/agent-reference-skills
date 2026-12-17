# AWS Well-Architected Tool API (wellarchitected)

| Name | Description | Path |
|---|---|---|
| `AssociateLenses` | Associate a lens to a workload. | [operations-1.md](operations-1.md#associatelenses) |
| `AssociateProfiles` | Associate a profile with a workload. | [operations-1.md](operations-1.md#associateprofiles) |
| `CreateAgentBasicProfile` | Creates a Basic profile for the calling account. | [operations-1.md](operations-1.md#createagentbasicprofile) |
| `CreateAgentContext` | Creates a context associated with an optimization profile. | [operations-1.md](operations-1.md#createagentcontext) |
| `CreateAgentGoal` | Creates an optimization goal associated with a profile. | [operations-1.md](operations-1.md#createagentgoal) |
| `CreateAgentOrganizationalProfile` | Creates an Organizational Profile for use with AWS Organizations integration. | [operations-1.md](operations-1.md#createagentorganizationalprofile) |
| `CreateAgentOrganizationalReport` | Creates an Organizational Report, which is an asynchronously-materialized, point-in-time snapshot of recommendations ... | [operations-1.md](operations-1.md#createagentorganizationalreport) |
| `CreateAgentProfile` | Creates an optimization profile that defines the scope and configuration for generating recommendations. | [operations-1.md](operations-1.md#createagentprofile) |
| `CreateLensShare` | Create a lens share. | [operations-1.md](operations-1.md#createlensshare) |
| `CreateLensVersion` | Create a new lens version. | [operations-1.md](operations-1.md#createlensversion) |
| `CreateMilestone` | Create a milestone for an existing workload. | [operations-1.md](operations-1.md#createmilestone) |
| `CreateProfile` | Create a profile. | [operations-1.md](operations-1.md#createprofile) |
| `CreateProfileShare` | Create a profile share. | [operations-1.md](operations-1.md#createprofileshare) |
| `CreateReviewTemplate` | Create a review template. | [operations-1.md](operations-1.md#createreviewtemplate) |
| `CreateTemplateShare` | Create a review template share. | [operations-1.md](operations-1.md#createtemplateshare) |
| `CreateWorkload` | Create a new workload. | [operations-1.md](operations-1.md#createworkload) |
| `CreateWorkloadShare` | Create a workload share. | [operations-1.md](operations-1.md#createworkloadshare) |
| `DeleteAgentContext` | Deletes a context associated with a profile. | [operations-1.md](operations-1.md#deleteagentcontext) |
| `DeleteAgentGoal` | Deletes an optimization goal from a profile. | [operations-1.md](operations-1.md#deleteagentgoal) |
| `DeleteAgentOrganizationalReport` | Deletes an Organizational Report and its associated artifacts. | [operations-1.md](operations-1.md#deleteagentorganizationalreport) |
| `DeleteAgentProfile` | Deletes an optimization profile and its associated configuration. | [operations-1.md](operations-1.md#deleteagentprofile) |
| `DeleteAgentProfilePolicy` | Removes the resource-based policy from an Agent Profile. | [operations-1.md](operations-1.md#deleteagentprofilepolicy) |
| `DeleteAgentRecommendationPolicy` | Removes the resource-based policy from an individual Agent Recommendation. | [operations-1.md](operations-1.md#deleteagentrecommendationpolicy) |
| `DeleteLens` | Delete an existing lens. | [operations-1.md](operations-1.md#deletelens) |
| `DeleteLensShare` | Delete a lens share. | [operations-1.md](operations-1.md#deletelensshare) |
| `DeleteProfile` | Delete a profile. | [operations-1.md](operations-1.md#deleteprofile) |
| `DeleteProfileShare` | Delete a profile share. | [operations-1.md](operations-1.md#deleteprofileshare) |
| `DeleteReviewTemplate` | Delete a review template. | [operations-1.md](operations-1.md#deletereviewtemplate) |
| `DeleteTemplateShare` | Delete a review template share. | [operations-1.md](operations-1.md#deletetemplateshare) |
| `DeleteWorkload` | Delete an existing workload. | [operations-1.md](operations-1.md#deleteworkload) |
| `DeleteWorkloadShare` | Delete a workload share. | [operations-1.md](operations-1.md#deleteworkloadshare) |
| `DisassociateLenses` | Disassociate a lens from a workload. | [operations-1.md](operations-1.md#disassociatelenses) |
| `DisassociateProfiles` | Disassociate a profile from a workload. | [operations-1.md](operations-1.md#disassociateprofiles) |
| `ExportLens` | Export an existing lens. | [operations-1.md](operations-1.md#exportlens) |
| `GetAgentContext` | Retrieves detailed information about a specific context associated with a profile. | [operations-1.md](operations-1.md#getagentcontext) |
| `GetAgentGoal` | Retrieves detailed information about a specific optimization goal. | [operations-1.md](operations-1.md#getagentgoal) |
| `GetAgentOrganizationalReport` | Retrieves metadata and current state for a single Organizational Report. | [operations-1.md](operations-1.md#getagentorganizationalreport) |
| `GetAgentOrganizationalReportData` | Retrieves the data artifact for a completed Organizational Report as a short-lived presigned S3 URL. | [operations-1.md](operations-1.md#getagentorganizationalreportdata) |
| `GetAgentPreferences` | Returns the caller's complete set of Well-Architected Agent preferences with their current states. | [operations-1.md](operations-1.md#getagentpreferences) |
| `GetAgentProfile` | Retrieves detailed information about an optimization profile, including its configuration and metadata. | [operations-1.md](operations-1.md#getagentprofile) |
| `GetAgentProfilePolicy` | Retrieves the resource-based policy attached to an Agent Profile. | [operations-1.md](operations-1.md#getagentprofilepolicy) |
| `GetAgentRecommendation` | Retrieves detailed information about a specific optimization recommendation, including its impact analysis, content, ... | [operations-1.md](operations-1.md#getagentrecommendation) |
| `GetAgentRecommendationGeneration` | Retrieves information about a recommendation generation process, including its status, progress, and results. | [operations-1.md](operations-1.md#getagentrecommendationgeneration) |
| `GetAgentRecommendationPolicy` | Retrieves the resource-based policy attached to an individual Agent Recommendation. | [operations-1.md](operations-1.md#getagentrecommendationpolicy) |
| `GetAnswer` | Get the answer to a specific question in a workload review. | [operations-1.md](operations-1.md#getanswer) |
| `GetConsolidatedReport` | Get a consolidated report of your workloads. | [operations-1.md](operations-1.md#getconsolidatedreport) |
| `GetGlobalSettings` | Global settings for all workloads. | [operations-1.md](operations-1.md#getglobalsettings) |
| `GetLens` | Get an existing lens. | [operations-1.md](operations-1.md#getlens) |
| `GetLensReview` | Get lens review. | [operations-1.md](operations-1.md#getlensreview) |
| `GetLensReviewReport` | Get lens review report. | [operations-1.md](operations-1.md#getlensreviewreport) |
| `GetLensVersionDifference` | Get lens version differences. | [operations-1.md](operations-1.md#getlensversiondifference) |
| `GetMilestone` | Get a milestone for an existing workload. | [operations-1.md](operations-1.md#getmilestone) |
| `GetProfile` | Get profile information. | [operations-1.md](operations-1.md#getprofile) |
| `GetProfileTemplate` | Get profile template. | [operations-1.md](operations-1.md#getprofiletemplate) |
| `GetReviewTemplate` | Get review template. | [operations-1.md](operations-1.md#getreviewtemplate) |
| `GetReviewTemplateAnswer` | Get review template answer. | [operations-1.md](operations-1.md#getreviewtemplateanswer) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `wellarchitected`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `wellarchitected`. | [shapes-2.md](shapes-2.md) |
