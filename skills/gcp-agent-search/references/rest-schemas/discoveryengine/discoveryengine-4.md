---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 4/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationSource`

- Citation source.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryReference`

- Document reference.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryReferenceChunkContent`

- Chunk content.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSummarySafetyAttributes`

- Safety Attribute categories and their associated confidence scores.
- Version: v1

### `GoogleCloudDiscoveryengineV1SearchResponseSummarySummaryWithMetadata`

- Summary with metadata information.
- Version: v1

### `GoogleCloudDiscoveryengineV1ServingConfig`

- Configures metadata that is used to generate serving time results (e.g. search results or recommendation predictions). The ServingConfig is passed in the search and predict request and generates results.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ServingConfigGenericConfig`

- Specifies the configurations needed for Generic Discovery.Currently we support: \* `content_search_spec`: configuration for generic content search.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ServingConfigMediaConfig`

- Specifies the configurations needed for Media Discovery. Currently we support: \* `demote_content_watched`: Threshold for watched content demotion. Customers can specify if using watched content demotion or use viewed detail page. Using the content watched demotion, customers need to specify the watched minutes or percentage exceeds the threshold, the content will be demoted in the recommendation result. \* `promote_fresh_content`: cutoff days for fresh content promotion. Customers can specify if using content freshness promotion. If the content was published within the cutoff days, the content will be promoted in the recommendation result. Can only be set if SolutionType is SOLUTION_TYPE_RECOMMENDATION.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1Session`

- External session proto definition.
- Version: v1

### `GoogleCloudDiscoveryengineV1SessionConfig`

- Configuration for the session.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SessionConfigSessionTtl`

- Defines the TTL for sessions.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SessionTurn`

- Represents a turn, including a query from the user and a answer from service.
- Version: v1

### `GoogleCloudDiscoveryengineV1SetUpDataConnectorMetadata`

- Metadata for DataConnectorService.SetUpDataConnector method.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1SetUpDataConnectorRequest`

- Request for DataConnectorService.SetUpDataConnector method.
- Version: v1

### `GoogleCloudDiscoveryengineV1SingleRegionKey`

- Metadata for single-regional CMEKs.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SiteSearchEngine`

- SiteSearchEngine captures DataStore level site search persisting configurations. It is a singleton value per data store.
- Version: v1

### `GoogleCloudDiscoveryengineV1SiteVerificationInfo`

- Verification information for target sites in advanced site search.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1Sitemap`

- A sitemap for the SiteSearchEngine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1SpannerSource`

- The Spanner source for importing data
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistRequest`

- Request for the AssistantService.StreamAssist method.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistRequestAgentsSpec`

- Specification of agents that are used to serve the request.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistRequestAgentsSpecAgentSpec`

- Specification of an agent.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistRequestGenerationSpec`

- Assistant generation specification for the request. This allows to override the default generation configuration at the engine level.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpec`

- Specification of tools that are used to serve the request.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecImageGenerationSpec`

- Specification of the image generation tool.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecVertexAiSearchSpec`

- Specification of the Vertex AI Search tool.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecVideoGenerationSpec`

- Specification of the video generation tool.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecWebGroundingSpec`

- Specification of the web grounding tool.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1StreamAssistResponse`

- Response for the AssistantService.StreamAssist method.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistResponseConnectorAuthError`

- Describes an authentication error for a specific data connector.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistResponseInvokedSkill`

- Represents a skill used during the assist call.
- Version: v1

### `GoogleCloudDiscoveryengineV1StreamAssistResponseSessionInfo`

- Information about the session.
- Version: v1

### `GoogleCloudDiscoveryengineV1SuggestionDenyListEntry`

- Suggestion deny list entry identifying the phrase to block from suggestions and the applied operation for the phrase.
- Version: v1

### `GoogleCloudDiscoveryengineV1TargetSite`

- A target site for the SiteSearchEngine.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1TargetSiteFailureReason`

- Site search indexing failure reasons.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1TargetSiteFailureReasonQuotaFailure`

- Failed due to insufficient quota.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1Tenant`

- Tenant information for a connector source. This includes some of the same information stored in the Credential message, but is limited to only what is needed to provide a list of accessible tenants to the user.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1TextInput`

- Defines text input.
- Version: v1

### `GoogleCloudDiscoveryengineV1TrainCustomModelMetadata`

- Metadata related to the progress of the TrainCustomModel operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1TrainCustomModelRequest`

- Request message for SearchTuningService.TrainCustomModel method.
- Version: v1

### `GoogleCloudDiscoveryengineV1TrainCustomModelRequestGcsTrainingInput`

- Cloud Storage training data input.
- Version: v1

### `GoogleCloudDiscoveryengineV1TrainCustomModelResponse`

- Response of the TrainCustomModelRequest. This message is returned by the google.longrunning.Operations.response field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1TransactionInfo`

- A transaction represents the entire purchase transaction.
- Version: v1

### `GoogleCloudDiscoveryengineV1UpdateCmekConfigMetadata`

- Metadata related to the progress of the CmekConfigService.UpdateCmekConfig operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1UpdateSchemaMetadata`

- Metadata for UpdateSchema LRO.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1UpdateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.UpdateTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1UserEvent`

- UserEvent captures all metadata information Discovery Engine API needs to know about how end users interact with your website.
- Version: v1

### `GoogleCloudDiscoveryengineV1UserInfo`

- Information of an end user.
- Version: v1

### `GoogleCloudDiscoveryengineV1UserInfoPreciseLocation`

- Precise location info with multiple representation options.
- Version: v1

### `GoogleCloudDiscoveryengineV1UserLicense`

- User License information assigned by the admin.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1UserStore`

- Configures metadata that is used for End User entities.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1WidgetConfig`

- WidgetConfig captures configs at the Widget level.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigAccessSettings`

- Describes widget access settings.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigAssistantSettings`

- Describes the assistant settings of the widget.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigBatchAuthStatus`

- Describes the batch authorization status for a batch_authorization_group.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigCollectionComponent`

- Read-only collection component that contains data store collections fields that may be used for filtering. For SaaS / Business engines, when `LookupWidgetConfig` is called with `view = WITH_AVAILABLE_CONNECTORS`, instances of this message are also used to represent synthetic placeholder entries for connectors the caller may attach but has not yet attached. Placeholder entries have `connector_auth_state.auth_state == AUTH_STATE_UNSPECIFIED` (or `NO_AUTH`), an empty `connector_auth_state.authorization_uri` (the widget calls `WidgetBuildAuthorizationUrl` on the user's "Connect" click), and synthetic placeholder values in `name` / `id` (see field comments). Fields that only make sense for materialized connectors (`data_store_components`, `tenant`, `action_connector`) are left unset for placeholder entries.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigConnectorAuthState`

- Read-only connector in CollectionComponent auth state.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigCustomerProvidedConfig`

- Customer provided configurations.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigDataStoreComponent`

- Read-only data store component that contains data stores fields that may be used for filtering, it's the child of `CollectionComponent`.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigDataStoreUiConfig`

- UI component configuration for data store.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigFacetField`

- Facet fields that store the mapping of fields to end user widget appearance.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigHomepageSetting`

- Describes the homepage setting of the widget. It includes all homepage related settings and configurations, such as shortcuts.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigHomepageSettingShortcut`

- Describes an entity of shortcut (aka pinned content) on the homepage. The home page will render these shortcuts in the same order as what the API returns. If a customer wants to reorder or remove a shortcut, the UI should always provide the new full list of shortcuts.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigImage`

- Options to store an image.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigNode`

- Represents a single reusable computational or logical unit.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUIComponentField`

- Facet field that maps to a UI Component.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiBrandingSettings`

- Describes widget UI branding settings.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettings`

- Describes general widget (or web app) UI settings as seen in the cloud console UI configuration page.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsFeatureToggleInfo`

- The resolved, server-side view of the feature toggle registry containing detailed info about each feature.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsFeatureToggleInfoFeatureToggle`

- A single feature toggle with its server-provided metadata.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsGenerativeAnswerConfig`

- Describes configuration for generative answer.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfo`

- The resolved, server-side view of model selector configuration for the end-user. The backend computes this per-request by applying, in order: Mendel flag evaluation, regional availability rules based on the engine's location, and admin-panel overrides from `model_configs`. The backend is the single source of truth for this configuration; clients should render `resolved_models` directly in the model selector dropdown, in the order provided, without applying their own filtering, ordering, or localization.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfoResolvedModel`

- A single model that is resolved to be available to the end-user in the model selector, with all of its localized display metadata.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfoResolvedModelAdminView`

- Admin-surface metadata. Populated only when the request originates from the Cloud Console admin "Feature Control" page; left unset for end-user surfaces (Web, Mobile). Lets the admin page render its toggle table directly from the backend instead of a hardcoded client-side registry.
- Version: v1

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsSearchAddonSpec`

- SearchAddonSpec is used to disable add-ons for search. By default, if this field is not specified, add-ons are enabled wherever applicable.
- Version: v1

### `GoogleCloudDiscoveryengineV1WorkspaceConfig`

- Config to store data store type configuration for workspace data
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaA2AAgentDefinition`

- Stored definition of an agent that uses A2A.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaA2AAgentDefinitionCloudMarketplaceConfig`

- Configuration specific to agents that are deployed from Cloud Marketplace.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAclConfig`

- Access Control Configuration.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAcquireAccessTokenRequest`

- Request message for the DataConnectorService.AcquireAccessToken method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAcquireAccessTokenResponse`

- Response message for the DataConnectorService.AcquireAccessToken method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAcquireProgramsRequest`

- Request message for AlphaEvolveService.AcquirePrograms.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAcquireProgramsResponse`

- Response message for AlphaEvolveService.AcquirePrograms.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaActionConfig`

- Informations to support actions on the connector.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaActionConfigScopeList`

- Stores a list of scopes.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAddPatientFilterRequest`

- Request for DataStoreService.AddPatientFilter method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAdkAgentDefinition`

- Stores the definition of an agent that uses ADK and is deployed to Agent Engine (formerly known as Reasoning Engine).
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdkAgentDefinitionProvisionedReasoningEngine`

- Keeps track of the reasoning engine that the agent is connected to. This message is not intended to keep track of agent's lifecycle. Instead it is only used to define parameters to connect to the agent that is already deployed to a reasoning engine.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequest`

- Request message for CompletionService.AdvancedCompleteQuery method. .
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestBoostSpec`

- Specification to boost suggestions based on the condition of the suggestion.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestBoostSpecConditionBoostSpec`

- Boost applies to suggestions which match a condition.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestSuggestionTypeSpec`

- Specification of each suggestion type.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponse`

- Response message for CompletionService.AdvancedCompleteQuery method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseContentSuggestion`

- Suggestions as content.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponsePersonSuggestion`

- Suggestions as people.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseQuerySuggestion`

- Suggestions as search queries.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseRecentSearchSuggestion`

- Suggestions from recent search history.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAdvancedSiteSearchConfig`

- Configuration data for advance site search.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAgent`

- Performs a predefined, specific task.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAgentFile`

- Describes a file used internally by an agent as a context on each invocation.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAgentGatewaySetting`

- Agent Gateway setting, which may be attached to Gemini Enterprise resources for egress control of Gemini Enterprise agents to agents and tools outside of Gemini Enterprise.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAgentGatewaySettingAgentGatewayReference`

- Reference to an Agent Gateway resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAgentImage`

- Represents an image.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAgentSharingConfig`

- Sharing related configuration.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAgentStarterPrompt`

- The starter prompt suggestion to show the user on the landing page of the agent.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyConfig`

- The connector level alert config.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyConfigAlertEnrollment`

- The alert enrollment status.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyResourceConfig`

- The resource level alert config. Used in: \* UserLicense \* EngineUserData The AlertPolicyConfig in data connector is of same usage. No easy way to migrate.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyResourceConfigAlertEnrollment`

- The alert enrollment status.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlloyDbSource`

- AlloyDB source import data from.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationInsights`

- Evaluation insights for a program.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationInsightsAlphaEvolveEvaluationInsight`

- A single evaluation insight.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationScores`

- Contains the evaluation scores for the target metrics to optimize.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationScoresAlphaEvolveEvaluationScore`

- Score for a single metric.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperiment`

- An experiment is a single run of the AlphaEvolve agent, an evolutionary coding agent powered by LLM for algorithm discovery and optimization.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfig`

- Configuration of an experiment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettings`

- Evolution settings for the experiment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettingsParentSamplingConfig`

- Configuration for parent sampling.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettingsParentSamplingConfigParetoSamplingConfig`

- Configuration for Pareto sampling.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigGenerationSettings`

- Generation settings for the experiment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigGenerationSettingsModelConfig`

- Per-model configuration. Mutually exclusive with `model_mixture` and `model`: when `models` is set, both `model_mixture` and `model` must be left unset. The same allowed-model list and at-most-2-models rule as for `model_mixture` apply. In addition, each entry may specify a per-model `temperature` for LLM sampling. Unlike `model_mixture`, weights here are \*relative\*: only their ratios matter (the server normalizes them), so callers may use any positive numbers without having to ensure they sum to 1.0.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigRunSettings`

- Run settings for the experiment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentStats`

- Stats about the experiment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgram`

- Represents a single program to be used within the context of an AlphaEvolve experiment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramContent`

- A self-contained message containing the content of a program. Can represent a collection of files.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramEvaluation`

- Evaluation results for a program candidate.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramEvaluationSubmission`

- Evaluation submission for a program candidate.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveSourceFile`

- A single source file with its path, content and metadata.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnalyticsConfig`

- The customer controllable config for Analytics.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswer`

- Defines an answer.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerBlobAttachment`

- Stores binarydata attached to text answer, e.g. image, video, audio, etc.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerBlobAttachmentBlob`

- The media type and data of the blob.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerCitation`

- Citation info for a segment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerCitationSource`

- Citation source.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerGenerationSpec`

- The specification for answer generation.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerGenerationSpecUserDefinedClassifierSpec`

- The specification for user defined classifier.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerGroundingSupport`

- Grounding support for a claim in `answer_text`.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### Shape of `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationSource`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "referenceIndex": "string (int64)"
}
```

### Example `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationSource` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "referenceIndex": "0"
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationSource` fields

| Field | Type | Description |
|---|---|---|
| `referenceIndex` | string (int64) | Document reference index from SummaryWithMetadata.references. It is 0-indexed and the value will be zero if the reference_index is not set explicitly. |

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkContents` | `array<GoogleCloudDiscoveryengineV1SearchResponseSummaryReferenceChunkContent>` | List of cited chunk contents derived from document content. |
| `document` | string | Required. Document.name of the document. Full resource name of the referenced document, in the format `projects/*/locations/*/collections/*/dataStores/*/branches/*/documents/*`. |
| `title` | string | Title of the document. |
| `uri` | string | Cloud Storage or HTTP uri for the document. |

### `GoogleCloudDiscoveryengineV1SearchResponseSummaryReferenceChunkContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Chunk textual content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1SearchResponseSummarySafetyAttributes` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<string>` | The display names of Safety Attribute categories associated with the generated content. Order matches the Scores. |
| `scores` | `array<number (float)>` | The confidence scores of the each category, higher value means higher confidence. Order matches the Categories. |

### `GoogleCloudDiscoveryengineV1SearchResponseSummarySummaryWithMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citationMetadata` | GoogleCloudDiscoveryengineV1SearchResponseSummaryCitationMetadata | Citation metadata for given summary. |
| `references` | `array<GoogleCloudDiscoveryengineV1SearchResponseSummaryReference>` | Document References. |
| `summary` | string | Summary text with no citation information. |

### `GoogleCloudDiscoveryengineV1ServingConfig` fields

| Field | Type | Description |
|---|---|---|
| `answerGenerationSpec` | GoogleCloudDiscoveryengineV1AnswerGenerationSpec | Optional. The specification for answer generation. |
| `boostControlIds` | `array<string>` | Boost controls to use in serving path. All triggered boost controls will be applied. Boost controls must be in the same data store as the serving config. Maximum of 20 boost controls. |
| `createTime` | string (google-datetime) | Output only. ServingConfig created timestamp. |
| `displayName` | string | Required. The human readable serving config display name. Used in Discovery UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `dissociateControlIds` | `array<string>` | Condition do not associate specifications. If multiple do not associate conditions match, all matching do not associate controls in the list will execute. Order does not matter. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `diversityLevel` | string | How much diversity to use in recommendation model results e.g. `medium-diversity` or `high-diversity`. Currently supported values: \* `no-diversity` \* `low-diversity` \* `medium-diversity` \* `high-diversity` \* `auto-diversity` If not specified, we choose default based on recommendation model type. Default value: `no-diversity`. Can only be set if SolutionType is SOLUTION_TYPE_RECOMMENDATION. |
| `filterControlIds` | `array<string>` | Filter controls to use in serving path. All triggered filter controls will be applied. Filter controls must be in the same data store as the serving config. Maximum of 20 filter controls. |
| `genericConfig` | GoogleCloudDiscoveryengineV1ServingConfigGenericConfig | The GenericConfig of the serving configuration. |
| `ignoreControlIds` | `array<string>` | Condition ignore specifications. If multiple ignore conditions match, all matching ignore controls in the list will execute. Order does not matter. Maximum number of specifications is 100. |
| `mediaConfig` | GoogleCloudDiscoveryengineV1ServingConfigMediaConfig | The MediaConfig of the serving configuration. |
| `modelId` | string | The id of the model to use at serving time. Currently only RecommendationModels are supported. Can be changed but only to a compatible model (e.g. others-you-may-like CTR to others-you-may-like CVR). Required when SolutionType is SOLUTION_TYPE_RECOMMENDATION. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}/servingConfigs/{serving_config_id}` |
| `onewaySynonymsControlIds` | `array<string>` | Condition oneway synonyms specifications. If multiple oneway synonyms conditions match, all matching oneway synonyms controls in the list will execute. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `promoteControlIds` | `array<string>` | Condition promote specifications. Maximum number of specifications is 100. |
| `rankingExpression` | string | The ranking expression controls the customized ranking on retrieval documents. To leverage this, document embedding is required. The ranking expression setting in ServingConfig applies to all search requests served by the serving config. However, if `SearchRequest.ranking_expression` is specified, it overrides the ServingConfig ranking expression. The ranking expression is a single function or multiple functions that are joined by "+". \* ranking_expression = function, { " + ", function }; Supported functions: `double * relevance_score` and `double * dotProduct(embedding_field_path)` (list restored from the source proto; each item is one product term; see Notes) Function variables: \* `relevance_score`: pre-defined keywords, used for measure relevance between query and document (the custom ranking guide writes it as `relevanceScore` for `RANK_BY_EMBEDDING`; which spelling the API accepts is not stated, see Notes). \* `embedding_field_path`: the document embedding field used with query embedding vector. \* `dotProduct`: embedding function between embedding_field_path and query embedding vector. Example ranking expression: If document has an embedding field doc_embedding, the ranking expression could be `0.5 * relevance_score + 0.3 * dotProduct(doc_embedding)`. |
| `redirectControlIds` | `array<string>` | IDs of the redirect controls. Only the first triggered redirect action is applied, even if multiple apply. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `replacementControlIds` | `array<string>` | Condition replacement specifications. Applied according to the order in the list. A previously replaced term can not be re-replaced. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `solutionType` | string enum | Required. Immutable. Specifies the solution type that a serving config can be associated with. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `synonymsControlIds` | `array<string>` | Condition synonyms specifications. If multiple synonyms conditions match, all matching synonyms controls in the list will execute. Maximum number of specifications is 100. Can only be set if SolutionType is SOLUTION_TYPE_SEARCH. |
| `updateTime` | string (google-datetime) | Output only. ServingConfig updated timestamp. |

### `GoogleCloudDiscoveryengineV1ServingConfigGenericConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpec | Specifies the expected behavior of content search. Only valid for content-search enabled data store. |

### `GoogleCloudDiscoveryengineV1ServingConfigMediaConfig` fields

| Field | Type | Description |
|---|---|---|
| `contentFreshnessCutoffDays` | integer (int32) | Specifies the content freshness used for recommendation result. Contents will be demoted if contents were published for more than content freshness cutoff days. |
| `contentWatchedPercentageThreshold` | number (float) | Specifies the content watched percentage threshold for demotion. Threshold value must be between \[0, 1.0\] inclusive. |
| `contentWatchedSecondsThreshold` | number (float) | Specifies the content watched minutes threshold for demotion. |
| `demoteContentWatchedPastDays` | integer (int32) | Optional. Specifies the number of days to look back for demoting watched content. If set to zero or unset, defaults to the maximum of 365 days. |
| `demotionEventType` | string | Specifies the event type used for demoting recommendation result. Currently supported values: \* `view-item`: Item viewed. \* `media-play`: Start/resume watching a video, playing a song, etc. \* `media-complete`: Finished or stopped midway through a video, song, etc. If unset, watch history demotion will not be applied. Content freshness demotion will still be applied. |

### `GoogleCloudDiscoveryengineV1Session` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The display name of the session. This field is used to identify the session in the UI. By default, the display name is the first turn query text in the session. |
| `endTime` | string (google-datetime) | Output only. The time the session finished. |
| `isPinned` | boolean | Optional. Whether the session is pinned, pinned session will be displayed on the top of the session list. |
| `labels` | `array<string>` | Optional. The labels for the session. Can be set as filter in ListSessionsRequest. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/engines/{engine}/sessions/*` |
| `pendingAsyncAssistOperationId` | string | Output only. Full resource name of an in-progress AsyncAssist operation for this session, e.g. `projects/*/locations/*/collections/*/engines/*/sessions/*/operations/*`. Set when the operation starts and cleared when it finishes. |
| `startTime` | string (google-datetime) | Output only. The time the session started. |
| `state` | string enum | The state of the session. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`. |
| `turns` | `array<GoogleCloudDiscoveryengineV1SessionTurn>` | Turns. |
| `userPseudoId` | string | A unique identifier for tracking users. |

### `GoogleCloudDiscoveryengineV1SessionConfig` fields

| Field | Type | Description |
|---|---|---|
| `sessionManagementPolicy` | string enum | Optional. Session management policy that defines who will manage the session. Values: `SESSION_MANAGEMENT_POLICY_UNSPECIFIED`, `NOT_MANAGED`, `VERTEX_AI_MANAGED`. |
| `sessionTtl` | GoogleCloudDiscoveryengineV1SessionConfigSessionTtl | Optional. The TTL for the session. If unset, the default value is 60 days. |

### `GoogleCloudDiscoveryengineV1SessionConfigSessionTtl` fields

| Field | Type | Description |
|---|---|---|
| `days` | integer (int32) | Defines the number of days for session TTL. |

### `GoogleCloudDiscoveryengineV1SessionTurn` fields

| Field | Type | Description |
|---|---|---|
| `answer` | string | Optional. The resource name of the answer to the user query. Only set if the answer generation (/answer API call) happened in this turn. |
| `detailedAnswer` | GoogleCloudDiscoveryengineV1Answer | Output only. In ConversationalSearchService.GetSession API, if GetSessionRequest.include_answer_details is set to true, this field will be populated when getting answer query session. |
| `detailedAssistAnswer` | GoogleCloudDiscoveryengineV1AssistAnswer | Output only. In ConversationalSearchService.GetSession API, if GetSessionRequest.include_answer_details is set to true, this field will be populated when getting assistant session. |
| `live` | boolean | Optional. Indicates whether this turn is a live turn. |
| `query` | GoogleCloudDiscoveryengineV1Query | Optional. The user query. May not be set if this turn is merely regenerating an answer to a different turn |
| `queryConfig` | `map<string, string>` | Optional. Represents metadata related to the query config, for example LLM model and version used, model parameters (temperature, grounding parameters, etc.). The prefix "google." is reserved for Google-developed functionality. |

### `GoogleCloudDiscoveryengineV1SetUpDataConnectorRequest` fields

| Field | Type | Description |
|---|---|---|
| `collectionDisplayName` | string | Required. The display name of the Collection. Should be human readable, used to display collections in the Console Dashboard. UTF-8 encoded string with limit of 1024 characters. |
| `collectionId` | string | Required. The ID to use for the Collection, which will become the final component of the Collection's resource name. A new Collection is created as part of the DataConnector setup. DataConnector is a singleton resource under Collection, managing all DataStores of the Collection. Should conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) standard with a length limit of 63 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `dataConnector` | GoogleCloudDiscoveryengineV1DataConnector | Required. The DataConnector to initialize in the newly created Collection. |

### `GoogleCloudDiscoveryengineV1SingleRegionKey` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. Single-regional kms key resource name which will be used to encrypt resources `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{keyId}`. |

### `GoogleCloudDiscoveryengineV1SiteSearchEngine` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The fully qualified resource name of the site search engine. Format: `projects/*/locations/*/dataStores/*/siteSearchEngine` |

### `GoogleCloudDiscoveryengineV1SiteVerificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `siteVerificationState` | string enum | Site verification state indicating the ownership and validity. Values: `SITE_VERIFICATION_STATE_UNSPECIFIED`, `VERIFIED`, `UNVERIFIED`, `EXEMPTED`. `SITE_VERIFICATION_STATE_UNSPECIFIED` defaults to `VERIFIED`. |
| `verifyTime` | string (google-datetime) | Latest site verification time. |

### `GoogleCloudDiscoveryengineV1Sitemap` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The sitemap's creation time. |
| `name` | string | Output only. The fully qualified resource name of the sitemap. `projects/*/locations/*/collections/*/dataStores/*/siteSearchEngine/sitemaps/*` The `sitemap_id` suffix is system-generated. |
| `uri` | string | Public URI for the sitemap, e.g. `www.example.com/sitemap.xml`. |

### `GoogleCloudDiscoveryengineV1SpannerSource` fields

| Field | Type | Description |
|---|---|---|
| `databaseId` | string | Required. The database ID of the source Spanner table. |
| `enableDataBoost` | boolean | Whether to apply data boost on Spanner export. Enabling this option will incur additional cost. More info can be found here (https://cloud.google.com/spanner/docs/databoost/databoost-overview#billing_and_quotas). |
| `instanceId` | string | Required. The instance ID of the source Spanner table. |
| `projectId` | string | The project ID that contains the Spanner source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The table name of the Spanner database that needs to be imported. |

### `GoogleCloudDiscoveryengineV1StreamAssistRequest` fields

| Field | Type | Description |
|---|---|---|
| `agentsSpec` | GoogleCloudDiscoveryengineV1StreamAssistRequestAgentsSpec | Optional. Specification of agents that are used to serve the request. |
| `generationSpec` | GoogleCloudDiscoveryengineV1StreamAssistRequestGenerationSpec | Optional. Specification of the generation configuration for the request. |
| `query` | GoogleCloudDiscoveryengineV1Query | Optional. Current user query. Empty query is only supported if `file_ids` are provided (no `file_ids` or `fileIds` field appears in the `StreamAssistRequest` or `Query` schemas of this Discovery document, so how to provide them is not stated; see Notes). In this case, the answer will be generated based on those context files. |
| `session` | string | Optional. The session to use for the request. If specified, the assistant has access to the session history, and the query and the answer are stored there. If `-` is specified as the session ID, or it is left empty, then a new session is created with an automatically generated ID. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}` |
| `toolsSpec` | GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpec | Optional. Specification of tools that are used to serve the request. |
| `userMetadata` | GoogleCloudDiscoveryengineV1AssistUserMetadata | Optional. Information about the user initiating the query. |

### `GoogleCloudDiscoveryengineV1StreamAssistRequestAgentsSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentSpecs` | `array<GoogleCloudDiscoveryengineV1StreamAssistRequestAgentsSpecAgentSpec>` | Optional. Specification of agents that are used to serve the request. |

### `GoogleCloudDiscoveryengineV1StreamAssistRequestAgentsSpecAgentSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Required. ID to identify the agent resource serving the request. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with a length limit of 63 characters. |

### `GoogleCloudDiscoveryengineV1StreamAssistRequestGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelId` | string | Optional. The Vertex AI model_id used for the generative model. If not set, the default Assistant model will be used. |

### `GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageGenerationSpec` | GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecImageGenerationSpec | Optional. Specification of the image generation tool. |
| `vertexAiSearchSpec` | GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecVertexAiSearchSpec | Optional. Specification of the Vertex AI Search tool. |
| `videoGenerationSpec` | GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecVideoGenerationSpec | Optional. Specification of the video generation tool. |
| `webGroundingSpec` | GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecWebGroundingSpec | Optional. Specification of the web grounding tool. If field is present, enables grounding with web search. Works only if Assistant.web_grounding_type is WEB_GROUNDING_TYPE_GOOGLE_SEARCH or WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH. |

### `GoogleCloudDiscoveryengineV1StreamAssistRequestToolsSpecVertexAiSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1SearchRequestDataStoreSpec>` | Optional. Specs defining DataStores to filter on in a search call and configurations for those data stores. This is only considered for Engines with multiple data stores. |
| `filter` | string | Optional. The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

### `GoogleCloudDiscoveryengineV1StreamAssistResponse` fields

| Field | Type | Description |
|---|---|---|
| `answer` | GoogleCloudDiscoveryengineV1AssistAnswer | Assist answer resource object containing parts of the assistant's final answer for the user's query. Not present if the current response doesn't add anything to previously sent AssistAnswer.replies. Observe AssistAnswer.state to see if more parts are to be expected. While the state is `IN_PROGRESS`, the AssistAnswer.replies field in each response will contain replies (reply fragments) to be appended to the ones received in previous responses. AssistAnswer.name won't be filled. If the state is `SUCCEEDED`, `FAILED` or `SKIPPED`, the response is the last response and AssistAnswer.name will have a value. |
| `assistToken` | string | A global unique ID that identifies the current pair of request and stream of responses. Used for feedback and support. |
| `connectorAuthErrors` | `array<GoogleCloudDiscoveryengineV1StreamAssistResponseConnectorAuthError>` | Per-connector authentication errors encountered during the request. Present when one or more connectors failed authentication but the request proceeded with the remaining connectors. |
| `invocationTools` | `array<string>` | The tool names of the tools that were invoked. |
| `invokedSkills` | `array<GoogleCloudDiscoveryengineV1StreamAssistResponseInvokedSkill>` | The skills executed during the turn. |
| `sessionInfo` | GoogleCloudDiscoveryengineV1StreamAssistResponseSessionInfo | Session information. Only included in the final StreamAssistResponse of the response stream. |

### `GoogleCloudDiscoveryengineV1StreamAssistResponseConnectorAuthError` fields

| Field | Type | Description |
|---|---|---|
| `dataConnector` | string | Resource name of the data connector that failed authentication. |
| `errorMessage` | string | Human-readable error message describing the auth failure. |

### `GoogleCloudDiscoveryengineV1StreamAssistResponseInvokedSkill` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the skill. |
| `name` | string | The resource name of the skill. |

### `GoogleCloudDiscoveryengineV1StreamAssistResponseSessionInfo` fields

| Field | Type | Description |
|---|---|---|
| `session` | string | Name of the newly generated or continued session. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}`. |

### `GoogleCloudDiscoveryengineV1SuggestionDenyListEntry` fields

| Field | Type | Description |
|---|---|---|
| `blockPhrase` | string | Required. Phrase to block from suggestions served. Can be maximum 125 characters. |
| `matchOperator` | string enum | Required. The match operator to apply for this phrase. Whether to block the exact phrase, or block any suggestions containing this phrase. Values: `MATCH_OPERATOR_UNSPECIFIED`, `EXACT_MATCH`, `CONTAINS`. |

### `GoogleCloudDiscoveryengineV1TargetSite` fields

| Field | Type | Description |
|---|---|---|
| `exactMatch` | boolean | Immutable. If set to false, a uri_pattern is generated to include all pages whose address contains the provided_uri_pattern. If set to true, an uri_pattern is generated to try to be an exact match of the provided_uri_pattern or just the specific page if the provided_uri_pattern is a specific one. provided_uri_pattern is always normalized to generate the URI pattern to be used by the search engine. |
| `failureReason` | GoogleCloudDiscoveryengineV1TargetSiteFailureReason | Output only. Failure reason. |
| `generatedUriPattern` | string | Output only. This is system-generated based on the provided_uri_pattern. |
| `indexingStatus` | string enum | Output only. Indexing status. Values: `INDEXING_STATUS_UNSPECIFIED`, `PENDING`, `FAILED`, `SUCCEEDED`, `DELETING`, `CANCELLABLE`, `CANCELLED`. `INDEXING_STATUS_UNSPECIFIED` defaults to `SUCCEEDED`. |
| `name` | string | Output only. The fully qualified resource name of the target site. `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine/targetSites/{target_site}` The `target_site_id` is system-generated. |
| `providedUriPattern` | string | Required. Input only. The user provided URI pattern from which the `generated_uri_pattern` is generated. |
| `rootDomainUri` | string | Output only. Root domain of the provided_uri_pattern. |
| `siteVerificationInfo` | GoogleCloudDiscoveryengineV1SiteVerificationInfo | Output only. Site ownership and validity verification status. |
| `type` | string enum | The type of the target site, e.g., whether the site is to be included or excluded. Values: `TYPE_UNSPECIFIED`, `INCLUDE`, `EXCLUDE`. |
| `updateTime` | string (google-datetime) | Output only. The target site's last updated time. |

### `GoogleCloudDiscoveryengineV1TargetSiteFailureReason` fields

| Field | Type | Description |
|---|---|---|
| `quotaFailure` | GoogleCloudDiscoveryengineV1TargetSiteFailureReasonQuotaFailure | Failed due to insufficient quota. |

### `GoogleCloudDiscoveryengineV1TargetSiteFailureReasonQuotaFailure` fields

| Field | Type | Description |
|---|---|---|
| `totalRequiredQuota` | string (int64) | This number is an estimation on how much total quota this project needs to successfully complete indexing. |

### `GoogleCloudDiscoveryengineV1Tenant` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional display name for the tenant, e.g. "My Slack Team". |
| `id` | string | The tenant's instance ID. Examples: Jira ("8594f221-9797-5f78-1fa4-485e198d7cd0"), Slack ("T123456"). |
| `uri` | string | The URI of the tenant, if applicable. For example, the URI of a Jira instance is https://my-jira-instance.atlassian.net, and a Slack tenant does not have a URI. |

### `GoogleCloudDiscoveryengineV1TextInput` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudDiscoveryengineV1ConversationContext | Conversation context of the input. |
| `input` | string | Text input. |

### `GoogleCloudDiscoveryengineV1TrainCustomModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1TrainCustomModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | The desired location of errors incurred during the data ingestion and training. |
| `gcsTrainingInput` | GoogleCloudDiscoveryengineV1TrainCustomModelRequestGcsTrainingInput | Cloud Storage training input. |
| `modelId` | string | If not provided, a UUID will be generated. |
| `modelType` | string | Model to be trained. Supported values are: \* \*\*search-tuning\*\*: Fine tuning the search system based on data provided. |

### `GoogleCloudDiscoveryengineV1TrainCustomModelRequestGcsTrainingInput` fields

| Field | Type | Description |
|---|---|---|
| `corpusDataPath` | string | The Cloud Storage corpus data which could be associated in train data. The data path format is `gs://<bucket_to_data>/<jsonl_file_name>` (placeholders restored from the source proto; see Notes). A newline delimited jsonl/ndjson file. For search-tuning model, each line should have the \_id, title and text. Example: `{"_id": "doc1", "title": "relevant doc", "text": "relevant text"}` (key `title` quoted; corrected, see Notes) |
| `queryDataPath` | string | The gcs query data which could be associated in train data. The data path format is `gs://<bucket_to_data>/<jsonl_file_name>` (placeholders restored from the source proto; see Notes). A newline delimited jsonl/ndjson file. For search-tuning model, each line should have the \_id and text. Example: {"\_id": "query1", "text": "example query"} |
| `testDataPath` | string | Cloud Storage test data. Same format as train_data_path. If not provided, a random 80/20 train/test split will be performed on train_data_path. |
| `trainDataPath` | string | Cloud Storage training data path whose format should be `gs://<bucket_to_data>/<tsv_file_name>` (placeholders restored from the source proto; see Notes). The file should be in tsv format. Each line should have the doc_id and query_id and score (number) (this order differs from the header and the example below, which put the query ID first; see Notes). For search-tuning model, it should have the query-id corpus-id score as tsv file header. The score should be a number in `[0, inf+)`. The larger the number is, the more relevant the pair is. Example: \* `query-id\tcorpus-id\tscore` \* `query1\tdoc1\t1` |

### `GoogleCloudDiscoveryengineV1TrainCustomModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1ImportErrorConfig | Echoes the destination for the complete errors in the request if set. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the data. |
| `metrics` | `map<string, number (double)>` | The metrics of the trained model. |
| `modelName` | string | Fully qualified name of the CustomTuningModel. |
| `modelStatus` | string | The trained model status. Possible values are: \* \*\*bad-data\*\*: The training data quality is bad. \* \*\*no-improvement\*\*: Tuning didn't improve performance. Won't deploy. \* \*\*in-progress\*\*: Model training job creation is in progress. \* \*\*training\*\*: Model is actively training. \* \*\*evaluating\*\*: The model is evaluating trained metrics. \* \*\*indexing\*\*: The model trained metrics are indexing. \* \*\*ready\*\*: The model is ready for serving. |

### `GoogleCloudDiscoveryengineV1TransactionInfo` fields

| Field | Type | Description |
|---|---|---|
| `cost` | number (float) | All the costs associated with the products. These can be manufacturing costs, shipping expenses not borne by the end user, or any other costs, such that: \* Profit = value - tax - cost |
| `currency` | string | Required. Currency code. Use three-character ISO-4217 code. |
| `discountValue` | number (float) | The total discount(s) value applied to this transaction. This figure should be excluded from TransactionInfo.value For example, if a user paid TransactionInfo.value amount, then nominal (pre-discount) value of the transaction is the sum of TransactionInfo.value and TransactionInfo.discount_value This means that profit is calculated the same way, regardless of the discount value, and that TransactionInfo.discount_value can be larger than TransactionInfo.value: \* Profit = value - tax - cost |
| `tax` | number (float) | All the taxes associated with the transaction. |
| `transactionId` | string | The transaction ID with a length limit of 128 characters. |
| `value` | number (float) | Required. Total non-zero value associated with the transaction. This value may include shipping, tax, or other adjustments to the total value that you want to include. |

### `GoogleCloudDiscoveryengineV1UpdateCmekConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1UpdateSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1UpdateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1UserEvent` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudDiscoveryengineV1CustomAttribute>` | Optional. Extra user event features to include in the recommendation model. These attributes must NOT contain data that needs to be parsed or processed further, e.g. JSON or other encodings. If you provide custom attributes for ingested user events, also include them in the user events that you associate with prediction requests. Custom attribute formatting must be consistent between imported events and events provided with prediction requests. This lets the Discovery Engine API use those custom attributes when training models and serving predictions, which helps improve recommendation quality. This field needs to pass all below criteria, otherwise an `INVALID_ARGUMENT` error is returned: \* The key must be a UTF-8 encoded string with a length limit of 5,000 characters. \* For text attributes, at most 400 values are allowed. Empty values are not allowed. Each value must be a UTF-8 encoded string with a length limit of 256 characters. \* For number attributes, at most 400 values are allowed. For product recommendations, an example of extra user information is `traffic_channel`, which is how a user arrives at the site. Users can arrive at the site by coming to the site directly, coming through Google search, or in other ways. |
| `attributionToken` | string | Token to attribute an API response to user action(s) to trigger the event. Highly recommended for user events that are the result of RecommendationService.Recommend. This field enables accurate attribution of recommendation model performance. The value must be one of: \* RecommendResponse.attribution_token for events that are the result of RecommendationService.Recommend. \* SearchResponse.attribution_token for events that are the result of SearchService.Search. This token enables us to accurately attribute page view or conversion completion back to the event and the particular predict response containing this clicked/purchased product. If user clicks on product K in the recommendation results, pass RecommendResponse.attribution_token as a URL parameter to product K's page. When recording events on product K's page, log the RecommendResponse.attribution_token to this field. |
| `completionInfo` | GoogleCloudDiscoveryengineV1CompletionInfo | CompletionService.CompleteQuery details related to the event. This field should be set for `search` event when autocomplete function is enabled and the user clicks a suggestion for search. |
| `conversionType` | string | Optional. Conversion type. Required if UserEvent.event_type is `conversion`. This is a customer-defined conversion name in lowercase letters or numbers separated by "-", such as "watch", "good-visit" etc. Do not set the field if UserEvent.event_type is not `conversion`. This mixes the custom conversion event with predefined events like `search`, `view-item` etc. |
| `dataStore` | string | The DataStore resource full name, of the form `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. Optional. Only required for user events whose data store can't by determined by UserEvent.engine or UserEvent.documents. If data store is set in the parent of write/import/collect user event requests, this field can be omitted. |
| `directUserRequest` | boolean | Should set to true if the request is made directly from the end user, in which case the UserEvent.user_info.user_agent can be populated from the HTTP request. This flag should be set only if the API request is made directly from the end user such as a mobile app (and not if a gateway or a server is processing and pushing the user events). This should not be set when using the JavaScript tag in UserEventService.CollectUserEvent. |
| `documents` | `array<GoogleCloudDiscoveryengineV1DocumentInfo>` | List of Documents associated with this user event. This field is optional except for the following event types: \* `view-item` \* `add-to-cart` \* `purchase` \* `media-play` \* `media-complete` In a `search` event, this field represents the documents returned to the end user on the current page (the end user may have not finished browsing the whole page yet). When a new page is returned to the end user, after pagination/filtering/ordering even for the same query, a new `search` event with different UserEvent.documents is desired. |
| `engine` | string | The Engine resource name, in the form of `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Optional. Only required for Engine produced user events. For example, user events from blended search. |
| `entity` | string | Optional. Represents the entity for customers that may run multiple different entities, domains, sites or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. We recommend that you set `entity` to get better per-entity search, completion, and prediction results. |
| `eventTime` | string (google-datetime) | Only required for UserEventService.ImportUserEvents method. Timestamp of when the user event happened. |
| `eventType` | string | Required. User event type. Allowed values are: Generic values: \* `search`: Search for Documents. \* `view-item`: Detailed page view of a Document. \* `view-item-list`: View of a panel or ordered list of Documents. \* `view-home-page`: View of the home page. \* `view-category-page`: View of a category page, e.g. Home > Men > Jeans Retail-related values: \* `add-to-cart`: Add an item(s) to cart, e.g. in Retail online shopping \* `purchase`: Purchase an item(s) Media-related values: \* `media-play`: Start/resume watching a video, playing a song, etc. \* `media-complete`: Finished or stopped midway through a video, song, etc. Custom conversion value: \* `conversion`: Customer defined conversion event. |
| `feedback` | GoogleCloudDiscoveryengineV1Feedback | Optional. This field is optional except for the `add-feedback` event types (`add-feedback` is not among the `eventType` values this schema lists, and whether the API accepts it is unconfirmed; see Notes). |
| `filter` | string | Optional. The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. One example is for `search` events, the associated SearchRequest may contain a filter expression in SearchRequest.filter conforming to https://google.aip.dev/160#filtering. Similarly, for `view-item-list` events that are generated from a RecommendRequest, this field may be populated directly from RecommendRequest.filter conforming to https://google.aip.dev/160#filtering. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `mediaInfo` | GoogleCloudDiscoveryengineV1MediaInfo | Media-specific info. |
| `pageInfo` | GoogleCloudDiscoveryengineV1PageInfo | Page metadata such as categories and other critical information for certain event types such as `view-category-page`. |
| `panel` | GoogleCloudDiscoveryengineV1PanelInfo | Panel metadata associated with this user event. |
| `panels` | `array<GoogleCloudDiscoveryengineV1PanelInfo>` | Optional. List of panels associated with this event. Used for page-level impression data. |
| `promotionIds` | `array<string>` | The promotion IDs if this is an event associated with promotions. Currently, this field is restricted to at most one ID. |
| `searchInfo` | GoogleCloudDiscoveryengineV1SearchInfo | SearchService.Search details related to the event. This field should be set for `search` event. |
| `sessionId` | string | A unique identifier for tracking a visitor session with a length limit of 128 bytes. A session is an aggregation of an end user behavior in a time span. A general guideline to populate the session_id: 1. If user has no activity for 30 min, a new session_id should be assigned. 2. The session_id should be unique across users, suggest use uuid or add UserEvent.user_pseudo_id as prefix. |
| `tagIds` | `array<string>` | A list of identifiers for the independent experiment groups this user event belongs to. This is used to distinguish between user events associated with different experiment setups. |
| `transactionInfo` | GoogleCloudDiscoveryengineV1TransactionInfo | The transaction metadata (if any) associated with this user event. |
| `userInfo` | GoogleCloudDiscoveryengineV1UserInfo | Information about the end user. |
| `userPseudoId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor log in/out of the website. Do not set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. The field should not contain PII or user-data. We recommend to use Google Analytics Client ID (https://developers.google.com/analytics/devguides/collection/analyticsjs/field-reference#clientId) for this field. |

### `GoogleCloudDiscoveryengineV1UserInfo` fields

| Field | Type | Description |
|---|---|---|
| `preciseLocation` | GoogleCloudDiscoveryengineV1UserInfoPreciseLocation | Optional. Input only. Precise location of the user. It is used in Custom Ranking to calculate the distance between the user and the relevant documents. |
| `timeZone` | string | Optional. IANA time zone, e.g. Europe/Budapest. |
| `userAgent` | string | User agent as included in the HTTP header. The field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. This should not be set when using the client side event reporting with GTM or JavaScript tag in UserEventService.CollectUserEvent or if UserEvent.direct_user_request is set. |
| `userId` | string | Highly recommended for logged-in users. Unique identifier for logged-in user, such as a user name. Don't set for anonymous users. Always use a hashed value for this ID. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. Represents an opaque ID to the Search API. The Search API doesn't interpret the value in any way. This field is used to associate events with a user across sessions if the events are being uploaded. |

### `GoogleCloudDiscoveryengineV1UserInfoPreciseLocation` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Location represented by a natural language address. Will later be geocoded and converted to either a point or a polygon. |
| `point` | GoogleTypeLatLng | Optional. Location represented by a latitude/longitude point. |

### `GoogleCloudDiscoveryengineV1UserLicense` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. User created timestamp. |
| `lastLoginTime` | string (google-datetime) | Output only. User last logged in time. If the user has not logged in yet, this field will be empty. |
| `licenseAssignmentState` | string enum | Output only. License assignment state of the user. If the user is assigned with a license config, the user login will be assigned with the license; If the user's license assignment state is unassigned or unspecified, no license config will be associated to the user; Values: `LICENSE_ASSIGNMENT_STATE_UNSPECIFIED`, `ASSIGNED`, `UNASSIGNED`, `NO_LICENSE`, `NO_LICENSE_ATTEMPTED_LOGIN`, `BLOCKED`. |
| `licenseConfig` | string | Optional. The full resource name of the Subscription(LicenseConfig) assigned to the user. |
| `updateTime` | string (google-datetime) | Output only. User update timestamp. |
| `userPrincipal` | string | Required. Immutable. The user principal of the User, could be email address or other prinical identifier. This field is immutable. Admin assign licenses based on the user principal. |
| `userProfile` | string | Optional. The user profile. We user user full name(First name + Last name) as user profile. |

### `GoogleCloudDiscoveryengineV1UserStore` fields

| Field | Type | Description |
|---|---|---|
| `defaultLicenseConfig` | string | Optional. The default subscription LicenseConfig for the UserStore, if UserStore.enable_license_auto_register is true, new users will automatically register under the default subscription. If default LicenseConfig doesn't have remaining license seats left, new users will not be assigned with license and will be blocked for Vertex AI Search features. This is used if `license_assignment_tier_rules` is not configured. |
| `displayName` | string | The display name of the User Store. |
| `enableExpiredLicenseAutoUpdate` | boolean | Optional. Whether to enable license auto update for users in this User Store. If true, users with expired licenses will automatically be updated to use the default license config as long as the default license config has seats left. |
| `enableLicenseAutoRegister` | boolean | Optional. Whether to enable license auto register for users in this User Store. If true, new users will automatically register under the default license config as long as the default license config has seats left. |
| `name` | string | Immutable. The full resource name of the User Store, in the format of `projects/{project}/locations/{location}/userStores/{user_store}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1WidgetConfig` fields

| Field | Type | Description |
|---|---|---|
| `accessSettings` | GoogleCloudDiscoveryengineV1WidgetConfigAccessSettings | Will be used for all widget access settings seen in cloud console integration page. Replaces top deprecated top level properties. |
| `allowPublicAccess` | boolean | Whether allow no-auth integration with widget. If set true, public access to search or other solutions from widget is allowed without authenication token provided by customer hosted backend server. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `allowlistedDomains` | `array<string>` | Allowlisted domains that can load this widget. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `assistantSettings` | GoogleCloudDiscoveryengineV1WidgetConfigAssistantSettings | Optional. Output only. Describes the assistant settings of the widget. |
| `batchAuthStatuses` | `array<GoogleCloudDiscoveryengineV1WidgetConfigBatchAuthStatus>` | Output only. The batch authorization statuses for the widget's connectors. |
| `collectionComponents` | `array<GoogleCloudDiscoveryengineV1WidgetConfigCollectionComponent>` | Output only. Collection components that lists all collections and child data stores associated with the widget config, those data sources can be used for filtering in widget service APIs, users can return results that from selected data sources. For SaaS / Business engines, when `LookupWidgetConfig` is called with `view = WITH_AVAILABLE_CONNECTORS`, this list is additionally augmented with synthetic placeholder entries for connectors the caller may attach but has not yet attached (see `CollectionComponent` for the placeholder contract). The frontend can therefore render a unified list of already-attached and available-to-attach sources by iterating this single field. For Enterprise engines and for the default `view`, only already-attached connectors are returned (today's behavior). |
| `configId` | string | Output only. Unique obfuscated identifier of a WidgetConfig. |
| `contentSearchSpec` | GoogleCloudDiscoveryengineV1SearchRequestContentSearchSpec | The content search spec that configs the desired behavior of content search. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `createTime` | string (google-datetime) | Output only. Timestamp the WidgetConfig was created. |
| `customerProvidedConfig` | GoogleCloudDiscoveryengineV1WidgetConfigCustomerProvidedConfig | Optional. Output only. Describes the customer related configurations, currently only used for government customers. This field cannot be modified after project onboarding. |
| `dataStoreType` | string enum | Output only. The type of the parent data store. Values: `DATA_STORE_TYPE_UNSPECIFIED`, `SITE_SEARCH`, `STRUCTURED`, `UNSTRUCTURED`, `BLENDED`. |
| `dataStoreUiConfigs` | `array<GoogleCloudDiscoveryengineV1WidgetConfigDataStoreUiConfig>` | Configurable UI configurations per data store. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `defaultSearchRequestOrderBy` | string | The default ordering for search results if specified. Used to set SearchRequest#order_by on applicable requests. https://cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1alpha/projects.locations.dataStores.servingConfigs/search#request-body Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `displayName` | string | Required. The human readable widget config display name. Used in Discovery UI. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `enableAutocomplete` | boolean | Whether or not to enable autocomplete. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableConversationalSearch` | boolean | Whether to allow conversational search (LLM, multi-turn) or not (non-LLM, single-turn). Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enablePrivateKnowledgeGraph` | boolean | Optional. Output only. Whether to enable private knowledge graph. |
| `enableQualityFeedback` | boolean | Turn on or off collecting the search result quality feedback from end users. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableResultScore` | boolean | Whether to show the result score. |
| `enableSafeSearch` | boolean | Whether to enable safe search. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableSearchAsYouType` | boolean | Whether to enable search-as-you-type behavior for the search widget Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableSnippetResultSummary` | boolean | Turn on or off summary for each snippets result. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableSummarization` | boolean | Turn on or off summarization for the search response. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `enableWebApp` | boolean | Whether to enable standalone web app. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `facetField` | `array<GoogleCloudDiscoveryengineV1WidgetConfigFacetField>` | The configuration and appearance of facets in the end user view. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `fieldsUiComponentsMap` | `map<string, GoogleCloudDiscoveryengineV1WidgetConfigUIComponentField>` | The key is the UI component. Mock. Currently supported `title`, `thumbnail`, `url`, `custom1`, `custom2`, `custom3`. The value is the name of the field along with its device visibility. The 3 custom fields are optional and can be added or removed. `title`, `thumbnail`, `url` are required UI components that cannot be removed. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `geminiBundle` | boolean | Output only. Whether the subscription is gemini bundle or not. |
| `homepageSetting` | GoogleCloudDiscoveryengineV1WidgetConfigHomepageSetting | Optional. Describes the homepage settings of the widget. |
| `industryVertical` | string enum | Output only. The industry vertical that the WidgetConfig registers. The WidgetConfig industry vertical is based on the associated Engine. Values: `INDUSTRY_VERTICAL_UNSPECIFIED`, `GENERIC`, `MEDIA`, `HEALTHCARE_FHIR`. |
| `llmEnabled` | boolean | Output only. Whether LLM is enabled in the corresponding data store. |
| `minimumDataTermAccepted` | boolean | Output only. Whether the customer accepted data use terms. |
| `name` | string | Immutable. The full resource name of the widget config. Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}/widgetConfigs/{widget_config_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `nodes` | `array<GoogleCloudDiscoveryengineV1WidgetConfigNode>` | Output only. The nodes associated with the Widget Config. |
| `resultDisplayType` | string enum | The type of snippet to display in UCS widget. - RESULT_DISPLAY_TYPE_UNSPECIFIED for existing users. - SNIPPET for new non-enterprise search users. - EXTRACTIVE_ANSWER for new enterprise search users. Deprecated (`deprecated: true` in the Discovery document; see Notes). Values: `RESULT_DISPLAY_TYPE_UNSPECIFIED`, `SNIPPET`, `EXTRACTIVE_ANSWER`. |
| `solutionType` | string enum | Required. Immutable. Specifies the solution type that this WidgetConfig can be used for. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `uiBranding` | GoogleCloudDiscoveryengineV1WidgetConfigUiBrandingSettings | Describes search widget UI branding settings, such as the widget title, logo, favicons, and colors. |
| `uiSettings` | GoogleCloudDiscoveryengineV1WidgetConfigUiSettings | Describes general widget search settings as seen in cloud console widget configuration page. Replaces top deprecated top level properties. |
| `updateTime` | string (google-datetime) | Output only. Timestamp the WidgetConfig was updated. |

### `GoogleCloudDiscoveryengineV1WidgetConfigAccessSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowPublicAccess` | boolean | Whether public unauthenticated access is allowed. |
| `allowlistedDomains` | `array<string>` | List of domains that are allowed to integrate the search widget. |
| `enableWebApp` | boolean | Whether web app access is enabled. |
| `languageCode` | string | Optional. Language code for user interface. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). If unset, the default language code is "en-US". |
| `workforceIdentityPoolProvider` | string | Optional. The workforce identity pool provider used to access the widget. |

### `GoogleCloudDiscoveryengineV1WidgetConfigAssistantSettings` fields

| Field | Type | Description |
|---|---|---|
| `defaultWebGroundingToggleOff` | boolean | Output only. This field controls the default web grounding toggle for end users if `web_grounding_type` is set to `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. By default, this field is set to false. If `web_grounding_type` is `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`, end users will have web grounding enabled by default on UI. If true, grounding toggle will be disabled by default on UI. End users can still enable web grounding in the UI if web grounding is enabled. |
| `disableLocationContext` | boolean | Optional. Output only. Whether to disable user location context. |
| `googleSearchGroundingEnabled` | boolean | Whether or not the Google search grounding toggle is shown. Deprecated. Use web_grounding_type instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `webGroundingType` (`web_grounding_type` in the description). |
| `webGroundingType` | string enum | Optional. The type of web grounding to use. Values: `WEB_GROUNDING_TYPE_UNSPECIFIED`, `WEB_GROUNDING_TYPE_DISABLED`, `WEB_GROUNDING_TYPE_GOOGLE_SEARCH`, `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GoogleCloudDiscoveryengineV1WidgetConfigBatchAuthStatus` fields

| Field | Type | Description |
|---|---|---|
| `batchAuthorizationGroup` | string | Output only. The batch authorization group the placeholder belongs to. |
| `connectorAuthState` | GoogleCloudDiscoveryengineV1WidgetConfigConnectorAuthState | Output only. The current authorization state for this connector. |
| `placeholder` | string | Output only. It is the batch authorization group placeholder full resource name. This is not a real data connector resource. E.g. projects/{project}/locations/{location}/collections/oauth_placeholder_google_workspace/dataStores/dataConnector. |

### `GoogleCloudDiscoveryengineV1WidgetConfigCollectionComponent` fields

| Field | Type | Description |
|---|---|---|
| `connectorAuthState` | GoogleCloudDiscoveryengineV1WidgetConfigConnectorAuthState | Output only. The auth uri of the connector source. |
| `connectorIconLink` | string | Output only. The icon link of the connector source. |
| `dataSource` | string | The name of the data source, retrieved from `Collection.data_connector.data_source`. |
| `dataSourceDisplayName` | string | Output only. The display name of the data source. |
| `dataSourceEndUserDisplayName` | string | Output only. The end-user-facing display name of the data source, sourced from `ConnectorSource.end_user_display_name`. When unset, clients fall back to `data_source_display_name`. |
| `dataSourceVersion` | number (double) | Output only. The version of the connector definition backing this collection, mirroring `DataConnector.data_source_version`. |
| `dataStoreComponents` | `array<GoogleCloudDiscoveryengineV1WidgetConfigDataStoreComponent>` | For the data store collection, list of the children data stores. |
| `displayName` | string | The display name of the collection. |
| `id` | string | Output only. the identifier of the collection, used for widget service. For now it refers to collection_id, in the future we will migrate the field to encrypted collection name UUID. For synthetic placeholder entries (see message-level comment) this is a synthetic placeholder id, not a real collection_id. |
| `isFirstParty` | boolean | Output only. Whether this is a first-party (Google-owned) connector, as opposed to a third-party connector. |
| `metadata` | GoogleCloudDiscoveryengineV1DataConnectorConnectorMetadata | Output only. User-facing connector metadata (`title`, `description`, `short_description`, `author`, `note`), retrieved from the registry `ConnectorSource.metadata` (joined by data source). Shown on the connector detail page. |
| `name` | string | The name of the collection. It should be collection resource name. Format: `projects/{project}/locations/{location}/collections/{collection_id}`. For APIs under WidgetService, such as WidgetService.LookupWidgetConfig, the project number and location part is erased in this field. For synthetic placeholder entries (see message-level comment) this carries a synthetic placeholder collection id that does not correspond to a real collection. Callers must not attempt to resolve / GET this resource until the user authorizes the connector. |
| `tag` | string | Output only. The version-independent label of the connector backing this collection, mirroring `DataConnector.tag`. Unlike the version-pinned data store id it survives a connector version upgrade, so an upgraded connector keeps the same tag. Not a unique key. As `DataConnector.tag` documents, several connectors may share a tag under the same (project, location, collection, data_source), and tag-based lookup resolves to the one with the greatest create_time. Clients must not treat this as a connector identifier. Empty when the connector was created before the tag-write launch, and for synthetic placeholder entries, which have no underlying `DataConnector`. Populated only when `ConnectorsFeature.enable_connector_tag` is on. |

### `GoogleCloudDiscoveryengineV1WidgetConfigConnectorAuthState` fields

| Field | Type | Description |
|---|---|---|
| `authState` | string enum | Output only. The authorization state of the data connector. Values: `AUTH_STATE_UNSPECIFIED`, `AUTHORIZED`, `EXPIRED`, `ACTIONS_DISABLED`, `NO_AUTH`. |
| `authorizationUri` | string | Output only. The authorization uri for the data connector. For synthetic placeholder `CollectionComponent` entries (returned by `LookupWidgetConfig` with `view = WITH_AVAILABLE_CONNECTORS` on SaaS / Business engines), this field is left empty. The widget should call `WidgetService.WidgetBuildAuthorizationUrl` on the user's "Connect" click to obtain a freshly-built authorization URL. |
| `updateTime` | string (google-datetime) | Output only. The authorization state update timestamp. |

### `GoogleCloudDiscoveryengineV1WidgetConfigCustomerProvidedConfig` fields

| Field | Type | Description |
|---|---|---|
| `complianceLevel` | string enum | Output only. The customer's Assured Workloads compliance level. `customer_type` collapses every compliance level into a single `GOVERNMENT_CUSTOMER` value, so a client that gates a feature on one specific level rather than on government status as a whole must read this field instead. Values: `COMPLIANCE_LEVEL_UNSPECIFIED`, `COMPLIANCE_LEVEL_FEDRAMP_HIGH`, `COMPLIANCE_LEVEL_IL4`, `COMPLIANCE_LEVEL_IL5`, `COMPLIANCE_LEVEL_ITAR`. |
| `customerType` | string enum | Customer type. Values: `DEFAULT_CUSTOMER`, `GOVERNMENT_CUSTOMER`. |

### `GoogleCloudDiscoveryengineV1WidgetConfigDataStoreComponent` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreConfigType` | string enum | Output only. The type of the data store config. Values: `DATA_STORE_CONFIG_TYPE_UNSPECIFIED`, `ALLOW_DB_CONFIG`, `THIRD_PARTY_OAUTH_CONFIG`, `NOTEBOOKLM_CONFIG`. |
| `displayName` | string | The display name of the data store. |
| `entityName` | string | The name of the entity, retrieved from `Collection.data_connector.entities.entityName`. |
| `id` | string | Output only. the identifier of the data store, used for widget service. For now it refers to data_store_id, in the future we will migrate the field to encrypted data store name UUID. |
| `name` | string | The name of the data store. It should be data store resource name Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. For APIs under WidgetService, such as WidgetService.LookupWidgetConfig, the project number and location part is erased in this field. |

### `GoogleCloudDiscoveryengineV1WidgetConfigDataStoreUiConfig` fields

| Field | Type | Description |
|---|---|---|
| `facetField` | `array<GoogleCloudDiscoveryengineV1WidgetConfigFacetField>` | Facet fields that store the mapping of fields to end user widget appearance. |
| `fieldsUiComponentsMap` | `map<string, GoogleCloudDiscoveryengineV1WidgetConfigUIComponentField>` | The key is the UI component. Mock. Currently supported `title`, `thumbnail`, `url`, `custom1`, `custom2`, `custom3`. The value is the name of the field along with its device visibility. The 3 custom fields are optional and can be added or removed. `title`, `thumbnail`, `url` are required UI components that cannot be removed. |
| `id` | string | Output only. the identifier of the data store, used for widget service. For now it refers to data_store_id, in the future we will migrate the field to encrypted data store name UUID. |
| `name` | string | The name of the data store. It should be data store resource name Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. For APIs under WidgetService, such as WidgetService.LookupWidgetConfig, the project number and location part is erased in this field. |

### `GoogleCloudDiscoveryengineV1WidgetConfigFacetField` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The field name that end users will see. |
| `field` | string | Required. Registered field name. The format is `field.abc`. |

### `GoogleCloudDiscoveryengineV1WidgetConfigHomepageSetting` fields

| Field | Type | Description |
|---|---|---|
| `shortcuts` | `array<GoogleCloudDiscoveryengineV1WidgetConfigHomepageSettingShortcut>` | Optional. The shortcuts to display on the homepage. |

### `GoogleCloudDiscoveryengineV1WidgetConfigHomepageSettingShortcut` fields

| Field | Type | Description |
|---|---|---|
| `destinationUri` | string | Optional. Destination URL of shortcut. |
| `icon` | GoogleCloudDiscoveryengineV1WidgetConfigImage | Optional. Icon URL of shortcut. |
| `title` | string | Optional. Title of the shortcut. |

### `GoogleCloudDiscoveryengineV1WidgetConfigImage` fields

| Field | Type | Description |
|---|---|---|
| `url` | string | Image URL. |

### `GoogleCloudDiscoveryengineV1WidgetConfigNode` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. A detailed description of what the node does. |
| `displayName` | string | Output only. A human readable name for the node. |
| `iconUrl` | string | Output only. An identifier or URL pointing to an icon representing this node type. |
| `outputSchema` | `map<string, any>` | Output only. The output schema of the tool. This schema is expected to conform to the OpenAPI Schema standard (see https://spec.openapis.org/oas/v3.0.3.html and AIP-146; trailing slash removed, see Notes). It describes the structure of the output produced by this node. |
| `parameterSchema` | `map<string, any>` | Output only. The parameter schema of the tool. This schema is expected to conform to the OpenAPI Schema standard (see https://spec.openapis.org/oas/v3.0.3.html and AIP-146). It describes the expected structure of the parameters that this node accepts. |
| `type` | string enum | Output only. The type of the node. Values: `TYPE_UNSPECIFIED`, `TRIGGER`, `FLOW`, `CONNECTOR`. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUIComponentField` fields

| Field | Type | Description |
|---|---|---|
| `deviceVisibility` | `array<string enum>` | The field visibility on different types of devices. Values: `DEVICE_VISIBILITY_UNSPECIFIED`, `MOBILE`, `DESKTOP`. |
| `displayTemplate` | string | The template to customize how the field is displayed. An example value would be a string that looks like: "Price: {value}". |
| `field` | string | Required. Registered field name. The format is `field.abc`. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiBrandingSettings` fields

| Field | Type | Description |
|---|---|---|
| `logo` | GoogleCloudDiscoveryengineV1WidgetConfigImage | Logo image. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettings` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreUiConfigs` | `array<GoogleCloudDiscoveryengineV1WidgetConfigDataStoreUiConfig>` | Per data store configuration. |
| `defaultSearchRequestOrderBy` | string | The default ordering for search results if specified. Used to set SearchRequest#order_by on applicable requests. https://cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1alpha/projects.locations.dataStores.servingConfigs/search#request-body |
| `disableUserEventsCollection` | boolean | If set to true, the widget will not collect user events. |
| `enableAutocomplete` | boolean | Whether or not to enable autocomplete. |
| `enableCreateAgentButton` | boolean | Optional. If set to true, the widget will enable the create agent button. |
| `enablePeopleSearch` | boolean | Optional. If set to true, the widget will enable people search. |
| `enableQualityFeedback` | boolean | Turn on or off collecting the search result quality feedback from end users. |
| `enableSafeSearch` | boolean | Whether to enable safe search. |
| `enableSearchAsYouType` | boolean | Whether to enable search-as-you-type behavior for the search widget. |
| `enableVisualContentSummary` | boolean | If set to true, the widget will enable visual content summary on applicable search requests. Only used by healthcare search. |
| `featureToggleInfo` | GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsFeatureToggleInfo | Output only. The resolved, server-side view of the feature toggle registry (launch stage per toggle). |
| `features` | `map<string, string enum>` | Output only. Feature config for the engine to opt in or opt out of features. Supported keys: \* `agent-gallery` \* `no-code-agent-builder` \* `prompt-gallery` \* `model-selector` \* `notebook-lm` \* `people-search` \* `people-search-org-chart` \* `bi-directional-audio` \* `speech-to-text` \* `feedback` \* `session-sharing` \* `personalization-memory` \* `personalization-suggested-highlights` \* `mobile-app-access` \* `disable-agent-sharing` \* `disable-image-generation` \* `disable-video-generation` \* `music-generation` \* `speech-generation` \* `disable-onedrive-upload` \* `disable-talk-to-content` \* `disable-google-drive-upload` \* `disable-welcome-emails` \* `disable-canvas` \* `canvas-workspace` \* `canvas-app-builder` \* `skills` \* `skill-sharing` \* `skill-sharing-without-admin-approval` \* `skill-security-scan` \* `disable-projects` \* `sobi` \* `enable-end-user-sharing-with-groups` \* `single-agent-orchestration` \* `multi-agent-orchestration` \* `cross-product-intelligence` \* `workflow-agents` \* `in-app-notifications` \* `code-extraction` \* `remote-vm` \* `license-tier-badge` \* `canvas-app-sharing` \* `agent-marketplace` \* `agent-scheduling` \* `preview-agents` \* `plugins` |
| `generativeAnswerConfig` | GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsGenerativeAnswerConfig | Describes generative answer configuration. |
| `googleDrivePickerEnabled` | boolean | Output only. Whether the Google Drive file picker is available to end-users. Declared `optional` for the same field-presence reason as `onedrive_picker_enabled` above. |
| `interactionType` | string enum | Describes widget (or web app) interaction type Values: `INTERACTION_TYPE_UNSPECIFIED`, `SEARCH_ONLY`, `SEARCH_WITH_ANSWER`, `SEARCH_WITH_FOLLOW_UPS`. `INTERACTION_TYPE_UNSPECIFIED` defaults to `SEARCH_ONLY`. |
| `modelConfigInfo` | GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfo | Output only. The resolved, server-side view of model selector configuration. Holds both the ordered list of models that should appear in the model selector dropdown and the model that should be selected by default. Clients should render this directly without applying their own filtering, ordering, or localization. The legacy `model_configs` map above is retained for backward compatibility with clients that have not yet migrated to consuming this field. |
| `modelConfigs` | `map<string, string enum>` | Output only. Maps a model name to its specific configuration for this engine. This allows admin users to turn on/off individual models. This only stores models whose states are overridden by the admin. When the state is unspecified, or model_configs is empty for this model, the system will decide if this model should be available or not based on the default configuration. For example, a preview model should be disabled by default if the admin has not chosen to enable it. |
| `onedrivePickerEnabled` | boolean | Output only. Whether the OneDrive file picker is available to end-users. Computed by the backend from admin connector enablement (Business edition) or attached OneDrive connectors (Enterprise edition), combined with the existing `disable-onedrive-upload` admin feature. Declared `optional` so an explicitly-computed `false` is serialized with field presence. A plain proto3 `bool` drops a default `false` on the wire, which prevented clients from distinguishing "picker disabled" (`false`) from "field not populated" (unset). |
| `resultDescriptionType` | string enum | Controls whether result extract is display and how (snippet or extractive answer). Default to no result if unspecified. Values: `RESULT_DISPLAY_TYPE_UNSPECIFIED`, `SNIPPET`, `EXTRACTIVE_ANSWER`. |
| `searchAddonSpec` | GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsSearchAddonSpec | Optional. SearchAddonSpec is used to disable add-ons for search. This field is only supported for search requests. |
| `sourceAdminDisplayNameEnabled` | boolean | Optional. Whether to show the admin-configured display name for data connectors in the widget sources UI (instead of the connector kind). Opt-in; defaults to false. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsFeatureToggleInfo` fields

| Field | Type | Description |
|---|---|---|
| `featureToggles` | `array<GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsFeatureToggleInfoFeatureToggle>` | Output only. The feature toggles known to the registry. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsFeatureToggleInfoFeatureToggle` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. Matches a key in the engine `features` map. |
| `launchStage` | string enum | Output only. Launch stage of the feature behind a toggle. Values: `LAUNCH_STAGE_UNSPECIFIED`, `PREVIEW`, `GA`, `SCHEDULED_GA`, `DELAYED_GA`, `RETIRED`. |
| `retirementDate` | GoogleTypeDate | Output only. The informational date the toggle is scheduled to retire, after which the feature is on for every customer. This is for display purposes only. The system does not transition feature states automatically on this date. Only when the launch stage is set to RETIRED does the feature turn on for every customer. Unset if no retirement is scheduled. |
| `supportsAccessPolicy` | boolean | Output only. Whether the engine's `feature_policies` may restrict this feature to specific users or groups. When false, EngineService.UpdateEngine rejects a policy for this feature. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsGenerativeAnswerConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableRelatedQuestions` | boolean | Whether generated answer contains suggested related questions. |
| `ignoreAdversarialQuery` | boolean | Optional. Specifies whether to filter out queries that are adversarial. |
| `ignoreLowRelevantContent` | boolean | Optional. Specifies whether to filter out queries that are not relevant to the content. |
| `ignoreNonAnswerSeekingQuery` | boolean | Optional. Specifies whether to filter out queries that are not answer-seeking. The default value is `false`. No answer is returned if the search query is classified as a non-answer seeking query. If this field is set to `true`, we skip generating answers for non-answer seeking queries and return fallback messages instead. |
| `imageSource` | string enum | Optional. Source of image returned in the answer. Values: `IMAGE_SOURCE_UNSPECIFIED`, `ALL_AVAILABLE_SOURCES`, `CORPUS_IMAGE_ONLY`, `FIGURE_GENERATION_ONLY`. |
| `languageCode` | string | Language code for Summary. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Note: This is an experimental feature. |
| `maxRephraseSteps` | integer (int32) | Max rephrase steps. The max number is 5 steps. If not set or set to < 1, it will be set to 1 by default. |
| `modelPromptPreamble` | string | Text at the beginning of the prompt that instructs the model that generates the answer. |
| `modelVersion` | string | The model version used to generate the answer. |
| `resultCount` | integer (int32) | The number of top results to generate the answer from. Up to 10. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfo` fields

| Field | Type | Description |
|---|---|---|
| `autoModelId` | string | Output only. The `model_id` a client must send when the end-user picks the "Auto" entry (the empty `model_id`). Populated only for surfaces known to have no true "Auto" mode, where leaving the model unset would fall back to a platform default rather than a backend-chosen model. Empty on every other surface, where "Auto" is resolved server-side, and when none of the surface's ranked models is available. When set, it is always one of the non-empty `model_id`s present in `resolved_models`. |
| `defaultModelId` | string | Output only. The `model_id` of the model that should be selected by default in the model selector when the end-user has not made an explicit choice. The value is always one of the `model_id`s present in `resolved_models`. |
| `resolvedModels` | `array<GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfoResolvedModel>` | Output only. The list of models that are available to the end-user in the model selector, in the order in which they should be displayed. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfoResolvedModel` fields

| Field | Type | Description |
|---|---|---|
| `adminView` | GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfoResolvedModelAdminView | Output only. Admin-surface metadata; populated only for the Console admin Feature Control page (see `AdminView`). Unset for end-user surfaces. |
| `description` | string | Output only. Localized description text (e.g. `State-of-the-art reasoning`). Localized using the same locale as `display_name`. |
| `displayName` | string | Output only. Localized display name of the model (e.g. `Gemini 3.1 Pro`). Localized server-side based on the LookupWidgetConfigRequest.language_code and LookupWidgetConfigRequest.region_code of the request. |
| `family` | string | Output only. Groups models that render together in the selector. Models sharing a value form one group; empty means the model belongs to no group. Compared for equality only -- never parsed, and never shown to a user, so it is not localized. |
| `icon` | string | Output only. GM3-compatible icon token associated with the model (e.g. `rocket_launch`, `bolt`, `graph_5`). |
| `iconUrl` | string | Output only. Absolute URL of a brand mark to render instead of `icon`, for models whose vendor logo is not a GM3 glyph. `icon` stays populated as the fallback, so a client that does not render images, or that fails to fetch this one, shows the glyph instead of nothing. |
| `isPreview` | boolean | Output only. Whether the model is currently in preview. Clients should surface this via a "Preview" badge in the selector UI. |
| `label` | string | Output only. Short label shown in the compact selector bar chip (e.g. `3.x Flash`) as opposed to the full `display_name` (`Gemini 3.x Flash`). Falls back to `display_name` when the backend registry does not specify a distinct short label. |
| `modelId` | string | Output only. Unique identifier of the model (e.g. `gemini-2.5-flash`, `gemini-3.1-pro-preview`). This is the same identifier that clients pass back to the assistant service to select this model. Virtual / "pseudo" models (e.g. `gemini-fast`) are also valid values here; they are resolved to the underlying concrete model on the backend. |
| `promoted` | boolean | Output only. Whether this model should be promoted in the GE chat homepage banner. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsModelConfigInfoResolvedModelAdminView` fields

| Field | Type | Description |
|---|---|---|
| `adminOverridable` | boolean | Output only. Whether the admin can toggle this model's enabled/disabled state via `UiSettings.model_configs`. Derived from `MODEL_TAG_ADMIN_OVERRIDABLE`. When false, the model is "forced" and its state is governed by `enabled_by_default`. |
| `enabledByDefault` | boolean | Output only. Whether the model is enabled when the admin has set no explicit override in `UiSettings.model_configs`. Derived from `MODEL_TAG_ENABLED_BY_DEFAULT`. |
| `regions` | `array<string>` | Output only. Regions where this model is launched. |

### `GoogleCloudDiscoveryengineV1WidgetConfigUiSettingsSearchAddonSpec` fields

| Field | Type | Description |
|---|---|---|
| `generativeAnswerAddOnDisabled` | boolean | Optional. If true, generative answer add-on is disabled. Generative answer add-on includes natural language to filters and simple answers. |
| `kpiPersonalizationAddOnDisabled` | boolean | Optional. If true, disables event re-ranking and personalization to optimize KPIs & personalize results. |
| `semanticAddOnDisabled` | boolean | Optional. If true, semantic add-on is disabled. Semantic add-on includes embeddings and jetstream. |

### `GoogleCloudDiscoveryengineV1WorkspaceConfig` fields

| Field | Type | Description |
|---|---|---|
| `dasherCustomerId` | string | Output only. Obfuscated Dasher customer ID. Derived by the server from the project's GCP organization at data store creation time; any value supplied in the request payload is ignored. |
| `superAdminEmailAddress` | string | Optional. The super admin email address for the workspace that will be used for access token generation. For now we only use it for Native Google Drive connector data ingestion. |
| `superAdminServiceAccount` | string | Optional. The super admin service account for the workspace that will be used for access token generation. For now we only use it for Native Google Drive connector data ingestion. |
| `type` | string enum | The Google Workspace data source. Values: `TYPE_UNSPECIFIED`, `GOOGLE_DRIVE`, `GOOGLE_MAIL`, `GOOGLE_SITES`, `GOOGLE_CALENDAR`, `GOOGLE_CHAT`, `GOOGLE_GROUPS`, `GOOGLE_KEEP`, `GOOGLE_PEOPLE`, `GOOGLE_WORKSPACE`. |

### `GoogleCloudDiscoveryengineV1alphaA2AAgentDefinition` fields

| Field | Type | Description |
|---|---|---|
| `cloudMarketplaceConfig` | GoogleCloudDiscoveryengineV1alphaA2AAgentDefinitionCloudMarketplaceConfig | Optional. Configuration specific to agents that are deployed from Cloud Marketplace. |
| `jsonAgentCard` | string | Optional. The agent card is a JSON string. |

### `GoogleCloudDiscoveryengineV1alphaA2AAgentDefinitionCloudMarketplaceConfig` fields

| Field | Type | Description |
|---|---|---|
| `entitlement` | string | Required. The Marketplace Entitlement this agent is associated with. Format: `projects/{project}/entitlements/{entitlement}`. |
| `order` | string | Output only. The Marketplace Order this agent belongs to. Format: `billingAccounts/{billing_account}/orders/{order}` |

### `GoogleCloudDiscoveryengineV1alphaAclConfig` fields

| Field | Type | Description |
|---|---|---|
| `idpConfig` | GoogleCloudDiscoveryengineV1alphaIdpConfig | Identity provider config. |
| `name` | string | Immutable. The full resource name of the acl configuration. Format: `projects/{project}/locations/{location}/aclConfig`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1alphaAcquireAccessTokenRequest` fields

| Field | Type | Description |
|---|---|---|
| `action` | string | Optional. The tool/action name being executed. If provided, the server will check the required scopes of the action and dynamically trigger incremental authorization if they are missing. |
| `scope` | string | Optional. The scope to request for the access token. Scope will override default scope if specified. |

### `GoogleCloudDiscoveryengineV1alphaAcquireAccessTokenResponse` fields

| Field | Type | Description |
|---|---|---|
| `accessToken` | string | The created access token. |
| `refreshTokenInfo` | GoogleCloudDiscoveryengineV1alphaRefreshTokenInfo | Info about the stored refresh token used to create the access token. |

### `GoogleCloudDiscoveryengineV1alphaAcquireProgramsRequest` fields

| Field | Type | Description |
|---|---|---|
| `desiredProgramsCount` | integer (int32) | Optional. Number of evolved programs to acquire. If not set, the default value is 1. |

### `GoogleCloudDiscoveryengineV1alphaAcquireProgramsResponse` fields

| Field | Type | Description |
|---|---|---|
| `programs` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgram>` | Output only. List of acquired program candidates to be evaluated. Note: The number of programs acquired might be lower than requested. |

### `GoogleCloudDiscoveryengineV1alphaActionConfig` fields

| Field | Type | Description |
|---|---|---|
| `actionParams` | `map<string, any>` | Optional. Action parameters in structured json format. |
| `createBapConnection` | boolean | Optional. Whether to create a BAP connection for the connector. |
| `customerManagedScopes` | `array<string>` | Optional. Customer-supplied OAuth scopes for connectors that opt into customer- managed scopes via ConnectorSource.enable_customer_managed_scopes. When non-empty on an opted-in connector, this list \*\*replaces\*\* the connector's built-in per-tool scopes: the OAuth authorization URL requests exactly these scopes for every operation, and the built-in scopes are never merged in. Ignored for connectors that do not opt in. |
| `isActionConfigured` | boolean | Output only. The connector contains the necessary parameters and is configured to support actions. |
| `jsonActionParams` | string | Optional. Action parameters in json string format. |
| `serviceName` | string | Optional. The Service Directory resource name (projects/\*/locations/\*/namespaces/\*/services/\*) representing a VPC network endpoint used to connect to the data source's `instance_uri`, defined in DataConnector.params. Required when VPC Service Controls are enabled. |
| `useStaticSecrets` | boolean | Optional. Whether to use static secrets for the connector. If true, the secrets provided in the action_params will be ignored. |
| `userDefinedScopesMapping` | `map<string, GoogleCloudDiscoveryengineV1alphaActionConfigScopeList>` | Optional. Mapping from operation name to the list of scopes. Only be populated if there are user specified scopes. |

### `GoogleCloudDiscoveryengineV1alphaActionConfigScopeList` fields

| Field | Type | Description |
|---|---|---|
| `scopes` | `array<string>` | Optional. The list of scopes. |

### `GoogleCloudDiscoveryengineV1alphaAddPatientFilterRequest` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Full resource name of DataStore, such as `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. If the caller does not have permission to access the DataStore, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the requested DataStore does not exist, a NOT_FOUND error is returned. If the requested DataStore already has a patient filter, an ALREADY_EXISTS error will be returned. |
| `filterGroups` | `array<string>` | Required. Names of the Group resources to use as a basis for the patient filter, in format `projects/{project_id}/locations/{location_id}/datasets/{dataset_id}/fhirStores/{fhir_store_id}/fhir/Group/{group_id}`. if the caller does not have permission to access the FHIR store, regardless of whether it exists, PERMISSION_DENIED error is returned. If the discovery engine service account does not have permission to access the FHIR store, regardless of whether or not it exists, a PERMISSION_DENIED error is returned. If the group is not found at the location, a RESOURCE_NOT_FOUND error will be returned. The filter group must be a FHIR resource name of type Group, and the filter will be constructed from the direct members of the group which are Patient resources. |

### `GoogleCloudDiscoveryengineV1alphaAdkAgentDefinition` fields

| Field | Type | Description |
|---|---|---|
| `provisionedReasoningEngine` | GoogleCloudDiscoveryengineV1alphaAdkAgentDefinitionProvisionedReasoningEngine | Optional. The reasoning engine that the agent is connected to. |

### `GoogleCloudDiscoveryengineV1alphaAdkAgentDefinitionProvisionedReasoningEngine` fields

| Field | Type | Description |
|---|---|---|
| `reasoningEngine` | string | Required. The reasoning engine that the agent is connected to. Format: `projects/{project}/locations/{location}/reasoningEngines/{reasoning_engine}` |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestBoostSpec | Optional. Specification to boost suggestions matching the condition. |
| `experimentIds` | `array<string>` | Optional. Experiment ids for this request. |
| `includeTailSuggestions` | boolean | Indicates if tail suggestions should be returned if there are no suggestions that match the full query. Even if set to true, if there are suggestions that match the full query, those are returned and no tail suggestions are returned. |
| `query` | string | Required. The typeahead input used to fetch suggestions. Maximum length is 128 characters. The query can not be empty for most of the suggestion types. If it is empty, an `INVALID_ARGUMENT` error is returned. The exception is when the suggestion_types contains only the type `RECENT_SEARCH`, the query can be an empty string. The is called "zero prefix" feature, which returns user's recently searched queries given the empty query. |
| `queryModel` | string | Specifies the autocomplete query model, which only applies to the QUERY SuggestionType. This overrides any model specified in the Configuration > Autocomplete section of the Cloud console. Currently supported values: \* `document` - Using suggestions generated from user-imported documents. \* `search-history` - Using suggestions generated from the past history of SearchService.Search API calls. Do not use it when there is no traffic for Search API. \* `user-event` - Using suggestions generated from user-imported search events. \* `document-completable` - Using suggestions taken directly from user-imported document fields marked as completable. Default values: \* `document` is the default model for regular dataStores. \* `search-history` is the default model for site search dataStores. |
| `suggestionTypeSpecs` | `array<GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestSuggestionTypeSpec>` | Optional. Specification of each suggestion type. |
| `suggestionTypes` | `array<string enum>` | Optional. Suggestion types to return. If empty or unspecified, query suggestions are returned. Only one suggestion type is supported at the moment. Values: `SUGGESTION_TYPE_UNSPECIFIED`, `QUERY`, `PEOPLE`, `CONTENT`, `RECENT_SEARCH`, `GOOGLE_WORKSPACE`. |
| `userInfo` | GoogleCloudDiscoveryengineV1alphaUserInfo | Optional. Information about the end user. This should be the same identifier information as UserEvent.user_info and SearchRequest.user_info. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and SearchRequest.user_pseudo_id. The field must be a UTF-8 encoded string with a length limit of 128 |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a suggestion matches multiple conditions in the specifications, boost values from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. Note: Currently only support language condition boost. |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the suggestions a big promotion. However, it does not necessarily mean that the top result will be a boosted suggestion. Setting to -1.0 gives the suggestions a big demotion. However, other suggestions that are relevant might still be shown. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `condition` | string | An expression which specifies a boost condition. The syntax is the same as filter expression syntax (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata#filter-expression-syntax). Currently, the only supported condition is a list of BCP-47 lang codes. Example: \* To boost suggestions in languages `en` or `fr`: `(lang_code: ANY("en", "fr"))` |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryRequestSuggestionTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxSuggestions` | integer (int32) | Optional. Maximum number of suggestions to return for each suggestion type. |
| `suggestionType` | string enum | Optional. Suggestion type. Values: `SUGGESTION_TYPE_UNSPECIFIED`, `QUERY`, `PEOPLE`, `CONTENT`, `RECENT_SEARCH`, `GOOGLE_WORKSPACE`. |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `contentSuggestions` | `array<GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseContentSuggestion>` | Results of the matched content suggestions. The result list is ordered and the first result is the top suggestion. |
| `peopleSuggestions` | `array<GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponsePersonSuggestion>` | Results of the matched people suggestions. The result list is ordered and the first result is the top suggestion. |
| `querySuggestions` | `array<GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseQuerySuggestion>` | Results of the matched query suggestions. The result list is ordered and the first result is a top suggestion. |
| `recentSearchSuggestions` | `array<GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseRecentSearchSuggestion>` | Results of the matched "recent search" suggestions. The result list is ordered and the first result is the top suggestion. |
| `tailMatchTriggered` | boolean | True if the returned suggestions are all tail suggestions. For tail matching to be triggered, include_tail_suggestions in the request must be true and there must be no suggestions that match the full query. |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseContentSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string enum | The type of the content suggestion. Values: `CONTENT_TYPE_UNSPECIFIED`, `GOOGLE_WORKSPACE`, `THIRD_PARTY`. |
| `dataStore` | string | The name of the dataStore that this suggestion belongs to. |
| `destinationUri` | string | The destination uri of the content suggestion. |
| `document` | GoogleCloudDiscoveryengineV1alphaDocument | The document data snippet in the suggestion. Only a subset of fields will be populated. |
| `iconUri` | string | The icon uri of the content suggestion. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponsePersonSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | The name of the dataStore that this suggestion belongs to. |
| `destinationUri` | string | The destination uri of the person suggestion. |
| `displayPhotoUri` | string | The photo uri of the person suggestion. |
| `document` | GoogleCloudDiscoveryengineV1alphaDocument | The document data snippet in the suggestion. Only a subset of fields is populated. |
| `personType` | string enum | The type of the person. Values: `PERSON_TYPE_UNSPECIFIED`, `CLOUD_IDENTITY`, `THIRD_PARTY_IDENTITY`, `GOOGLE_GROUP`. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseQuerySuggestion` fields

| Field | Type | Description |
|---|---|---|
| `completableFieldPaths` | `array<string>` | The unique document field paths that serve as the source of this suggestion if it was generated from completable fields. This field is only populated for the document-completable model. |
| `dataStore` | `array<string>` | The name of the dataStore that this suggestion belongs to. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1alphaAdvancedCompleteQueryResponseRecentSearchSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `recentSearchTime` | string (google-datetime) | The time when this recent rearch happened. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1alphaAdvancedSiteSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableAutomaticRefresh` | boolean | If set true, automatic refresh is disabled for the DataStore. |
| `disableInitialIndex` | boolean | If set true, initial indexing is disabled for the DataStore. |

### `GoogleCloudDiscoveryengineV1alphaAgent` fields

| Field | Type | Description |
|---|---|---|
| `a2aAgentDefinition` | GoogleCloudDiscoveryengineV1alphaA2AAgentDefinition | Optional. The behavior of the agent is defined as an A2A agent. |
| `adkAgentDefinition` | GoogleCloudDiscoveryengineV1alphaAdkAgentDefinition | Optional. The behavior of the agent is defined as an ADK agent. |
| `authorizationConfig` | GoogleCloudDiscoveryengineV1alphaAuthorizationConfig | Optional. The authorizations that are required by the agent. |
| `createTime` | string (google-datetime) | Output only. Timestamp when this Agent was created. |
| `creationFailureReason` | string | Output only. The reason why the agent creation (provisioning) failed. Only set if the state is CREATION_FAILED. |
| `customPlaceholderText` | string | Optional. The custom placeholder text that appears in the text box before the user enters any text. |
| `defaultPinned` | boolean | Optional. Whether the agent is pinned by default for users who have access to it and have not explicitly unpinned it. Setting this field requires an admin. |
| `deploymentFailureReason` | string | Output only. The reason why the agent deployment failed. Only set if the state is DEPLOYMENT_FAILED. |
| `description` | string | Required. Human-readable description of the agent. This might be used by an LLM to automatically select an agent to respond to a user query. |
| `dialogflowAgentDefinition` | GoogleCloudDiscoveryengineV1alphaDialogflowAgentDefinition | Optional. The behavior of the agent is defined as a Dialogflow agent. |
| `displayName` | string | Required. Display name of the agent. This might be used by an LLM to automatically select an agent to respond to a user query. |
| `icon` | GoogleCloudDiscoveryengineV1alphaAgentImage | Optional. The icon that represents the agent on the UI. |
| `languageCode` | string | Optional. The code of the language of the text in the description, display_name and starter_prompts fields. |
| `managedAgentDefinition` | GoogleCloudDiscoveryengineV1alphaManagedAgentDefinition | Optional. The behavior of the Google managed agent. |
| `name` | string | Identifier. Resource name of the agent. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{agent}` |
| `observabilityConfig` | GoogleCloudDiscoveryengineV1alphaObservabilityConfig | Optional. Observability config for the agent. |
| `rejectionReason` | string | Output only. The reason why the agent was rejected. Only set if the state is PRIVATE, and got there via rejection. |
| `sharingConfig` | GoogleCloudDiscoveryengineV1alphaAgentSharingConfig | Optional. The sharing config of the agent. |
| `starterPrompts` | `array<GoogleCloudDiscoveryengineV1alphaAgentStarterPrompt>` | Optional. The starter prompt suggestions to show the user on the landing page of the agent. |
| `state` | string enum | Output only. The lifecycle state of the agent. Values: `STATE_UNSPECIFIED`, `CONFIGURED`, `DEPLOYING`, `DISABLED`, `DEPLOYMENT_FAILED`, `PRIVATE`, `ENABLED`, `SUSPENDED`, `CREATING`, `CREATION_FAILED`. |
| `suspensionReason` | string | Output only. The reason why the agent was suspended. Only set if the state is SUSPENDED. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when this Agent was most recently updated. |

### `GoogleCloudDiscoveryengineV1alphaAgentFile` fields

| Field | Type | Description |
|---|---|---|
| `fileName` | string | Required. The name of the file. |
| `mimeType` | string | Immutable. The content type of the file. |
| `name` | string | Identifier. The resource name of the file. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/agents/{agent}/files/{file}` |

### `GoogleCloudDiscoveryengineV1alphaAgentGatewaySetting` fields

| Field | Type | Description |
|---|---|---|
| `defaultEgressAgentGateway` | GoogleCloudDiscoveryengineV1alphaAgentGatewaySettingAgentGatewayReference | Optional. The default egress agent gateway to use, when this setting is applied to a Gemini Enterprise resource. The deployment mode must be GOOGLE_MANAGED, and the governed access path must be AGENT_TO_ANYWHERE. |

### `GoogleCloudDiscoveryengineV1alphaAgentGatewaySettingAgentGatewayReference` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Immutable. The resource name of the agent gateway. Expected format: `projects/{project_number}/locations/{location}/agentGateways/{agent_gateway}`. |

### `GoogleCloudDiscoveryengineV1alphaAgentImage` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Base64-encoded image file contents. |
| `uri` | string | Image URI. |

### `GoogleCloudDiscoveryengineV1alphaAgentSharingConfig` fields

| Field | Type | Description |
|---|---|---|
| `scope` | string enum | Optional. The sharing scope of the agent. Values: `SCOPE_UNSPECIFIED`, `RESTRICTED`, `ALL_USERS`, `PRIVATE`. |

### `GoogleCloudDiscoveryengineV1alphaAgentStarterPrompt` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Required. The text of the starter prompt. |

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyConfig` fields

| Field | Type | Description |
|---|---|---|
| `alertEnrollments` | `array<GoogleCloudDiscoveryengineV1alphaAlertPolicyConfigAlertEnrollment>` | Optional. The enrollment states of each alert. |
| `alertPolicyName` | string | Immutable. The fully qualified resource name of the AlertPolicy. |

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyConfigAlertEnrollment` fields

| Field | Type | Description |
|---|---|---|
| `alertId` | string | Immutable. The id of an alert. |
| `enrollState` | string enum | Required. The enrollment status of a customer. Values: `ENROLL_STATES_UNSPECIFIED`, `ENROLLED`, `DECLINED`. |

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyResourceConfig` fields

| Field | Type | Description |
|---|---|---|
| `alertEnrollments` | `array<GoogleCloudDiscoveryengineV1alphaAlertPolicyResourceConfigAlertEnrollment>` | Optional. The enrollment state of each alert. |
| `alertPolicy` | string | Immutable. The fully qualified resource name of the AlertPolicy. |
| `contactDetails` | `array<GoogleCloudDiscoveryengineV1alphaContactDetails>` | Optional. The contact details for each alert policy. |
| `languageCode` | string | Optional. The language code used for notifications |
| `regionCode` | string | Optional. The region code used of the user that subscribed to the alert policy. |

### `GoogleCloudDiscoveryengineV1alphaAlertPolicyResourceConfigAlertEnrollment` fields

| Field | Type | Description |
|---|---|---|
| `alertId` | string | Immutable. The id of an alert. |
| `enrollState` | string enum | Required. The enrollment status of a customer. Values: `ENROLL_STATE_UNSPECIFIED`, `ENROLLED`, `DECLINED`. |
| `notificationParams` | `map<string, string>` | Optional. Parameters used to instantiate a notification. Used for notifications that are triggered when registered. Not stored. \* Gemini Business welcome emails. \* Gemini Business user invitation emails. |

### `GoogleCloudDiscoveryengineV1alphaAlloyDbSource` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Required. The AlloyDB cluster to copy the data from with a length limit of 256 characters. |
| `databaseId` | string | Required. The AlloyDB database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the AlloyDB export to a specific Cloud Storage directory. Ensure that the AlloyDB service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `locationId` | string | Required. The AlloyDB location to copy the data from with a length limit of 256 characters. |
| `projectId` | string | The project ID that contains the AlloyDB source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The AlloyDB table to copy the data from with a length limit of 256 characters. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationInsights` fields

| Field | Type | Description |
|---|---|---|
| `insights` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationInsightsAlphaEvolveEvaluationInsight>` | Optional. List of evaluation insights. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationInsightsAlphaEvolveEvaluationInsight` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | Optional. Label of the insight. |
| `text` | string | Optional. Text of the insight. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationScores` fields

| Field | Type | Description |
|---|---|---|
| `scores` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationScoresAlphaEvolveEvaluationScore>` | Required. List of evaluation scores. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationScoresAlphaEvolveEvaluationScore` fields

| Field | Type | Description |
|---|---|---|
| `metric` | string | Required. Name of the metric. |
| `score` | number (float) | Required. Score of a program for this metric. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperiment` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfig | Required. Experiment configuration. |
| `createTime` | string (google-datetime) | Output only. Time when the experiment was created. |
| `initialAlphaEvolveProgram` | string | Output only. Specifies the name of the seed program used to start the experiment. |
| `name` | string | Identifier. The full resource name of the experiment. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}` |
| `state` | string enum | Output only. The state of the experiment. Values: `STATE_UNSPECIFIED`, `CREATED`, `RUNNING`, `PAUSED`, `COMPLETED`, `FAILED`. |
| `stats` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentStats | Output only. Experiment stats. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfig` fields

| Field | Type | Description |
|---|---|---|
| `evolutionSettings` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettings | Optional. Evolution settings for the experiment. |
| `generationSettings` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigGenerationSettings | Optional. Generation settings for the experiment, controlling how new program candidates are generated, including things LLM parameters and user-provided context and prompts. |
| `problemDescription` | string | Required. Description of the problem to be solved by the experiment. |
| `programLanguage` | string | Required. Primary programming language of the code being optimized. |
| `runSettings` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigRunSettings | Required. Run settings for the experiment, controlling the overall behavior of the experiment run. |
| `title` | string | Required. Title of the experiment. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettings` fields

| Field | Type | Description |
|---|---|---|
| `parentSamplingConfig` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettingsParentSamplingConfig | Optional. Parent sampling configuration. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettingsParentSamplingConfig` fields

| Field | Type | Description |
|---|---|---|
| `paretoSamplingConfig` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettingsParentSamplingConfigParetoSamplingConfig | Optional. Pareto sampling configuration. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigEvolutionSettingsParentSamplingConfigParetoSamplingConfig` fields

| Field | Type | Description |
|---|---|---|
| `paretoSamplingProbability` | number (float) | Optional. Probability \[0.0, 1.0\] of sampling parent programs from the Pareto frontier instead of normal fitness-based sampling during candidate generation. Useful when optimizing multiple metrics simultaneously. Default 0.0 (disabled). Only effective when evaluation returns multiple metrics in scores_to_optimize. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigGenerationSettings` fields

| Field | Type | Description |
|---|---|---|
| `context` | string | Optional. Additional user-provided context to be used during generation. |
| `includeFullProgramInPrompt` | boolean | Optional. When true, the LLM prompt includes the full program text (both mutable EVOLVE-BLOCK regions and immutable boilerplate). When false (default), only the mutable EVOLVE-BLOCK regions are shown, saving context window. |
| `models` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigGenerationSettingsModelConfig>` | Optional. Per-model configuration. See `ModelConfig` for details. If left unset, the server selects a default model. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigGenerationSettingsModelConfig` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Model name (e.g. `gemini-2.5-flash`, `gemini-3.1-pro-preview`). See `model_mixture` for the list of allowed models. |
| `thinkingLevel` | string enum | Optional. Sent as Vertex `ThinkingConfig.thinking_level`. Values: `THINKING_LEVEL_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`. |
| `weight` | number (float) | Optional. Relative weight for this model in the mixture. Must be a finite, strictly positive value. Weights across all entries are normalized server-side, so they need not sum to 1.0. Defaults to 1.0 when unset, which is convenient when configuring a single model or an even mixture. Some Pro-tier models are capped at most 50% of the total weight; requests violating that cap are rejected with INVALID_ARGUMENT. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentConfigRunSettings` fields

| Field | Type | Description |
|---|---|---|
| `concurrency` | integer (int32) | Required. Maximum number of programs that can be generated in parallel. Must be positive. |
| `maxDuration` | string (google-duration) | Optional. Maximum duration of the experiment. If unset, defaults to 24 hours. |
| `maxPrograms` | integer (int32) | Required. Maximum number of programs to generate during the experiment run. The initial program counts towards this limit. Must be greater than 1. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveExperimentStats` fields

| Field | Type | Description |
|---|---|---|
| `candidatesCount` | integer (int32) | Output only. Number of candidates generated. |
| `evaluatedCandidatesCount` | integer (int32) | Output only. Number of candidates evaluated. |
| `inputTokenCount` | string (int64) | Output only. Number of billed input tokens consumed by the experiment. |
| `outputTokenCount` | string (int64) | Output only. Number of billed output tokens consumed by the experiment. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgram` fields

| Field | Type | Description |
|---|---|---|
| `content` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramContent | Optional. Content of the program. |
| `createTime` | string (google-datetime) | Output only. Time when the program was created. |
| `evaluation` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramEvaluation | Optional. Evaluation results for the program. |
| `lockToken` | string | Optional. Lock token for the program. |
| `name` | string | Identifier. Unique identifier for the program. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}/alphaEvolvePrograms/{alpha_evolve_program}` |
| `parentPrograms` | `array<string>` | Output only. Optionally specifies which parent programs this program was evolved from. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}/alphaEvolvePrograms/{alpha_evolve_program}` |
| `state` | string enum | Output only. State of the program. Values: `PROGRAM_STATE_UNSPECIFIED`, `INITIALIZED`, `GENERATING`, `EVALUATING`, `COMPLETED`. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramContent` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the program. |
| `files` | `array<GoogleCloudDiscoveryengineV1alphaAlphaEvolveSourceFile>` | Required. A list of source files that make up the overall program. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `insights` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationInsights | Optional. Represents various insights about the candidate, which are not directly used as optimization target, but that can be used to improve subsequent generations, and as such can be used to construct the evolution prompt. |
| `scores` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveEvaluationScores | Optional. Contains the evaluation scores for the target metrics to optimize. |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramEvaluationSubmission` fields

| Field | Type | Description |
|---|---|---|
| `evaluation` | GoogleCloudDiscoveryengineV1alphaAlphaEvolveProgramEvaluation | Required. Evaluation results for the program candidate. |
| `lockToken` | string | Required. Lock token for the program obtained in the AcquireAlphaEvolvePrograms call. |
| `program` | string | Required. Unique identifier for the program. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/alphaEvolveExperiments/{alpha_evolve_experiment}/alphaEvolvePrograms/{alpha_evolve_program}` |

### `GoogleCloudDiscoveryengineV1alphaAlphaEvolveSourceFile` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Required. The raw content of the file. This is a string and not bytes, because it should be ultimately processed by the LLM as text. |
| `description` | string | Optional. Additional description of the file. |
| `path` | string | Required. The relative path of the file, including the filename. e.g., "src/main.py", "utils/helpers.js", "README.md" |
| `programLanguage` | string | Optional. The programming language of the file. |

### `GoogleCloudDiscoveryengineV1alphaAnalyticsConfig` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The resource name of the analytics customer config. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}/analytics/config` |
| `userLevelMetricsEnabled` | boolean | Whether user-level metrics are enabled. |

### `GoogleCloudDiscoveryengineV1alphaAnswer` fields

| Field | Type | Description |
|---|---|---|
| `answerSkippedReasons` | `array<string enum>` | Additional answer-skipped reasons. This provides the reason for ignored cases. If nothing is skipped, this field is not set. Values: `ANSWER_SKIPPED_REASON_UNSPECIFIED`, `ADVERSARIAL_QUERY_IGNORED`, `NON_ANSWER_SEEKING_QUERY_IGNORED`, `OUT_OF_DOMAIN_QUERY_IGNORED`, `POTENTIAL_POLICY_VIOLATION`, `NO_RELEVANT_CONTENT`, `JAIL_BREAKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`, `NON_ANSWER_SEEKING_QUERY_IGNORED_V2`, `LOW_GROUNDED_ANSWER`, `USER_DEFINED_CLASSIFICATION_QUERY_IGNORED`, `UNHELPFUL_ANSWER`. |
| `answerText` | string | The textual answer. |
| `blobAttachments` | `array<GoogleCloudDiscoveryengineV1alphaAnswerBlobAttachment>` | Output only. List of blob attachments in the answer. |
| `citations` | `array<GoogleCloudDiscoveryengineV1alphaAnswerCitation>` | Citations. |
| `completeTime` | string (google-datetime) | Output only. Answer completed timestamp. |
| `createTime` | string (google-datetime) | Output only. Answer creation timestamp. |
| `groundingScore` | number (double) | A score in the range of \[0, 1\] describing how grounded the answer is by the reference chunks. |
| `groundingSupports` | `array<GoogleCloudDiscoveryengineV1alphaAnswerGroundingSupport>` | Optional. Grounding supports. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/engines/{engine}/sessions/*/answers/*` |
| `queryUnderstandingInfo` | GoogleCloudDiscoveryengineV1alphaAnswerQueryUnderstandingInfo | Query understanding information. |
| `references` | `array<GoogleCloudDiscoveryengineV1alphaAnswerReference>` | References. |
| `relatedQuestions` | `array<string>` | Suggested related questions. |
| `safetyRatings` | `array<GoogleCloudDiscoveryengineV1alphaSafetyRating>` | Optional. Safety ratings. |
| `state` | string enum | The state of the answer generation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`, `STREAMING`. |
| `steps` | `array<GoogleCloudDiscoveryengineV1alphaAnswerStep>` | Answer generation steps. |

### `GoogleCloudDiscoveryengineV1alphaAnswerBlobAttachment` fields

| Field | Type | Description |
|---|---|---|
| `attributionType` | string enum | Output only. The attribution type of the blob. Values: `ATTRIBUTION_TYPE_UNSPECIFIED`, `CORPUS`, `GENERATED`. |
| `data` | GoogleCloudDiscoveryengineV1alphaAnswerBlobAttachmentBlob | Output only. The mime type and data of the blob. |

### `GoogleCloudDiscoveryengineV1alphaAnswerBlobAttachmentBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Output only. Raw bytes. |
| `mimeType` | string | Output only. The media type (MIME type) of the generated or retrieved data. |

### `GoogleCloudDiscoveryengineV1alphaAnswerCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the attributed segment, exclusive. Measured in bytes (UTF-8 unicode). If there are multi-byte characters,such as non-ASCII characters, the index measurement is longer than the string length. |
| `sources` | `array<GoogleCloudDiscoveryengineV1alphaAnswerCitationSource>` | Citation sources for the attributed segment. |
| `startIndex` | string (int64) | Index indicates the start of the segment, measured in bytes (UTF-8 unicode). If there are multi-byte characters,such as non-ASCII characters, the index measurement is longer than the string length. |

### `GoogleCloudDiscoveryengineV1alphaAnswerCitationSource` fields

| Field | Type | Description |
|---|---|---|
| `referenceId` | string | ID of the citation source. |

### `GoogleCloudDiscoveryengineV1alphaAnswerGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `userDefinedClassifierSpec` | GoogleCloudDiscoveryengineV1alphaAnswerGenerationSpecUserDefinedClassifierSpec | Optional. The specification for user specified classifier spec. |

### `GoogleCloudDiscoveryengineV1alphaAnswerGenerationSpecUserDefinedClassifierSpec` fields

| Field | Type | Description |
|---|---|---|
| `enableUserDefinedClassifier` | boolean | Optional. Whether or not to enable and include user defined classifier. |
| `modelId` | string | Optional. The model id to be used for the user defined classifier. |
| `preamble` | string | Optional. The preamble to be used for the user defined classifier. |
| `seed` | integer (int32) | Optional. The seed value to be used for the user defined classifier. |
| `taskMarker` | string | Optional. The task marker to be used for the user defined classifier. |
| `temperature` | number (double) | Optional. The temperature value to be used for the user defined classifier. |
| `topK` | string (int64) | Optional. The top-k value to be used for the user defined classifier. |
| `topP` | number (double) | Optional. The top-p value to be used for the user defined classifier. |

### `GoogleCloudDiscoveryengineV1alphaAnswerGroundingSupport` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | Required. End of the claim, exclusive. |
| `groundingCheckRequired` | boolean | Indicates that this claim required grounding check. When the system decided this claim didn't require attribution/grounding check, this field is set to false. In that case, no grounding check was done for the claim and therefore `grounding_score`, `sources` is not returned. |
| `groundingScore` | number (double) | A score in the range of \[0, 1\] describing how grounded is a specific claim by the references. Higher value means that the claim is better supported by the reference chunks. |
| `sources` | `array<GoogleCloudDiscoveryengineV1alphaAnswerCitationSource>` | Optional. Citation sources for the claim. |
| `startIndex` | string (int64) | Required. Index indicates the start of the claim, measured in bytes (UTF-8 unicode). |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261106) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Source inconsistency: the `feedback` field of the `UserEvent` schemas is described as "optional except for the `add-feedback` event types", but the `eventType` description of the same schemas, which lists the allowed values, does not include `add-feedback`; the source proto has the same two comments (google/cloud/discoveryengine/v1beta/user_event.proto, googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/user_event.proto). Neither says whether `add-feedback` is accepted, so check it against the current user event documentation before you send or validate it.
- Source inconsistency: the `trainDataPath` description first lists the columns as "the doc_id and query_id and score", then gives the header and the example in the order query ID, corpus ID, score (`query-id\tcorpus-id\tscore`, `query1\tdoc1\t1`); the source proto has the same text (google/cloud/discoveryengine/v1beta/search_tuning_service.proto, googleapis commit 56eddd2). In the example, `\t` stands for the tab character that separates the columns of a TSV file, not the two characters `\` and `t`.
- Corrected from the Discovery document: the `outputSchema` description links `https://spec.openapis.org/oas/v3.0.3.html/` with a trailing slash; this page links `https://spec.openapis.org/oas/v3.0.3.html`, as the `parameterSchema` description does.
- Corrected from the Discovery document: the `rankingExpression` descriptions flatten the list of supported functions into `Supported functions: * double * relevance_score * double * dotProduct(embedding_field_path)`; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) has two list items, `double * relevance_score` and `double * dotProduct(embedding_field_path)`, each a coefficient multiplied by a function.
- Source inconsistency: the `query` description of the `StreamAssistRequest` schemas says "Empty query is only supported if `file_ids` are provided", but the `StreamAssistRequest` and `Query` schemas of the v1, v1alpha and v1beta Discovery documents have no `file_ids` / `fileIds` field; do not send an empty `query` relying on this sentence until you find where the API takes the file IDs.
- Source inconsistency: for `RANK_BY_EMBEDDING`, the `rankingExpression` descriptions use `relevance_score` (the `Supported functions:` items `double * relevance_score` and `double * dotProduct(embedding_field_path)`), while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) writes "(`double * relevanceScore`)"; the same guide lists `relevance_score` among the signals for `RANK_BY_FORMULA`. Check which spelling the API version you use accepts before you rely on it.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Corrected from the Discovery document: the `corpusDataPath` and `queryDataPath` descriptions (`GcsTrainingInput`) give the data path format as `gs:///`, with the placeholders dropped; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) both comments read "The data path format is `gs://<bucket_to_data>/<jsonl_file_name>`.", which this page shows.
- Corrected from the Discovery document: the `trainDataPath` description (`GcsTrainingInput`) gives the format as `gs:///`; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) the comment reads "`gs://<bucket_to_data>/<tsv_file_name>`", which this page shows.
- Corrected from the Discovery document: the `corpusDataPath` example line reads `{"_id": "doc1", title: "relevant doc", "text": "relevant text"}`, with the key `title` unquoted (the source proto comment is the same); a JSONL line must be valid JSON, where object keys are strings in double quotes, so this page quotes it.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.allowPublicAccess` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.allowlistedDomains` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.contentSearchSpec` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.dataStoreUiConfigs` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.defaultSearchRequestOrderBy` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableAutocomplete` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableConversationalSearch` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableQualityFeedback` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableSafeSearch` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableSearchAsYouType` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableSnippetResultSummary` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableSummarization` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.enableWebApp` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.facetField` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.fieldsUiComponentsMap` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfig.resultDisplayType` (v1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1WidgetConfigAssistantSettings.googleSearchGroundingEnabled` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use web_grounding_type instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `webGroundingType` (`web_grounding_type` in the description).
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
