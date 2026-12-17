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
| `GetReviewTemplateLensReview` | Get a lens review associated with a review template. | [operations-2.md](operations-2.md#getreviewtemplatelensreview) |
| `GetWorkload` | Get an existing workload. | [operations-2.md](operations-2.md#getworkload) |
| `ImportLens` | Import a new custom lens or update an existing custom lens. | [operations-2.md](operations-2.md#importlens) |
| `ListAgentContexts` | Lists contexts associated with a profile. | [operations-2.md](operations-2.md#listagentcontexts) |
| `ListAgentGoals` | Lists optimization goals associated with a specified profile. | [operations-2.md](operations-2.md#listagentgoals) |
| `ListAgentOrganizationalReports` | Lists Organizational Reports owned by the caller's account within the caller's AWS Organization, ordered by most ... | [operations-2.md](operations-2.md#listagentorganizationalreports) |
| `ListAgentProfiles` | Lists optimization profiles in your account. | [operations-2.md](operations-2.md#listagentprofiles) |
| `ListAgentRecommendationGenerations` | Lists recommendation generation processes for a specified profile. | [operations-2.md](operations-2.md#listagentrecommendationgenerations) |
| `ListAgentRecommendationItems` | Lists recommendation items for a specific recommendation. | [operations-2.md](operations-2.md#listagentrecommendationitems) |
| `ListAgentRecommendations` | Lists active optimization recommendations for a specified profile with optional filtering by state. | [operations-2.md](operations-2.md#listagentrecommendations) |
| `ListAnswers` | List of answers for a particular workload and lens. | [operations-2.md](operations-2.md#listanswers) |
| `ListCheckDetails` | List of Trusted Advisor check details by account related to the workload. | [operations-2.md](operations-2.md#listcheckdetails) |
| `ListCheckSummaries` | List of Trusted Advisor checks summarized for all accounts related to the workload. | [operations-2.md](operations-2.md#listchecksummaries) |
| `ListLensReviewImprovements` | List the improvements of a particular lens review. | [operations-2.md](operations-2.md#listlensreviewimprovements) |
| `ListLensReviews` | List lens reviews for a particular workload. | [operations-2.md](operations-2.md#listlensreviews) |
| `ListLensShares` | List the lens shares associated with the lens. | [operations-2.md](operations-2.md#listlensshares) |
| `ListLenses` | List the available lenses. | [operations-2.md](operations-2.md#listlenses) |
| `ListMilestones` | List all milestones for an existing workload. | [operations-2.md](operations-2.md#listmilestones) |
| `ListNotifications` | List lens notifications. | [operations-2.md](operations-2.md#listnotifications) |
| `ListProfileNotifications` | List profile notifications. | [operations-2.md](operations-2.md#listprofilenotifications) |
| `ListProfileShares` | List profile shares. | [operations-2.md](operations-2.md#listprofileshares) |
| `ListProfiles` | List profiles. | [operations-2.md](operations-2.md#listprofiles) |
| `ListReviewTemplateAnswers` | List the answers of a review template. | [operations-2.md](operations-2.md#listreviewtemplateanswers) |
| `ListReviewTemplates` | List review templates. | [operations-2.md](operations-2.md#listreviewtemplates) |
| `ListShareInvitations` | List the share invitations. | [operations-2.md](operations-2.md#listshareinvitations) |
| `ListTagsForResource` | List the tags for a resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTemplateShares` | List review template shares. | [operations-2.md](operations-2.md#listtemplateshares) |
| `ListWorkloadShares` | List the workload shares associated with the workload. | [operations-2.md](operations-2.md#listworkloadshares) |
| `ListWorkloads` | Paginated list of workloads. | [operations-2.md](operations-2.md#listworkloads) |
| `PutAgentPreferences` | Creates or replaces the caller's Well-Architected Agent preferences. | [operations-2.md](operations-2.md#putagentpreferences) |
| `PutAgentProfilePolicy` | Attaches or replaces a resource-based policy on an Agent Profile. | [operations-2.md](operations-2.md#putagentprofilepolicy) |
| `PutAgentRecommendationFeedback` | Submits user feedback on a recommendation to help improve future optimization suggestions and track implementation ... | [operations-2.md](operations-2.md#putagentrecommendationfeedback) |
| `PutAgentRecommendationPolicy` | Attaches or replaces a resource-based policy on an individual Agent Recommendation. | [operations-2.md](operations-2.md#putagentrecommendationpolicy) |
| `SendAgentOrganizationalReportDataToS3` | Writes the data artifact for a completed Organizational Report directly into a caller-owned S3 bucket. | [operations-2.md](operations-2.md#sendagentorganizationalreportdatatos3) |
| `StartAgentRecommendationGeneration` | Starts a recommendation generation process for the specified agent profile. | [operations-2.md](operations-2.md#startagentrecommendationgeneration) |
| `TagResource` | Adds one or more tags to the specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Deletes specified tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAgentContext` | Updates an existing context associated with a profile. | [operations-2.md](operations-2.md#updateagentcontext) |
| `UpdateAgentGoal` | Updates the pillars and title of an existing goal associated with a profile. | [operations-2.md](operations-2.md#updateagentgoal) |
| `UpdateAgentOrganizationalProfile` | Updates an Organizational Profile. | [operations-2.md](operations-2.md#updateagentorganizationalprofile) |
| `UpdateAgentProfile` | Updates an existing optimization profile's configuration, including its pillars, execution role, and aggregation ... | [operations-2.md](operations-2.md#updateagentprofile) |
| `UpdateAgentRecommendationStatus` | Updates the status of a recommendation to track its progress through the implementation lifecycle. | [operations-2.md](operations-2.md#updateagentrecommendationstatus) |
| `UpdateAnswer` | Update the answer to a specific question in a workload review. | [operations-2.md](operations-2.md#updateanswer) |
| `UpdateGlobalSettings` | Update whether the Amazon Web Services account is opted into organization sharing and discovery integration features. | [operations-2.md](operations-2.md#updateglobalsettings) |
| `UpdateIntegration` | Update integration features. | [operations-2.md](operations-2.md#updateintegration) |
| `UpdateLensReview` | Update lens review for a particular workload. | [operations-2.md](operations-2.md#updatelensreview) |
| `UpdateProfile` | Update a profile. | [operations-2.md](operations-2.md#updateprofile) |
| `UpdateReviewTemplate` | Update a review template. | [operations-2.md](operations-2.md#updatereviewtemplate) |
| `UpdateReviewTemplateAnswer` | Update a review template answer. | [operations-2.md](operations-2.md#updatereviewtemplateanswer) |
| `UpdateReviewTemplateLensReview` | Update a lens review associated with a review template. | [operations-2.md](operations-2.md#updatereviewtemplatelensreview) |
| `UpdateShareInvitation` | Update a workload or custom lens share invitation. | [operations-2.md](operations-2.md#updateshareinvitation) |
| `UpdateWorkload` | Update an existing workload. | [operations-2.md](operations-2.md#updateworkload) |
| `UpdateWorkloadShare` | Update a workload share. | [operations-2.md](operations-2.md#updateworkloadshare) |
| `UpgradeLensReview` | Upgrade lens review for a particular workload. | [operations-3.md](operations-3.md#upgradelensreview) |
| `UpgradeProfileVersion` | Upgrade a profile. | [operations-3.md](operations-3.md#upgradeprofileversion) |
| `UpgradeReviewTemplateLensReview` | Upgrade the lens review of a review template. | [operations-3.md](operations-3.md#upgradereviewtemplatelensreview) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `wellarchitected`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `wellarchitected`. | [shapes-2.md](shapes-2.md) |
