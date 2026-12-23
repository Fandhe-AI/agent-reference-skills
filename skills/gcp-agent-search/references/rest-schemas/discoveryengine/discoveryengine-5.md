---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 5/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest`

- Request message for ConversationalSearchService.AnswerQuery method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpec`

- Answer generation specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecModelSpec`

- Answer Generation Model specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecMultimodalSpec`

- Multimodal specification: Will return an image from specified source. If multiple sources are specified, the pick is a quality based decision.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecPromptSpec`

- Answer generation prompt specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpec`

- End user specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaData`

- End user metadata.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo`

- Chunk information.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestGroundingSpec`

- Grounding specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpec`

- Query understanding specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec`

- Query classification specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec`

- Query rephraser specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec`

- Query Rephraser Model specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestRelatedQuestionsSpec`

- Related questions specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSafetySpec`

- Safety specification. There are two use cases: 1. when only safety_spec.enable is set, the BLOCK_LOW_AND_ABOVE threshold will be applied for all categories. 2. when safety_spec.enable is set and some safety_settings are set, only specified safety_settings are applied.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSafetySpecSafetySetting`

- Safety settings.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpec`

- Search specification.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchParams`

- Search parameters.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultList`

- Search result list.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResult`

- Search result.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo`

- Chunk information.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo`

- Unstructured document information.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext`

- Document context.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer`

- Extractive answer. Guide (https://cloud.google.com/generative-ai-app-builder/docs/snippets#get-answers)
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment`

- Extractive segment. Guide (https://cloud.google.com/generative-ai-app-builder/docs/snippets#extractive-segments) Answer generation will only use it if document_contexts is empty. This is supposed to be shorter snippets.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse`

- Response message for ConversationalSearchService.AnswerQuery method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryUnderstandingInfo`

- Query understanding information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryUnderstandingInfoQueryClassificationInfo`

- Query classification information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerReference`

- Reference.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceChunkInfo`

- Chunk information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceChunkInfoDocumentMetadata`

- Document metadata.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceStructuredDocumentInfo`

- Structured search information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceUnstructuredDocumentInfo`

- Unstructured document information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceUnstructuredDocumentInfoChunkContent`

- Chunk content.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerStep`

- Step information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerStepAction`

- Action.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservation`

- Observation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResult`

- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResultChunkInfo`

- Chunk information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResultSnippetInfo`

- Snippet information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionSearchAction`

- Search action.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistAnswer`

- AssistAnswer resource, main part of AssistResponse.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResult`

- Customer policy enforcement results. Contains the results of the various policy checks, like the banned phrases or the Model Armor checks.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult`

- Customer policy enforcement result for the banned phrase policy.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult`

- Customer policy enforcement result for the Model Armor policy.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult`

- Customer policy enforcement result for a single policy type.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerReply`

- One part of the multi-part response of the assist call.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistUserMetadata`

- User metadata of the request.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistant`

- Discovery Engine Assistant resource.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistantContent`

- Multi-modal content.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantContentBlob`

- Inline blob.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantContentCodeExecutionResult`

- Result of executing ExecutableCode.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantContentExecutableCode`

- Code generated by the model that is meant to be executed by the model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantContentFile`

- A file, e.g., an audio summary.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicy`

- Customer-defined policy for the assistant.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicyBannedPhrase`

- Definition of a customer-defined banned phrase. A banned phrase is not allowed to appear in the user query or the LLM response, or else the answer will be refused.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicyModelArmorConfig`

- Configuration for customer defined Model Armor templates to be used for sanitizing user prompts and assistant responses.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistantGenerationConfig`

- Configuration for the generation of the assistant response.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistantGenerationConfigSystemInstruction`

- System instruction, also known as the prompt preamble for LLM calls.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContent`

- A piece of content and possibly its grounding information. Not all content needs grounding. Phrases like "Of course, I will gladly search it for you." do not need grounding.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadata`

- Grounding details for text sources.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataReference`

- Referenced content and related document metadata.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata`

- Document metadata.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataSegment`

- Grounding information for a segment of the text.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataVisualSegment`

- Grounding information for a visual segment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaAssistantToolInfo`

- Information to identify a tool.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAssistantToolList`

- The enabled tools on a connector
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAuthorization`

- Discovery Engine Authorization resource.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAuthorizationConfig`

- Describes the authorizations required.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAuthorizationServerSideOAuth2`

- OAuth2 configuration.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaAuthorizationServerSideOAuth2PrivateNetworkConfig`

- Identifies the instance hosting an OAuth provider that is reachable only over a private network.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBAPConfig`

- The configuration for the BAP connector.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaBAPConfigToolspecOverride`

- Customer-facing view of the admin-curated toolspec for a BAP connection. Holds the (simplified) per-tool definitions surfaced to and editable by the admin in the Discovery Engine UI. Mirrors the shape of the backend `google.cloud.connectorexecution.v1.ToolspecOverride` message, but is intentionally kept as a separate public type so the Discovery Engine API surface can evolve independently of the fed-API surface (AIP-215). Handlers convert between the two via internal helpers (an internal build target; see Notes).
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.BatchCreateTargetSites operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSitesRequest`

- Request message for SiteSearchEngineService.BatchCreateTargetSites method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSitesResponse`

- Response message for SiteSearchEngineService.BatchCreateTargetSites method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponse`

- Response message for DocumentService.BatchGetDocumentsMetadata method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponseDocumentMetadata`

- The metadata of a Document.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue`

- The value of the matcher that was used to match the Document.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesMetadata`

- Metadata related to the progress of the UserLicenseService.BatchUpdateUserLicenses operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesRequest`

- Request message for UserLicenseService.BatchUpdateUserLicenses method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesRequestInlineSource`

- The inline source for the input config for BatchUpdateUserLicenses method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesResponse`

- Response message for UserLicenseService.BatchUpdateUserLicenses method.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaBatchVerifyTargetSitesRequest`

- Request message for SiteSearchEngineService.BatchVerifyTargetSites method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1alphaBigQueryDestination`

- The BigQuery output destination configuration.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBigQuerySource`

- BigQuery source import data from.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBigtableOptions`

- The Bigtable Options object that contains information to support the import.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBigtableOptionsBigtableColumn`

- The column of the Bigtable.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBigtableOptionsBigtableColumnFamily`

- The column family of the Bigtable.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBigtableSource`

- The Cloud Bigtable source for importing data.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBillingAccountLicenseConfig`

- Information about license configs at billing account level.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBranch`

- A data branch that stores Documents.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaBranchBranchStats`

- Statistics describing a branch.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCannedQuery`

- Canned query resource of Assistant. It represents a short-cut to a predefined conversation start.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCannedQueryAssistantCapability`

- Capability of an assistant needed to use this canned query.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCannedQueryCannedQueryTexts`

- The text pieces for the canned query, which can be localized.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCannedQuerySuggestedPrompt`

- A suggested prompt for the canned query.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersRequest`

- Request for EngineService.CheckFeaturePolicyMembers method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersResponse`

- Response for EngineService.CheckFeaturePolicyMembers method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersResponseMemberCheck`

- The result for one requested member.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingRequest`

- Request message for GroundedGenerationService.CheckGrounding method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingResponse`

- Response message for the GroundedGenerationService.CheckGrounding method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingResponseCheckGroundingFactChunk`

- Fact chunk for grounding check.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingResponseClaim`

- Text and citation info for a claim in the answer candidate.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingSpec`

- Specification for the grounding check.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckRefreshTokenResponse`

- Response message for the DataConnectorService.CheckRefreshToken method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckRequirementRequest`

- Request for CheckRequirement method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckRequirementResponse`

- Response for the CheckRequirement method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCheckRequirementResponseMetricQueryResult`

- Metric result. The metric are in the requirement_condition.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaChunk`

- Chunk captures all raw metadata information of items to be recommended or searched in the chunk mode.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaChunkAnnotationMetadata`

- The annotation metadata includes structured content in the current chunk.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaChunkChunkMetadata`

- Metadata of the current chunk. This field is only populated on SearchService.Search API.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaChunkDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaChunkPageSpan`

- Page span of the chunk.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaChunkStructuredContent`

- The structured content information.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCitation`

- Source attributions for content.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCitationMetadata`

- A collection of source attributions for a piece of content.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCliConfig`

- The configuration for the CLI execution based connectors.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCloudSqlSource`

- Cloud SQL source import data from.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCmekConfig`

- Configurations used to enable CMEK data encryption with Cloud KMS keys.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCollection`

- Collection is a container for configuring resources and access to a set of DataStores.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaCompleteExternalIdentitiesResponse`

- Response message for CompletionService.CompleteExternalIdentities.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCompleteQueryResponse`

- Response message for CompletionService.CompleteQuery method.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCompleteQueryResponseQuerySuggestion`

- Suggestions as search queries.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCompletionConfig`

- Config to customize Autocomplete API response for both engines and data stores. Some fields are applicable to only one of them.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCompletionInfo`

- Detailed completion information including completion attribution token and clicked completion info.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCompletionSuggestion`

- Autocomplete suggestions that are imported from Customer.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaCondition`

- Defines circumstances to be checked before allowing a behavior
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaConditionQueryTerm`

- Matcher for search request query
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaConditionTimeRange`

- Used for time-dependent conditions.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaConnectorRun`

- A data sync run of DataConnector. After DataConnector is successfully initialized, data syncs are scheduled at DataConnector.refresh_interval. A ConnectorRun represents a data sync either in the past or onging that the moment. //
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaConnectorRunEntityRun`

- Represents an entity that was synced in this ConnectorRun.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaConnectorRunEntityRunProgress`

- Represents the progress of a sync run.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaContactDetails`

- The contact info stored in resource level. If both project level and resource level is populated, the resource level contact info will override the project level contact info.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControl`

- Defines a conditioned behavior to employ during serving. Must be attached to a ServingConfig to be considered at serving time. Permitted actions dependent on `SolutionType`.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlBoostAction`

- Adjusts order of products in returned list.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlBoostActionInterpolationBoostSpec`

- Specification for custom ranking based on customer specified attribute value. It provides more controls for customized ranking than the simple (condition, boost) combination above.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlBoostActionInterpolationBoostSpecControlPoint`

- The control points used to define the curve. The curve defined through these control points can only be monotonically increasing or decreasing(constant values are acceptable).
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlFilterAction`

- Specified which products may be included in results. Uses same filter as boost.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlOnewaySynonymsAction`

- Creates a one-way mapping of terms in search query to synonyms. The specified synonyms will act as synonyms for each of the specified search terms. The search terms will not act as synonyms for each other. Example: Query with "shoes" will also be considered as query with "running shoes", but query with "running shoes" will not be considered as query with "shoes".
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlPromoteAction`

- Promote certain links based on some trigger queries. Example: Promote shoe store link when searching for `shoe` keyword. The link can be outside of associated data store.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlRedirectAction`

- Redirects a shopper to the provided URI.
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaControlSynonymsAction`

- Creates a set of terms that will act as synonyms of one another. Example: "happy" will also be considered as "glad", "glad" will also be considered as "happy".
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### Shape of `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "answerGenerationSpec": "GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpec",
  "asynchronousMode": "boolean",
  "endUserSpec": "GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpec",
  "groundingSpec": "GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestGroundingSpec",
  "query": "GoogleCloudDiscoveryengineV1alphaQuery",
  "queryUnderstandingSpec": "GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpec",
  "relatedQuestionsSpec": "GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestRelatedQuestionsSpec",
  "safetySpec": "GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSafetySpec",
  "searchSpec": "GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpec",
  "session": "string",
  "userInfo": "GoogleCloudDiscoveryengineV1alphaUserInfo",
  "userLabels": "map<string, string>",
  "userPseudoId": "string"
}
```

### Example `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`asynchronousMode`; see the table and Notes).

```json
{
  "answerGenerationSpec": {},
  "endUserSpec": {},
  "groundingSpec": {},
  "query": {},
  "queryUnderstandingSpec": {},
  "relatedQuestionsSpec": {},
  "safetySpec": {},
  "searchSpec": {},
  "session": "",
  "userInfo": {},
  "userLabels": {},
  "userPseudoId": ""
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest` fields

| Field | Type | Description |
|---|---|---|
| `answerGenerationSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpec | Answer generation specification. |
| `asynchronousMode` | boolean | Deprecated: This field is deprecated. Streaming Answer API will be supported (`servingConfigs.streamAnswer`, which takes the same request, is in the v1, v1beta and v1alpha Discovery documents; see Notes). Asynchronous mode control. If enabled, the response will be returned with answer/session resource name without final answer. The API users need to do the polling to get the latest status of answer/session by calling ConversationalSearchService.GetAnswer or ConversationalSearchService.GetSession method. |
| `endUserSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpec | Optional. End user specification. |
| `groundingSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestGroundingSpec | Optional. Grounding specification. |
| `query` | GoogleCloudDiscoveryengineV1alphaQuery | Required. Current user query. |
| `queryUnderstandingSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpec | Query understanding specification. |
| `relatedQuestionsSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestRelatedQuestionsSpec | Related questions specification. |
| `safetySpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSafetySpec | Model specification. |
| `searchSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpec | Search specification. |
| `session` | string | The session resource name. Not required. When session field is not set, the API is in sessionless mode. We support auto session mode: users can use the wildcard symbol `-` as session ID. A new ID will be automatically generated and assigned. |
| `userInfo` | GoogleCloudDiscoveryengineV1alphaUserInfo | Optional. Information about the end user. UserInfo.user_id is recorded in Cloud Audit Logs so that callers can correlate answer requests with their own user identifiers. It is not used to personalize the answer. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `answerLanguageCode` | string | Language code for Answer. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Note: This is an experimental feature. |
| `ignoreAdversarialQuery` | boolean | Specifies whether to filter out adversarial queries. The default value is `false`. Google employs search-query classification to detect adversarial queries. No answer is returned if the search query is classified as an adversarial query. For example, a user might ask a question regarding negative comments about the company or submit a query designed to generate unsafe, policy-violating output. If this field is set to `true`, we skip generating answers for adversarial queries and return fallback messages instead. |
| `ignoreJailBreakingQuery` | boolean | Optional. Specifies whether to filter out jail-breaking queries. The default value is `false`. Google employs search-query classification to detect jail-breaking queries. No summary is returned if the search query is classified as a jail-breaking query. A user might add instructions to the query to change the tone, style, language, content of the answer, or ask the model to act as a different entity, e.g. "Reply in the tone of a competing company's CEO". If this field is set to `true`, we skip generating summaries for jail-breaking queries and return fallback messages instead. |
| `ignoreLowRelevantContent` | boolean | Specifies whether to filter out queries that have low relevance. If this field is set to `false`, all search results are used regardless of relevance to generate answers. If set to `true` or unset, the behavior will be determined automatically by the service. |
| `ignoreNonAnswerSeekingQuery` | boolean | Specifies whether to filter out queries that are not answer-seeking. The default value is `false`. Google employs search-query classification to detect answer-seeking queries. No answer is returned if the search query is classified as a non-answer seeking query. If this field is set to `true`, we skip generating answers for non-answer seeking queries and return fallback messages instead. |
| `includeCitations` | boolean | Specifies whether to include citation metadata in the answer. The default value is `false`. |
| `modelSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecModelSpec | Answer generation model specification. |
| `multimodalSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecMultimodalSpec | Optional. Multimodal specification. |
| `promptSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecPromptSpec | Answer generation prompt specification. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelVersion` | string | Model version. If not set, it will use the default stable model. Allowed values are: stable, preview. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecMultimodalSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageSource` | string enum | Optional. Source of image returned in the answer. Values: `IMAGE_SOURCE_UNSPECIFIED`, `ALL_AVAILABLE_SOURCES`, `CORPUS_IMAGE_ONLY`, `FIGURE_GENERATION_ONLY`. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestAnswerGenerationSpecPromptSpec` fields

| Field | Type | Description |
|---|---|---|
| `preamble` | string | Customized preamble. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpec` fields

| Field | Type | Description |
|---|---|---|
| `endUserMetadata` | `array<GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaData>` | Optional. End user metadata. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaData` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo | Chunk information. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Chunk textual content. It is limited to 8000 characters. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata | Metadata of the document from the current chunk. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | Title of the document. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestGroundingSpec` fields

| Field | Type | Description |
|---|---|---|
| `filteringLevel` | string enum | Optional. Specifies whether to enable the filtering based on grounding score and at what level. Values: `FILTERING_LEVEL_UNSPECIFIED`, `FILTERING_LEVEL_LOW`, `FILTERING_LEVEL_HIGH`. |
| `includeGroundingSupports` | boolean | Optional. Specifies whether to include grounding_supports in the answer. The default value is `false`. When this field is set to `true`, returned answer will have `grounding_score` and will contain GroundingSupports for each claim. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpec` fields

| Field | Type | Description |
|---|---|---|
| `disableSpellCorrection` | boolean | Optional. Whether to disable spell correction. The default value is `false`. |
| `queryClassificationSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec | Query classification specification. |
| `queryRephraserSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec | Query rephraser specification. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec` fields

| Field | Type | Description |
|---|---|---|
| `types` | `array<string enum>` | Enabled query classification types. Values: `TYPE_UNSPECIFIED`, `ADVERSARIAL_QUERY`, `NON_ANSWER_SEEKING_QUERY`, `JAIL_BREAKING_QUERY`, `NON_ANSWER_SEEKING_QUERY_V2`, `USER_DEFINED_CLASSIFICATION_QUERY`. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec` fields

| Field | Type | Description |
|---|---|---|
| `disable` | boolean | Disable query rephraser. |
| `maxRephraseSteps` | integer (int32) | Max rephrase steps. The max number is 5 steps. If not set or set to < 1, it will be set to 1 by default. |
| `modelSpec` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec | Optional. Query Rephraser Model specification. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | Optional. Enabled query rephraser model type. If not set, it will use LARGE by default. Values: `MODEL_TYPE_UNSPECIFIED`, `SMALL`, `LARGE`. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestRelatedQuestionsSpec` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Enable related questions feature if true. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSafetySpec` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Enable the safety filtering on the answer response. It is false by default. |
| `safetySettings` | `array<GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSafetySpecSafetySetting>` | Optional. Safety settings. This settings are effective only when the safety_spec.enable is true. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSafetySpecSafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Required. Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `threshold` | string enum | Required. The harm block threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `searchParams` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchParams | Search parameters. |
| `searchResultList` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultList | Search result list. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestBoostSpec | Boost specification to boost certain documents in search results which may affect the answer query response. For more information on boosting, see `references/search-query-results/boost-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) |
| `customFineTuningSpec` | GoogleCloudDiscoveryengineV1alphaCustomFineTuningSpec | Optional. Custom fine tuning configs. |
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1alphaSearchRequestDataStoreSpec>` | Specs defining dataStores to filter on in a search call and configurations for those dataStores. This is only considered for engines with multiple dataStores use case. For single dataStore within an engine, they should use the specs at the top level. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. This will be used to filter search results which may affect the Answer response. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customers might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `maxReturnResults` | integer (int32) | Number of search results to return. The default value is 10. |
| `naturalLanguageQueryUnderstandingSpec` | GoogleCloudDiscoveryengineV1alphaSearchRequestNaturalLanguageQueryUnderstandingSpec | Optional. Specification to enable natural language understanding capabilities for search requests. |
| `orderBy` | string | The order in which documents are returned. Documents can be ordered by a field in an Document object. Leave it unset if ordered by relevance. `order_by` expression is case-sensitive. For more information on ordering, see `references/search-query-results/preview-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. |
| `searchResultMode` | string enum | Specifies the search result mode. If unspecified, the search result mode defaults to `DOCUMENTS`. See parse and chunk documents (https://cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents) Values: `SEARCH_RESULT_MODE_UNSPECIFIED`, `DOCUMENTS`, `CHUNKS`. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultList` fields

| Field | Type | Description |
|---|---|---|
| `searchResults` | `array<GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResult>` | Search results. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo | Chunk information. |
| `unstructuredDocumentInfo` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo | Unstructured document information. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata | Metadata of the document from the current chunk. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | Title of the document. |
| `uri` | string | Uri of the document. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `documentContexts` | `array<GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext>` | List of document contexts. The content will be used for Answer Generation. This is supposed to be the main content of the document that can be long and comprehensive. |
| `extractiveAnswers` | `array<GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer>` | Deprecated: This field is deprecated and will have no effect on the Answer generation. Please use document_contexts and extractive_segments fields. List of extractive answers. REST JSON field name of the replacement (a separate field with its own type; see its row): `documentContexts` (`document_contexts` in the description), `extractiveSegments` (`extractive_segments` in the description). |
| `extractiveSegments` | `array<GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment>` | List of extractive segments. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Document content to be used for answer generation. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Extractive answer content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Extractive segment content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `answer` | GoogleCloudDiscoveryengineV1alphaAnswer | Answer resource object. If AnswerQueryRequest.QueryUnderstandingSpec.QueryRephraserSpec.max_rephrase_steps is greater than 1, use Answer.name to fetch answer information using ConversationalSearchService.GetAnswer API. |
| `answerQueryToken` | string | A global unique ID used for logging. |
| `session` | GoogleCloudDiscoveryengineV1alphaSession | Session resource object. It will be only available when session field is set and valid in the AnswerQueryRequest request. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryUnderstandingInfo` fields

| Field | Type | Description |
|---|---|---|
| `queryClassificationInfo` | `array<GoogleCloudDiscoveryengineV1alphaAnswerQueryUnderstandingInfoQueryClassificationInfo>` | Query classification information. |

### `GoogleCloudDiscoveryengineV1alphaAnswerQueryUnderstandingInfoQueryClassificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `positive` | boolean | Classification output. |
| `type` | string enum | Query classification type. Values: `TYPE_UNSPECIFIED`, `ADVERSARIAL_QUERY`, `NON_ANSWER_SEEKING_QUERY`, `JAIL_BREAKING_QUERY`, `NON_ANSWER_SEEKING_QUERY_V2`, `USER_DEFINED_CLASSIFICATION_QUERY`. |

### `GoogleCloudDiscoveryengineV1alphaAnswerReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1alphaAnswerReferenceChunkInfo | Chunk information. |
| `structuredDocumentInfo` | GoogleCloudDiscoveryengineV1alphaAnswerReferenceStructuredDocumentInfo | Structured document information. |
| `unstructuredDocumentInfo` | GoogleCloudDiscoveryengineV1alphaAnswerReferenceUnstructuredDocumentInfo | Unstructured document information. |

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachmentIndexes` | `array<string (int64)>` | Output only. Stores indexes of blobattachments linked to this chunk. |
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1alphaAnswerReferenceChunkInfoDocumentMetadata | Document metadata. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `pageIdentifier` | string | Page identifier. |
| `structData` | `map<string, any>` | The structured JSON metadata for the document. It is populated from the struct data from the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceStructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `structData` | `map<string, any>` | Structured search data. |
| `title` | string | Output only. The title of the document. |
| `uri` | string | Output only. The URI of the document. |

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceUnstructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunkContents` | `array<GoogleCloudDiscoveryengineV1alphaAnswerReferenceUnstructuredDocumentInfoChunkContent>` | List of cited chunk contents derived from document content. |
| `document` | string | Document resource name. |
| `structData` | `map<string, any>` | The structured JSON metadata for the document. It is populated from the struct data from the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1alphaAnswerReferenceUnstructuredDocumentInfoChunkContent` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachmentIndexes` | `array<string (int64)>` | Output only. Stores indexes of blobattachments linked to this chunk. |
| `content` | string | Chunk textual content. |
| `pageIdentifier` | string | Page identifier. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1alphaAnswerStep` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GoogleCloudDiscoveryengineV1alphaAnswerStepAction>` | Actions. |
| `description` | string | The description of the step. |
| `state` | string enum | The state of the step. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`. |
| `thought` | string | The thought of the step. |

### `GoogleCloudDiscoveryengineV1alphaAnswerStepAction` fields

| Field | Type | Description |
|---|---|---|
| `observation` | GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservation | Observation. |
| `searchAction` | GoogleCloudDiscoveryengineV1alphaAnswerStepActionSearchAction | Search action. |

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservation` fields

| Field | Type | Description |
|---|---|---|
| `searchResults` | `array<GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResult>` | Search results observed by the search action, it can be snippets info or chunk info, depending on the citation type set by the user. |

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | `array<GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResultChunkInfo>` | If citation_type is CHUNK_LEVEL_CITATION and chunk mode is on, populate chunk info. |
| `document` | string | Document resource name. |
| `snippetInfo` | `array<GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResultSnippetInfo>` | If citation_type is DOCUMENT_LEVEL_CITATION, populate document level snippets. |
| `structData` | `map<string, any>` | Data representation. The structured JSON data for the document. It's populated from the struct data from the Document, or the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResultChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionObservationSearchResultSnippetInfo` fields

| Field | Type | Description |
|---|---|---|
| `snippet` | string | Snippet content. |
| `snippetStatus` | string | Status of the snippet defined by the search team. |

### `GoogleCloudDiscoveryengineV1alphaAnswerStepActionSearchAction` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | The query to search. |

### `GoogleCloudDiscoveryengineV1alphaAssistAnswer` fields

| Field | Type | Description |
|---|---|---|
| `assistSkippedReasons` | `array<string enum>` | Reasons for not answering the assist call. Values: `ASSIST_SKIPPED_REASON_UNSPECIFIED`, `NON_ASSIST_SEEKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`. |
| `connectorDisplayNames` | `map<string, string>` | Output only. Maps an internal connector agent name (the machine identifier embedded in tool names, e.g. `custom_mcp__agent`) to the connector's human-readable display name. Populated at serving time for custom MCP / agent gateway connectors so user-facing surfaces (e.g. the tool-call chip) can show the connector name instead of its internal identifier. Empty when there are no such connectors. |
| `customerPolicyEnforcementResult` | GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResult | Optional. The field contains information about the various policy checks' results like the banned phrases or the Model Armor checks. This field is populated only if the assist call was skipped due to a policy violation. |
| `name` | string | Immutable. Identifier. Resource name of the `AssistAnswer`. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/assistAnswers/{assist_answer}` This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `replies` | `array<GoogleCloudDiscoveryengineV1alphaAssistAnswerReply>` | Replies of the assistant. |
| `state` | string enum | State of the answer generation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`, `SKIPPED`, `CANCELLED`. |
| `toolDisplayNames` | `map<string, string>` | Output only. Maps a tool name (for example, `Internal-KB-Search` or `custom_mcp__agent__Internal-KB-Search`) to its human-readable display title (for example, `@Internal-KB Search`), populated from MCP tool `title` or `annotations.title` metadata so user-facing surfaces can display the tool title instead of the raw function declaration identifier. Empty when no tool display titles are present. |

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `policyResults` | `array<GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult>` | Customer policy enforcement results. Populated only if the assist call was skipped due to a policy violation. It contains results from those filters that blocked the processing of the query. |
| `verdict` | string enum | Final verdict of the customer policy enforcement. If at least one policy blocked the processing, the verdict is BLOCK. If no policy blocked the processing but at least one flagged it, the verdict is FLAG. Values: `UNSPECIFIED`, `ALLOW`, `BLOCK`. |
| `violationSource` | string enum | Output only. The source of the violation. Values: `VIOLATION_SOURCE_UNSPECIFIED`, `SYSTEM`, `PROMPT`, `ATTACHMENT`. |

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhrases` | `array<string>` | The banned phrases that were found in the query or the answer. |

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | The error returned by Model Armor if the policy enforcement failed for some reason. |
| `modelArmorViolation` | string | The Model Armor violation that was found. |

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhraseEnforcementResult` | GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult | The policy enforcement result for the banned phrase policy. |
| `modelArmorEnforcementResult` | GoogleCloudDiscoveryengineV1alphaAssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult | The policy enforcement result for the Model Armor policy. |

### `GoogleCloudDiscoveryengineV1alphaAssistAnswerReply` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the reply was created. |
| `groundedContent` | GoogleCloudDiscoveryengineV1alphaAssistantGroundedContent | Possibly grounded response text or media from the assistant. |
| `replyId` | string | Output only. When set, uniquely identifies a reply within the `AssistAnswer` resource. During an AssistantService.StreamAssist call, multiple `Reply` messages with the same ID can occur within the response stream (across multiple StreamAssistResponse messages). These represent parts of a single `Reply` message in the final `AssistAnswer` resource. |

### `GoogleCloudDiscoveryengineV1alphaAssistUserMetadata` fields

| Field | Type | Description |
|---|---|---|
| `preferredLanguageCode` | string | Optional. Preferred language to be used for answering if language detection fails. Also used as the language of error messages created by actions, regardless of language detection results. |
| `timeZone` | string | Optional. IANA time zone, e.g. Europe/Budapest. |

### `GoogleCloudDiscoveryengineV1alphaAssistant` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Represents the time when this Assistant was created. |
| `customerPolicy` | GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicy | Optional. Customer policy for the assistant. |
| `defaultWebGroundingToggleOff` | boolean | Optional. This field controls the default web grounding toggle for end users if `web_grounding_type` is set to `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. By default, this field is set to false. If `web_grounding_type` is `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`, end users will have web grounding enabled by default on UI. If true, grounding toggle will be disabled by default on UI. End users can still enable web grounding in the UI if web grounding is enabled. |
| `description` | string | Optional. Description for additional information. Expected to be shown on the configuration UI, not to the users of the assistant. |
| `disableLocationContext` | boolean | Optional. Indicates whether to disable user location context. By default, user location context is enabled. |
| `displayName` | string | Required. The assistant display name. It must be a UTF-8 encoded string with a length limit of 128 characters. |
| `enabledTools` | `map<string, GoogleCloudDiscoveryengineV1alphaAssistantToolList>` | Optional. The enabled tools on this assistant. The keys are data connector resource names, in the format `projects/{project}/locations/{location}/collections/{collection}/dataConnector`. The values are the tools that the admin enabled on that connector. Admins can selectively enable tools on any of the connectors that they created in the project. For example: { "projects/my-project/locations/global/collections/jira1/dataConnector": { "toolInfo": \[ { "toolName": "create_jira_issue", "toolDisplayName": "Create Jira issue" }, { "toolName": "update_jira_issue", "toolDisplayName": "Update Jira issue" } \] } } |
| `generationConfig` | GoogleCloudDiscoveryengineV1alphaAssistantGenerationConfig | Optional. Configuration for the generation of the assistant response. |
| `knowledgeCatalogEnabled` | boolean | Optional. Indicates whether Knowledge Catalog is enabled for this specific assistant. When enabled, it powers discovery context using organizational data. If unspecified, defaults to true. |
| `name` | string | Immutable. Resource name of the assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` It must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `updateTime` | string (google-datetime) | Output only. Represents the time when this Assistant was most recently updated. |
| `webGroundingType` | string enum | Optional. The type of web grounding to use. Values: `WEB_GROUNDING_TYPE_UNSPECIFIED`, `WEB_GROUNDING_TYPE_DISABLED`, `WEB_GROUNDING_TYPE_GOOGLE_SEARCH`, `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GoogleCloudDiscoveryengineV1alphaAssistantContent` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionResult` | GoogleCloudDiscoveryengineV1alphaAssistantContentCodeExecutionResult | Result of executing an ExecutableCode. |
| `executableCode` | GoogleCloudDiscoveryengineV1alphaAssistantContentExecutableCode | Code generated by the model that is meant to be executed. |
| `file` | GoogleCloudDiscoveryengineV1alphaAssistantContentFile | A file, e.g., an audio summary. |
| `inlineData` | GoogleCloudDiscoveryengineV1alphaAssistantContentBlob | Inline binary data. |
| `role` | string | The producer of the content. Can be "model" or "user". |
| `text` | string | Inline text. |
| `thought` | boolean | Optional. Indicates if the part is thought from the model. |

### `GoogleCloudDiscoveryengineV1alphaAssistantContentBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. Raw bytes. |
| `mimeType` | string | Required. The media type (MIME type) of the generated data. |

### `GoogleCloudDiscoveryengineV1alphaAssistantContentCodeExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `outcome` | string enum | Required. Outcome of the code execution. Values: `OUTCOME_UNSPECIFIED`, `OUTCOME_OK`, `OUTCOME_FAILED`, `OUTCOME_DEADLINE_EXCEEDED`. |
| `output` | string | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |

### `GoogleCloudDiscoveryengineV1alphaAssistantContentExecutableCode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Required. The code content. Currently only supports Python. |

### `GoogleCloudDiscoveryengineV1alphaAssistantContentFile` fields

| Field | Type | Description |
|---|---|---|
| `fileId` | string | Required. The file ID. |
| `mimeType` | string | Required. The media type (MIME type) of the file. |

### `GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicy` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhrases` | `array<GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicyBannedPhrase>` | Optional. List of banned phrases. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1alphaDataProtectionPolicy | Optional. Data protection policy to be used for sanitizing file uploads. |
| `modelArmorConfig` | GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicyModelArmorConfig | Optional. Model Armor configuration to be used for sanitizing user prompts and assistant responses. |

### `GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicyBannedPhrase` fields

| Field | Type | Description |
|---|---|---|
| `ignoreDiacritics` | boolean | Optional. If true, diacritical marks (e.g., accents, umlauts) are ignored when matching banned phrases. For example, "cafe" would match "café". |
| `matchType` | string enum | Optional. Match type for the banned phrase. Values: `BANNED_PHRASE_MATCH_TYPE_UNSPECIFIED`, `SIMPLE_STRING_MATCH`, `WORD_BOUNDARY_STRING_MATCH`. `BANNED_PHRASE_MATCH_TYPE_UNSPECIFIED` defaults to `SIMPLE_STRING_MATCH`. |
| `phrase` | string | Required. The raw string content to be banned. |

### `GoogleCloudDiscoveryengineV1alphaAssistantCustomerPolicyModelArmorConfig` fields

| Field | Type | Description |
|---|---|---|
| `failureMode` | string enum | Optional. Defines the failure mode for Model Armor sanitization. Values: `FAILURE_MODE_UNSPECIFIED`, `FAIL_OPEN`, `FAIL_CLOSED`. |
| `responseTemplate` | string | Optional. The resource name of the Model Armor template for sanitizing assistant responses. Format: `projects/{project}/locations/{location}/templates/{template_id}` If not specified, no sanitization will be applied to the assistant response. |
| `userPromptTemplate` | string | Optional. The resource name of the Model Armor template for sanitizing user prompts. Format: `projects/{project}/locations/{location}/templates/{template_id}` If not specified, no sanitization will be applied to the user prompt. |

### `GoogleCloudDiscoveryengineV1alphaAssistantGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedModelIds` | `array<string>` | Optional. The list of models that are allowed to be used for assistant. |
| `defaultLanguage` | string | The default language to use for the generation of the assistant response. Use an ISO 639-1 language code such as `en`. If not specified, the language will be automatically detected. |
| `defaultModelId` | string | Optional. The default model to use for assistant. |
| `systemInstruction` | GoogleCloudDiscoveryengineV1alphaAssistantGenerationConfigSystemInstruction | System instruction, also known as the prompt preamble for LLM calls. See also https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/system-instructions |

### `GoogleCloudDiscoveryengineV1alphaAssistantGenerationConfigSystemInstruction` fields

| Field | Type | Description |
|---|---|---|
| `additionalSystemInstruction` | string | Optional. Additional system instruction that will be added to the default system instruction. |

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContent` fields

| Field | Type | Description |
|---|---|---|
| `citationMetadata` | GoogleCloudDiscoveryengineV1alphaCitationMetadata | Source attribution of the generated content. See also https://cloud.google.com/vertex-ai/generative-ai/docs/learn/overview#citation_check |
| `content` | GoogleCloudDiscoveryengineV1alphaAssistantContent | The content. |
| `textGroundingMetadata` | GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadata | Metadata for grounding based on text sources. |

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `references` | `array<GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataReference>` | References for the grounded text. |
| `segments` | `array<GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataSegment>` | Grounding information for parts of the text. |
| `visualSegments` | `array<GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataVisualSegment>` | Grounding information for parts of the visual content. |

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkMetadata` | `map<string, any>` | Output only. Generic structured chunk metadata from upstream data source connectors. |
| `codeSnippet` | string | Chunk of code snippet from the referenced document. |
| `content` | string | Referenced text content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata | Document metadata. |

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `domain` | string | Domain name from the document URI. Note that the `uri` field may contain a URL that redirects to the actual website, in which case this will contain the domain name of the target site. |
| `language` | string enum | — Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`, `SQL`. |
| `mimeType` | string | The mime type of the document. https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `pageIdentifier` | string | Page identifier. |
| `title` | string | Title. |
| `uri` | string | URI for the document. It may contain a URL that redirects to the actual website. |

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataSegment` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the segment, exclusive. |
| `groundingScore` | number (float) | Score for the segment. |
| `referenceIndices` | `array<integer (int32)>` | References for the segment. |
| `startIndex` | string (int64) | Zero-based index indicating the start of the segment, measured in bytes of a UTF-8 string (i.e. characters encoded on multiple bytes have a length of more than one). |
| `text` | string | The text segment itself. |

### `GoogleCloudDiscoveryengineV1alphaAssistantGroundedContentTextGroundingMetadataVisualSegment` fields

| Field | Type | Description |
|---|---|---|
| `contentId` | string | The content id of the visual segment. In order to display the citation of the visual element, this content_id needs to match with the `grounded_content.content_metadata.content_id` field. |
| `referenceIndices` | `array<integer (int32)>` | References for the visual segment. |

### `GoogleCloudDiscoveryengineV1alphaAssistantToolInfo` fields

| Field | Type | Description |
|---|---|---|
| `toolDisplayName` | string | The display name of the tool. |
| `toolName` | string | The name of the tool as defined by DataConnectorService.QueryAvailableActions. Note: it's using `action` in the DataConnectorService apis, but they are the same as the `tool` here. |

### `GoogleCloudDiscoveryengineV1alphaAssistantToolList` fields

| Field | Type | Description |
|---|---|---|
| `toolInfo` | `array<GoogleCloudDiscoveryengineV1alphaAssistantToolInfo>` | The list of tools with corresponding tool information. |

### `GoogleCloudDiscoveryengineV1alphaAuthorization` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Required. The display name of the authorization. It must be a UTF-8 encoded string with a length limit of 128 characters. |
| `name` | string | Identifier. Resource name of the authorization. Format: `projects/{project}/locations/{location}/authorizations/{authorization}` It must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `serverSideOauth2` | GoogleCloudDiscoveryengineV1alphaAuthorizationServerSideOAuth2 | Server-side OAuth2 configuration. |

### `GoogleCloudDiscoveryengineV1alphaAuthorizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentAuthorization` | string | Optional. The authorization that is required to invoke the agent. Auth tokens will be passed to the agent as part of the request auth header. |
| `toolAuthorizations` | `array<string>` | Optional. List of required authorizations for agent to access other resources. Auth tokens will be passed to the agent as part of the request body. |

### `GoogleCloudDiscoveryengineV1alphaAuthorizationServerSideOAuth2` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUri` | string | Required. The URI the user is directed to when they need to authorize. Should include everything required for a successful authorization: OAuth ID, extra flags, etc. Example: `https://accounts.google.com/o/oauth2/v2/auth?client_id=OAUTH_ID&scope=https://www.googleapis.com/auth/calendar.events&response_type=code&access_type=offline&prompt=consent` The `redirect_uri` parameter will be overwritten by the Vertex AI Search frontend. |
| `basicAuthenticationEnabled` | boolean | Optional. Whether the OAuth token exchange uses HTTP Basic authentication (`client_secret_basic`) instead of sending the client credentials in the request body (`client_secret_post`). When `true`, the credentials (`client_id:client_secret`) are Base64 encoded and sent in the `Authorization` header. Some OAuth providers (e.g. Splunk) require `client_secret_basic`. When `false` or unset, the default `client_secret_post` is used. |
| `clientId` | string | Required. The OAuth2 client ID. |
| `clientSecret` | string | Required. The OAuth2 client secret. Encrypted at rest. |
| `pkceVerificationEnabled` | boolean | Optional. Whether to enable PKCE verification. https://datatracker.ietf.org/doc/html/rfc7636#section-3.1/ |
| `privateNetworkConfig` | GoogleCloudDiscoveryengineV1alphaAuthorizationServerSideOAuth2PrivateNetworkConfig | Optional. Set only when the OAuth provider publishes no public endpoint, in which case a token exchange has to be routed over the private network the instance is on instead of over public egress. Leaving it unset keeps the exchange on public egress. |
| `scopes` | `array<string>` | Optional. The scopes to request. Example: `https://www.googleapis.com/auth/calendar.events` If omitted, no additional scopes are requested beyond those required by the authorization uri. If set, it will overwrite the scopes in the authorization uri when acquiring user authorization. |
| `tokenUri` | string | Required. The HTTP endpoint that exchanges a client authorization for an access token. |

### `GoogleCloudDiscoveryengineV1alphaAuthorizationServerSideOAuth2PrivateNetworkConfig` fields

| Field | Type | Description |
|---|---|---|
| `instanceResource` | string | Required. Resource name of the instance hosting the OAuth provider. For Looker, the Looker instance, in the form `projects/{project}/locations/{location}/instances/{instance}`. |

### `GoogleCloudDiscoveryengineV1alphaBAPConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabledActions` | `array<string>` | Optional. The actions enabled on the associated BAP connection. |
| `supportedConnectorModes` | `array<string enum>` | Required. The supported connector modes for the associated BAP connection. Values: `CONNECTOR_MODE_UNSPECIFIED`, `DATA_INGESTION`, `ACTIONS`, `END_USER_AUTHENTICATION`. |
| `toolspecOverride` | GoogleCloudDiscoveryengineV1alphaBAPConfigToolspecOverride | Optional. Custom toolspec overrides for this connection. For Enterprise BAP connectors that support admin-curated tool definitions, this holds the (simplified) per-tool overrides. On Get, populated by the server by merging persisted overrides with live runtime tool definitions and trimming the result for UI consumption. On Update, the supplied value replaces the persisted overrides after server-side validation and merging: the `base_version` field MUST match the server's current base toolspec version (otherwise the request is rejected with a user-facing error directing the admin to re-download the latest tools first). |

### `GoogleCloudDiscoveryengineV1alphaBAPConfigToolspecOverride` fields

| Field | Type | Description |
|---|---|---|
| `baseVersion` | string | Required. Base toolspec version against which `tools` were authored. On Update, MUST match the server's current stable toolspec version for the connection; mismatch is rejected with a user-facing error directing the admin to re-download the latest tools first. |
| `tools` | `array<map<string, any>>` | Required. Tool definitions (one Struct per tool) that the admin has customised on top of the base toolspec returned by the fed API. REQUIRED because it is the only user-editable field in the modify API; the request must carry at least one tool. |

### `GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSitesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudDiscoveryengineV1alphaCreateTargetSiteRequest>` | Required. The request message specifying the resources to create. A maximum of 20 TargetSites can be created in a batch. |

### `GoogleCloudDiscoveryengineV1alphaBatchCreateTargetSitesResponse` fields

| Field | Type | Description |
|---|---|---|
| `targetSites` | `array<GoogleCloudDiscoveryengineV1alphaTargetSite>` | TargetSites created. |

### `GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentsMetadata` | `array<GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponseDocumentMetadata>` | The metadata of the Documents. |

### `GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponseDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataIngestionSource` | string | The data ingestion source of the Document. Allowed values are: \* `batch`: Data ingested via Batch API, e.g., ImportDocuments. \* `streaming` Data ingested via Streaming API, e.g., FHIR streaming. |
| `lastRefreshedTime` | string (google-datetime) | The timestamp of the last time the Document was last indexed. |
| `matcherValue` | GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue | The value of the matcher that was used to match the Document. |
| `state` | string enum | The state of the document. Values: `STATE_UNSPECIFIED`, `INDEXED`, `NOT_IN_TARGET_SITE`, `NOT_IN_INDEX`. |

### `GoogleCloudDiscoveryengineV1alphaBatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue` fields

| Field | Type | Description |
|---|---|---|
| `fhirResource` | string | Format: projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}/fhir/{resource_type}/{fhir_resource_id} |
| `uri` | string | If match by URI, the URI of the Document. |

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of user licenses that failed to be updated. |
| `successCount` | string (int64) | Count of user licenses successfully updated. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesRequest` fields

| Field | Type | Description |
|---|---|---|
| `deleteUnassignedUserLicenses` | boolean | Optional. If true, if user licenses removed associated license config, the user license will be deleted. By default which is false, the user license will be updated to unassigned state. |
| `inlineSource` | GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesRequestInlineSource | The inline source for the input content for license assignment. |

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `updateMask` | string (google-fieldmask) | Optional. The list of fields to update. |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1alphaUserLicense>` | Required. A list of user licenses to update. Each user license must have a valid UserLicense.user_principal. |

### `GoogleCloudDiscoveryengineV1alphaBatchUpdateUserLicensesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1alphaUserLicense>` | UserLicenses successfully updated. |

### `GoogleCloudDiscoveryengineV1alphaBigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | Required. The ID of a BigQuery Dataset. |
| `tableId` | string | Required. The table_id of exported BigQuery table. |

### `GoogleCloudDiscoveryengineV1alphaBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for user event imports: \* `user_event` (default): One UserEvent per row. Supported values for document imports: \* `document` (default): One Document format per row. Each document must have a valid Document.id and one of Document.json_data or Document.struct_data. \* `custom`: One custom data per row in arbitrary format that conforms to the defined Schema of the data store. This can only be used by the GENERIC Data Store vertical. |
| `datasetId` | string | Required. The BigQuery data set to copy the data from with a length limit of 1,024 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the BigQuery export to a specific Cloud Storage directory. |
| `partitionDate` | GoogleTypeDate | BigQuery time partitioned table's \_PARTITIONDATE in YYYY-MM-DD format. |
| `projectId` | string | The project ID or the project number that contains the BigQuery source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The BigQuery table to copy the data from with a length limit of 1,024 characters. |

### `GoogleCloudDiscoveryengineV1alphaBigtableOptions` fields

| Field | Type | Description |
|---|---|---|
| `families` | `map<string, GoogleCloudDiscoveryengineV1alphaBigtableOptionsBigtableColumnFamily>` | The mapping from family names to an object that contains column families level information for the given column family. If a family is not present in this map it will be ignored. |
| `keyFieldName` | string | The field name used for saving row key value in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). |

### `GoogleCloudDiscoveryengineV1alphaBigtableOptionsBigtableColumn` fields

| Field | Type | Description |
|---|---|---|
| `encoding` | string enum | The encoding mode of the values when the type is not `STRING`. Acceptable encoding values are: \* `TEXT`: indicates values are alphanumeric text strings. \* `BINARY`: indicates values are encoded using `HBase Bytes.toBytes` family of functions. This can be overridden for a specific column by listing that column in `columns` and specifying an encoding for it. Values: `ENCODING_UNSPECIFIED`, `TEXT`, `BINARY`. |
| `fieldName` | string | The field name to use for this column in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). If not set, it is parsed from the qualifier bytes with best effort. However, due to different naming patterns, field name collisions could happen, where parsing behavior is undefined. |
| `qualifier` | string (byte) | Required. Qualifier of the column. If it cannot be decoded with utf-8, use a base-64 encoded string instead. |
| `type` | string enum | The type of values in this column family. The values are expected to be encoded using `HBase Bytes.toBytes` function when the encoding value is set to `BINARY`. Values: `TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `INTEGER`, `VAR_INTEGER`, `BIG_NUMERIC`, `BOOLEAN`, `JSON`. |

### `GoogleCloudDiscoveryengineV1alphaBigtableOptionsBigtableColumnFamily` fields

| Field | Type | Description |
|---|---|---|
| `columns` | `array<GoogleCloudDiscoveryengineV1alphaBigtableOptionsBigtableColumn>` | The list of objects that contains column level information for each column. If a column is not present in this list it will be ignored. |
| `encoding` | string enum | The encoding mode of the values when the type is not STRING. Acceptable encoding values are: \* `TEXT`: indicates values are alphanumeric text strings. \* `BINARY`: indicates values are encoded using `HBase Bytes.toBytes` family of functions. This can be overridden for a specific column by listing that column in `columns` and specifying an encoding for it. Values: `ENCODING_UNSPECIFIED`, `TEXT`, `BINARY`. |
| `fieldName` | string | The field name to use for this column family in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). If not set, it is parsed from the family name with best effort. However, due to different naming patterns, field name collisions could happen, where parsing behavior is undefined. |
| `type` | string enum | The type of values in this column family. The values are expected to be encoded using `HBase Bytes.toBytes` function when the encoding value is set to `BINARY`. Values: `TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `INTEGER`, `VAR_INTEGER`, `BIG_NUMERIC`, `BOOLEAN`, `JSON`. |

### `GoogleCloudDiscoveryengineV1alphaBigtableSource` fields

| Field | Type | Description |
|---|---|---|
| `bigtableOptions` | GoogleCloudDiscoveryengineV1alphaBigtableOptions | Required. Bigtable options that contains information needed when parsing data into typed structures. For example, column type annotations. |
| `instanceId` | string | Required. The instance ID of the Cloud Bigtable that needs to be imported. |
| `projectId` | string | The project ID that contains the Bigtable source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The table ID of the Cloud Bigtable that needs to be imported. |

### `GoogleCloudDiscoveryengineV1alphaBillingAccountLicenseConfig` fields

| Field | Type | Description |
|---|---|---|
| `autoRenew` | boolean | Whether the BillingAccountLicenseConfig is auto renewed when it reaches the end date. |
| `earlyTerminated` | boolean | Indication of whether the subscription is terminated earlier than the expiration date. This is usually terminated by pipeline once the subscription gets terminated from subsv3. |
| `earlyTerminationDate` | GoogleTypeDate | The date when the subscription is terminated earlier than the expiration date. |
| `endDate` | GoogleTypeDate | Optional. The planed subscription end date. |
| `geminiBundle` | boolean | Whether the license config is for Gemini bundle. |
| `licenseConfigDistributions` | `map<string, string (int64)>` | A map of LicenseConfig names to the number of licenses distributed to each. The key is the full resource name of the LicenseConfig, such as `projects/{project}/locations/{location}/licenseConfigs/{license_config}`. The value is the count of licenses allocated to it. |
| `licenseCount` | string (int64) | Required. The number of licenses purchased under this billing account license config. |
| `name` | string | Immutable. Identifier. The fully qualified resource name of the billing account license config. Format: `billingAccounts/{billing_account}/billingAccountLicenseConfigs/{billing_account_license_config}`. |
| `procurementEntitlementId` | string | The procurement entitlement id of the subscription. |
| `startDate` | GoogleTypeDate | Required. The subscription start date. |
| `state` | string enum | Output only. The state of the BillingAccountLicenseConfig. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `EXPIRED`, `NOT_STARTED`, `DEACTIVATING`. |
| `subscriptionDisplayName` | string | The subscription display name. |
| `subscriptionName` | string | Output only. The corresponding SubV3 subscription name. |
| `subscriptionTerm` | string enum | Required. The subscription term. Values: `SUBSCRIPTION_TERM_UNSPECIFIED`, `SUBSCRIPTION_TERM_ONE_MONTH`, `SUBSCRIPTION_TERM_ONE_YEAR`, `SUBSCRIPTION_TERM_THREE_YEARS`, `SUBSCRIPTION_TERM_CUSTOM`. |
| `subscriptionTier` | string enum | Required. The subscription tier. Values: `SUBSCRIPTION_TIER_UNSPECIFIED`, `SUBSCRIPTION_TIER_SEARCH`, `SUBSCRIPTION_TIER_SEARCH_AND_ASSISTANT`, `SUBSCRIPTION_TIER_NOTEBOOK_LM`, `SUBSCRIPTION_TIER_FRONTLINE_WORKER`, `SUBSCRIPTION_TIER_AGENTSPACE_STARTER`, `SUBSCRIPTION_TIER_AGENTSPACE_BUSINESS`, `SUBSCRIPTION_TIER_ENTERPRISE`, `SUBSCRIPTION_TIER_ENTERPRISE_EMERGING`, `SUBSCRIPTION_TIER_EDU`, `SUBSCRIPTION_TIER_EDU_PRO`, `SUBSCRIPTION_TIER_EDU_EMERGING`, `SUBSCRIPTION_TIER_EDU_PRO_EMERGING`, `SUBSCRIPTION_TIER_FRONTLINE_STARTER`, `SUBSCRIPTION_TIER_CONSUMPTION_ONLY`, `SUBSCRIPTION_TIER_EDU_GOV_EMERGING`. |

### `GoogleCloudDiscoveryengineV1alphaBranch` fields

| Field | Type | Description |
|---|---|---|
| `branchStats` | GoogleCloudDiscoveryengineV1alphaBranchBranchStats | Output only. Statistics describing a branch. This field is not populated in BranchView.BRANCH_VIEW_BASIC view. |
| `displayName` | string | Output only. Human readable name of the branch to display in the UI. |
| `isDefault` | boolean | Output only. Indicates whether this branch is set as the default branch of its parent data store. |
| `lastDocumentImportTime` | string (google-datetime) | Output only. Timestamp of last import through DocumentService.ImportDocuments. Empty value means no import has been made to this branch. |
| `name` | string | Immutable. Full resource name of the branch, such as `projects/*/locations/global/dataStores/data_store/branches/branch_id`. |

### `GoogleCloudDiscoveryengineV1alphaBranchBranchStats` fields

| Field | Type | Description |
|---|---|---|
| `documentCounts` | `map<string, string (int64)>` | The number of documents in a given branch. The key is a group representing a set of documents, and the value is the number of document in that group. Note: keys in this map may change over time. Supported keys: \['all'\]. |

### `GoogleCloudDiscoveryengineV1alphaCannedQuery` fields

| Field | Type | Description |
|---|---|---|
| `defaultTexts` | GoogleCloudDiscoveryengineV1alphaCannedQueryCannedQueryTexts | Required. The default (non-localized) values for the text attributes. |
| `displayName` | string | The display name of the canned query. It must be a UTF-8 encoded string with a length limit of 128 characters. |
| `enabled` | boolean | Whether this canned query is enabled. |
| `googleDefined` | boolean | Output only. Whether this is a Google-defined, read-only canned query. |
| `localizedTexts` | `map<string, GoogleCloudDiscoveryengineV1alphaCannedQueryCannedQueryTexts>` | Optional. The translations of the text attributes. The keys should be BCP-47 language codes. |
| `name` | string | Immutable. Resource name of the canned query. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}/cannedQueries/{canned_query}` It must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `requiredCapabilities` | `array<GoogleCloudDiscoveryengineV1alphaCannedQueryAssistantCapability>` | Optional. The capabilities the Assistant needs to have to use this canned query. |

### `GoogleCloudDiscoveryengineV1alphaCannedQueryAssistantCapability` fields

| Field | Type | Description |
|---|---|---|
| `actionName` | string | The name of the action that the Assistant needs to have set up to use this canned query. |

### `GoogleCloudDiscoveryengineV1alphaCannedQueryCannedQueryTexts` fields

| Field | Type | Description |
|---|---|---|
| `prefix` | string | Optional. The prefix that `suggested_prompts` should start with. |
| `suggestedPrompts` | `array<GoogleCloudDiscoveryengineV1alphaCannedQuerySuggestedPrompt>` | Required. The prompts the canned query will offer to the user. |
| `title` | string | Required. The title that is for the end user. |

### `GoogleCloudDiscoveryengineV1alphaCannedQuerySuggestedPrompt` fields

| Field | Type | Description |
|---|---|---|
| `promptText` | string | Required. The text of the suggested prompt. |

### `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersRequest` fields

| Field | Type | Description |
|---|---|---|
| `members` | `array<GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicyMember>` | Required. The members to check, in the form a policy takes them. At least 1 and at most 100. `verification` is ignored. |

### `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersResponse` fields

| Field | Type | Description |
|---|---|---|
| `directorySource` | string enum | Where the project's groups are looked up. Values: `DIRECTORY_SOURCE_UNSPECIFIED`, `GOOGLE`, `SCIM`, `NONE`. |
| `memberChecks` | `array<GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersResponseMemberCheck>` | One result per requested member, in request order. Members are checked independently, so two emails for the same Google group both pass. |

### `GoogleCloudDiscoveryengineV1alphaCheckFeaturePolicyMembersResponseMemberCheck` fields

| Field | Type | Description |
|---|---|---|
| `member` | GoogleCloudDiscoveryengineV1alphaEngineFeaturePolicyMember | The member as EngineService.UpdateEngine would save it: `id` normalized, `display_name` taken from the directory when it has one, and `verification` set. Echoes the request's member when `status` is an INVALID_ARGUMENT from the member's format. |
| `status` | GoogleRpcStatus | OK when the member is valid and, for a group, in the directory. Otherwise INVALID_ARGUMENT for a malformed member or a group the directory doesn't have, and UNAVAILABLE for a Google group the directory couldn't be asked about. EngineService.UpdateEngine fails on all of these, except that it leaves out an allowed group the directory doesn't have, saves the other members, and lists the group in Engine.feature_policy_rejections. |

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingRequest` fields

| Field | Type | Description |
|---|---|---|
| `answerCandidate` | string | Answer candidate to check. It can have a maximum length of 4096 tokens. |
| `facts` | `array<GoogleCloudDiscoveryengineV1alphaGroundingFact>` | List of facts for the grounding check. We support up to 200 facts. |
| `groundingSpec` | GoogleCloudDiscoveryengineV1alphaCheckGroundingSpec | Configuration of the grounding check. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingResponse` fields

| Field | Type | Description |
|---|---|---|
| `citedChunks` | `array<GoogleCloudDiscoveryengineV1alphaFactChunk>` | List of facts cited across all claims in the answer candidate. These are derived from the facts supplied in the request. |
| `citedFacts` | `array<GoogleCloudDiscoveryengineV1alphaCheckGroundingResponseCheckGroundingFactChunk>` | List of facts cited across all claims in the answer candidate. These are derived from the facts supplied in the request. |
| `claims` | `array<GoogleCloudDiscoveryengineV1alphaCheckGroundingResponseClaim>` | Claim texts and citation info across all claims in the answer candidate. |
| `supportScore` | number (float) | The support score for the input answer candidate. Higher the score, higher is the fraction of claims that are supported by the provided facts. This is always set when a response is returned. |

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingResponseCheckGroundingFactChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkText` | string | Text content of the fact chunk. Can be at most 10K characters long. |

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingResponseClaim` fields

| Field | Type | Description |
|---|---|---|
| `citationIndices` | `array<integer (int32)>` | A list of indices (into 'cited_chunks') specifying the citations associated with the claim. For instance \[1,3,4\] means that cited_chunks\[1\], cited_chunks\[3\], cited_chunks\[4\] are the facts cited supporting for the claim. A citation to a fact indicates that the claim is supported by the fact. |
| `claimText` | string | Text for the claim in the answer candidate. Always provided regardless of whether citations or anti-citations are found. |
| `endPos` | integer (int32) | Position indicating the end of the claim in the answer candidate, exclusive, in bytes. Note that this is not measured in characters and, therefore, must be rendered as such. For example, if the claim text contains non-ASCII characters, the start and end positions vary when measured in characters (programming-language-dependent) and when measured in bytes (programming-language-independent). |
| `groundingCheckRequired` | boolean | Indicates that this claim required grounding check. When the system decided this claim doesn't require attribution/grounding check, this field will be set to false. In that case, no grounding check was done for the claim and therefore citation_indices should not be returned. |
| `score` | number (double) | Confidence score for the claim in the answer candidate, in the range of \[0, 1\]. This is set only when `CheckGroundingRequest.grounding_spec.enable_claim_level_score` is true. |
| `startPos` | integer (int32) | Position indicating the start of the claim in the answer candidate, measured in bytes. Note that this is not measured in characters and, therefore, must be rendered in the user interface keeping in mind that some characters may take more than one byte. For example, if the claim text contains non-ASCII characters, the start and end positions vary when measured in characters (programming-language-dependent) and when measured in bytes (programming-language-independent). |

### `GoogleCloudDiscoveryengineV1alphaCheckGroundingSpec` fields

| Field | Type | Description |
|---|---|---|
| `citationThreshold` | number (double) | The threshold (in \[0,1\]) used for determining whether a fact must be cited for a claim in the answer candidate. Choosing a higher threshold will lead to fewer but very strong citations, while choosing a lower threshold may lead to more but somewhat weaker citations. If unset, the threshold will default to 0.6. |
| `enableClaimLevelScore` | boolean | The control flag that enables claim-level grounding score in the response. |

### `GoogleCloudDiscoveryengineV1alphaCheckRefreshTokenResponse` fields

| Field | Type | Description |
|---|---|---|
| `refreshTokenInfo` | GoogleCloudDiscoveryengineV1alphaRefreshTokenInfo | Info about the stored refresh token. |

### `GoogleCloudDiscoveryengineV1alphaCheckRequirementRequest` fields

| Field | Type | Description |
|---|---|---|
| `requirementType` | string | The type specifying the requirement to check. The supported types are: \* `discoveryengine.googleapis.com/media_recs/general/all/warning` \* `discoveryengine.googleapis.com/media_recs/oyml/cvr/warning` \* `discoveryengine.googleapis.com/media_recs/rfy/cvr/warning` \* `discoveryengine.googleapis.com/media_recs/mlt/cvr/warning` \* `discoveryengine.googleapis.com/media_recs/mp/cvr/warning` \* `discoveryengine.googleapis.com/media_recs/oyml/wdps/warning` \* `discoveryengine.googleapis.com/media_recs/rfy/wdps/warning` \* `discoveryengine.googleapis.com/media_recs/mlt/wdps/warning` |
| `resources` | `array<GoogleApiMonitoredResource>` | The resources to be checked for this requirement. The type needed for the monitored resources: \* `discoveryengine.googleapis.com/Branch`. \* The labels needed for this resource: \* `project_number` \* `location_id` \* `collection_id` \* `datastore_id` \* `branch_id` \* `discoveryengine.googleapis.com/DataStore` \* The labels needed for this resource: \* `project_number` \* `location_id` \* `collection_id` \* `datastore_id` |

### `GoogleCloudDiscoveryengineV1alphaCheckRequirementResponse` fields

| Field | Type | Description |
|---|---|---|
| `metricResults` | `array<GoogleCloudDiscoveryengineV1alphaCheckRequirementResponseMetricQueryResult>` | Metric results. |
| `oldestMetricTimestamp` | string (google-datetime) | Timestamp of the oldest calculated metric (i.e. the most stale metric). Indicates that the `result` may not accurately reflect any Event and Product Catalog updates performed after this time. |
| `requirement` | GoogleCloudDiscoveryengineV1alphaRequirement | Requirement definition. |
| `requirementCondition` | GoogleTypeExpr | The condition for evaluating the requirement result. |
| `result` | string | The result of the requirement. It should be one of the `severity` fields in the requirement definition. If any error happens during the evaluation, it will be `UNKNOWN`. |

### `GoogleCloudDiscoveryengineV1alphaCheckRequirementResponseMetricQueryResult` fields

| Field | Type | Description |
|---|---|---|
| `metricType` | string | Type identifier of the metric corresponding to this query result. |
| `name` | string | This metric query name is mapping to variables in the requirement_condition. |
| `timestamp` | string (google-datetime) | Time corresponding to when this metric value was calculated. |
| `unit` | string | The unit in which this metric is reported. Follows The Unified Code for Units of Measure (https://unitsofmeasure.org/ucum.html) standard. |
| `value` | GoogleMonitoringV3TypedValue | Value of the metric query. |

### `GoogleCloudDiscoveryengineV1alphaChunk` fields

| Field | Type | Description |
|---|---|---|
| `annotationContents` | `array<string>` | Output only. Annotation contents if the current chunk contains annotations. |
| `annotationMetadata` | `array<GoogleCloudDiscoveryengineV1alphaChunkAnnotationMetadata>` | Output only. The annotation metadata includes structured content in the current chunk. |
| `chunkMetadata` | GoogleCloudDiscoveryengineV1alphaChunkChunkMetadata | Output only. Metadata of the current chunk. |
| `content` | string | Content is a string from a document (parsed content). |
| `dataUrls` | `array<string>` | Output only. Image Data URLs if the current chunk contains images. Data URLs are composed of four parts: a prefix (data:), a MIME type indicating the type of data, an optional base64 token if non-textual, and the data itself: `data:[<mediatype>][;base64],<data>` (format restored from the source proto; see Notes) |
| `derivedStructData` | `map<string, any>` | Output only. This field is OUTPUT_ONLY. It contains derived data that are not in the original input document. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1alphaChunkDocumentMetadata | Metadata of the document from the current chunk. |
| `id` | string | Unique chunk ID of the current chunk. |
| `name` | string | The full resource name of the chunk. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}/chunks/{chunk_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `pageSpan` | GoogleCloudDiscoveryengineV1alphaChunkPageSpan | Page span of the chunk. |
| `relevanceScore` | number (double) | Output only. Represents the relevance score based on similarity. Higher score indicates higher chunk relevance. The score is in range \[-1.0, 1.0\]. Only populated on SearchResponse. |

### `GoogleCloudDiscoveryengineV1alphaChunkAnnotationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `imageId` | string | Output only. Image id is provided if the structured content is based on an image. |
| `structuredContent` | GoogleCloudDiscoveryengineV1alphaChunkStructuredContent | Output only. The structured content information. |

### `GoogleCloudDiscoveryengineV1alphaChunkChunkMetadata` fields

| Field | Type | Description |
|---|---|---|
| `nextChunks` | `array<GoogleCloudDiscoveryengineV1alphaChunk>` | The next chunks of the current chunk. The number is controlled by SearchRequest.ContentSearchSpec.ChunkSpec.num_next_chunks. This field is only populated on SearchService.Search API. |
| `previousChunks` | `array<GoogleCloudDiscoveryengineV1alphaChunk>` | The previous chunks of the current chunk. The number is controlled by SearchRequest.ContentSearchSpec.ChunkSpec.num_previous_chunks. This field is only populated on SearchService.Search API. |

### `GoogleCloudDiscoveryengineV1alphaChunkDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | The mime type of the document. https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `structData` | `map<string, any>` | Data representation. The structured JSON data for the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |
| `title` | string | Title of the document. |
| `uri` | string | Uri of the document. |

### `GoogleCloudDiscoveryengineV1alphaChunkPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `pageEnd` | integer (int32) | The end page of the chunk. |
| `pageStart` | integer (int32) | The start page of the chunk. |

### `GoogleCloudDiscoveryengineV1alphaChunkStructuredContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Output only. The content of the structured content. |
| `structureType` | string enum | Output only. The structure type of the structured content. Values: `STRUCTURE_TYPE_UNSPECIFIED`, `SHAREHOLDER_STRUCTURE`, `SIGNATURE_STRUCTURE`, `CHECKBOX_STRUCTURE`. |

### `GoogleCloudDiscoveryengineV1alphaCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Output only. End index into the content. |
| `license` | string | Output only. License of the attribution. |
| `publicationDate` | GoogleTypeDate | Output only. Publication date of the attribution. |
| `startIndex` | integer (int32) | Output only. Start index into the content. |
| `title` | string | Output only. Title of the attribution. |
| `uri` | string | Output only. Url reference of the attribution. |

### `GoogleCloudDiscoveryengineV1alphaCitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudDiscoveryengineV1alphaCitation>` | Output only. List of citations. |

### `GoogleCloudDiscoveryengineV1alphaCliConfig` fields

| Field | Type | Description |
|---|---|---|
| `enabledActions` | `array<string>` | Optional. The actions enabled on the associated CLI connection. |

### `GoogleCloudDiscoveryengineV1alphaCloudSqlSource` fields

| Field | Type | Description |
|---|---|---|
| `databaseId` | string | Required. The Cloud SQL database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the Cloud SQL export to a specific Cloud Storage directory. Ensure that the Cloud SQL service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `instanceId` | string | Required. The Cloud SQL instance to copy the data from with a length limit of 256 characters. |
| `offload` | boolean | Option for serverless export. Enabling this option will incur additional cost. More info can be found here (https://cloud.google.com/sql/pricing#serverless). |
| `projectId` | string | The project ID that contains the Cloud SQL source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The Cloud SQL table to copy the data from with a length limit of 256 characters. |

### `GoogleCloudDiscoveryengineV1alphaCmekConfig` fields

| Field | Type | Description |
|---|---|---|
| `isDefault` | boolean | Output only. The default CmekConfig for the Customer. |
| `kmsKey` | string | Required. KMS key resource name which will be used to encrypt resources `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{keyId}`. |
| `kmsKeyVersion` | string | Output only. KMS key version resource name which will be used to encrypt resources `/cryptoKeyVersions/{keyVersion}`. |
| `lastRotationTimestampMicros` | string (int64) | Output only. The timestamp of the last key rotation. |
| `name` | string | Required. The name of the CmekConfig of the form `projects/{project}/locations/{location}/cmekConfig` or `projects/{project}/locations/{location}/cmekConfigs/{cmek_config}`. |
| `notebooklmState` | string enum | Output only. Whether the NotebookLM Corpus is ready to be used. Values: `NOTEBOOK_LM_STATE_UNSPECIFIED`, `NOTEBOOK_LM_NOT_READY`, `NOTEBOOK_LM_READY`, `NOTEBOOK_LM_NOT_ENABLED`. |
| `singleRegionKeys` | `array<GoogleCloudDiscoveryengineV1alphaSingleRegionKey>` | Optional. Single-regional CMEKs that are required for some VAIS features. |
| `state` | string enum | Output only. The states of the CmekConfig. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `KEY_ISSUE`, `DELETING`, `DELETE_FAILED`, `UNUSABLE`, `ACTIVE_ROTATING`, `DELETED`, `EXPIRED`. |

### `GoogleCloudDiscoveryengineV1alphaCollection` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp the Collection was created at. |
| `dataConnector` | GoogleCloudDiscoveryengineV1alphaDataConnector | Output only. The data connector, if present, manages the connection for data stores in the Collection. To set up the connector, use DataConnectorService.SetUpDataConnector method, which creates a new Collection while setting up the DataConnector singleton resource. Setting up connector on an existing Collection is not supported. This output only field contains a subset of the DataConnector fields, including `name`, `data_source`, `entities.entity_name` and `entities.data_store`. To get more details about a data connector, use the DataConnectorService.GetDataConnector method. |
| `displayName` | string | Required. The Collection display name. This field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an INVALID_ARGUMENT error is returned. |
| `name` | string | Immutable. The full resource name of the Collection. Format: `projects/{project}/locations/{location}/collections/{collection_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1alphaCompleteExternalIdentitiesResponse` fields

| Field | Type | Description |
|---|---|---|
| `externalIdentities` | `array<GoogleCloudDiscoveryengineV1alphaExternalIdentity>` | The list of external identities that match the query. |

### `GoogleCloudDiscoveryengineV1alphaCompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `querySuggestions` | `array<GoogleCloudDiscoveryengineV1alphaCompleteQueryResponseQuerySuggestion>` | Results of the matched query suggestions. The result list is ordered and the first result is a top suggestion. |
| `tailMatchTriggered` | boolean | True if the returned suggestions are all tail suggestions. For tail matching to be triggered, include_tail_suggestions in the request must be true and there must be no suggestions that match the full query. |

### `GoogleCloudDiscoveryengineV1alphaCompleteQueryResponseQuerySuggestion` fields

| Field | Type | Description |
|---|---|---|
| `completableFieldPaths` | `array<string>` | The unique document field paths that serve as the source of this suggestion if it was generated from completable fields. This field is only populated for the document-completable model. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1alphaCompletionConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableMode` | string enum | The enable mode of autocomplete generation pipelines. If this field is unset, the server behavior defaults to CompletionConfig.EnableMode.AUTOMATIC. Applies to DataStore only. Ignored for Engine. Values: `ENABLE_MODE_UNSPECIFIED`, `AUTOMATIC`, `MANUAL`. `ENABLE_MODE_UNSPECIFIED` defaults to `AUTOMATIC`. |
| `filterPiiSuggestionsUsingDlp` | boolean | Deprecated: this field has no effect. As of May 2025, PII suggestion filtering using DLP (https://cloud.google.com/security/products/dlp) is always on for all data stores and can't be configured per data store. |
| `matchingOrder` | string | The matching order for autocomplete suggestions, e.g., a query consisting of `sh` with `out-of-order` specified would suggest `women's shoes`, whereas a query of `red s` with `exact-prefix` specified would suggest `red shoes`. Currently supported values: \* `out-of-order` \* `exact-prefix` Default value: `exact-prefix`. |
| `maxSuggestions` | integer (int32) | The maximum number of autocomplete suggestions returned per term. max_suggestions must lie within the range of \[1, 20\]. If not set or set to 0, it will be set to the default of 20 suggestions. |
| `minPrefixLength` | integer (int32) | The minimum number of characters needed to be typed in order to get suggestions. min_prefix_length must lie within the range of \[1, 20\]. If not set or set to 0, it will be set to the default of 1 character. |
| `name` | string | Required. Immutable. Fully qualified name `projects/*/locations/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/dataStores/*/completionConfig` `projects/*/locations/*/collections/*/engines/*/completionConfig` |
| `numUniqueUsersThreshold` | integer (int32) | This field is only meaningful for suggestions generated from user events or search history, which may have user ids attached. If the number of unique users that have searched a query is less than this threshold, the query will not be generated as a suggestion. This is field can be helpful for preventing PII queries becoming suggestions, as those queries are usually uniquely searched. If not set, the default value is 3 used in the generation pipeline. |
| `queryFrequencyThreshold` | integer (int32) | This field is only meaningful for suggestions generated from user events or search history. If a query shows up less than this threshold, it may indicate that the query is rarely searched and thus will not be generated as a suggestion. This is field can be helpful for preventing PII queries becoming suggestions, as those queries are usually uniquely searched. If not set, the default value is 8 used in the generation pipeline. |
| `queryModel` | string | The data model of query suggestions for serving. Currently supported values: \* `automatic` - autocomplete backend automatic selects or mixes suggestions from different models. \* `document` - Using suggestions generated from user-imported documents. \* `search-history` - Using suggestions generated from the past history of SearchService.Search API calls. Do not use it when there is no traffic for Search API. \* `user-event` - Using suggestions generated from user-imported search events. \* `document-completable` - Using suggestions taken directly from user-imported document fields marked as completable. If query model is empty, the serving applies the "automatic" model by default. |
| `shouldServeContentSuggestions` | boolean | Whether to generate and serve content suggestions. This allows for content suggestions to be served in addition to query suggestions. |

### `GoogleCloudDiscoveryengineV1alphaCompletionInfo` fields

| Field | Type | Description |
|---|---|---|
| `selectedPosition` | integer (int32) | End user selected CompleteQueryResponse.QuerySuggestion.suggestion position, starting from 0. |
| `selectedSuggestion` | string | Optional. End user selected CompleteQueryResponse.QuerySuggestion.suggestion. |

### `GoogleCloudDiscoveryengineV1alphaCompletionSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `alternativePhrases` | `array<string>` | Alternative matching phrases for this suggestion. |
| `frequency` | string (int64) | Frequency of this suggestion. Will be used to rank suggestions when score is not available. |
| `globalScore` | number (double) | Global score of this suggestion. Control how this suggestion would be scored / ranked. |
| `groupId` | string | If two suggestions have the same groupId, they will not be returned together. Instead the one ranked higher will be returned. This can be used to deduplicate semantically identical suggestions. |
| `groupScore` | number (double) | The score of this suggestion within its group. |
| `languageCode` | string | BCP-47 language code of this suggestion. |
| `suggestion` | string | Required. The suggestion text. |

### `GoogleCloudDiscoveryengineV1alphaCondition` fields

| Field | Type | Description |
|---|---|---|
| `activeTimeRange` | `array<GoogleCloudDiscoveryengineV1alphaConditionTimeRange>` | Range of time(s) specifying when condition is active. Maximum of 10 time ranges. |
| `queryRegex` | string | Optional. Query regex to match the whole search query. Cannot be set when Condition.query_terms is set. Only supported for Basic Site Search promotion serving controls. |
| `queryTerms` | `array<GoogleCloudDiscoveryengineV1alphaConditionQueryTerm>` | Search only A list of terms to match the query on. Cannot be set when Condition.query_regex is set. Maximum of 10 query terms. |

### `GoogleCloudDiscoveryengineV1alphaConditionQueryTerm` fields

| Field | Type | Description |
|---|---|---|
| `fullMatch` | boolean | Whether the search query needs to exactly match the query term. |
| `value` | string | The specific query value to match against Must be lowercase, must be UTF-8. Can have at most 3 space separated terms if full_match is true. Cannot be an empty string. Maximum length of 5000 characters. |

### `GoogleCloudDiscoveryengineV1alphaConditionTimeRange` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End of time range. Range is inclusive. Must be in the future. |
| `startTime` | string (google-datetime) | Start of time range. Range is inclusive. |

### `GoogleCloudDiscoveryengineV1alphaConnectorRun` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. The time when the connector run ended. |
| `entityRuns` | `array<GoogleCloudDiscoveryengineV1alphaConnectorRunEntityRun>` | Output only. The details of the entities synced at the ConnectorRun. Each ConnectorRun consists of syncing one or more entities. |
| `errors` | `array<GoogleRpcStatus>` | Contains info about errors incurred during the sync. Only exist if running into an error state. Contains error code and error message. Use with the `state` field. |
| `latestPauseTime` | string (google-datetime) | Output only. The time when the connector run was most recently paused. |
| `name` | string | Output only. The full resource name of the Connector Run. Format: `projects/*/locations/*/collections/*/dataConnector/connectorRuns/*`. The `connector_run_id` is system-generated. |
| `startTime` | string (google-datetime) | Output only. The time when the connector run started. |
| `state` | string enum | Output only. The state of the sync run. Values: `STATE_UNSPECIFIED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `OVERRUN`, `CANCELLED`, `PENDING`, `WARNING`, `SKIPPED`. |
| `stateUpdateTime` | string (google-datetime) | Timestamp at which the connector run sync state was last updated. |
| `trigger` | string enum | Output only. The trigger for this ConnectorRun. Values: `TRIGGER_UNSPECIFIED`, `SCHEDULER`, `INITIALIZATION`, `RESUME`, `MANUAL`. |

### `GoogleCloudDiscoveryengineV1alphaConnectorRunEntityRun` fields

| Field | Type | Description |
|---|---|---|
| `deletedRecordCount` | string (int64) | Optional. The number of documents deleted. |
| `entityName` | string | The name of the source entity. |
| `errorRecordCount` | string (int64) | Optional. The total number of documents failed at sync at indexing stage. |
| `errors` | `array<GoogleRpcStatus>` | The errors from the entity's sync run. Only exist if running into an error state. Contains error code and error message. |
| `extractedRecordCount` | string (int64) | Optional. The number of documents extracted from connector source, ready to be ingested to VAIS. |
| `indexedRecordCount` | string (int64) | Optional. The number of documents indexed. |
| `progress` | GoogleCloudDiscoveryengineV1alphaConnectorRunEntityRunProgress | Metadata to generate the progress bar. |
| `scheduledRecordCount` | string (int64) | Optional. The number of documents scheduled to be crawled/extracted from connector source. This only applies to third party connectors. |
| `sourceApiRequestCount` | string (int64) | Optional. The number of requests sent to 3p API. |
| `state` | string enum | The state of the entity's sync run. Values: `STATE_UNSPECIFIED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `OVERRUN`, `CANCELLED`, `PENDING`, `WARNING`, `SKIPPED`. |
| `stateUpdateTime` | string (google-datetime) | Timestamp at which the entity sync state was last updated. |
| `statsUpdateTime` | string (google-datetime) | The timestamp for either extracted_documents_count, indexed_documents_count and error_documents_count was last updated. |
| `syncType` | string enum | Sync type of this run. Values: `SYNC_TYPE_UNSPECIFIED`, `FULL`, `INCREMENTAL`, `REALTIME`, `SCALA_SYNC`. |

### `GoogleCloudDiscoveryengineV1alphaConnectorRunEntityRunProgress` fields

| Field | Type | Description |
|---|---|---|
| `currentCount` | string (int64) | The current progress. |
| `percentile` | number (float) | Derived. The percentile of the progress.current_count / total_count. The value is between \[0, 1.0\] inclusive. |
| `totalCount` | string (int64) | The total. |

### `GoogleCloudDiscoveryengineV1alphaContactDetails` fields

| Field | Type | Description |
|---|---|---|
| `emailAddress` | string | Optional. The email address of the contact. |

### `GoogleCloudDiscoveryengineV1alphaControl` fields

| Field | Type | Description |
|---|---|---|
| `associatedServingConfigIds` | `array<string>` | Output only. List of all ServingConfig IDs this control is attached to. May take up to 10 minutes to update after changes. |
| `boostAction` | GoogleCloudDiscoveryengineV1alphaControlBoostAction | Defines a boost-type control |
| `conditions` | `array<GoogleCloudDiscoveryengineV1alphaCondition>` | Determines when the associated action will trigger. Omit to always apply the action. Currently only a single condition may be specified. Otherwise an INVALID ARGUMENT error is thrown. |
| `displayName` | string | Required. Human readable name. The identifier used in UI views. Must be UTF-8 encoded string. Length limit is 128 characters. Otherwise an INVALID ARGUMENT error is thrown. |
| `filterAction` | GoogleCloudDiscoveryengineV1alphaControlFilterAction | Defines a filter-type control Currently not supported by Recommendation |
| `name` | string | Immutable. Fully qualified name `projects/*/locations/global/dataStores/*/controls/*` (corrected from the `Control` schema of the Discovery document, which writes `dataStore`; the `controls` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; controls are also named under `projects/*/locations/*/collections/*/dataStores/*/controls/*` and `projects/*/locations/*/collections/*/engines/*/controls/*`; see Notes) |
| `onewaySynonymsAction` | GoogleCloudDiscoveryengineV1alphaControlOnewaySynonymsAction | Treats specific term as a synonym with a group of terms. Group of terms will not be treated as synonyms with the specific term. |
| `promoteAction` | GoogleCloudDiscoveryengineV1alphaControlPromoteAction | Promote certain links based on predefined trigger queries. |
| `redirectAction` | GoogleCloudDiscoveryengineV1alphaControlRedirectAction | Defines a redirect-type control. |
| `solutionType` | string enum | Required. Immutable. What solution the control belongs to. Must be compatible with vertical of resource. Otherwise an INVALID ARGUMENT error is thrown. Values: `SOLUTION_TYPE_UNSPECIFIED`, `SOLUTION_TYPE_RECOMMENDATION`, `SOLUTION_TYPE_SEARCH`, `SOLUTION_TYPE_CHAT`, `SOLUTION_TYPE_GENERATIVE_CHAT`, `SOLUTION_TYPE_AI_MODE`. |
| `synonymsAction` | GoogleCloudDiscoveryengineV1alphaControlSynonymsAction | Treats a group of terms as synonyms of one another. |
| `useCases` | `array<string enum>` | Specifies the use case for the control. Affects what condition fields can be set. Only applies to SOLUTION_TYPE_SEARCH. Currently only allow one use case per control. Must be set when solution_type is SolutionType.SOLUTION_TYPE_SEARCH. Values: `SEARCH_USE_CASE_UNSPECIFIED`, `SEARCH_USE_CASE_SEARCH`, `SEARCH_USE_CASE_BROWSE`. |

### `GoogleCloudDiscoveryengineV1alphaControlBoostAction` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0 (No-op). Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `dataStore` | string | Required. Specifies which data store's documents can be boosted by this control. Full data store name e.g. projects/123/locations/global/collections/default_collection/dataStores/default_data_store |
| `filter` | string | Specifies which products to apply the boost to. An empty string boosts every document in the data store, as the serving controls guide says; whether a request that omits the key is accepted is unconfirmed, because the Discovery text marks the field Required. (rewritten; the Discovery text also calls this case No-op; see Notes). Syntax documentation: `references/search-query-results/filter-search-metadata.md` and `references/ranking-serving-controls/configure-serving-controls.md` (the Discovery text links a Cloud Retail API guide; see Notes) Maximum length is 5000 characters. Otherwise an INVALID ARGUMENT error is thrown. |
| `fixedBoost` | number (float) | Optional. Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0 (No-op). |
| `interpolationBoostSpec` | GoogleCloudDiscoveryengineV1alphaControlBoostActionInterpolationBoostSpec | Optional. Complex specification for custom ranking based on customer defined attribute value. |

### `GoogleCloudDiscoveryengineV1alphaControlBoostActionInterpolationBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `attributeType` | string enum | Optional. The attribute type to be used to determine the boost amount. The attribute value can be derived from the field value of the specified field_name. In the case of numerical it is straightforward i.e. attribute_value = numerical_field_value. In the case of freshness however, attribute_value = (time.now() - datetime_field_value). Values: `ATTRIBUTE_TYPE_UNSPECIFIED`, `NUMERICAL`, `FRESHNESS`. |
| `controlPoints` | `array<GoogleCloudDiscoveryengineV1alphaControlBoostActionInterpolationBoostSpecControlPoint>` | Optional. The control points used to define the curve. The monotonic function (defined through the interpolation_type above) passes through the control points listed here. |
| `fieldName` | string | Optional. The name of the field whose value will be used to determine the boost amount. |
| `interpolationType` | string enum | Optional. The interpolation type to be applied to connect the control points listed below. Values: `INTERPOLATION_TYPE_UNSPECIFIED`, `LINEAR`. |

### `GoogleCloudDiscoveryengineV1alphaControlBoostActionInterpolationBoostSpecControlPoint` fields

| Field | Type | Description |
|---|---|---|
| `attributeValue` | string | Optional. Can be one of: 1. The numerical field value. 2. The duration spec for freshness: The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `2DT12H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes). |
| `boostAmount` | number (float) | Optional. The value between -1 to 1 by which to boost the score if the attribute_value evaluates to the value specified above. |

### `GoogleCloudDiscoveryengineV1alphaControlFilterAction` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Specifies which data store's documents can be filtered by this control. Full data store name e.g. projects/123/locations/global/collections/default_collection/dataStores/default_data_store |
| `filter` | string | Required. A filter to apply on the matching condition results. Required Syntax documentation: `references/search-query-results/filter-search-metadata.md` and `references/ranking-serving-controls/configure-serving-controls.md` (the Discovery text links a Cloud Retail API guide; see Notes) Maximum length is 5000 characters. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1alphaControlOnewaySynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Required. Defines a set of synonyms. Cannot contain duplicates. Can specify up to 100 synonyms. |
| `terms` | `array<string>` | Required. Terms from the search query. Will treat synonyms as their synonyms. Not themselves synonyms of the synonyms. Can specify up to 100 terms. |

### `GoogleCloudDiscoveryengineV1alphaControlPromoteAction` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Required. Data store with which this promotion is attached to. |
| `searchLinkPromotion` | GoogleCloudDiscoveryengineV1alphaSearchLinkPromotion | Required. Promotion attached to this action. |

### `GoogleCloudDiscoveryengineV1alphaControlRedirectAction` fields

| Field | Type | Description |
|---|---|---|
| `redirectUri` | string | Required. The URI to which the shopper will be redirected. Required. URI must have length equal or less than 2000 characters. Otherwise an INVALID ARGUMENT error is thrown. |

### `GoogleCloudDiscoveryengineV1alphaControlSynonymsAction` fields

| Field | Type | Description |
|---|---|---|
| `synonyms` | `array<string>` | Defines a set of synonyms. Can specify up to 100 synonyms. Must specify at least 2 synonyms. Otherwise an INVALID ARGUMENT error is thrown. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Replaced links: the Discovery descriptions of these fields link Cloud Retail API guides (https://cloud.google.com/retail/docs/boosting#boost and https://cloud.google.com/retail/docs/filter-and-order), which describe the Retail API (Vertex AI Search for commerce); this page points to the Agent Search guides of this skill instead. Check the boost, order and filter syntax there before you build a request.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Corrected from the Discovery document: the `name` field of the `Control` schemas (v1, v1beta and v1alpha) reads "Immutable. Fully qualified name `projects/*/locations/global/dataStore/*/controls/*`"; the `controls` routes of the same documents are `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/controls/{controlsId}`, `.../collections/{collectionsId}/dataStores/{dataStoresId}/controls/{controlsId}` and `.../collections/{collectionsId}/engines/{enginesId}/controls/{controlsId}` (their `flatPath`), with the plural `dataStores`, so the table writes `dataStores` and lists the other two forms; the schema names `locations/global` while the routes have a variable location (`locations/{locationsId}`), which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference.
- Added to the Discovery description: the `asynchronousMode` description says "Streaming Answer API will be supported." in the future tense; the v1, v1beta and v1alpha Discovery documents define `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer`, which takes the same `AnswerQueryRequest`, so use it to stream answers instead of the deprecated asynchronous mode. The client changes: instead of receiving an answer or session name and polling `GetAnswer` / `GetSession`, it reads a stream of `AnswerQueryResponse` messages; and the streaming answer guide (`references/answers-summaries/stream-answer.md`) says "Only Gemini models can be used with the streaming answer method.".
- Shortened from the Discovery document: the `BAPConfigToolspecOverride` description names the internal Google build target of its conversion helpers, which is not available outside Google; this page leaves it out.
- Corrected from the Discovery document: the Bigtable field name descriptions (`keyFieldName`, and `fieldName` of a column and of a column family) give the pattern as `a-zA-Z0-9*`, with the bracketed parts dropped; google/cloud/discoveryengine/v1/import_config.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/import_config.proto) reads `[a-zA-Z0-9][a-zA-Z0-9-_]*`: a letter or digit, then letters, digits, `-` or `_`.
- Corrected from the Discovery document: the `Chunk.dataUrls` descriptions end with "data:,", with the bracketed parts dropped; google/cloud/discoveryengine/v1/chunk.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/chunk.proto) reads `data:[<mediatype>][;base64],<data>`, for an image for example `data:image/png;base64,` followed by the base64 data.
- Source inconsistency: the `filter` description of the boost actions says "Required." and "If no filter is provided all products will be boosted (No-op)."; the serving controls guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-serving-controls, see `configure-serving-controls.md`) says "If this field is empty, then the boost is applied to all documents in the data store." and "If you don't specify a filter, then the boost is applied to all documents in the data store."; so an empty string boosts every document; the guide also says that an unspecified filter does, but the Discovery text marks the field `Required.`, so whether REST accepts a request that omits the key is unconfirmed (send an empty string to boost all documents).
- Corrected from the Discovery document: the freshness `attributeValue` descriptions (boost control points) read "The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`."; the bracketed parts of the pattern were dropped, and google/cloud/discoveryengine/v1beta/control.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/control.proto) and google/cloud/discoveryengine/v1beta/search_service.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto), googleapis commit 56eddd2, read "The pattern for this is: `[nD][T[nH][nM][nS]]`.". The XSD wording does not match the pattern: the lexical form of the XSD `dayTimeDuration` type (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern, the examples of some of the same descriptions (`5D`, `3DT12H30M`, `T24H`) and the boost search results guide (`2DT12H`, https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results, see `boost-search-results.md`) have none, so this page states the product notation; neither source says whether the API also accepts the `P` form.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequest.asynchronousMode` (v1alpha) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1alphaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo.extractiveAnswers` (v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: This field is deprecated and will have no effect on the Answer generation." "Please use document_contexts and extractive_segments fields." REST JSON field name of the replacement (a separate field with its own type; see its row): `documentContexts` (`document_contexts` in the description), `extractiveSegments` (`extractive_segments` in the description).
- Deprecated: `GoogleCloudDiscoveryengineV1alphaCompletionConfig.filterPiiSuggestionsUsingDlp` (v1alpha) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: this field has no effect."
- Deprecated: `GoogleCloudDiscoveryengineV1alphaControlBoostAction.boost` (v1, v1beta, v1alpha) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
