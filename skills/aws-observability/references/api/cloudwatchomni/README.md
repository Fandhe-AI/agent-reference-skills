# CloudWatch Omni API (cloudwatchomni)

| Name | Description | Path |
|---|---|---|
| `BatchGetOmniSloReport` | Returns the current measurements of up to 50 SLOs in one space: state, attainment, error budget consumed, burn rate ... | [operations-1.md](operations-1.md#batchgetomnisloreport) |
| `CompleteExperimentRun` | Completes a run that is reported from the caller's code. | [operations-1.md](operations-1.md#completeexperimentrun) |
| `CreateAccessGrant` | Creates an AccessGrant that authorizes a principal to perform a set of actions on resources in a space. | [operations-1.md](operations-1.md#createaccessgrant) |
| `CreateAccessProfile` | Creates an access profile in a space. | [operations-1.md](operations-1.md#createaccessprofile) |
| `CreateAlert` | Creates a new alert within a space. | [operations-1.md](operations-1.md#createalert) |
| `CreateDomain` | Creates a domain with identity provider configuration. | [operations-1.md](operations-1.md#createdomain) |
| `CreateDomainAccessGrantForOrganization` | Creates an AccessGrant that authorizes a principal to administer an organization domain. | [operations-1.md](operations-1.md#createdomainaccessgrantfororganization) |
| `CreateDomainForOrganization` | Creates an organization-scoped domain for the caller's AWS Organization. | [operations-1.md](operations-1.md#createdomainfororganization) |
| `CreateExperiment` | Creates an experiment. | [operations-1.md](operations-1.md#createexperiment) |
| `CreateIntegration` | Creates an integration with a third-party provider. | [operations-1.md](operations-1.md#createintegration) |
| `CreateLookup` | Creates a lookup table from CSV content. | [operations-1.md](operations-1.md#createlookup) |
| `CreateOmniDashboard` | Creates a new dashboard within a space. | [operations-1.md](operations-1.md#createomnidashboard) |
| `CreateOmniSlo` | Creates a service level objective (SLO) within a space. | [operations-1.md](operations-1.md#createomnislo) |
| `CreateOneTimeDeepLinkCode` | Generates a one-time code for deep-link authentication. | [operations-1.md](operations-1.md#createonetimedeeplinkcode) |
| `CreateProvisioningRolesForOrganization` | Creates the IAM roles that an organization member account needs before a space can be set up in it: the provisioning ... | [operations-1.md](operations-1.md#createprovisioningrolesfororganization) |
| `CreateSpace` | Creates a space in a domain. | [operations-1.md](operations-1.md#createspace) |
| `CreateView` | Creates a new SQL view. | [operations-1.md](operations-1.md#createview) |
| `DeleteAccessGrant` | Removes an existing AccessGrant, revoking the access it granted. | [operations-1.md](operations-1.md#deleteaccessgrant) |
| `DeleteAccessProfile` | Removes an access profile. | [operations-1.md](operations-1.md#deleteaccessprofile) |
| `DeleteAlert` | Deletes an alert by its identifier. | [operations-1.md](operations-1.md#deletealert) |
| `DeleteDomain` | Removes a domain and all of its resources. | [operations-1.md](operations-1.md#deletedomain) |
| `DeleteDomainAccessGrantForOrganization` | Removes an existing organization access grant, revoking the access it granted. | [operations-1.md](operations-1.md#deletedomainaccessgrantfororganization) |
| `DeleteDomainForOrganization` | Removes an organization domain and all of its resources. | [operations-1.md](operations-1.md#deletedomainfororganization) |
| `DeleteExperiment` | Deletes an experiment and its runs. | [operations-1.md](operations-1.md#deleteexperiment) |
| `DeleteExperimentRun` | Deletes a run that has ended. | [operations-1.md](operations-1.md#deleteexperimentrun) |
| `DeleteIntegration` | Deletes an integration. | [operations-1.md](operations-1.md#deleteintegration) |
| `DeleteLookup` | Deletes the specified lookup table. | [operations-1.md](operations-1.md#deletelookup) |
| `DeleteOmniDashboard` | Removes a dashboard from a space. | [operations-1.md](operations-1.md#deleteomnidashboard) |
| `DeleteOmniSlo` | Deletes an SLO by its identifier and stops its evaluation. | [operations-1.md](operations-1.md#deleteomnislo) |
| `DeleteSpace` | Removes a space and all of its resources. | [operations-1.md](operations-1.md#deletespace) |
| `DeleteView` | Deletes the specified view. | [operations-2.md](operations-2.md#deleteview) |
| `GetAccessGrant` | Retrieves the full detail of a single AccessGrant by ID. | [operations-2.md](operations-2.md#getaccessgrant) |
| `GetAccessProfile` | Retrieves an access profile by ID. | [operations-2.md](operations-2.md#getaccessprofile) |
| `GetAlert` | Retrieves a single alert by its identifier. | [operations-2.md](operations-2.md#getalert) |
| `GetContextGraph` | Queries the context graph with filtering, traversal, and pagination support. | [operations-2.md](operations-2.md#getcontextgraph) |
| `GetDomain` | Retrieves the details of a domain by ID. | [operations-2.md](operations-2.md#getdomain) |
| `GetDomainAccessGrantForOrganization` | Retrieves the full detail of a single organization access grant by ID. | [operations-2.md](operations-2.md#getdomainaccessgrantfororganization) |
| `GetDomainForOrganization` | Retrieves the details of an organization domain by ID. | [operations-2.md](operations-2.md#getdomainfororganization) |
| `GetExperiment` | Retrieves the details of an experiment by ID. | [operations-2.md](operations-2.md#getexperiment) |
| `GetExperimentRun` | Retrieves the details of a run. | [operations-2.md](operations-2.md#getexperimentrun) |
| `GetIntegration` | Returns the details of a single integration, identified by its identifier, Amazon Resource Name, or name. | [operations-2.md](operations-2.md#getintegration) |
| `GetIntelligenceConfiguration` | Retrieves the intelligence configuration for the calling account in the current Region. | [operations-2.md](operations-2.md#getintelligenceconfiguration) |
| `GetLookup` | Returns the metadata of the specified lookup table. | [operations-2.md](operations-2.md#getlookup) |
| `GetLookupData` | Returns the content of the specified lookup table as CSV. | [operations-2.md](operations-2.md#getlookupdata) |
| `GetOmniDashboard` | Retrieves a dashboard by ID within a space. | [operations-2.md](operations-2.md#getomnidashboard) |
| `GetOmniSlo` | Retrieves a single service level objective (SLO) by its identifier, including its definition and its current state. | [operations-2.md](operations-2.md#getomnislo) |
| `GetSpace` | Retrieves the details of a space by ID. | [operations-2.md](operations-2.md#getspace) |
| `GetSpaceCredentialsForOrganization` | Returns temporary credentials for a space in an organization member account. | [operations-2.md](operations-2.md#getspacecredentialsfororganization) |
| `GetSpaceDataAccess` | Returns temporary credentials for working with data in a space, limited to the actions you request. | [operations-2.md](operations-2.md#getspacedataaccess) |
| `GetTelemetryQueryResults` | Returns the results for the specified query. | [operations-2.md](operations-2.md#gettelemetryqueryresults) |
| `GetView` | Returns the definition and metadata of the specified view. | [operations-2.md](operations-2.md#getview) |
| `ListAccessGrants` | Returns AccessGrants, with optional filtering by domain, space, principal, or permission. | [operations-2.md](operations-2.md#listaccessgrants) |
| `ListAccessProfiles` | Returns the access profiles in a space. | [operations-2.md](operations-2.md#listaccessprofiles) |
| `ListAlerts` | Lists alerts within a space, optionally filtered by exact name(s), a single name prefix, or exact alertId(s), with ... | [operations-3.md](operations-3.md#listalerts) |
| `ListAnomalies` | This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. | [operations-3.md](operations-3.md#listanomalies) |
| `ListDomainAccessGrantsForOrganization` | Returns organization-level domain access grants, with optional filtering by domain, principal, or permission. | [operations-3.md](operations-3.md#listdomainaccessgrantsfororganization) |
| `ListDomains` | Returns the caller's domains: the account-scoped domain and the organization-scoped domain, if either exists. | [operations-3.md](operations-3.md#listdomains) |
| `ListExperimentRuns` | Lists the runs of an experiment. | [operations-3.md](operations-3.md#listexperimentruns) |
| `ListExperiments` | Lists the experiments in the caller's account. | [operations-3.md](operations-3.md#listexperiments) |
| `ListIntegrations` | Lists the integrations in the account, optionally filtered by type, status, or name. | [operations-3.md](operations-3.md#listintegrations) |
| `ListLookups` | Lists the lookup tables in the caller's account and Region. | [operations-3.md](operations-3.md#listlookups) |
| `ListObservations` | This operation is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. | [operations-3.md](operations-3.md#listobservations) |
| `ListOmniDashboards` | Returns the dashboards in a space, optionally filtered by name prefix. | [operations-3.md](operations-3.md#listomnidashboards) |
| `ListOmniSlos` | Lists the SLOs in a space, with their current state, optionally filtered and sorted, with pagination. | [operations-3.md](operations-3.md#listomnislos) |
| `ListSpaces` | Returns the spaces in the account, optionally filtered by domain. | [operations-3.md](operations-3.md#listspaces) |
| `ListSpacesForOrganization` | Returns the spaces across all member accounts in the organization. | [operations-3.md](operations-3.md#listspacesfororganization) |
| `ListTelemetryFields` | Lists fields available for telemetry queries. | [operations-3.md](operations-3.md#listtelemetryfields) |
| `ListTelemetryQuerySessions` | Lists telemetry query sessions. | [operations-3.md](operations-3.md#listtelemetryquerysessions) |
| `ListViews` | Lists the views in the caller's account and region. | [operations-3.md](operations-3.md#listviews) |
| `PutExperimentRunResults` | Reports a batch of scored cases for a run. | [operations-3.md](operations-3.md#putexperimentrunresults) |
| `PutIntelligenceConfiguration` | Creates or updates the intelligence configuration for the calling account in the current Region. | [operations-3.md](operations-3.md#putintelligenceconfiguration) |
| `SearchPrincipals` | Searches Identity Center for users and groups in a domain. | [operations-3.md](operations-3.md#searchprincipals) |
| `StartExperimentRun` | Starts a hosted run of an experiment. | [operations-3.md](operations-3.md#startexperimentrun) |
| `StartTelemetryQuery` | Starts a telemetry query within a session. | [operations-3.md](operations-3.md#starttelemetryquery) |
| `StartTelemetryQuerySession` | Starts a new telemetry query session. | [operations-3.md](operations-3.md#starttelemetryquerysession) |
| `StopExperimentRun` | Stops a run. | [operations-3.md](operations-3.md#stopexperimentrun) |
| `StopTelemetryQuery` | Stops a running telemetry query. | [operations-3.md](operations-3.md#stoptelemetryquery) |
| `StopTelemetryQuerySession` | Stops a telemetry query session. | [operations-3.md](operations-3.md#stoptelemetryquerysession) |
| `SubmitFeedback` | This operation is in preview release for Amazon CloudWatch Omni and is subject to change. | [operations-3.md](operations-3.md#submitfeedback) |
| `UpdateAccessProfile` | Updates the name or description of an access profile. | [operations-3.md](operations-3.md#updateaccessprofile) |
| `UpdateAlert` | Updates an existing alert. | [operations-3.md](operations-3.md#updatealert) |
| `UpdateDomain` | Updates a domain's name or identity provider configuration. | [operations-3.md](operations-3.md#updatedomain) |
| `UpdateDomainForOrganization` | Updates an organization domain's name or identity provider configuration. | [operations-4.md](operations-4.md#updatedomainfororganization) |
| `UpdateExperiment` | Updates an experiment. | [operations-4.md](operations-4.md#updateexperiment) |
| `UpdateIntegration` | Updates an existing integration, identified by its id, ARN, or name. | [operations-4.md](operations-4.md#updateintegration) |
| `UpdateLookup` | Replaces a lookup table's content, its description, or both. | [operations-4.md](operations-4.md#updatelookup) |
| `UpdateOmniDashboard` | Updates an existing dashboard within a space. | [operations-4.md](operations-4.md#updateomnidashboard) |
| `UpdateOmniSlo` | Updates an existing SLO. | [operations-4.md](operations-4.md#updateomnislo) |
| `UpdateSpace` | Updates a space. | [operations-4.md](operations-4.md#updatespace) |
| `UpdateView` | Updates an existing view's definition and/or description. | [operations-4.md](operations-4.md#updateview) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cloudwatchomni`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cloudwatchomni`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `cloudwatchomni`. | [shapes-3.md](shapes-3.md) |
