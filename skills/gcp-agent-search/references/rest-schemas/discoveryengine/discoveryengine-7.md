---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 7/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsRequest`

- Request message for Import methods.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsRequestInlineSource`

- The inline source for the input config for ImportDocuments method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsResponse`

- Response of the ImportDocumentsRequest. If the long running operation is done, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportErrorConfig`

- Configuration of destination for Import related errors.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsRequest`

- Request message for IdentityMappingStoreService.ImportIdentityMappings
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsRequestInlineSource`

- The inline source to import identity mapping entries from.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsResponse`

- Response message for IdentityMappingStoreService.ImportIdentityMappings
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesMetadata`

- Metadata related to the progress of the ImportSampleQueries operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesRequest`

- Request message for SampleQueryService.ImportSampleQueries method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesRequestInlineSource`

- The inline source for SampleQuerys.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesResponse`

- Response of the SampleQueryService.ImportSampleQueries method. If the long running operation is done, this message is returned by the google.longrunning.Operations.response field if the operation is successful.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesMetadata`

- Metadata related to the progress of the ImportSuggestionDenyListEntries operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesRequest`

- Request message for CompletionService.ImportSuggestionDenyListEntries method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesRequestInlineSource`

- The inline source for SuggestionDenyListEntry.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesResponse`

- Response message for CompletionService.ImportSuggestionDenyListEntries method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsMetadata`

- Metadata related to the progress of the Import operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsRequest`

- Request message for the ImportUserEvents request.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsRequestInlineSource`

- The inline source for the input config for ImportUserEvents method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsResponse`

- Response of the ImportUserEventsRequest. If the long running operation was successful, then this message is returned by the google.longrunning.Operations.response field if the operation was successful.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaInterval`

- A floating point interval.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaInvokeConnectorMcpRequest`

- Request message for making a call to an MCP connector. It carries the connector name, the method to invoke, and optional parameters.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaInvokeConnectorMcpResponse`

- Response message returning the result of an MCP connector invocation. It contains either a successful result payload or error details.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaLanguageInfo`

- Language info for DataStore.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaLicenseConfig`

- Information about users' licenses.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaLicenseConfigUsageStats`

- Stats about users' licenses.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListAgentsResponse`

- Response message for the AgentService.ListAgents method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListAlphaEvolveExperimentsResponse`

- Response message for AlphaEvolveService.ListAlphaEvolveExperiments.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListAlphaEvolveProgramsResponse`

- Response message for AlphaEvolveService.ListAlphaEvolvePrograms.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListAssistantsResponse`

- Response message for the AssistantService.ListAssistants method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListAuthorizationsResponse`

- Response message for the AuthorizationService.ListAuthorizations method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListBillingAccountLicenseConfigsResponse`

- Response message for LicenseConfigService.ListBillingAccountLicenseConfigs method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListBranchesResponse`

- Response for BranchService.ListBranches method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListCannedQueriesResponse`

- Response message for the CannedQueryService.ListCannedQueries method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListChunksResponse`

- Response message for ChunkService.ListChunks method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListCmekConfigsResponse`

- Response message for CmekConfigService.ListCmekConfigs method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListCollectionsResponse`

- Response message for CollectionService.ListCollections method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListConnectorRunsResponse`

- Response for DataConnectorService.ListConnectorRuns method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListControlsResponse`

- Response for ListControls method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListConversationsResponse`

- Response for ListConversations method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListCustomModelsResponse`

- Response message for SearchTuningService.ListCustomModels method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListDataStoresResponse`

- Response message for DataStoreService.ListDataStores method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListDocumentsResponse`

- Response message for DocumentService.ListDocuments method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListEnginesResponse`

- Response message for EngineService.ListEngines method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListEvaluationResultsResponse`

- Response message for EvaluationService.ListEvaluationResults method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListEvaluationResultsResponseEvaluationResult`

- Represents the results of an evaluation for a single SampleQuery.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListEvaluationsResponse`

- Response message for EvaluationService.ListEvaluations method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListFilesResponse`

- Response message for SessionService.ListFiles method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListIdentityMappingStoresResponse`

- Response message for IdentityMappingStoreService.ListIdentityMappingStores
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListIdentityMappingsResponse`

- Response message for IdentityMappingStoreService.ListIdentityMappings
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListLicenseConfigsResponse`

- Response message for LicenseConfigService.ListLicenseConfigs method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListLicenseConfigsUsageStatsResponse`

- Response message for UserLicenseService.ListLicenseConfigsUsageStats method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListSampleQueriesResponse`

- Response message for SampleQueryService.ListSampleQueries method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListSampleQuerySetsResponse`

- Response message for SampleQuerySetService.ListSampleQuerySets method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListSchemasResponse`

- Response message for SchemaService.ListSchemas method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListServingConfigsResponse`

- Response for ListServingConfigs method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListSessionsRequest`

- Request for ListSessions method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaListSessionsResponse`

- Response for ListSessions method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaListTargetSitesResponse`

- Response message for SiteSearchEngineService.ListTargetSites method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaListUserLicensesResponse`

- Response message for UserLicenseService.ListUserLicenses.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaManagedAgentDefinition`

- Stores the definition of a Google managed agent.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaMcpError`

- McpError represents error details when an MCP call fails. This structure follows the JSON-RPC 2.0 error object shape.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaMediaInfo`

- Media-specific user event information.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaNaturalLanguageQueryUnderstandingConfig`

- Configuration for Natural Language Query Understanding.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaObservabilityConfig`

- Observability config for a resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaObtainCrawlRateRequest`

- Request message for CrawlRateManagementService.ObtainCrawlRate method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaObtainCrawlRateResponse`

- Response message for CrawlRateManagementService.ObtainCrawlRate method. The response contains organcic or dedicated crawl rate time series data for monitoring, depending on whether dedicated crawl rate is set.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaOrganicCrawlRateTimeSeries`

- The historical organic crawl rate timeseries data, used for monitoring. Organic crawl is auto-determined by Google to crawl the user's website when dedicate crawl is not set. Crawl rate is the QPS of crawl request Google sends to the user's website.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaOutputConfig`

- The output configuration setting.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPageInfo`

- Detailed page information.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPanelInfo`

- Detailed panel information associated with a user event.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPatientFilterOperationMetadata`

- Metadata related to the progress of the various patient filter operations. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPauseEngineRequest`

- Request for pausing training of an engine.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaPrincipal`

- Principal identifier of a user or a group.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaProcessedDocument`

- Document captures all raw metadata information of items to be recommended or searched.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaProject`

- Metadata and configurations for a Google Cloud project in the service.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectConfigurableBillingStatus`

- Represents the currently effective configurable billing parameters. These values are derived from the customer's subscription history stored internally and reflect the thresholds actively being used for billing purposes at the time of the GetProject call. This includes the start_time of the subscription and may differ from the values in `customer_provided_config` due to billing rules (e.g., scale-downs taking effect only at the start of a new month). We also include the update type to indicate the type of update performed on the configurable billing configuration in the UpdateProject operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus`

- Per-model Agent Search TPM subscription status. One entry per active `core_subscription.agent_search_token_subscriptions[*]` entry in the customer-provided config; populated by UpdateProject and GetProject. The lifecycle scalars on this message (`start_time`, `terminate_time`, `update_type`, `tpm_threshold_next_update_time`) are per (project, model_version) — siblings of the whole-relationship `start_time` / `terminate_time` / `update_type` on the enclosing ConfigurableBillingStatus, but scoped to this specific Agent Search TPM subscription instead of to the overall customer-configurable- pricing relationship. This per-instance granularity is intentional: the underlying SubV3 storage is per-(project, model_version), so each model has its own activation, termination, and deferred-update clock; surfacing that on the response gives customers the granularity they need to manage per-model commitments independently. QPM / IndexingCore differ — their storage is one row per (project, location), so their lifecycle is represented only by the whole- relationship scalars on ConfigurableBillingStatus.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfig`

- Customer provided configurations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfig`

- Configuration for NotebookLM.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy`

- Data protection policy config for NotebookLM.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy`

- Specifies a Sensitive Data Protection (https://cloud.google.com/sensitive-data-protection/docs/sensitive-data-protection-overview) policy.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig`

- Configuration for customer defined Model Armor templates to be used for sanitizing user prompts and LLM responses.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigResourceAccessControlConfig`

- Controls resource-level access control for Gemini Enterprise users.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProjectServiceTerms`

- Metadata about the terms of service.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaProvisionProjectMetadata`

- Metadata associated with a project provision operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaProvisionProjectRequest`

- Request for ProjectService.ProvisionProject method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaProvisionProjectRequestSaasParams`

- Parameters for Agentspace.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPurgeCompletionSuggestionsMetadata`

- Metadata related to the progress of the PurgeCompletionSuggestions operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPurgeCompletionSuggestionsRequest`

- Request message for CompletionService.PurgeCompletionSuggestions method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaPurgeCompletionSuggestionsResponse`

- Response message for CompletionService.PurgeCompletionSuggestions method. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsMetadata`

- Metadata related to the progress of the PurgeDocuments operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsRequest`

- Request message for DocumentService.PurgeDocuments method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsRequestInlineSource`

- The inline source for the input config for DocumentService.PurgeDocuments method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsResponse`

- Response message for DocumentService.PurgeDocuments method. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPurgeErrorConfig`

- Configuration of destination for Purge related errors.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPurgeIdentityMappingsRequest`

- Request message for IdentityMappingStoreService.PurgeIdentityMappings
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPurgeIdentityMappingsRequestInlineSource`

- The inline source to purge identity mapping entries from.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPurgeSuggestionDenyListEntriesMetadata`

- Metadata related to the progress of the PurgeSuggestionDenyListEntries operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPurgeSuggestionDenyListEntriesRequest`

- Request message for CompletionService.PurgeSuggestionDenyListEntries method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaPurgeSuggestionDenyListEntriesResponse`

- Response message for CompletionService.PurgeSuggestionDenyListEntries method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPurgeUserEventsMetadata`

- Metadata related to the progress of the PurgeUserEvents operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaPurgeUserEventsRequest`

- Request message for PurgeUserEvents method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaPurgeUserEventsResponse`

- Response of the PurgeUserEventsRequest. If the long running operation is successfully done, then this message is returned by the google.longrunning.Operations.response field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQualityMetrics`

- Describes the metrics produced by the evaluation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQualityMetricsTopkMetrics`

- Stores the metric values at specific top-k levels.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQuery`

- Defines a user inputed query.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponse`

- Response for \[ProjectService.QueryConfigurablePricingUsageStats\] method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponseDatedUsage`

- A list of usages for a specific day.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponseMetricUsage`

- The usage of a metric over a list of days.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaQueryPart`

- Represents a part or the whole of a content, used to represent a query. A query can be made up of multiple parts.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQueryPartDocumentReference`

- Represents a document reference.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQueryPartDriveDocumentReference`

- Represents a Google Drive document reference.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQueryPartPersonReference`

- Represents a person reference.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaQueryPartUserSuppliedSobiArtifactReference`

- Reference to a user-supplied file attached to a long-running-agent (Sobi) task. Rendered by the client as an attachment chip on the user turn's bubble. The file itself is stored on the task's `AgentArtifact` list; the client resolves full metadata (source URI, size, ...) for download or preview by calling `GetTask` on the Sobi Task API and matching `AgentArtifact.name` against `file_name`. Only `file_name` and `mime_type` appear on this wire deliberately: the backing `gs://` or Drive URI is not exposed to conversation-history readers. Same variant is used for both byte-uploaded and Drive-picked files -- "user attached a file" is one concept regardless of source.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRankRequest`

- Request message for RankService.Rank method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRankResponse`

- Response message for RankService.Rank method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRankingRecord`

- Record message for RankService.Rank method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRecommendRequest`

- Request message for Recommend method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRecommendResponse`

- Response message for Recommend method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRecommendResponseRecommendationResult`

- RecommendationResult represents a generic recommendation result with associated metadata.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisMetadata`

- Metadata related to the progress of the SiteSearchEngineService.RecrawlUris operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisRequest`

- Request message for SiteSearchEngineService.RecrawlUris method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponse`

- Response message for SiteSearchEngineService.RecrawlUris method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponseFailureInfo`

- Details about why a particular URI failed to be crawled. Each FailureInfo contains one FailureReason per CorpusType.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponseFailureInfoFailureReason`

- Details about why crawling failed for a particular CorpusType, e.g., DESKTOP and MOBILE crawling may fail for different reasons.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRefreshTokenInfo`

- Describes a refresh token.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRemoveDedicatedCrawlRateMetadata`

- Metadata related to the progress of the CrawlRateManagementService.RemoveDedicatedCrawlRate operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRemoveDedicatedCrawlRateRequest`

- Request message for CrawlRateManagementService.RemoveDedicatedCrawlRate method. The user can remove the dedicated crawl rate for a crawl_rate_scope they own, and Google will fall back to organic crawl, and the crawl rate will be determined by Google.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRemoveDedicatedCrawlRateResponse`

- Response message for CrawlRateManagementService.RemoveDedicatedCrawlRate method. It simply returns the state of the response, and an error message if the state is FAILED.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRemovePatientFilterRequest`

- Request for DataStoreService.RemovePatientFilter method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaRemoveSuggestionRequest`

- Request message for CompletionService.RemoveSuggestion method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRemoveSuggestionResponse`

- Response message for CompletionService.RemoveSuggestion method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaReplacePatientFilterRequest`

- Request for DataStoreService.ReplacePatientFilter method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaReply`

- Defines a reply message to user.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaReplyReference`

- Defines reference in reply.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaReportConsentChangeRequest`

- Request for ReportConsentChange method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRequirement`

- A data requirement.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRequirementMetricBinding`

- Specifies a metrics query and bind its result to a variable which will be used in the `condition`.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRequirementThresholdBinding`

- Specifies a multi-level threshold to apply to apply to a `metric_bindings` in the `condition` CEL expression.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRequirementThresholdBindingThresholdValue`

- Specifies a threshold value for a given severity.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRequirementViolationSamplesBinding`

- Specifies a samples query and bind its result to a variable which will be used in the `condition`.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaResumeEngineRequest`

- Request for resuming training of an engine.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaResumeExperimentMetadata`

- Metadata for AlphaEvolveService.ResumeExperiment long running operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaResumeExperimentRequest`

- Request message for AlphaEvolveService.ResumeExperiment.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaRetractLicenseConfigRequest`

- Request message for LicenseConfigService.RetractLicenseConfig method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaRetractLicenseConfigResponse`

- Response message for LicenseConfigService.RetractLicenseConfig method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSafetyRating`

- Safety rating corresponding to the generated content.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSampleQuery`

- Sample Query captures metadata to be used for evaluation.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSampleQueryQueryEntry`

- Query Entry captures metadata to be used for search evaluation.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSampleQueryQueryEntryTarget`

- Defines the parameters of the query's expected outcome.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSampleQuerySet`

- A SampleQuerySet is the parent resource of SampleQuery, and contains the configurations shared by all SampleQuery under it.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaSchema`

- Defines the structure and layout of a type of document data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaSearchInfo`

- Detailed search information.
- Version: v1alpha

### Shape of `GoogleCloudDiscoveryengineV1alphaImportDocumentsRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "alloyDbSource": "GoogleCloudDiscoveryengineV1alphaAlloyDbSource",
  "autoGenerateIds": "boolean",
  "bigquerySource": "GoogleCloudDiscoveryengineV1alphaBigQuerySource",
  "bigtableSource": "GoogleCloudDiscoveryengineV1alphaBigtableSource",
  "cloudSqlSource": "GoogleCloudDiscoveryengineV1alphaCloudSqlSource",
  "errorConfig": "GoogleCloudDiscoveryengineV1alphaImportErrorConfig",
  "fhirStoreSource": "GoogleCloudDiscoveryengineV1alphaFhirStoreSource",
  "firestoreSource": "GoogleCloudDiscoveryengineV1alphaFirestoreSource",
  "forceRefreshContent": "boolean",
  "gcsSource": "GoogleCloudDiscoveryengineV1alphaGcsSource",
  "idField": "string",
  "inlineSource": "GoogleCloudDiscoveryengineV1alphaImportDocumentsRequestInlineSource",
  "reconciliationMode": "string enum",
  "spannerSource": "GoogleCloudDiscoveryengineV1alphaSpannerSource",
  "updateMask": "string (google-fieldmask)"
}
```

### Example `GoogleCloudDiscoveryengineV1alphaImportDocumentsRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "alloyDbSource": {},
  "autoGenerateIds": false,
  "bigquerySource": {},
  "bigtableSource": {},
  "cloudSqlSource": {},
  "errorConfig": {},
  "fhirStoreSource": {},
  "firestoreSource": {},
  "forceRefreshContent": false,
  "gcsSource": {},
  "idField": "",
  "inlineSource": {},
  "reconciliationMode": "INCREMENTAL",
  "spannerSource": {},
  "updateMask": ""
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `alloyDbSource` | GoogleCloudDiscoveryengineV1alphaAlloyDbSource | AlloyDB input source. |
| `autoGenerateIds` | boolean | Whether to automatically generate IDs for the documents if absent. If set to `true`, Document.ids are automatically generated based on the hash of the payload, where IDs may not be consistent during multiple imports. In which case ReconciliationMode.FULL is highly recommended to avoid duplicate contents (`FULL` may delete existing documents that are not in the source location, so use it only when the source holds every document you want to keep; see Notes). If unset or set to `false`, Document.ids have to be specified using id_field, otherwise, documents without IDs fail to be imported. Supported data sources: \* GcsSource. GcsSource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* BigQuerySource. BigQuerySource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* SpannerSource. \* CloudSqlSource. \* FirestoreSource. \* BigtableSource. |
| `bigquerySource` | GoogleCloudDiscoveryengineV1alphaBigQuerySource | BigQuery input source. |
| `bigtableSource` | GoogleCloudDiscoveryengineV1alphaBigtableSource | Cloud Bigtable input source. |
| `cloudSqlSource` | GoogleCloudDiscoveryengineV1alphaCloudSqlSource | Cloud SQL input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | The desired location of errors incurred during the Import. |
| `fhirStoreSource` | GoogleCloudDiscoveryengineV1alphaFhirStoreSource | FhirStore input source. |
| `firestoreSource` | GoogleCloudDiscoveryengineV1alphaFirestoreSource | Firestore input source. |
| `forceRefreshContent` | boolean | Optional. Whether to force refresh the unstructured content of the documents. If set to `true`, the content part of the documents will be refreshed regardless of the update status of the referencing content. |
| `gcsSource` | GoogleCloudDiscoveryengineV1alphaGcsSource | Cloud Storage location for the input content. |
| `idField` | string | The field indicates the ID field or column to be used as unique IDs of the documents. For GcsSource it is the key of the JSON field. For instance, `my_id` for JSON `{"my_id": "some_uuid"}`. For others, it may be the column name of the table where the unique ids are stored. The values of the JSON field or the table column are used as the Document.ids. The JSON field or the table column must be of string type, and the values must be set as valid strings conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with 1-63 characters. Otherwise, documents without valid IDs fail to be imported. Only set this field when auto_generate_ids is unset or set as `false`. Otherwise, an INVALID_ARGUMENT error is thrown. If it is unset, a default value `_id` is used when importing from the allowed data sources. Supported data sources: \* GcsSource. GcsSource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* BigQuerySource. BigQuerySource.data_schema must be `custom` or `csv`. Otherwise, an INVALID_ARGUMENT error is thrown. \* SpannerSource. \* CloudSqlSource. \* BigtableSource. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaImportDocumentsRequestInlineSource | The Inline source for the input content for documents. |
| `reconciliationMode` | string enum | The mode of reconciliation between existing documents and the documents to be imported. Defaults to ReconciliationMode.INCREMENTAL. (`INCREMENTAL` inserts new documents or updates existing ones; `FULL` replaces the entire document dataset and may delete existing documents that are not in the source location; from the enum descriptions, see Notes.) Values: `RECONCILIATION_MODE_UNSPECIFIED`, `INCREMENTAL`, `FULL`. `RECONCILIATION_MODE_UNSPECIFIED` defaults to `INCREMENTAL`. |
| `spannerSource` | GoogleCloudDiscoveryengineV1alphaSpannerSource | Spanner input source. |
| `updateMask` | string (google-fieldmask) | Indicates which fields in the provided imported documents to update. If not set, the default is to update all fields. |

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDiscoveryengineV1alphaDocument>` | Required. A list of documents to update/create. Each document must have a valid Document.id. Recommended max of 100 items. |

### `GoogleCloudDiscoveryengineV1alphaImportDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | Echoes the destination for the complete errors in the request if set. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1alphaImportErrorConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Cloud Storage prefix for import errors. This must be an empty, existing Cloud Storage directory. Import errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsRequest` fields

| Field | Type | Description |
|---|---|---|
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsRequestInlineSource | The inline source to import identity mapping entries from. |

### `GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1alphaIdentityMappingEntry>` | A maximum of 10000 entries can be imported at one time |

### `GoogleCloudDiscoveryengineV1alphaImportIdentityMappingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | ImportSampleQueries operation create time. |
| `failureCount` | string (int64) | Count of SampleQuerys that failed to be imported. |
| `successCount` | string (int64) | Count of SampleQuerys successfully imported. |
| `totalCount` | string (int64) | Total count of SampleQuerys that were processed. |
| `updateTime` | string (google-datetime) | ImportSampleQueries operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1alphaBigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | The desired location of errors incurred during the Import. |
| `gcsSource` | GoogleCloudDiscoveryengineV1alphaGcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaImportSampleQueriesRequestInlineSource | The Inline source for sample query entries. |

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `sampleQueries` | `array<GoogleCloudDiscoveryengineV1alphaSampleQuery>` | Required. A list of SampleQuerys to import. Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1alphaImportSampleQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | The desired location of errors incurred during the Import. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudDiscoveryengineV1alphaGcsSource | Cloud Storage location for the input content. Only 1 file can be specified that contains all entries to import. Supported values `gcsSource.dataSchema` (corrected from `gcs_source.schema`; see Notes) for autocomplete suggestion deny list entry imports: \* `suggestion_deny_list` (default): One JSON \[SuggestionDenyListEntry\] per line. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesRequestInlineSource | The Inline source for the input content for suggestion deny list entries. |

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<GoogleCloudDiscoveryengineV1alphaSuggestionDenyListEntry>` | Required. A list of all denylist entries to import. Max of 1000 items. |

### `GoogleCloudDiscoveryengineV1alphaImportSuggestionDenyListEntriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `failedEntriesCount` | string (int64) | Count of deny list entries that failed to be imported. |
| `importedEntriesCount` | string (int64) | Count of deny list entries successfully imported. |

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were processed successfully. |
| `updateTime` | string (google-datetime) | Output only. Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigquerySource` | GoogleCloudDiscoveryengineV1alphaBigQuerySource | BigQuery input source. |
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | The desired location of errors incurred during the Import. Cannot be set for inline user event imports. |
| `gcsSource` | GoogleCloudDiscoveryengineV1alphaGcsSource | Cloud Storage location for the input content. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaImportUserEventsRequestInlineSource | The Inline source for the input content for UserEvents. |

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `userEvents` | `array<GoogleCloudDiscoveryengineV1alphaUserEvent>` | Required. A list of user events to import. Recommended max of 10k items. |

### `GoogleCloudDiscoveryengineV1alphaImportUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaImportErrorConfig | Echoes the destination for the complete errors if this field was set in the request. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `joinedEventsCount` | string (int64) | Count of user events imported with complete existing Documents. |
| `unjoinedEventsCount` | string (int64) | Count of user events imported, but with Document information not found in the existing Branch. |

### `GoogleCloudDiscoveryengineV1alphaInterval` fields

| Field | Type | Description |
|---|---|---|
| `exclusiveMaximum` | number (double) | Exclusive upper bound. |
| `exclusiveMinimum` | number (double) | Exclusive lower bound. |
| `maximum` | number (double) | Inclusive upper bound. |
| `minimum` | number (double) | Inclusive lower bound. |

### `GoogleCloudDiscoveryengineV1alphaInvokeConnectorMcpRequest` fields

| Field | Type | Description |
|---|---|---|
| `engine` | string | Optional. The engine resource name (e.g. "projects/{project}/locations/{location}/collections/{collection}/engines/{engine}"). Used as the search engine id when invoking tool registry tools that issue Discovery Search Service requests. |
| `method` | string | Required. The method to invoke (e.g. "tools/list", "tools/call", "resources/read", "prompts/get", etc.). |
| `params` | `map<string, any>` | Optional. Arbitrary structured parameters for the method. Using google.protobuf.Struct keeps the payload schema-flexible, matching JSON-RPC's free-form `params` field. |
| `toolSpecVersion` | string | Optional. The tool spec version to resolve the connector's tool surface against. This corresponds to the connector's BAP tool spec file name (e.g. "v2", "v5.2"). When unset, the server uses its default (latest) tool spec for the connector. Applies to all methods (e.g. "tools/list" and "tools/call"). |

### `GoogleCloudDiscoveryengineV1alphaInvokeConnectorMcpResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleCloudDiscoveryengineV1alphaMcpError | Error details when the call fails. |
| `result` | any | Successful result — arbitrary structured data. |

### `GoogleCloudDiscoveryengineV1alphaLanguageInfo` fields

| Field | Type | Description |
|---|---|---|
| `language` | string | Output only. Language part of normalized_language_code. E.g.: `en-US` -> `en`, `zh-Hans-HK` -> `zh`, `en` -> `en`. |
| `languageCode` | string | The language code for the DataStore. |
| `normalizedLanguageCode` | string | Output only. This is the normalized form of language_code. E.g.: language_code of `en-GB`, `en_GB`, `en-UK` or `en-gb` will have normalized_language_code of `en-GB`. |
| `region` | string | Output only. Region part of normalized_language_code, if present. E.g.: `en-US` -> `US`, `zh-Hans-HK` -> `HK`, `en` -> an empty string (see Notes). |

### `GoogleCloudDiscoveryengineV1alphaLicenseConfig` fields

| Field | Type | Description |
|---|---|---|
| `alertPolicyResourceConfig` | GoogleCloudDiscoveryengineV1alphaAlertPolicyResourceConfig | Optional. The alert policy config for this license config. |
| `autoRenew` | boolean | Optional. Whether the license config should be auto renewed when it reaches the end date. |
| `billingAccountLicenseConfig` | string | Output only. The name of the BillingAccountLicenseConfig from which this LicenseConfig is assigned, if this field is set. |
| `earlyTerminated` | boolean | Output only. Indication of whether the subscription is terminated earlier than the expiration date. |
| `earlyTerminationDate` | GoogleTypeDate | Output only. The date when the subscription is terminated earlier than the expiration date. |
| `endDate` | GoogleTypeDate | Optional. The planed end date. |
| `freeTrial` | boolean | Optional. Whether the license config is for free trial. |
| `geminiBundle` | boolean | Output only. Whether the license config is for Gemini bundle. |
| `lastUserUpdateTime` | string (google-datetime) | Optional. Timestamp of the most recent user-initiated update (seat count change or subscription term change). Unlike `update_time`, this field is only stamped when a customer explicitly updates the license (e.g. via the UI), and is not touched by system-driven writes (subscription pipeline, BALC propagation, etc.). |
| `licenseCount` | string (int64) | Required. Number of licenses purchased. |
| `name` | string | Immutable. Identifier. The fully qualified resource name of the license config. Format: `projects/{project}/locations/{location}/licenseConfigs/{license_config}` |
| `startDate` | GoogleTypeDate | Required. The start date. |
| `state` | string enum | Output only. The state of the license config. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `EXPIRED`, `NOT_STARTED`, `WITHDRAWN`, `DEACTIVATING`. |
| `subscriptionTerm` | string enum | Required. Subscription term. Values: `SUBSCRIPTION_TERM_UNSPECIFIED`, `SUBSCRIPTION_TERM_ONE_MONTH`, `SUBSCRIPTION_TERM_ONE_YEAR`, `SUBSCRIPTION_TERM_THREE_YEARS`, `SUBSCRIPTION_TERM_CUSTOM`. |
| `subscriptionTier` | string enum | Required. Subscription tier information for the license config. Values: `SUBSCRIPTION_TIER_UNSPECIFIED`, `SUBSCRIPTION_TIER_SEARCH`, `SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT`, `SUBSCRIPTION_TIER_NOTEBOOK_LM`, `SUBSCRIPTION_TIER_FRONTLINE_WORKER`, `SUBSCRIPTION_TIER_AGENTSPACE_STARTER`, `SUBSCRIPTION_TIER_AGENTSPACE_BUSINESS`, `SUBSCRIPTION_TIER_ENTERPRISE`, `SUBSCRIPTION_TIER_ENTERPRISE_EMERGING`, `SUBSCRIPTION_TIER_EDU`, `SUBSCRIPTION_TIER_EDU_PRO`, `SUBSCRIPTION_TIER_EDU_EMERGING`, `SUBSCRIPTION_TIER_EDU_PRO_EMERGING`, `SUBSCRIPTION_TIER_FRONTLINE_STARTER`, `SUBSCRIPTION_TIER_CONSUMPTION_ONLY`, `SUBSCRIPTION_TIER_EDU_GOV_EMERGING`. |

### `GoogleCloudDiscoveryengineV1alphaLicenseConfigUsageStats` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | string | Required. The LicenseConfig name. |
| `usedLicenseCount` | string (int64) | Required. The number of licenses used. |

### `GoogleCloudDiscoveryengineV1alphaListAgentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `agents` | `array<GoogleCloudDiscoveryengineV1alphaAgent>` | The agents visible to the caller under the parent Assistant. |
| `nextPageToken` | string | A token that can be sent as ListAgentsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListAlphaEvolveExperimentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `alphaEvolveExperiments` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperiment>` | Output only. List of experiments. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListAlphaEvolveProgramsResponse` fields

| Field | Type | Description |
|---|---|---|
| `alphaEvolvePrograms` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgram>` | Output only. List of programs matching the criteria provided in the request. |
| `nextPageToken` | string | Output only. A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListAssistantsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assistants` | `array<GoogleCloudDiscoveryengineV1alphaAssistant>` | All the customer's Assistants. |
| `nextPageToken` | string | A token that can be sent as ListAssistantsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListAuthorizationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `authorizations` | `array<GoogleCloudDiscoveryengineV1alphaAuthorization>` | All the customer's Authorizations. |
| `nextPageToken` | string | A token that can be sent as ListAuthorizationsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListBillingAccountLicenseConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountLicenseConfigs` | `array<GoogleCloudDiscoveryengineV1alphaBillingAccountLicenseConfig>` | All BillingAccountLicenseConfigs for the given billing account. |
| `nextPageToken` | string | A token that can be sent as ListBillingAccountLicenseConfigsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListBranchesResponse` fields

| Field | Type | Description |
|---|---|---|
| `branches` | `array<GoogleCloudDiscoveryengineV1alphaBranch>` | The Branches. |

### `GoogleCloudDiscoveryengineV1alphaListCannedQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `cannedQueries` | `array<GoogleCloudDiscoveryengineV1alphaCannedQuery>` | The list of CannedQuerys matching the request. |
| `nextPageToken` | string | A token that can be sent as ListCannedQueriesRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListChunksResponse` fields

| Field | Type | Description |
|---|---|---|
| `chunks` | `array<GoogleCloudDiscoveryengineV1alphaChunk>` | The Chunks. |
| `nextPageToken` | string | A token that can be sent as ListChunksRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListCmekConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfigs` | `array<GoogleCloudDiscoveryengineV1alphaCmekConfig>` | All the customer's CmekConfigs. |

### `GoogleCloudDiscoveryengineV1alphaListCollectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `collections` | `array<GoogleCloudDiscoveryengineV1alphaCollection>` | The Collections. |
| `nextPageToken` | string | A token that can be sent as ListCollectionsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListConnectorRunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `connectorRuns` | `array<GoogleCloudDiscoveryengineV1alphaConnectorRun>` | List of ConnectorRuns. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListControlsResponse` fields

| Field | Type | Description |
|---|---|---|
| `controls` | `array<GoogleCloudDiscoveryengineV1alphaControl>` | All the Controls for a given data store. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudDiscoveryengineV1alphaListConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<GoogleCloudDiscoveryengineV1alphaConversation>` | All the Conversations for a given data store. |
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |

### `GoogleCloudDiscoveryengineV1alphaListCustomModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<GoogleCloudDiscoveryengineV1alphaCustomTuningModel>` | List of custom tuning models. |

### `GoogleCloudDiscoveryengineV1alphaListDataStoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `dataStores` | `array<GoogleCloudDiscoveryengineV1alphaDataStore>` | All the customer's DataStores. |
| `nextPageToken` | string | A token that can be sent as ListDataStoresRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<GoogleCloudDiscoveryengineV1alphaDocument>` | The Documents. |
| `nextPageToken` | string | A token that can be sent as ListDocumentsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListEnginesResponse` fields

| Field | Type | Description |
|---|---|---|
| `engines` | `array<GoogleCloudDiscoveryengineV1alphaEngine>` | All the customer's Engines. |
| `nextPageToken` | string | Not supported. |

### `GoogleCloudDiscoveryengineV1alphaListEvaluationResultsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluationResults` | `array<GoogleCloudDiscoveryengineV1alphaListEvaluationResultsResponseEvaluationResult>` | The evaluation results for the SampleQuerys. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationResultsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListEvaluationResultsResponseEvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `qualityMetrics` | GoogleCloudDiscoveryengineV1alphaQualityMetrics | Output only. The metrics produced by the evaluation, for a given SampleQuery. |
| `sampleQuery` | GoogleCloudDiscoveryengineV1alphaSampleQuery | Output only. The SampleQuery that was evaluated. |

### `GoogleCloudDiscoveryengineV1alphaListEvaluationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `evaluations` | `array<GoogleCloudDiscoveryengineV1alphaEvaluation>` | The Evaluations. |
| `nextPageToken` | string | A token that can be sent as ListEvaluationsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListFilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `files` | `array<GoogleCloudDiscoveryengineV1alphaFileMetadata>` | The FileMetadatas. |
| `nextPageToken` | string | A token to retrieve next page of results. Pass this value in the ListFilesRequest.page_token field in the subsequent call to `ListFiles` method to retrieve the next page of results. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListIdentityMappingStoresResponse` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingStores` | `array<GoogleCloudDiscoveryengineV1alphaIdentityMappingStore>` | The Identity Mapping Stores. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListIdentityMappingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1alphaIdentityMappingEntry>` | The Identity Mapping Entries. |
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudDiscoveryengineV1alphaListLicenseConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigs` | `array<GoogleCloudDiscoveryengineV1alphaLicenseConfig>` | All the customer's LicenseConfigs. |
| `nextPageToken` | string | Not supported. |

### `GoogleCloudDiscoveryengineV1alphaListLicenseConfigsUsageStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfigUsageStats` | `array<GoogleCloudDiscoveryengineV1alphaLicenseConfigUsageStats>` | All the customer's LicenseConfigUsageStats. |

### `GoogleCloudDiscoveryengineV1alphaListSampleQueriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListSampleQueriesRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `sampleQueries` | `array<GoogleCloudDiscoveryengineV1alphaSampleQuery>` | The SampleQuerys. |

### `GoogleCloudDiscoveryengineV1alphaListSampleQuerySetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListSampleQuerySetsRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `sampleQuerySets` | `array<GoogleCloudDiscoveryengineV1alphaSampleQuerySet>` | The SampleQuerySets. |

### `GoogleCloudDiscoveryengineV1alphaListSchemasResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as ListSchemasRequest.page_token to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `schemas` | `array<GoogleCloudDiscoveryengineV1alphaSchema>` | The Schemas. |

### `GoogleCloudDiscoveryengineV1alphaListServingConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `servingConfigs` | `array<GoogleCloudDiscoveryengineV1alphaServingConfig>` | All the ServingConfigs for a given dataStore. |

### `GoogleCloudDiscoveryengineV1alphaListSessionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A comma-separated list of fields to filter by, in EBNF grammar. The supported fields are: \* `user_pseudo_id` \* `state` \* `display_name` \* `starred` \* `is_pinned` \* `labels` \* `create_time` \* `update_time` \* `collaborative_project` Examples: \* `user_pseudo_id = some_id` \* `display_name = "some_name"` \* `starred = true` \* `is_pinned=true AND (NOT labels:hidden)` \* `create_time > "1970-01-01T12:00:00Z"` \* `collaborative_project = "projects/123/locations/global/collections/default_collection/engines/" "default_engine/collaborative_projects/cp1"` |
| `orderBy` | string | A comma-separated list of fields to order by, sorted in ascending order. Use "desc" after a field name for descending. Supported fields: \* `update_time` \* `create_time` \* `session_name` \* `is_pinned` \* `display_name` Example: \* `update_time desc` \* `create_time` \* `is_pinned desc,update_time desc`: list sessions by is_pinned first, then by update_time. |
| `pageSize` | integer (int32) | Maximum number of results to return. If unspecified, defaults to 50. Max allowed value is 1000. |
| `pageToken` | string | A page token, received from a previous `ListSessions` call. Provide this to retrieve the subsequent page. |
| `parent` | string | Required. The data store resource name. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}` |

### `GoogleCloudDiscoveryengineV1alphaListSessionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Pagination token, if not returned indicates the last page. |
| `sessions` | `array<GoogleCloudDiscoveryengineV1alphaSession>` | All the Sessions for a given data store. |

### `GoogleCloudDiscoveryengineV1alphaListTargetSitesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `targetSites` | `array<GoogleCloudDiscoveryengineV1alphaTargetSite>` | List of TargetSites. |
| `totalSize` | integer (int32) | The total number of items matching the request. This will always be populated in the response. |

### `GoogleCloudDiscoveryengineV1alphaListUserLicensesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1alphaUserLicense>` | All the customer's UserLicenses. |

### `GoogleCloudDiscoveryengineV1alphaMcpError` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | Numeric error code. |
| `data` | any | Optional structured data with additional error context. |
| `message` | string | Short, human-readable description of the error. |

### `GoogleCloudDiscoveryengineV1alphaMediaInfo` fields

| Field | Type | Description |
|---|---|---|
| `mediaProgressDuration` | string (google-duration) | The media progress time in seconds, if applicable. For example, if the end user has finished 90 seconds of a playback video, then MediaInfo.media_progress_duration.seconds should be set to 90 (in REST JSON, `"mediaProgressDuration": "90s"`; see Notes). |
| `mediaProgressPercentage` | number (float) | Media progress should be computed using only the media_progress_duration relative to the media total length. This value must be between `[0, 1.0]` inclusive. If this is not a playback or the progress cannot be computed (e.g. ongoing livestream), this field should be unset. |

### `GoogleCloudDiscoveryengineV1alphaNaturalLanguageQueryUnderstandingConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Mode of Natural Language Query Understanding. If this field is unset, the behavior defaults to NaturalLanguageQueryUnderstandingConfig.Mode.DISABLED. Values: `MODE_UNSPECIFIED`, `DISABLED`, `ENABLED`. |

### `GoogleCloudDiscoveryengineV1alphaObservabilityConfig` fields

| Field | Type | Description |
|---|---|---|
| `artifactGcsBucket` | string | Optional. The Cloud Storage bucket that agent artifacts are written to. Artifacts are the multi-modal content (e.g. generated images and files) that an agent produces while handling an invocation. Persisting them makes them available for inspection alongside the observability traces and logs emitted for the same invocation. This must be a bucket URI without an object path. Example value: `gs://my-observability-bucket`. The bucket must be owned by the same project as the resource, and the Gemini Enterprise service agent must be able to write to it. Otherwise an `INVALID_ARGUMENT` or `PERMISSION_DENIED` error is returned. If unset, artifacts are only held for the duration of the invocation and are not persisted. This field has no effect when set on a Project; setting it there returns an `INVALID_ARGUMENT` error. Configure it on an Engine or an Agent instead. When set on both, the agent-level value takes precedence. |
| `observabilityEnabled` | boolean | Optional. Enables observability. If `false`, all other flags are ignored. |
| `sensitiveLoggingEnabled` | boolean | Optional. Enables sensitive logging. Sensitive logging includes customer core content (e.g. prompts, responses). If `false`, will sanitize all sensitive fields. |
| `userPrincipalLoggingEnabled` | boolean | Optional. Logs the end user's identity on activity log entries even when `sensitive_logging_enabled` is `false`. Prompt and response content stays redacted. Has no effect when `sensitive_logging_enabled` is `true`. Setting this field on a Project returns an `INVALID_ARGUMENT` error. Configure it on an Engine or an Agent instead. |

### `GoogleCloudDiscoveryengineV1alphaObtainCrawlRateRequest` fields

| Field | Type | Description |
|---|---|---|
| `crawlRateScope` | string | Required. The scope of the crawl rate that the user wants to monitor. Currently, only domain and host name are supported. A domain name example: `example.com`. A host name example: `www.example.com`. Please do not include `/` in the domain or host name. |

### `GoogleCloudDiscoveryengineV1alphaObtainCrawlRateResponse` fields

| Field | Type | Description |
|---|---|---|
| `dedicatedCrawlRateTimeSeries` | GoogleCloudDiscoveryengineV1alphaDedicatedCrawlRateTimeSeries | The historical dedicated crawl rate timeseries data, used for monitoring. |
| `error` | GoogleRpcStatus | Errors from service when handling the request. |
| `organicCrawlRateTimeSeries` | GoogleCloudDiscoveryengineV1alphaOrganicCrawlRateTimeSeries | The historical organic crawl rate timeseries data, used for monitoring. |
| `state` | string enum | Output only. The state of the response. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1alphaOrganicCrawlRateTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `googleOrganicCrawlRate` | GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries | Google's organic crawl rate time series, which is the sum of all googlebots' crawl rate. Please refer to https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers for more details about googlebots. |
| `vertexAiOrganicCrawlRate` | GoogleCloudDiscoveryengineV1alphaCrawlRateTimeSeries | Vertex AI's organic crawl rate time series, which is the crawl rate of Google-CloudVertexBot when dedicate crawl is not set. Please refer to https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers#google-cloudvertexbot for more details about Google-CloudVertexBot. |

### `GoogleCloudDiscoveryengineV1alphaOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudDiscoveryengineV1alphaBigQueryDestination | The BigQuery location where the output is to be written to. |

### `GoogleCloudDiscoveryengineV1alphaPageInfo` fields

| Field | Type | Description |
|---|---|---|
| `pageCategory` | string | The most specific category associated with a category page. To represent full path of category, use '>' sign to separate different hierarchies. If '>' is part of the category name, replace it with other character(s). Category pages include special pages such as sales or promotions. For instance, a special sale page may have the category hierarchy: `"pageCategory" : "Sales > 2017 Black Friday Deals"`. Required for `view-category-page` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `pageviewId` | string | A unique ID of a web page view. This should be kept the same for all user events triggered from the same pageview. For example, an item detail page view could trigger multiple events as the user is browsing the page. The `pageview_id` property should be kept the same for all these events so that they can be grouped together properly. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. |
| `referrerUri` | string | The referrer URL of the current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. However, some browser privacy restrictions may cause this field to be empty. |
| `uri` | string | Complete URL (window.location.href) of the user's current page. When using the client side event reporting with JavaScript pixel and Google Tag Manager, this value is filled in automatically. Maximum length 5,000 characters. |

### `GoogleCloudDiscoveryengineV1alphaPanelInfo` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the panel. |
| `documents` | `array<GoogleCloudDiscoveryengineV1alphaDocumentInfo>` | Optional. The document IDs associated with this panel. |
| `panelId` | string | Required. The panel ID. |
| `panelPosition` | integer (int32) | The ordered position of the panel, if shown to the user with other panels. If set, then total_panels must also be set. |
| `totalPanels` | integer (int32) | The total number of panels, including this one, shown to the user. Must be set if panel_position is set. |

### `GoogleCloudDiscoveryengineV1alphaPatientFilterOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `filtersAddedCount` | string (int64) | The number of patient IDs added to the patient filter. |
| `filtersRemovedCount` | string (int64) | The number of patient IDs removed from the patient filter. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaPrincipal` fields

| Field | Type | Description |
|---|---|---|
| `externalEntityId` | string | For 3P application identities which are not present in the customer identity provider. |
| `groupId` | string | Group identifier. For Google Workspace user account, group_id should be the google workspace group email. For non-google identity provider user account, group_id is the mapped group identifier configured during the workforcepool config. |
| `userId` | string | User identifier. For Google Workspace user account, user_id should be the google workspace user email. For non-google identity provider user account, user_id is the mapped user identifier configured during the workforcepool config. |

### `GoogleCloudDiscoveryengineV1alphaProcessedDocument` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Required. Full resource name of the referenced document, in the format `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. |
| `jsonData` | string | The JSON string representation of the processed document. |

### `GoogleCloudDiscoveryengineV1alphaProject` fields

| Field | Type | Description |
|---|---|---|
| `configurableBillingStatus` | GoogleCloudDiscoveryengineV1alphaProjectConfigurableBillingStatus | Output only. The current status of the project's configurable billing. |
| `createTime` | string (google-datetime) | Output only. The timestamp when this project is created. |
| `customerProvidedConfig` | GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfig | Optional. Customer provided configurations. |
| `experienceState` | string enum | Output only. The current experience state of the project. Values: `EXPERIENCE_STATE_UNSPECIFIED`, `SOBI_ONLY`, `LEGACY_ONLY`, `LEGACY_AND_SOBI`. |
| `name` | string | Output only. Full resource name of the project, for example `projects/{project}`. Note that when making requests, project number and project id are both acceptable, but the server will always respond in project number. |
| `ownerDirectoryCustomerId` | string | Output only. Obfuscated Cloud Identity customer ID of the organization that owns this project, for example `C01abc23d`. This is the `directoryCustomerId` form used by organization policies (distinct from a decimal Google Workspace customer ID). Populated on `GetProject` responses; empty if not populated, if the organization has none, or if it cannot be resolved. |
| `ownerOrganizationId` | string | Output only. Numeric ID of the Google Cloud organization that owns this project, for example `123456789012`. Administrators of another organization need it to permit this project's principals under the Domain Restricted Sharing constraint, as `is:principalSet://iam.googleapis.com/organizations/{id}`. Populated on `GetProject` responses; empty if not populated or if the organization cannot be resolved. |
| `provisionCompletionTime` | string (google-datetime) | Output only. The timestamp when this project is successfully provisioned. Empty value means this project is still provisioning and is not ready for use. |
| `serviceTermsMap` | `map<string, GoogleCloudDiscoveryengineV1alphaProjectServiceTerms>` | Output only. A map of terms of services. The key is the `id` of ServiceTerms. |

### `GoogleCloudDiscoveryengineV1alphaProjectConfigurableBillingStatus` fields

| Field | Type | Description |
|---|---|---|
| `agentSearchTokenSubscriptionStatuses` | `array<GoogleCloudDiscoveryengineV1alphaProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus>` | Output only. Per-model Agent Search TPM subscription status. |
| `effectiveIndexingCoreThreshold` | string (int64) | Optional. The currently effective Indexing Core threshold. This is the threshold against which Indexing Core usage is compared for overage calculations. |
| `effectiveSearchQpmThreshold` | string (int64) | Optional. The currently effective Search QPM threshold in queries per minute. This is the threshold against which QPM usage is compared for overage calculations. |
| `indexingCoreThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the indexing core subscription threshold. This is based on the next_update_time returned by the underlying Cloud Billing Subscription V3 API. This field is populated only if an update indexing core subscription threshold request is succeeded. |
| `searchQpmThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the search QPM subscription threshold. This is based on the next_update_time returned by the underlying Cloud Billing Subscription V3 API. This field is populated only if an update QPM subscription threshold request is succeeded. |
| `startTime` | string (google-datetime) | Optional. The start time of the currently active billing subscription. |
| `terminateTime` | string (google-datetime) | Output only. The latest terminate effective time of search qpm and indexing core subscriptions. |
| `updateType` | string enum | Output only. The type of update performed in this operation. This field is populated in the response of UpdateProject. Values: `UPDATE_TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `SCALE_UP`, `SCALE_DOWN`. |

### `GoogleCloudDiscoveryengineV1alphaProjectConfigurableBillingStatusAgentSearchTokenSubscriptionStatus` fields

| Field | Type | Description |
|---|---|---|
| `effectiveTpmThreshold` | string (int64) | Output only. The currently effective TPM threshold. Reflects scale-up immediately and scale-down at the next billing cycle, matching `effective_search_qpm_threshold` semantics. |
| `modelVersion` | string | Output only. The Gemini model version this status corresponds to. Matches CoreSubscription.AgentSearchTokenSubscription.model_version (a stable Gemini model version from the Gemini Enterprise Agent Platform model-versions registry; see https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions#gemini-models). |
| `startTime` | string (google-datetime) | Output only. When this (project, model_version) Agent Search TPM subscription was first activated. Set once on first activation of this model version and never moved by subsequent threshold updates; on termination + re-activation a new value is recorded. Does NOT move the whole-relationship `start_time` on the enclosing ConfigurableBillingStatus, which continues to represent the first activation of the overall customer-configurable-pricing relationship. |
| `terminateTime` | string (google-datetime) | Output only. If set, the scheduled effective time at which this (project, model_version) Agent Search TPM subscription will terminate. Populated when the customer removes this entry from `core_subscription.agent_search_token_subscriptions[*]`. Does NOT move the whole-relationship `terminate_time` on the enclosing ConfigurableBillingStatus, which is populated only when the entire customer-configurable-pricing relationship is being torn down. |
| `tpmThresholdNextUpdateTime` | string (google-datetime) | Output only. The earliest next update time for the TPM subscription threshold for this (project, model_version). Populated only after a successful update. |
| `updateType` | string enum | Output only. The type of the most recent update to this (project, model_version) subscription, as performed by the most recent UpdateProject call. `UPDATE_TYPE_UNSPECIFIED` indicates this model_version was not touched by the most recent UpdateProject (its `effective_tpm_threshold` reflects an earlier update). The whole-relationship `update_type` on the enclosing ConfigurableBillingStatus continues to summarize the direction of the most recent update across all surfaces in the project (QPM, IndexingCore, and Agent Search TPM together). Values: `UPDATE_TYPE_UNSPECIFIED`, `CREATE`, `DELETE`, `SCALE_UP`, `SCALE_DOWN`. |

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfig` fields

| Field | Type | Description |
|---|---|---|
| `notebooklmConfig` | GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfig | Optional. Configuration for NotebookLM settings. |
| `resourceAccessControlConfig` | GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigResourceAccessControlConfig | Optional. Resource-level access control config for Gemini Enterprise users. |

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy | Optional. Specifies the data protection policy for NotebookLM. |
| `modelArmorConfig` | GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig | Model Armor configuration to be used for sanitizing user prompts and LLM responses. |
| `observabilityConfig` | GoogleCloudDiscoveryengineV1alphaObservabilityConfig | Optional. Observability config for NotebookLM. |
| `optOutNotebookSharing` | boolean | Optional. Whether to disable the notebook sharing feature for the project. Default to false if not specified. |

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `sensitiveDataProtectionPolicy` | GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy | Optional. The sensitive data protection policy. |

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigDataProtectionPolicySensitiveDataProtectionPolicy` fields

| Field | Type | Description |
|---|---|---|
| `policy` | string | Optional. The Sensitive Data Protection policy resource name. |

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigNotebooklmConfigModelArmorConfig` fields

| Field | Type | Description |
|---|---|---|
| `responseTemplate` | string | Optional. The resource name of the Model Armor Template for sanitizing LLM responses. Format: projects/{project}/locations/{location}/templates/{template_id} If not specified, no sanitization will be applied to the LLM response. |
| `userPromptTemplate` | string | Optional. The resource name of the Model Armor Template for sanitizing user prompts. Format: projects/{project}/locations/{location}/templates/{template_id} If not specified, no sanitization will be applied to the user prompt. |

### `GoogleCloudDiscoveryengineV1alphaProjectCustomerProvidedConfigResourceAccessControlConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreAccessControlEnabled` | boolean | Optional. If `true`, the data stores and data connectors shown to Gemini Enterprise users are filtered to those the user has the required resource-level `.get` IAM permission on. |

### `GoogleCloudDiscoveryengineV1alphaProjectServiceTerms` fields

| Field | Type | Description |
|---|---|---|
| `acceptTime` | string (google-datetime) | The last time when the project agreed to the terms of service. |
| `declineTime` | string (google-datetime) | The last time when the project declined or revoked the agreement to terms of service. |
| `id` | string | The unique identifier of this terms of service. Available terms: \* `GA_DATA_USE_TERMS`: Terms for data use (https://cloud.google.com/retail/data-use-terms). When using this as `id`, the acceptable version to provide is `2022-11-23`. |
| `state` | string enum | Whether the project has accepted/rejected the service terms or it is still pending. Values: `STATE_UNSPECIFIED`, `TERMS_ACCEPTED`, `TERMS_PENDING`, `TERMS_DECLINED`. |
| `version` | string | The version string of the terms of service. For acceptable values, see the comments for id above. |

### `GoogleCloudDiscoveryengineV1alphaProvisionProjectRequest` fields

| Field | Type | Description |
|---|---|---|
| `acceptDataUseTerms` | boolean | Required. Set to `true` to specify that caller has read and would like to give consent to the Terms for data use (https://cloud.google.com/retail/data-use-terms). |
| `dataUseTermsVersion` | string | Required. The version of the Terms for data use (https://cloud.google.com/retail/data-use-terms) that caller has read and would like to give consent to. Acceptable version is `2022-11-23`, and this may change over time. |
| `idpConfig` | GoogleCloudDiscoveryengineV1alphaIdpConfig | Optional. The identity provider for this location. When provided, the location's AclConfig is set from it as part of provisioning. |
| `preProvisionMode` | boolean | Optional. Runs only the common project-level pre-provisioning steps (agent identity pools, project-scoped extension bindings, App Hub registry, and Sobi agent default identity) without reading or writing the Customer, Collection, or UserStore tables, CapabilityConfig, tenant project, default engine, or trial licenses when `true`. Assumes no customer exists yet unless `provision_intent` is `PROVISION_INTENT_AGENT_INFRA`, which also runs when a Customer row already exists and ensures the project's `AGENT_MANAGEMENT` `CapabilityConfig`, service agents, and Sobi default Model Armor template. Customer-level or non-SOBI fields (`accept_data_use_terms`, `data_use_terms_version`, `saas_params`, `idp_config`, and `PROVISION_INTENT_LEGACY`) are rejected with `INVALID_ARGUMENT`, and the returned completed `Operation` has an empty response. |
| `provisionIntent` | string enum | Optional. The caller states whether the provisioning is for the new or the classic Gemini Enterprise experience. Values: `PROVISION_INTENT_UNSPECIFIED`, `PROVISION_INTENT_SOBI`, `PROVISION_INTENT_LEGACY`, `PROVISION_INTENT_AGENT_INFRA`. |
| `saasParams` | GoogleCloudDiscoveryengineV1alphaProvisionProjectRequestSaasParams | Optional. Parameters for Agentspace. |

### `GoogleCloudDiscoveryengineV1alphaProvisionProjectRequestSaasParams` fields

| Field | Type | Description |
|---|---|---|
| `acceptBizQos` | boolean | Optional. Set to `true` to specify that caller has read and would like to give consent to the \[Terms for Agent Space quality of service\]. |
| `isBiz` | boolean | Optional. Indicates if the current request is for Biz edition (= true) or not (= false). |

### `GoogleCloudDiscoveryengineV1alphaPurgeCompletionSuggestionsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaPurgeCompletionSuggestionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `purgeSucceeded` | boolean | Whether the completion suggestions were successfully purged. |

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `ignoredCount` | string (int64) | Count of entries that were ignored as entries were not found. |
| `successCount` | string (int64) | Count of entries that were deleted successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1alphaPurgeErrorConfig | The desired location of errors incurred during the purge. |
| `filter` | string | Required. Filter matching documents to purge. Only currently supported value is `*` (all items). |
| `force` | boolean | Actually performs the purge. If `force` is set to false, return the expected purge count without deleting any documents. |
| `gcsSource` | GoogleCloudDiscoveryengineV1alphaGcsSource | Cloud Storage location for the input content. Supported `data_schema`: \* `document_id`: One valid Document.id per line. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaPurgeDocumentsRequestInlineSource | Inline source for the input content for purge. |

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `documents` | `array<string>` | Required. A list of full resource name of documents to purge. In the format `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. Recommended max of 100 items. |

### `GoogleCloudDiscoveryengineV1alphaPurgeDocumentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The total count of documents purged as a result of the operation. |
| `purgeSample` | `array<string>` | A sample of document names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random. |

### `GoogleCloudDiscoveryengineV1alphaPurgeErrorConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsPrefix` | string | Cloud Storage prefix for purge errors. This must be an empty, existing Cloud Storage directory. Purge errors are written to sharded files in this directory, one per line, as a JSON-encoded `google.rpc.Status` message. |

### `GoogleCloudDiscoveryengineV1alphaPurgeIdentityMappingsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter matching identity mappings to purge. The eligible field for filtering is: \* `update_time`: in ISO 8601 "zulu" format. \* `external_id` Examples: \* Deleting all identity mappings updated in a time range: `update_time > "2012-04-23T18:25:43.511Z" AND update_time < "2012-04-23T18:30:43.511Z"` \* Deleting all identity mappings for a given external_id: `external_id = "id1"` \* Deleting all identity mappings inside an identity mapping store: `*` The filtering fields are assumed to have an implicit AND. Should not be used with source. An error will be thrown, if both are provided. |
| `force` | boolean | Actually performs the purge. If `force` is set to false, return the expected purge count without deleting any identity mappings. This field is only supported for purge with filter. For input source this field is ignored and data will be purged regardless of the value of this field. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaPurgeIdentityMappingsRequestInlineSource | The inline source to purge identity mapping entries from. |

### `GoogleCloudDiscoveryengineV1alphaPurgeIdentityMappingsRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `identityMappingEntries` | `array<GoogleCloudDiscoveryengineV1alphaIdentityMappingEntry>` | A maximum of 10000 entries can be purged at one time |

### `GoogleCloudDiscoveryengineV1alphaPurgeSuggestionDenyListEntriesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaPurgeSuggestionDenyListEntriesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `purgeCount` | string (int64) | Number of suggestion deny list entries purged. |

### `GoogleCloudDiscoveryengineV1alphaPurgeUserEventsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of entries that encountered errors while processing. |
| `successCount` | string (int64) | Count of entries that were deleted successfully. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaPurgeUserEventsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. The filter string to specify the events to be deleted with a length limit of 5,000 characters. The eligible fields for filtering are: \* `eventType`: Double quoted UserEvent.event_type string. \* `eventTime`: in ISO 8601 "zulu" format. \* `userPseudoId`: Double quoted string. Specifying this will delete all events associated with a visitor. \* `userId`: Double quoted string. Specifying this will delete all events associated with a user. Note: This API only supports purging a max range of 30 days. Examples: \* Deleting all events in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z"` \* Deleting specific eventType in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z" eventType = "search"` \* Deleting all events for a specific visitor in a time range: `eventTime > "2012-04-23T18:25:43.511Z" eventTime < "2012-04-23T18:30:43.511Z" userPseudoId = "visitor1024"` \* Deleting the past 30 days of events inside a DataStore: `*` The filtering fields are assumed to have an implicit AND. |
| `force` | boolean | The `force` field is currently not supported. Purge user event requests will permanently delete all purgeable events. Once the development is complete: If `force` is set to false, the method will return the expected purge count without deleting any user events. This field will default to false if not included in the request. (Today, `force: false` or an omitted `force` does not protect anything: the request permanently deletes every purgeable event that matches `filter`; the purge-count behavior described for `false` applies only once development is complete. See Notes.) |

### `GoogleCloudDiscoveryengineV1alphaPurgeUserEventsResponse` fields

| Field | Type | Description |
|---|---|---|
| `purgeCount` | string (int64) | The total count of events purged as a result of the operation. |

### `GoogleCloudDiscoveryengineV1alphaQualityMetrics` fields

| Field | Type | Description |
|---|---|---|
| `docNdcg` | GoogleCloudDiscoveryengineV1alphaQualityMetricsTopkMetrics | Normalized discounted cumulative gain (NDCG) per document, at various top-k cutoff levels. NDCG measures the ranking quality, giving higher relevance to top results. Example (top-3): Suppose SampleQuery with three retrieved documents (D1, D2, D3) and binary relevance judgements (1 for relevant, 0 for not relevant): Retrieved: \[D3 (0), D1 (1), D2 (1)\] Ideal: \[D1 (1), D2 (1), D3 (0)\] Calculate NDCG@3 for each SampleQuery: \* DCG@3: 0/log2(1+1) + 1/log2(2+1) + 1/log2(3+1) = 1.13 \* Ideal DCG@3: 1/log2(1+1) + 1/log2(2+1) + 0/log2(3+1) = 1.63 \* NDCG@3: 1.13/1.63 = 0.693 |
| `docPrecision` | GoogleCloudDiscoveryengineV1alphaQualityMetricsTopkMetrics | Precision per document, at various top-k cutoff levels. Precision is the fraction of retrieved documents that are relevant. Example (top-5): \* For a single SampleQuery, If 4 out of 5 retrieved documents in the top-5 are relevant, precision@5 = 4/5 = 0.8 |
| `docRecall` | GoogleCloudDiscoveryengineV1alphaQualityMetricsTopkMetrics | Recall per document, at various top-k cutoff levels. Recall is the fraction of relevant documents retrieved out of all relevant documents. Example (top-5): \* For a single SampleQuery, If 3 out of 5 relevant documents are retrieved in the top-5, recall@5 = 3/5 = 0.6 |
| `pageNdcg` | GoogleCloudDiscoveryengineV1alphaQualityMetricsTopkMetrics | Normalized discounted cumulative gain (NDCG) per page, at various top-k cutoff levels. NDCG measures the ranking quality, giving higher relevance to top results. Example (top-3): Suppose SampleQuery with three retrieved pages (P1, P2, P3) and binary relevance judgements (1 for relevant, 0 for not relevant): Retrieved: \[P3 (0), P1 (1), P2 (1)\] Ideal: \[P1 (1), P2 (1), P3 (0)\] Calculate NDCG@3 for SampleQuery: \* DCG@3: 0/log2(1+1) + 1/log2(2+1) + 1/log2(3+1) = 1.13 \* Ideal DCG@3: 1/log2(1+1) + 1/log2(2+1) + 0/log2(3+1) = 1.63 \* NDCG@3: 1.13/1.63 = 0.693 |
| `pageRecall` | GoogleCloudDiscoveryengineV1alphaQualityMetricsTopkMetrics | Recall per page, at various top-k cutoff levels. Recall is the fraction of relevant pages retrieved out of all relevant pages. Example (top-5): \* For a single SampleQuery, if 3 out of 5 relevant pages are retrieved in the top-5, recall@5 = 3/5 = 0.6 |

### `GoogleCloudDiscoveryengineV1alphaQualityMetricsTopkMetrics` fields

| Field | Type | Description |
|---|---|---|
| `top1` | number (double) | The top-1 value. |
| `top10` | number (double) | The top-10 value. |
| `top3` | number (double) | The top-3 value. |
| `top5` | number (double) | The top-5 value. |

### `GoogleCloudDiscoveryengineV1alphaQuery` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the server accepted this query. |
| `parts` | `array<GoogleCloudDiscoveryengineV1alphaQueryPart>` | Query content parts. |
| `queryId` | string | Output only. Unique Id for the query. |
| `text` | string | Plain text. |

### `GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `metricUsages` | `array<GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponseMetricUsage>` | A list of metric usages, one for each requested resource type that has data in the requested time range. |

### `GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponseDatedUsage` fields

| Field | Type | Description |
|---|---|---|
| `date` | GoogleTypeDate | The date of the usage. |
| `usage` | number (double) | The usage value on the date. |

### `GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponseMetricUsage` fields

| Field | Type | Description |
|---|---|---|
| `datedUsages` | `array<GoogleCloudDiscoveryengineV1alphaQueryConfigurablePricingUsageStatsResponseDatedUsage>` | The list of usages for this resource type, chronologically sorted by date. This is populated for metrics with daily aggregation like DAILY_MDN_QPM. |
| `metricType` | string enum | The metric type. Values: `BILLING_METRIC_TYPE_UNSPECIFIED`, `DAILY_MDN_QPM`, `DAILY_MIN_QPM`, `DAILY_MAX_QPM`, `DAILY_SEARCH_REQUEST`, `TOTAL_STORAGE`. |
| `totalUsage` | number (double) | The total usage for this resource type. This is populated for metrics like TOTAL_STORAGE. |

### `GoogleCloudDiscoveryengineV1alphaQueryPart` fields

| Field | Type | Description |
|---|---|---|
| `documentReference` | GoogleCloudDiscoveryengineV1alphaQueryPartDocumentReference | Other VAIS Document references. |
| `driveDocumentReference` | GoogleCloudDiscoveryengineV1alphaQueryPartDriveDocumentReference | Reference to a Google Drive document. |
| `mimeType` | string | Optional. The IANA standard MIME type of the data. See https://www.iana.org/assignments/media-types/media-types.xhtml. This field is optional. If not set, the default assumed MIME type is "text/plain" for the "data" field. |
| `personReference` | GoogleCloudDiscoveryengineV1alphaQueryPartPersonReference | Reference to a person. |
| `text` | string | Text content. |
| `uiJsonPayload` | string | This field is expected to be a ui message in JSON format. As of Q1 2026, ui_json_payload is only supported for A2UI messages. |
| `userSuppliedSobiArtifactReference` | GoogleCloudDiscoveryengineV1alphaQueryPartUserSuppliedSobiArtifactReference | Reference to a user-supplied file attached to a long-running-agent (Sobi) task. See `UserSuppliedSobiArtifactReference` above. |

### `GoogleCloudDiscoveryengineV1alphaQueryPartDocumentReference` fields

| Field | Type | Description |
|---|---|---|
| `destinationUri` | string | The destination uri of the reference. |
| `displayTitle` | string | The display title of the reference. |
| `documentName` | string | The full resource name of the document. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}`. |
| `fileId` | string | Output only. The file id of the document data stored in the session context files. |
| `iconUri` | string | The icon uri of the reference. |
| `urlForConnector` | string | Input only. The url_for_connector of the document returned by Federated Search. |

### `GoogleCloudDiscoveryengineV1alphaQueryPartDriveDocumentReference` fields

| Field | Type | Description |
|---|---|---|
| `destinationUri` | string | The destination uri of the reference. |
| `displayTitle` | string | The display title of the reference. |
| `documentName` | string | The full resource name of the document. Format: `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. |
| `driveId` | string | The Drive id of the document. |
| `fileId` | string | Output only. The file id of the Drive document data stored in the session context files. |
| `iconUri` | string | The icon uri of the Drive document reference. |

### `GoogleCloudDiscoveryengineV1alphaQueryPartPersonReference` fields

| Field | Type | Description |
|---|---|---|
| `destinationUri` | string | The destination uri of the person. |
| `displayName` | string | The display name of the person. |
| `displayPhotoUri` | string | The display photo url of the person. |
| `documentName` | string | The full resource name of the person. Format: `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. |
| `email` | string | The email of the person. |
| `fileId` | string | Output only. The file id of the person data stored in the session context files. |
| `personId` | string | The person id of the person. |

### `GoogleCloudDiscoveryengineV1alphaQueryPartUserSuppliedSobiArtifactReference` fields

| Field | Type | Description |
|---|---|---|
| `fileName` | string | Required. Client-supplied filename. Unique per task within the user-supplied artifact set (UI dedupes before upload). Doubles as the artifact identifier used to look up the artifact on `Task.artifacts`. The `_name` suffix is deliberate and the AIP-122 lint is suppressed: this field is not a resource name (which is what AIP-122 reserves the bare `name` for). It is the literal filename, and it serves as the join key against `AgentArtifact.name` on the backing Sobi task -- a structural role that `title` or `display_name` would not communicate to a client picking what to send. The internal mirror (`cloud/ml/discoveryengine/schema/assistant.proto`) uses the same field name so the round-trip converter stays name-for-name. |
| `mimeType` | string | Optional. IANA MIME type. Used for icon/preview rendering. |

### `GoogleCloudDiscoveryengineV1alphaRankRequest` fields

| Field | Type | Description |
|---|---|---|
| `ignoreRecordDetailsInResponse` | boolean | If true, the response will contain only record ID and score. By default, it is false, the response will contain record details. |
| `model` | string | The identifier of the model to use. It is one of: \* `semantic-ranker-512@latest`: Semantic ranking model with maximum input token size 512. It is set to `semantic-ranker-512@latest` by default if unspecified (the ranking guide gives `semantic-ranker-default@latest` as the default; set `model` explicitly when you need a specific model; see Notes). |
| `query` | string | The query to use. |
| `records` | `array<GoogleCloudDiscoveryengineV1alphaRankingRecord>` | Required. A list of records to rank. |
| `topN` | integer (int32) | The number of results to return. If this is unset or no bigger than zero, returns all results. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1alphaRankResponse` fields

| Field | Type | Description |
|---|---|---|
| `records` | `array<GoogleCloudDiscoveryengineV1alphaRankingRecord>` | A list of records sorted by descending score. |

### `GoogleCloudDiscoveryengineV1alphaRankingRecord` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The content of the record. Empty by default. At least one of title or content should be set otherwise an INVALID_ARGUMENT error is thrown. |
| `id` | string | The unique ID to represent the record. |
| `score` | number (float) | The score of this record based on the given query and selected model. The score will be rounded to 4 decimal places. If the score is close to 0, it will be rounded to 0.00001 to avoid returning unset. |
| `title` | string | The title of the record. Empty by default. At least one of title or content should be set otherwise an INVALID_ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1alphaRecommendRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter for restricting recommendation results with a length limit of 5,000 characters. Currently, only filter expressions on the `filter_tags` attribute is supported. Examples: \* `(filter_tags: ANY("Red", "Blue") OR filter_tags: ANY("Hot", "Cold"))` \* `(filter_tags: ANY("Red", "Blue")) AND NOT (filter_tags: ANY("Green"))` If `attributeFilteringSyntax` is set to true under the `params` field, then attribute-based expressions are expected instead of the above described tag-based syntax. Examples: \* (language: ANY("en", "es")) AND NOT (categories: ANY("Movie")) \* (available: true) AND (language: ANY("en", "es")) OR (categories: ANY("Movie")) If your filter blocks all results, the API returns generic (unfiltered) popular Documents (the `params` description of the same request says `strictFiltering` is true by default, which returns empty results instead; set `params.strictFiltering` explicitly to get the behavior you need; see Notes). If you only want results strictly matching the filters, set `strictFiltering` to `true` in RecommendRequest.params to receive empty results instead. Note that the API never returns Documents with `storageStatus` as `EXPIRED` or `DELETED` regardless of filter choices. |
| `pageSize` | integer (int32) | Maximum number of results to return. Set this property to the number of recommendation results needed. If zero, the service chooses a reasonable default. The maximum allowed value is 100. Values above 100 are set to 100. |
| `params` | `map<string, any>` | Additional domain specific parameters for the recommendations. Allowed values: \* `returnDocument`: Boolean. If set to `true`, the associated Document object is returned in RecommendResponse.RecommendationResult.document. \* `returnScore`: Boolean. If set to true, the recommendation score corresponding to each returned Document is set in RecommendResponse.RecommendationResult.metadata. The given score indicates the probability of a Document conversion given the user's context and history. \* `strictFiltering`: Boolean. True by default (the `filter` description of the same request implies the opposite when `params` is omitted, so the default is unconfirmed; set it explicitly, `true` for only matching results; see Notes). If set to `false`, the service returns generic (unfiltered) popular Documents instead of empty if your filter blocks all recommendation results. \* `diversityLevel`: String. Default empty. If set to be non-empty, then it needs to be one of: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` This gives request-level control and adjusts recommendation results based on Document category. \* `attributeFilteringSyntax`: Boolean. False by default. If set to true, the `filter` field is interpreted according to the new, attribute-based syntax. |
| `userEvent` | GoogleCloudDiscoveryengineV1alphaUserEvent | Required. Context about the user, what they are looking at and what action they took to trigger the Recommend request. Note that this user event detail won't be ingested to userEvent logs. Thus, a separate userEvent write request is required for event logging. Don't set UserEvent.user_pseudo_id or UserEvent.user_info.user_id to the same fixed ID for different users. If you are trying to receive non-personalized recommendations (not recommended; this can negatively impact model performance), instead set UserEvent.user_pseudo_id to a random unique ID and leave UserEvent.user_info.user_id unset. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Requirements for labels (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `validateOnly` | boolean | Use validate only mode for this recommendation query. If set to `true`, a fake model is used that returns arbitrary Document IDs. Note that the validate only mode should only be used for testing the API, or if the model is not ready. |

### `GoogleCloudDiscoveryengineV1alphaRecommendResponse` fields

| Field | Type | Description |
|---|---|---|
| `attributionToken` | string | A unique attribution token. This should be included in the UserEvent logs resulting from this recommendation, which enables accurate attribution of recommendation model performance. |
| `missingIds` | `array<string>` | IDs of documents in the request that were missing from the default Branch associated with the requested ServingConfig. |
| `results` | `array<GoogleCloudDiscoveryengineV1alphaRecommendResponseRecommendationResult>` | A list of recommended Documents. The order represents the ranking (from the most relevant Document to the least). |
| `validateOnly` | boolean | True if RecommendRequest.validate_only was set. |

### `GoogleCloudDiscoveryengineV1alphaRecommendResponseRecommendationResult` fields

| Field | Type | Description |
|---|---|---|
| `document` | GoogleCloudDiscoveryengineV1alphaDocument | Set if `returnDocument` is set to true in RecommendRequest.params. |
| `id` | string | Resource ID of the recommended Document. |
| `metadata` | `map<string, any>` | Additional Document metadata or annotations. Possible values: \* `score`: Recommendation score in double value. Is set if `returnScore` is set to true in RecommendRequest.params. |

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `invalidUris` | `array<string>` | Unique URIs in the request that have invalid format. Sample limited to 1000. |
| `invalidUrisCount` | integer (int32) | Total number of unique URIs in the request that have invalid format. |
| `noindexUris` | `array<string>` | URIs that have no index meta tag. Sample limited to 1000. |
| `noindexUrisCount` | integer (int32) | Total number of URIs that have no index meta tag. |
| `pendingCount` | integer (int32) | Total number of URIs that have yet to be crawled. |
| `quotaExceededCount` | integer (int32) | Total number of URIs that were rejected due to insufficient indexing resources. |
| `successCount` | integer (int32) | Total number of URIs that have been crawled so far. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |
| `urisNotMatchingTargetSites` | `array<string>` | Unique URIs in the request that don't match any TargetSite in the DataStore, only match TargetSites that haven't been fully indexed, or match a TargetSite with type EXCLUDE. Sample limited to 1000. |
| `urisNotMatchingTargetSitesCount` | integer (int32) | Total number of URIs that don't match any TargetSites. |
| `validUrisCount` | integer (int32) | Total number of unique URIs in the request that are not in invalid_uris. |

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisRequest` fields

| Field | Type | Description |
|---|---|---|
| `siteCredential` | string | Optional. Credential id to use for crawling. |
| `uris` | `array<string>` | Required. List of URIs to crawl. At most 10K URIs are supported, otherwise an INVALID_ARGUMENT error is thrown. Each URI should match at least one TargetSite in `site_search_engine`. |

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponse` fields

| Field | Type | Description |
|---|---|---|
| `failedUris` | `array<string>` | URIs that were not crawled before the LRO terminated. |
| `failureSamples` | `array<GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponseFailureInfo>` | Details for a sample of up to 10 `failed_uris`. |

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponseFailureInfo` fields

| Field | Type | Description |
|---|---|---|
| `failureReasons` | `array<GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponseFailureInfoFailureReason>` | List of failure reasons by corpus type (e.g. desktop, mobile). |
| `uri` | string | URI that failed to be crawled. |

### `GoogleCloudDiscoveryengineV1alphaRecrawlUrisResponseFailureInfoFailureReason` fields

| Field | Type | Description |
|---|---|---|
| `corpusType` | string enum | DESKTOP, MOBILE, or CORPUS_TYPE_UNSPECIFIED. Values: `CORPUS_TYPE_UNSPECIFIED`, `DESKTOP`, `MOBILE`. |
| `errorMessage` | string | Reason why the URI was not crawled. |

### `GoogleCloudDiscoveryengineV1alphaRefreshTokenInfo` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The connection for which this token applies. |
| `scopes` | `array<string>` | The list of scopes for this token. |

### `GoogleCloudDiscoveryengineV1alphaRemoveDedicatedCrawlRateMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaRemoveDedicatedCrawlRateRequest` fields

| Field | Type | Description |
|---|---|---|
| `crawlRateScope` | string | Required. The scope of the crawl rate change. Currently, only domain and host name are supported. A domain name example: `example.com`. A host name example: `www.example.com`. Please do not include `/` in the domain or host name. |

### `GoogleCloudDiscoveryengineV1alphaRemoveDedicatedCrawlRateResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Errors from service when handling the request. |
| `state` | string enum | Output only. The state of the response. Values: `STATE_UNSPECIFIED`, `SUCCEEDED`, `FAILED`. |

### `GoogleCloudDiscoveryengineV1alphaRemovePatientFilterRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore does not have a patient filter, a NOT_FOUND error will be returned |
| `filterGroups` | `array<string>` | Required. Names of the Group resources to use as a basis for the list of patients to remove from the patient filter, in format `projects/{project_id}/locations/{location_id}/datasets/{dataset_id}/fhirStores/{fhir_store_id}/fhir/Group/{group_id}`. if the caller does not have permission to access the FHIR store, regardless of whether it exists, PERMISSION_DENIED error is returned. If the discovery engine service account does not have permission to access the FHIR store, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the group is not found at the location, a RESOURCE_NOT_FOUND error will be returned. The filter group must be a FHIR resource name of type Group, and the list of IDs to remove will be constructed from the direct members of the group which are Patient resources. |

### `GoogleCloudDiscoveryengineV1alphaRemoveSuggestionRequest` fields

| Field | Type | Description |
|---|---|---|
| `removeAllSearchHistorySuggestions` | boolean | Remove all search history suggestions for the user. |
| `removeTime` | string (google-datetime) | Required. Time at which the suggestion was removed. If not set, the current time will be used. |
| `searchHistorySuggestion` | string | The search history suggestion to be removed. |
| `userInfo` | GoogleCloudDiscoveryengineV1alphaUserInfo | Optional. Information about the end user. This should be the same identifier information as UserEvent.user_info and SearchRequest.user_info. |
| `userPseudoId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and SearchRequest.user_pseudo_id. The field must be a UTF-8 encoded string with a length limit of 128. |

### `GoogleCloudDiscoveryengineV1alphaReplacePatientFilterRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore already has a patient filter, an ALREADY_EXISTS error will be returned. |
| `filterGroups` | `array<string>` | Required. Names of the Group resources to use as a basis for the list of patients for the new patient filter, in format `projects/{project_id}/locations/{location_id}/datasets/{dataset_id}/fhirStores/{fhir_store_id}/fhir/Group/{group_id}`. if the caller does not have permission to access the FHIR store, regardless of whether it exists, PERMISSION_DENIED error is returned. If the discovery engine service account does not have permission to access the FHIR store, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the group is not found at the location, a RESOURCE_NOT_FOUND error will be returned. The filter group must be a FHIR resource name of type Group, and the new filter will be constructed from the direct members of the group which are Patient resources. |

### `GoogleCloudDiscoveryengineV1alphaReply` fields

| Field | Type | Description |
|---|---|---|
| `references` | `array<GoogleCloudDiscoveryengineV1alphaReplyReference>` | References in the reply. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `reply` | string | DEPRECATED: use `summary` instead. Text reply. |
| `summary` | GoogleCloudDiscoveryengineV1alphaSearchResponseSummary | Summary based on search results. |

### `GoogleCloudDiscoveryengineV1alphaReplyReference` fields

| Field | Type | Description |
|---|---|---|
| `anchorText` | string | Anchor text. |
| `end` | integer (int32) | Anchor text end index. |
| `start` | integer (int32) | Anchor text start index. |
| `uri` | string | URI link reference. |

### `GoogleCloudDiscoveryengineV1alphaReportConsentChangeRequest` fields

| Field | Type | Description |
|---|---|---|
| `consentChangeAction` | string enum | Required. Whether customer decides to accept or decline service term. At this moment, only accept action is supported. Values: `CONSENT_CHANGE_ACTION_UNSPECIFIED`, `ACCEPT`. |
| `serviceTermId` | string | Required. The unique identifier of the terms of service to update. Available term ids: \* `GA_DATA_USE_TERMS`: Terms for data use (https://cloud.google.com/retail/data-use-terms). When using this service term id, the acceptable service_term_version to provide is `2022-11-23`. |
| `serviceTermVersion` | string | Required. The version string of the terms of service to update. |

### `GoogleCloudDiscoveryengineV1alphaRequirement` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GoogleTypeExpr | The condition for evaluating the requirement result. Variables in the expression should be provided by `metrics_bindings` or `threshold_bindings`. Where `metrics_bindings` are used for computed metrics and `threshold_bindings` are used to define thresholds for corresponding `metric_bindings`. |
| `description` | string | The description of the requirement. |
| `displayName` | string | The name of the requirement. |
| `metricBindings` | `array<GoogleCloudDiscoveryengineV1alphaRequirementMetricBinding>` | A list of the metric bindings to be used in `condition`. |
| `severity` | `array<string>` | The severity of errors if the requirement is not met. It must be ordered from the most strict to the least strict. Examples: \* `BLOCKING` \* `CRITICAL` \* `WARNING` All thresholds in the requirement must have all the severity here. |
| `thresholdBindings` | `array<GoogleCloudDiscoveryengineV1alphaRequirementThresholdBinding>` | A list of threshold bindings to be used in `condition`. |
| `type` | string | The requirement type, used as an identifier. Must be unique. The type should prefix with service name to avoid possible collision. It's encouraged to use natural hierarchical grouping for similar requirements. Examples: \* `library.googleapis.com/books/min_available_books` \* `discoveryengine.googleapis.com/media_rec/recommended_for_you/conversion_rate` |
| `violationSamplesBindings` | `array<GoogleCloudDiscoveryengineV1alphaRequirementViolationSamplesBinding>` | A list of the metric bindings to be used in `condition`. |

### `GoogleCloudDiscoveryengineV1alphaRequirementMetricBinding` fields

| Field | Type | Description |
|---|---|---|
| `category` | string | The category of the metric's target resource. Example: "Events" |
| `description` | string | Human readable description of the corresponding metric filter. |
| `metricFilter` | string | The filter string used for metrics query. Example: "metric.type = \\"discoveryengine.googleapis.com/events/day_count\\" AND " "metric.conditions.time_range = \\"NINETY_DAYS\\"" |
| `resourceType` | string | The resource being monitored for the metric. |
| `variableId` | string | The variable id to be referenced in `condition`. |

### `GoogleCloudDiscoveryengineV1alphaRequirementThresholdBinding` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Human readable description of the corresponding threshold and sub-requirement. |
| `thresholdValues` | `array<GoogleCloudDiscoveryengineV1alphaRequirementThresholdBindingThresholdValue>` | The values of the threshold. The values should be ordered from the most strict to the least strict. |
| `variableId` | string | The variable id to be referenced in `condition`. Must be unique across all `metric_bindings` and `threshold_bindings`. |

### `GoogleCloudDiscoveryengineV1alphaRequirementThresholdBindingThresholdValue` fields

| Field | Type | Description |
|---|---|---|
| `severity` | string | The severity of errors if the threshold is not met. It should be one of the `severity` fields in the requirement. |
| `value` | number (double) | The value of the threshold. |

### `GoogleCloudDiscoveryengineV1alphaRequirementViolationSamplesBinding` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of this sample binding. Used by the UI to render user friendly descriptions for each requirement condition. Should be less than 128 characters long. |
| `sampleFilter` | string | The filter string used for samples query. Example: "sample.type = \\"retail.googleapis.com/user_event\\" AND " "sample.labels.event_type = \\"PURCHASE\\" " |
| `variableId` | string | The variable id to be referenced in `condition`. |

### `GoogleCloudDiscoveryengineV1alphaResumeExperimentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `updateTime` | string (google-datetime) | Output only. The time the operation was last updated. |

### `GoogleCloudDiscoveryengineV1alphaRetractLicenseConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `fullRetract` | boolean | Optional. If set to true, retract the entire license config. Otherwise, retract the specified license count. |
| `licenseConfig` | string | Required. Full resource name of LicenseConfig. Format: `projects/{project}/locations/{location}/licenseConfigs/{license_config_id}`. |
| `licenseCount` | string (int64) | Optional. The number of licenses to retract. Only used when full_retract is false. |

### `GoogleCloudDiscoveryengineV1alphaRetractLicenseConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `licenseConfig` | GoogleCloudDiscoveryengineV1alphaLicenseConfig | The updated LicenseConfig. |

### `GoogleCloudDiscoveryengineV1alphaSafetyRating` fields

| Field | Type | Description |
|---|---|---|
| `blocked` | boolean | Output only. Indicates whether the content was filtered out because of this rating. |
| `category` | string enum | Output only. Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `probability` | string enum | Output only. Harm probability levels in the content. Values: `HARM_PROBABILITY_UNSPECIFIED`, `NEGLIGIBLE`, `LOW`, `MEDIUM`, `HIGH`. |
| `probabilityScore` | number (float) | Output only. Harm probability score. |
| `severity` | string enum | Output only. Harm severity levels in the content. Values: `HARM_SEVERITY_UNSPECIFIED`, `HARM_SEVERITY_NEGLIGIBLE`, `HARM_SEVERITY_LOW`, `HARM_SEVERITY_MEDIUM`, `HARM_SEVERITY_HIGH`. |
| `severityScore` | number (float) | Output only. Harm severity score. |

### `GoogleCloudDiscoveryengineV1alphaSampleQuery` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the SampleQuery was created at. |
| `name` | string | Identifier. The full resource name of the sample query, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}/sampleQueries/{sample_query}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `queryEntry` | GoogleCloudDiscoveryengineV1alphaSampleQueryQueryEntry | The query entry. |

### `GoogleCloudDiscoveryengineV1alphaSampleQueryQueryEntry` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | Required. The query. |
| `targets` | `array<GoogleCloudDiscoveryengineV1alphaSampleQueryQueryEntryTarget>` | List of targets for the query. |

### `GoogleCloudDiscoveryengineV1alphaSampleQueryQueryEntryTarget` fields

| Field | Type | Description |
|---|---|---|
| `pageNumbers` | `array<integer (int32)>` | Expected page numbers of the target. Each page number must be non negative. |
| `score` | number (double) | Relevance score of the target. |
| `uri` | string | Expected uri of the target. This field must be a UTF-8 encoded string with a length limit of 2048 characters. Example of valid uris: `https://example.com/abc`, `gcs://example/example.pdf`. |

### `GoogleCloudDiscoveryengineV1alphaSampleQuerySet` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the SampleQuerySet was created at. |
| `description` | string | The description of the SampleQuerySet. |
| `displayName` | string | Required. The sample query set display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. |
| `name` | string | Identifier. The full resource name of the SampleQuerySet, in the format of `projects/{project}/locations/{location}/sampleQuerySets/{sample_query_set}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1alphaSchema` fields

| Field | Type | Description |
|---|---|---|
| `fieldConfigs` | `array<GoogleCloudDiscoveryengineV1alphaFieldConfig>` | Output only. Configurations for fields of the schema. |
| `jsonSchema` | string | The JSON representation of the schema. |
| `name` | string | Immutable. The full resource name of the schema, in the format of `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/schemas/{schema}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `structSchema` | `map<string, any>` | The structured representation of the schema. |

### `GoogleCloudDiscoveryengineV1alphaSearchInfo` fields

| Field | Type | Description |
|---|---|---|
| `offset` | integer (int32) | An integer that specifies the current offset for pagination (the 0-indexed starting location, amongst the products deemed by the API as relevant). See SearchRequest.offset for definition. If this field is negative, an `INVALID_ARGUMENT` is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `orderBy` | string | The order in which products are returned, if applicable. See SearchRequest.order_by for definition and syntax. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. This can only be set for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `searchQuery` | string | Optional. The user's search query. See SearchRequest.query for definition. The value must be a UTF-8 encoded string with a length limit of 5,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. At least one of search_query or PageInfo.page_category is required for `search` events. Other event types should not set this field. Otherwise, an `INVALID_ARGUMENT` error is returned. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of 22 types (`GoogleCloudDiscoveryengineV1alphaListAgentsResponse` … `GoogleCloudDiscoveryengineV1alphaListUserLicensesResponse`) end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Source inconsistency: the `filter` description of `RecommendRequest` says that when the filter blocks all results "the API returns generic (unfiltered) popular Documents" unless `strictFiltering` is set to `true`, while its `params` description says "`strictFiltering`: Boolean. True by default. If set to `false`, the service returns generic (unfiltered) popular Documents instead of empty"; which applies when `params` is omitted is not stated, so set `params.strictFiltering` to `true` when you want only results that match the filter, or `false` when you want popular documents as a fallback.
- Source inconsistency: the `model` description of `RankRequest` lists only `semantic-ranker-512@latest` and calls it the default, while the ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking, see `ranking.md`) uses `semantic-ranker-default@latest` as the default and in its request examples; set `model` explicitly.
- Added to the Discovery description: the `FULL` value of `reconciliationMode` is described as "Calculates diff and replaces the entire document dataset. Existing documents may be deleted if they are not present in the source location." (its `enumDescriptions` entry); the table repeats this where `autoGenerateIds` recommends `FULL` and in the `reconciliationMode` row, because an import of only new or changed documents in `FULL` mode can delete the others.
- Corrected from the Discovery document: the `gcsSource` description of `ImportSuggestionDenyListEntriesRequest` names the field `gcs_source.schema`, but `GcsSource` has no `schema` field; its fields are `dataSchema` and `inputUris` (proto `data_schema`), so the table writes `gcsSource.dataSchema`.
- Added to the Discovery description: the `force` description of `PurgeUserEventsRequest` says the field "is currently not supported" and that purge requests "will permanently delete all purgeable events", and describes what `force: false` will do "once the development is complete"; the table therefore states that today `force: false` or an omitted `force` still deletes the matching events. Confirm the `filter` before you send the request (see `references/user-events-autocomplete/manage-user-events.md`).
- Adapted from the Discovery document: `mediaProgressDuration` is a `google.protobuf.Duration` (`format: google-duration`); the description sets its proto field `seconds`, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"mediaProgressDuration": "90s"`.
- Clarified from the Discovery document: the `region` description of the language info ends "`en` -> ``." with an empty code span, as does the comment in google/cloud/discoveryengine/v1beta/data_store.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/data_store.proto); for a tag with no region, `region` holds the empty string (the proto3 default for `string`), and under the proto3 JSON mapping a field with its default value may be left out of the response.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaReply.references` (v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaReply.reply` (v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: use `summary` instead."
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
