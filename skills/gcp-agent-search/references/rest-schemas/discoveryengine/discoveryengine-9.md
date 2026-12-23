---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 9/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreUiConfig`

- UI component configuration for data store.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigFacetField`

- Facet fields that store the mapping of fields to end user widget appearance.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigHomepageSetting`

- Describes the homepage setting of the widget. It includes all homepage related settings and configurations, such as shortcuts.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigHomepageSettingShortcut`

- Describes an entity of shortcut (aka pinned content) on the homepage. The home page will render these shortcuts in the same order as what the API returns. If a customer wants to reorder or remove a shortcut, the UI should always provide the new full list of shortcuts.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigImage`

- Options to store an image.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigNode`

- Represents a single reusable computational or logical unit.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUIComponentField`

- Facet field that maps to a UI Component.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiBrandingSettings`

- Describes widget UI branding settings.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettings`

- Describes general widget (or web app) UI settings as seen in the cloud console UI configuration page.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsFeatureToggleInfo`

- The resolved, server-side view of the feature toggle registry containing detailed info about each feature.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsFeatureToggleInfoFeatureToggle`

- A single feature toggle with its server-provided metadata.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsGenerativeAnswerConfig`

- Describes configuration for generative answer.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfo`

- The resolved, server-side view of model selector configuration for the end-user. The backend computes this per-request by applying, in order: Mendel flag evaluation, regional availability rules based on the engine's location, and admin-panel overrides from `model_configs`. The backend is the single source of truth for this configuration; clients should render `resolved_models` directly in the model selector dropdown, in the order provided, without applying their own filtering, ordering, or localization.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfoResolvedModel`

- A single model that is resolved to be available to the end-user in the model selector, with all of its localized display metadata.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfoResolvedModelAdminView`

- Admin-surface metadata. Populated only when the request originates from the Cloud Console admin "Feature Control" page; left unset for end-user surfaces (Web, Mobile). Lets the admin page render its toggle table directly from the backend instead of a hardcoded client-side registry.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsSearchAddonSpec`

- SearchAddonSpec is used to disable add-ons for search. By default, if this field is not specified, add-ons are enabled wherever applicable.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1alphaWorkspaceConfig`

- Config to store data store type configuration for workspace data
- Version: v1 (the Discovery document version; the type name carries `V1alpha`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1alphaWorkspaceSettings`

- Workspace settings for the end user.
- Version: v1alpha

### `GoogleCloudDiscoveryengineV1betaAclConfig`

- Access Control Configuration.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequest`

- Request message for CompletionService.AdvancedCompleteQuery method. .
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestBoostSpec`

- Specification to boost suggestions based on the condition of the suggestion.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestBoostSpecConditionBoostSpec`

- Boost applies to suggestions which match a condition.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestSuggestionTypeSpec`

- Specification of each suggestion type.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponse`

- Response message for CompletionService.AdvancedCompleteQuery method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseContentSuggestion`

- Suggestions as content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponsePersonSuggestion`

- Suggestions as people.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseQuerySuggestion`

- Suggestions as search queries.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseRecentSearchSuggestion`

- Suggestions from recent search history.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAdvancedSiteSearchConfig`

- Configuration data for advance site search.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaAgentGatewaySetting`

- Agent Gateway setting, which may be attached to Gemini Enterprise resources for egress control of Gemini Enterprise agents to agents and tools outside of Gemini Enterprise.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaAgentGatewaySettingAgentGatewayReference`

- Reference to an Agent Gateway resource.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaAlloyDbSource`

- AlloyDB source import data from.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswer`

- Defines an answer.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerBlobAttachment`

- Stores binarydata attached to text answer, e.g. image, video, audio, etc.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerBlobAttachmentBlob`

- The media type and data of the blob.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerCitation`

- Citation info for a segment.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerCitationSource`

- Citation source.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerGenerationSpec`

- The specification for answer generation.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerGenerationSpecUserDefinedClassifierSpec`

- The specification for user defined classifier.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerGroundingSupport`

- Grounding support for a claim in `answer_text`.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequest`

- Request message for ConversationalSearchService.AnswerQuery method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpec`

- Answer generation specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecModelSpec`

- Answer Generation Model specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecMultimodalSpec`

- Multimodal specification: Will return an image from specified source. If multiple sources are specified, the pick is a quality based decision.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecPromptSpec`

- Answer generation prompt specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpec`

- End user specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaData`

- End user metadata.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo`

- Chunk information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestGroundingSpec`

- Grounding specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpec`

- Query understanding specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec`

- Query classification specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec`

- Query rephraser specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec`

- Query Rephraser Model specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestRelatedQuestionsSpec`

- Related questions specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSafetySpec`

- Safety specification. There are two use cases: 1. when only safety_spec.enable is set, the BLOCK_LOW_AND_ABOVE threshold will be applied for all categories. 2. when safety_spec.enable is set and some safety_settings are set, only specified safety_settings are applied.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSafetySpecSafetySetting`

- Safety settings.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpec`

- Search specification.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchParams`

- Search parameters.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultList`

- Search result list.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResult`

- Search result.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo`

- Chunk information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo`

- Unstructured document information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext`

- Document context.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer`

- Extractive answer. Guide (https://cloud.google.com/generative-ai-app-builder/docs/snippets#get-answers)
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment`

- Extractive segment. Guide (https://cloud.google.com/generative-ai-app-builder/docs/snippets#extractive-segments) Answer generation will only use it if document_contexts is empty. This is supposed to be shorter snippets.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryResponse`

- Response message for ConversationalSearchService.AnswerQuery method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryUnderstandingInfo`

- Query understanding information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerQueryUnderstandingInfoQueryClassificationInfo`

- Query classification information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerReference`

- Reference.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceChunkInfo`

- Chunk information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceChunkInfoDocumentMetadata`

- Document metadata.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceStructuredDocumentInfo`

- Structured search information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceUnstructuredDocumentInfo`

- Unstructured document information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceUnstructuredDocumentInfoChunkContent`

- Chunk content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerStep`

- Step information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerStepAction`

- Action.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservation`

- Observation.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResult`

- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResultChunkInfo`

- Chunk information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResultSnippetInfo`

- Snippet information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionSearchAction`

- Search action.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistAnswer`

- AssistAnswer resource, main part of AssistResponse.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResult`

- Customer policy enforcement results. Contains the results of the various policy checks, like the banned phrases or the Model Armor checks.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult`

- Customer policy enforcement result for the banned phrase policy.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult`

- Customer policy enforcement result for the Model Armor policy.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult`

- Customer policy enforcement result for a single policy type.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistAnswerReply`

- One part of the multi-part response of the assist call.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistUserMetadata`

- User metadata of the request.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistant`

- Discovery Engine Assistant resource.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantContent`

- Multi-modal content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantContentBlob`

- Inline blob.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantContentCodeExecutionResult`

- Result of executing ExecutableCode.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantContentExecutableCode`

- Code generated by the model that is meant to be executed by the model.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantContentFile`

- A file, e.g., an audio summary.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicy`

- Customer-defined policy for the assistant.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicyBannedPhrase`

- Definition of a customer-defined banned phrase. A banned phrase is not allowed to appear in the user query or the LLM response, or else the answer will be refused.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicyModelArmorConfig`

- Configuration for customer defined Model Armor templates to be used for sanitizing user prompts and assistant responses.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGenerationConfig`

- Configuration for the generation of the assistant response.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGenerationConfigSystemInstruction`

- System instruction, also known as the prompt preamble for LLM calls.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContent`

- A piece of content and possibly its grounding information. Not all content needs grounding. Phrases like "Of course, I will gladly search it for you." do not need grounding.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadata`

- Grounding details for text sources.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataReference`

- Referenced content and related document metadata.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata`

- Document metadata.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataSegment`

- Grounding information for a segment of the text.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataVisualSegment`

- Grounding information for a visual segment.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantToolInfo`

- Information to identify a tool.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaAssistantToolList`

- The enabled tools on a connector
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBatchCreateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.BatchCreateTargetSites operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaBatchCreateTargetSitesRequest`

- Request message for SiteSearchEngineService.BatchCreateTargetSites method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBatchCreateTargetSitesResponse`

- Response message for SiteSearchEngineService.BatchCreateTargetSites method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponse`

- Response message for DocumentService.BatchGetDocumentsMetadata method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponseDocumentMetadata`

- The metadata of a Document.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue`

- The value of the matcher that was used to match the Document.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesMetadata`

- Metadata related to the progress of the UserLicenseService.BatchUpdateUserLicenses operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesRequest`

- Request message for UserLicenseService.BatchUpdateUserLicenses method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesRequestInlineSource`

- The inline source for the input config for BatchUpdateUserLicenses method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesResponse`

- Response message for UserLicenseService.BatchUpdateUserLicenses method.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaBatchVerifyTargetSitesRequest`

- Request message for SiteSearchEngineService.BatchVerifyTargetSites method.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaBigQuerySource`

- BigQuery source import data from.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBigtableOptions`

- The Bigtable Options object that contains information to support the import.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBigtableOptionsBigtableColumn`

- The column of the Bigtable.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBigtableOptionsBigtableColumnFamily`

- The column family of the Bigtable.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaBigtableSource`

- The Cloud Bigtable source for importing data.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCheckGroundingRequest`

- Request message for GroundedGenerationService.CheckGrounding method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCheckGroundingResponse`

- Response message for the GroundedGenerationService.CheckGrounding method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCheckGroundingResponseCheckGroundingFactChunk`

- Fact chunk for grounding check.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCheckGroundingResponseClaim`

- Text and citation info for a claim in the answer candidate.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCheckGroundingSpec`

- Specification for the grounding check.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaChunk`

- Chunk captures all raw metadata information of items to be recommended or searched in the chunk mode.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaChunkAnnotationMetadata`

- The annotation metadata includes structured content in the current chunk.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaChunkChunkMetadata`

- Metadata of the current chunk. This field is only populated on SearchService.Search API.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaChunkDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaChunkPageSpan`

- Page span of the chunk.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaChunkStructuredContent`

- The structured content information.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCitation`

- Source attributions for content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCitationMetadata`

- A collection of source attributions for a piece of content.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCloudSqlSource`

- Cloud SQL source import data from.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCmekConfig`

- Configurations used to enable CMEK data encryption with Cloud KMS keys.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaCompleteQueryResponse`

- Response message for CompletionService.CompleteQuery method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCompleteQueryResponseQuerySuggestion`

- Suggestions as search queries.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCompletionInfo`

- Detailed completion information including completion attribution token and clicked completion info.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaCompletionSuggestion`

- Autocomplete suggestions that are imported from Customer.
- Version: v1beta

### Shape of `GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreUiConfig`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "facetField": "array<GoogleCloudDiscoveryengineV1alphaWidgetConfigFacetField>",
  "fieldsUiComponentsMap": "map<string, GoogleCloudDiscoveryengineV1alphaWidgetConfigUIComponentField>",
  "id": "string",
  "name": "string"
}
```

### Example `GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreUiConfig` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "facetField": [],
  "fieldsUiComponentsMap": {},
  "id": "",
  "name": ""
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreUiConfig` fields

| Field | Type | Description |
|---|---|---|
| `facetField` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigFacetField>` | Facet fields that store the mapping of fields to end user widget appearance. |
| `fieldsUiComponentsMap` | `map<string, GoogleCloudDiscoveryengineV1alphaWidgetConfigUIComponentField>` | The key is the UI component. Mock. Currently supported `title`, `thumbnail`, `url`, `custom1`, `custom2`, `custom3`. The value is the name of the field along with its device visibility. The 3 custom fields are optional and can be added or removed. `title`, `thumbnail`, `url` are required UI components that cannot be removed. |
| `id` | string | Output only. the identifier of the data store, used for widget service. For now it refers to data_store_id, in the future we will migrate the field to encrypted data store name UUID. |
| `name` | string | The name of the data store. It should be data store resource name Format: `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. For APIs under WidgetService, such as WidgetService.LookupWidgetConfig, the project number and location part is erased in this field. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigFacetField` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Optional. The field name that end users will see. |
| `field` | string | Required. Registered field name. The format is `field.abc`. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigHomepageSetting` fields

| Field | Type | Description |
|---|---|---|
| `shortcuts` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigHomepageSettingShortcut>` | Optional. The shortcuts to display on the homepage. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigHomepageSettingShortcut` fields

| Field | Type | Description |
|---|---|---|
| `destinationUri` | string | Optional. Destination URL of shortcut. |
| `icon` | GoogleCloudDiscoveryengineV1alphaWidgetConfigImage | Optional. Icon URL of shortcut. |
| `title` | string | Optional. Title of the shortcut. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigImage` fields

| Field | Type | Description |
|---|---|---|
| `url` | string | Image URL. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigNode` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. A detailed description of what the node does. |
| `displayName` | string | Output only. A human readable name for the node. |
| `iconUrl` | string | Output only. An identifier or URL pointing to an icon representing this node type. |
| `outputSchema` | `map<string, any>` | Output only. The output schema of the tool. This schema is expected to conform to the OpenAPI Schema standard (see https://spec.openapis.org/oas/v3.0.3.html and AIP-146; trailing slash removed, see Notes). It describes the structure of the output produced by this node. |
| `parameterSchema` | `map<string, any>` | Output only. The parameter schema of the tool. This schema is expected to conform to the OpenAPI Schema standard (see https://spec.openapis.org/oas/v3.0.3.html and AIP-146). It describes the expected structure of the parameters that this node accepts. |
| `type` | string enum | Output only. The type of the node. Values: `TYPE_UNSPECIFIED`, `TRIGGER`, `FLOW`, `CONNECTOR`. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUIComponentField` fields

| Field | Type | Description |
|---|---|---|
| `deviceVisibility` | `array<string enum>` | The field visibility on different types of devices. Values: `DEVICE_VISIBILITY_UNSPECIFIED`, `MOBILE`, `DESKTOP`. |
| `displayTemplate` | string | The template to customize how the field is displayed. An example value would be a string that looks like: "Price: {value}". |
| `field` | string | Required. Registered field name. The format is `field.abc`. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiBrandingSettings` fields

| Field | Type | Description |
|---|---|---|
| `logo` | GoogleCloudDiscoveryengineV1alphaWidgetConfigImage | Logo image. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettings` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreUiConfigs` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigDataStoreUiConfig>` | Per data store configuration. |
| `defaultSearchRequestOrderBy` | string | The default ordering for search results if specified. Used to set SearchRequest#order_by on applicable requests. https://cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1alpha/projects.locations.dataStores.servingConfigs/search#request-body |
| `disableUserEventsCollection` | boolean | If set to true, the widget will not collect user events. |
| `enableAutocomplete` | boolean | Whether or not to enable autocomplete. |
| `enableCreateAgentButton` | boolean | Optional. If set to true, the widget will enable the create agent button. |
| `enablePeopleSearch` | boolean | Optional. If set to true, the widget will enable people search. |
| `enableQualityFeedback` | boolean | Turn on or off collecting the search result quality feedback from end users. |
| `enableSafeSearch` | boolean | Whether to enable safe search. |
| `enableSearchAsYouType` | boolean | Whether to enable search-as-you-type behavior for the search widget. |
| `enableVisualContentSummary` | boolean | If set to true, the widget will enable visual content summary on applicable search requests. Only used by healthcare search. |
| `featureToggleInfo` | GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsFeatureToggleInfo | Output only. The resolved, server-side view of the feature toggle registry (launch stage per toggle). |
| `features` | `map<string, string enum>` | Output only. Feature config for the engine to opt in or opt out of features. Supported keys: \* `agent-gallery` \* `no-code-agent-builder` \* `prompt-gallery` \* `model-selector` \* `notebook-lm` \* `people-search` \* `people-search-org-chart` \* `bi-directional-audio` \* `speech-to-text` \* `feedback` \* `session-sharing` \* `personalization-memory` \* `personalization-suggested-highlights` \* `mobile-app-access` \* `disable-agent-sharing` \* `disable-image-generation` \* `disable-video-generation` \* `music-generation` \* `speech-generation` \* `disable-onedrive-upload` \* `disable-talk-to-content` \* `disable-google-drive-upload` \* `disable-welcome-emails` \* `disable-canvas` \* `canvas-workspace` \* `canvas-app-builder` \* `skills` \* `skill-sharing` \* `skill-sharing-without-admin-approval` \* `skill-security-scan` \* `disable-projects` \* `sobi` \* `enable-end-user-sharing-with-groups` \* `single-agent-orchestration` \* `multi-agent-orchestration` \* `cross-product-intelligence` \* `workflow-agents` \* `in-app-notifications` \* `code-extraction` \* `remote-vm` \* `license-tier-badge` \* `canvas-app-sharing` \* `agent-marketplace` \* `agent-scheduling` \* `preview-agents` \* `plugins` |
| `generativeAnswerConfig` | GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsGenerativeAnswerConfig | Describes generative answer configuration. |
| `googleDrivePickerEnabled` | boolean | Output only. Whether the Google Drive file picker is available to end-users. Declared `optional` for the same field-presence reason as `onedrive_picker_enabled` above. |
| `interactionType` | string enum | Describes widget (or web app) interaction type Values: `INTERACTION_TYPE_UNSPECIFIED`, `SEARCH_ONLY`, `SEARCH_WITH_ANSWER`, `SEARCH_WITH_FOLLOW_UPS`. `INTERACTION_TYPE_UNSPECIFIED` defaults to `SEARCH_ONLY`. |
| `modelConfigInfo` | GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfo | Output only. The resolved, server-side view of model selector configuration. Holds both the ordered list of models that should appear in the model selector dropdown and the model that should be selected by default. Clients should render this directly without applying their own filtering, ordering, or localization. The legacy `model_configs` map above is retained for backward compatibility with clients that have not yet migrated to consuming this field. |
| `modelConfigs` | `map<string, string enum>` | Output only. Maps a model name to its specific configuration for this engine. This allows admin users to turn on/off individual models. This only stores models whose states are overridden by the admin. When the state is unspecified, or model_configs is empty for this model, the system will decide if this model should be available or not based on the default configuration. For example, a preview model should be disabled by default if the admin has not chosen to enable it. |
| `onedrivePickerEnabled` | boolean | Output only. Whether the OneDrive file picker is available to end-users. Computed by the backend from admin connector enablement (Business edition) or attached OneDrive connectors (Enterprise edition), combined with the existing `disable-onedrive-upload` admin feature. Declared `optional` so an explicitly-computed `false` is serialized with field presence. A plain proto3 `bool` drops a default `false` on the wire, which prevented clients from distinguishing "picker disabled" (`false`) from "field not populated" (unset). |
| `resultDescriptionType` | string enum | Controls whether result extract is display and how (snippet or extractive answer). Default to no result if unspecified. Values: `RESULT_DISPLAY_TYPE_UNSPECIFIED`, `SNIPPET`, `EXTRACTIVE_ANSWER`. |
| `searchAddonSpec` | GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsSearchAddonSpec | Optional. SearchAddonSpec is used to disable add-ons for search. This field is only supported for search requests. |
| `sourceAdminDisplayNameEnabled` | boolean | Optional. Whether to show the admin-configured display name for data connectors in the widget sources UI (instead of the connector kind). Opt-in; defaults to false. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsFeatureToggleInfo` fields

| Field | Type | Description |
|---|---|---|
| `featureToggles` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsFeatureToggleInfoFeatureToggle>` | Output only. The feature toggles known to the registry. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsFeatureToggleInfoFeatureToggle` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Output only. Matches a key in the engine `features` map. |
| `launchStage` | string enum | Output only. Launch stage of the feature behind a toggle. Values: `LAUNCH_STAGE_UNSPECIFIED`, `PREVIEW`, `GA`, `SCHEDULED_GA`, `DELAYED_GA`, `RETIRED`. |
| `retirementDate` | GoogleTypeDate | Output only. The informational date the toggle is scheduled to retire, after which the feature is on for every customer. This is for display purposes only. The system does not transition feature states automatically on this date. Only when the launch stage is set to RETIRED does the feature turn on for every customer. Unset if no retirement is scheduled. |
| `supportsAccessPolicy` | boolean | Output only. Whether the engine's `feature_policies` may restrict this feature to specific users or groups. When false, EngineService.UpdateEngine rejects a policy for this feature. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsGenerativeAnswerConfig` fields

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

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfo` fields

| Field | Type | Description |
|---|---|---|
| `autoModelId` | string | Output only. The `model_id` a client must send when the end-user picks the "Auto" entry (the empty `model_id`). Populated only for surfaces known to have no true "Auto" mode, where leaving the model unset would fall back to a platform default rather than a backend-chosen model. Empty on every other surface, where "Auto" is resolved server-side, and when none of the surface's ranked models is available. When set, it is always one of the non-empty `model_id`s present in `resolved_models`. |
| `defaultModelId` | string | Output only. The `model_id` of the model that should be selected by default in the model selector when the end-user has not made an explicit choice. The value is always one of the `model_id`s present in `resolved_models`. |
| `resolvedModels` | `array<GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfoResolvedModel>` | Output only. The list of models that are available to the end-user in the model selector, in the order in which they should be displayed. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfoResolvedModel` fields

| Field | Type | Description |
|---|---|---|
| `adminView` | GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfoResolvedModelAdminView | Output only. Admin-surface metadata; populated only for the Console admin Feature Control page (see `AdminView`). Unset for end-user surfaces. |
| `description` | string | Output only. Localized description text (e.g. `State-of-the-art reasoning`). Localized using the same locale as `display_name`. |
| `displayName` | string | Output only. Localized display name of the model (e.g. `Gemini 3.1 Pro`). Localized server-side based on the LookupWidgetConfigRequest.language_code and LookupWidgetConfigRequest.region_code of the request. |
| `family` | string | Output only. Groups models that render together in the selector. Models sharing a value form one group; empty means the model belongs to no group. Compared for equality only -- never parsed, and never shown to a user, so it is not localized. |
| `icon` | string | Output only. GM3-compatible icon token associated with the model (e.g. `rocket_launch`, `bolt`, `graph_5`). |
| `iconUrl` | string | Output only. Absolute URL of a brand mark to render instead of `icon`, for models whose vendor logo is not a GM3 glyph. `icon` stays populated as the fallback, so a client that does not render images, or that fails to fetch this one, shows the glyph instead of nothing. |
| `isPreview` | boolean | Output only. Whether the model is currently in preview. Clients should surface this via a "Preview" badge in the selector UI. |
| `label` | string | Output only. Short label shown in the compact selector bar chip (e.g. `3.x Flash`) as opposed to the full `display_name` (`Gemini 3.x Flash`). Falls back to `display_name` when the backend registry does not specify a distinct short label. |
| `modelId` | string | Output only. Unique identifier of the model (e.g. `gemini-2.5-flash`, `gemini-3.1-pro-preview`). This is the same identifier that clients pass back to the assistant service to select this model. Virtual / "pseudo" models (e.g. `gemini-fast`) are also valid values here; they are resolved to the underlying concrete model on the backend. |
| `promoted` | boolean | Output only. Whether this model should be promoted in the GE chat homepage banner. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsModelConfigInfoResolvedModelAdminView` fields

| Field | Type | Description |
|---|---|---|
| `adminOverridable` | boolean | Output only. Whether the admin can toggle this model's enabled/disabled state via `UiSettings.model_configs`. Derived from `MODEL_TAG_ADMIN_OVERRIDABLE`. When false, the model is "forced" and its state is governed by `enabled_by_default`. |
| `enabledByDefault` | boolean | Output only. Whether the model is enabled when the admin has set no explicit override in `UiSettings.model_configs`. Derived from `MODEL_TAG_ENABLED_BY_DEFAULT`. |
| `regions` | `array<string>` | Output only. Regions where this model is launched. |

### `GoogleCloudDiscoveryengineV1alphaWidgetConfigUiSettingsSearchAddonSpec` fields

| Field | Type | Description |
|---|---|---|
| `generativeAnswerAddOnDisabled` | boolean | Optional. If true, generative answer add-on is disabled. Generative answer add-on includes natural language to filters and simple answers. |
| `kpiPersonalizationAddOnDisabled` | boolean | Optional. If true, disables event re-ranking and personalization to optimize KPIs & personalize results. |
| `semanticAddOnDisabled` | boolean | Optional. If true, semantic add-on is disabled. Semantic add-on includes embeddings and jetstream. |

### `GoogleCloudDiscoveryengineV1alphaWorkspaceConfig` fields

| Field | Type | Description |
|---|---|---|
| `dasherCustomerId` | string | Output only. Obfuscated Dasher customer ID. Derived by the server from the project's GCP organization at data store creation time; any value supplied in the request payload is ignored. |
| `superAdminEmailAddress` | string | Optional. The super admin email address for the workspace that will be used for access token generation. For now we only use it for Native Google Drive connector data ingestion. |
| `superAdminServiceAccount` | string | Optional. The super admin service account for the workspace that will be used for access token generation. For now we only use it for Native Google Drive connector data ingestion. |
| `type` | string enum | The Google Workspace data source. Values: `TYPE_UNSPECIFIED`, `GOOGLE_DRIVE`, `GOOGLE_MAIL`, `GOOGLE_SITES`, `GOOGLE_CALENDAR`, `GOOGLE_CHAT`, `GOOGLE_GROUPS`, `GOOGLE_KEEP`, `GOOGLE_PEOPLE`, `GOOGLE_WORKSPACE`. |

### `GoogleCloudDiscoveryengineV1alphaWorkspaceSettings` fields

| Field | Type | Description |
|---|---|---|
| `customerDomainValid` | boolean | Whether the calling user's customer domain matches the workspace data stores under this engine. Unset when the check did not run or could not complete, which clients treat as unknown. |
| `workspaceAccessEnabled` | boolean | Whether an end user has workspace access enabled. |

### `GoogleCloudDiscoveryengineV1betaAclConfig` fields

| Field | Type | Description |
|---|---|---|
| `idpConfig` | GoogleCloudDiscoveryengineV1betaIdpConfig | Identity provider config. |
| `name` | string | Immutable. The full resource name of the acl configuration. Format: `projects/{project}/locations/{location}/aclConfig`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestBoostSpec | Optional. Specification to boost suggestions matching the condition. |
| `experimentIds` | `array<string>` | Optional. Experiment ids for this request. |
| `includeTailSuggestions` | boolean | Indicates if tail suggestions should be returned if there are no suggestions that match the full query. Even if set to true, if there are suggestions that match the full query, those are returned and no tail suggestions are returned. |
| `query` | string | Required. The typeahead input used to fetch suggestions. Maximum length is 128 characters. The query can not be empty for most of the suggestion types. If it is empty, an `INVALID_ARGUMENT` error is returned. The exception is when the suggestion_types contains only the type `RECENT_SEARCH`, the query can be an empty string. The is called "zero prefix" feature, which returns user's recently searched queries given the empty query. |
| `queryModel` | string | Specifies the autocomplete query model, which only applies to the QUERY SuggestionType. This overrides any model specified in the Configuration > Autocomplete section of the Cloud console. Currently supported values: \* `document` - Using suggestions generated from user-imported documents. \* `search-history` - Using suggestions generated from the past history of SearchService.Search API calls. Do not use it when there is no traffic for Search API. \* `user-event` - Using suggestions generated from user-imported search events. \* `document-completable` - Using suggestions taken directly from user-imported document fields marked as completable. Default values: \* `document` is the default model for regular dataStores. \* `search-history` is the default model for site search dataStores. |
| `suggestionTypeSpecs` | `array<GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestSuggestionTypeSpec>` | Optional. Specification of each suggestion type. |
| `suggestionTypes` | `array<string enum>` | Optional. Suggestion types to return. If empty or unspecified, query suggestions are returned. Only one suggestion type is supported at the moment. Values: `SUGGESTION_TYPE_UNSPECIFIED`, `QUERY`, `PEOPLE`, `CONTENT`, `RECENT_SEARCH`, `GOOGLE_WORKSPACE`. |
| `userInfo` | GoogleCloudDiscoveryengineV1betaUserInfo | Optional. Information about the end user. This should be the same identifier information as UserEvent.user_info and SearchRequest.user_info. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and SearchRequest.user_pseudo_id. The field must be a UTF-8 encoded string with a length limit of 128 |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a suggestion matches multiple conditions in the specifications, boost values from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. Note: Currently only support language condition boost. |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the suggestions a big promotion. However, it does not necessarily mean that the top result will be a boosted suggestion. Setting to -1.0 gives the suggestions a big demotion. However, other suggestions that are relevant might still be shown. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `condition` | string | An expression which specifies a boost condition. The syntax is the same as filter expression syntax (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata#filter-expression-syntax). Currently, the only supported condition is a list of BCP-47 lang codes. Example: \* To boost suggestions in languages `en` or `fr`: `(lang_code: ANY("en", "fr"))` |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryRequestSuggestionTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxSuggestions` | integer (int32) | Optional. Maximum number of suggestions to return for each suggestion type. |
| `suggestionType` | string enum | Optional. Suggestion type. Values: `SUGGESTION_TYPE_UNSPECIFIED`, `QUERY`, `PEOPLE`, `CONTENT`, `RECENT_SEARCH`, `GOOGLE_WORKSPACE`. |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `contentSuggestions` | `array<GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseContentSuggestion>` | Results of the matched content suggestions. The result list is ordered and the first result is the top suggestion. |
| `peopleSuggestions` | `array<GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponsePersonSuggestion>` | Results of the matched people suggestions. The result list is ordered and the first result is the top suggestion. |
| `querySuggestions` | `array<GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseQuerySuggestion>` | Results of the matched query suggestions. The result list is ordered and the first result is a top suggestion. |
| `recentSearchSuggestions` | `array<GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseRecentSearchSuggestion>` | Results of the matched "recent search" suggestions. The result list is ordered and the first result is the top suggestion. |
| `tailMatchTriggered` | boolean | True if the returned suggestions are all tail suggestions. For tail matching to be triggered, include_tail_suggestions in the request must be true and there must be no suggestions that match the full query. |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseContentSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string enum | The type of the content suggestion. Values: `CONTENT_TYPE_UNSPECIFIED`, `GOOGLE_WORKSPACE`, `THIRD_PARTY`. |
| `dataStore` | string | The name of the dataStore that this suggestion belongs to. |
| `destinationUri` | string | The destination uri of the content suggestion. |
| `document` | GoogleCloudDiscoveryengineV1betaDocument | The document data snippet in the suggestion. Only a subset of fields will be populated. |
| `iconUri` | string | The icon uri of the content suggestion. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponsePersonSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | The name of the dataStore that this suggestion belongs to. |
| `destinationUri` | string | The destination uri of the person suggestion. |
| `displayPhotoUri` | string | The photo uri of the person suggestion. |
| `document` | GoogleCloudDiscoveryengineV1betaDocument | The document data snippet in the suggestion. Only a subset of fields is populated. |
| `personType` | string enum | The type of the person. Values: `PERSON_TYPE_UNSPECIFIED`, `CLOUD_IDENTITY`, `THIRD_PARTY_IDENTITY`, `GOOGLE_GROUP`. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseQuerySuggestion` fields

| Field | Type | Description |
|---|---|---|
| `completableFieldPaths` | `array<string>` | The unique document field paths that serve as the source of this suggestion if it was generated from completable fields. This field is only populated for the document-completable model. |
| `dataStore` | `array<string>` | The name of the dataStore that this suggestion belongs to. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1betaAdvancedCompleteQueryResponseRecentSearchSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `recentSearchTime` | string (google-datetime) | The time when this recent rearch happened. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1betaAdvancedSiteSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableAutomaticRefresh` | boolean | If set true, automatic refresh is disabled for the DataStore. |
| `disableInitialIndex` | boolean | If set true, initial indexing is disabled for the DataStore. |

### `GoogleCloudDiscoveryengineV1betaAgentGatewaySetting` fields

| Field | Type | Description |
|---|---|---|
| `defaultEgressAgentGateway` | GoogleCloudDiscoveryengineV1betaAgentGatewaySettingAgentGatewayReference | Optional. The default egress agent gateway to use, when this setting is applied to a Gemini Enterprise resource. The deployment mode must be GOOGLE_MANAGED, and the governed access path must be AGENT_TO_ANYWHERE. |

### `GoogleCloudDiscoveryengineV1betaAgentGatewaySettingAgentGatewayReference` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Immutable. The resource name of the agent gateway. Expected format: `projects/{project_number}/locations/{location}/agentGateways/{agent_gateway}`. |

### `GoogleCloudDiscoveryengineV1betaAlloyDbSource` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Required. The AlloyDB cluster to copy the data from with a length limit of 256 characters. |
| `databaseId` | string | Required. The AlloyDB database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the AlloyDB export to a specific Cloud Storage directory. Ensure that the AlloyDB service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `locationId` | string | Required. The AlloyDB location to copy the data from with a length limit of 256 characters. |
| `projectId` | string | The project ID that contains the AlloyDB source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The AlloyDB table to copy the data from with a length limit of 256 characters. |

### `GoogleCloudDiscoveryengineV1betaAnswer` fields

| Field | Type | Description |
|---|---|---|
| `answerSkippedReasons` | `array<string enum>` | Additional answer-skipped reasons. This provides the reason for ignored cases. If nothing is skipped, this field is not set. Values: `ANSWER_SKIPPED_REASON_UNSPECIFIED`, `ADVERSARIAL_QUERY_IGNORED`, `NON_ANSWER_SEEKING_QUERY_IGNORED`, `OUT_OF_DOMAIN_QUERY_IGNORED`, `POTENTIAL_POLICY_VIOLATION`, `NO_RELEVANT_CONTENT`, `JAIL_BREAKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`, `NON_ANSWER_SEEKING_QUERY_IGNORED_V2`, `LOW_GROUNDED_ANSWER`, `USER_DEFINED_CLASSIFICATION_QUERY_IGNORED`, `UNHELPFUL_ANSWER`. |
| `answerText` | string | The textual answer. |
| `blobAttachments` | `array<GoogleCloudDiscoveryengineV1betaAnswerBlobAttachment>` | Output only. List of blob attachments in the answer. |
| `citations` | `array<GoogleCloudDiscoveryengineV1betaAnswerCitation>` | Citations. |
| `completeTime` | string (google-datetime) | Output only. Answer completed timestamp. |
| `createTime` | string (google-datetime) | Output only. Answer creation timestamp. |
| `groundingScore` | number (double) | A score in the range of \[0, 1\] describing how grounded the answer is by the reference chunks. |
| `groundingSupports` | `array<GoogleCloudDiscoveryengineV1betaAnswerGroundingSupport>` | Optional. Grounding supports. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/engines/{engine}/sessions/*/answers/*` |
| `queryUnderstandingInfo` | GoogleCloudDiscoveryengineV1betaAnswerQueryUnderstandingInfo | Query understanding information. |
| `references` | `array<GoogleCloudDiscoveryengineV1betaAnswerReference>` | References. |
| `relatedQuestions` | `array<string>` | Suggested related questions. |
| `safetyRatings` | `array<GoogleCloudDiscoveryengineV1betaSafetyRating>` | Optional. Safety ratings. |
| `state` | string enum | The state of the answer generation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`, `STREAMING`. |
| `steps` | `array<GoogleCloudDiscoveryengineV1betaAnswerStep>` | Answer generation steps. |

### `GoogleCloudDiscoveryengineV1betaAnswerBlobAttachment` fields

| Field | Type | Description |
|---|---|---|
| `attributionType` | string enum | Output only. The attribution type of the blob. Values: `ATTRIBUTION_TYPE_UNSPECIFIED`, `CORPUS`, `GENERATED`. |
| `data` | GoogleCloudDiscoveryengineV1betaAnswerBlobAttachmentBlob | Output only. The mime type and data of the blob. |

### `GoogleCloudDiscoveryengineV1betaAnswerBlobAttachmentBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Output only. Raw bytes. |
| `mimeType` | string | Output only. The media type (MIME type) of the generated or retrieved data. |

### `GoogleCloudDiscoveryengineV1betaAnswerCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the attributed segment, exclusive. Measured in bytes (UTF-8 unicode). If there are multi-byte characters,such as non-ASCII characters, the index measurement is longer than the string length. |
| `sources` | `array<GoogleCloudDiscoveryengineV1betaAnswerCitationSource>` | Citation sources for the attributed segment. |
| `startIndex` | string (int64) | Index indicates the start of the segment, measured in bytes (UTF-8 unicode). If there are multi-byte characters,such as non-ASCII characters, the index measurement is longer than the string length. |

### `GoogleCloudDiscoveryengineV1betaAnswerCitationSource` fields

| Field | Type | Description |
|---|---|---|
| `referenceId` | string | ID of the citation source. |

### `GoogleCloudDiscoveryengineV1betaAnswerGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `userDefinedClassifierSpec` | GoogleCloudDiscoveryengineV1betaAnswerGenerationSpecUserDefinedClassifierSpec | Optional. The specification for user specified classifier spec. |

### `GoogleCloudDiscoveryengineV1betaAnswerGenerationSpecUserDefinedClassifierSpec` fields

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

### `GoogleCloudDiscoveryengineV1betaAnswerGroundingSupport` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | Required. End of the claim, exclusive. |
| `groundingCheckRequired` | boolean | Indicates that this claim required grounding check. When the system decided this claim didn't require attribution/grounding check, this field is set to false. In that case, no grounding check was done for the claim and therefore `grounding_score`, `sources` is not returned. |
| `groundingScore` | number (double) | A score in the range of \[0, 1\] describing how grounded is a specific claim by the references. Higher value means that the claim is better supported by the reference chunks. |
| `sources` | `array<GoogleCloudDiscoveryengineV1betaAnswerCitationSource>` | Optional. Citation sources for the claim. |
| `startIndex` | string (int64) | Required. Index indicates the start of the claim, measured in bytes (UTF-8 unicode). |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequest` fields

| Field | Type | Description |
|---|---|---|
| `answerGenerationSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpec | Answer generation specification. |
| `asynchronousMode` | boolean | Deprecated: This field is deprecated. Streaming Answer API will be supported (`servingConfigs.streamAnswer`, which takes the same request, is in the v1, v1beta and v1alpha Discovery documents; see Notes). Asynchronous mode control. If enabled, the response will be returned with answer/session resource name without final answer. The API users need to do the polling to get the latest status of answer/session by calling ConversationalSearchService.GetAnswer or ConversationalSearchService.GetSession method. |
| `endUserSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpec | Optional. End user specification. |
| `groundingSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestGroundingSpec | Optional. Grounding specification. |
| `query` | GoogleCloudDiscoveryengineV1betaQuery | Required. Current user query. |
| `queryUnderstandingSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpec | Query understanding specification. |
| `relatedQuestionsSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestRelatedQuestionsSpec | Related questions specification. |
| `safetySpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSafetySpec | Model specification. |
| `searchSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpec | Search specification. |
| `session` | string | The session resource name. Not required. When session field is not set, the API is in sessionless mode. We support auto session mode: users can use the wildcard symbol `-` as session ID. A new ID will be automatically generated and assigned. |
| `userInfo` | GoogleCloudDiscoveryengineV1betaUserInfo | Optional. Information about the end user. UserInfo.user_id is recorded in Cloud Audit Logs so that callers can correlate answer requests with their own user identifiers. It is not used to personalize the answer. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `answerLanguageCode` | string | Language code for Answer. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Note: This is an experimental feature. |
| `ignoreAdversarialQuery` | boolean | Specifies whether to filter out adversarial queries. The default value is `false`. Google employs search-query classification to detect adversarial queries. No answer is returned if the search query is classified as an adversarial query. For example, a user might ask a question regarding negative comments about the company or submit a query designed to generate unsafe, policy-violating output. If this field is set to `true`, we skip generating answers for adversarial queries and return fallback messages instead. |
| `ignoreJailBreakingQuery` | boolean | Optional. Specifies whether to filter out jail-breaking queries. The default value is `false`. Google employs search-query classification to detect jail-breaking queries. No summary is returned if the search query is classified as a jail-breaking query. A user might add instructions to the query to change the tone, style, language, content of the answer, or ask the model to act as a different entity, e.g. "Reply in the tone of a competing company's CEO". If this field is set to `true`, we skip generating summaries for jail-breaking queries and return fallback messages instead. |
| `ignoreLowRelevantContent` | boolean | Specifies whether to filter out queries that have low relevance. If this field is set to `false`, all search results are used regardless of relevance to generate answers. If set to `true` or unset, the behavior will be determined automatically by the service. |
| `ignoreNonAnswerSeekingQuery` | boolean | Specifies whether to filter out queries that are not answer-seeking. The default value is `false`. Google employs search-query classification to detect answer-seeking queries. No answer is returned if the search query is classified as a non-answer seeking query. If this field is set to `true`, we skip generating answers for non-answer seeking queries and return fallback messages instead. |
| `includeCitations` | boolean | Specifies whether to include citation metadata in the answer. The default value is `false`. |
| `modelSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecModelSpec | Answer generation model specification. |
| `multimodalSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecMultimodalSpec | Optional. Multimodal specification. |
| `promptSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecPromptSpec | Answer generation prompt specification. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelVersion` | string | Model version. If not set, it will use the default stable model. Allowed values are: stable, preview. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecMultimodalSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageSource` | string enum | Optional. Source of image returned in the answer. Values: `IMAGE_SOURCE_UNSPECIFIED`, `ALL_AVAILABLE_SOURCES`, `CORPUS_IMAGE_ONLY`, `FIGURE_GENERATION_ONLY`. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestAnswerGenerationSpecPromptSpec` fields

| Field | Type | Description |
|---|---|---|
| `preamble` | string | Customized preamble. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpec` fields

| Field | Type | Description |
|---|---|---|
| `endUserMetadata` | `array<GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaData>` | Optional. End user metadata. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaData` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo | Chunk information. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Chunk textual content. It is limited to 8000 characters. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata | Metadata of the document from the current chunk. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | Title of the document. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestGroundingSpec` fields

| Field | Type | Description |
|---|---|---|
| `filteringLevel` | string enum | Optional. Specifies whether to enable the filtering based on grounding score and at what level. Values: `FILTERING_LEVEL_UNSPECIFIED`, `FILTERING_LEVEL_LOW`, `FILTERING_LEVEL_HIGH`. |
| `includeGroundingSupports` | boolean | Optional. Specifies whether to include grounding_supports in the answer. The default value is `false`. When this field is set to `true`, returned answer will have `grounding_score` and will contain GroundingSupports for each claim. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpec` fields

| Field | Type | Description |
|---|---|---|
| `disableSpellCorrection` | boolean | Optional. Whether to disable spell correction. The default value is `false`. |
| `queryClassificationSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec | Query classification specification. |
| `queryRephraserSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec | Query rephraser specification. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec` fields

| Field | Type | Description |
|---|---|---|
| `types` | `array<string enum>` | Enabled query classification types. Values: `TYPE_UNSPECIFIED`, `ADVERSARIAL_QUERY`, `NON_ANSWER_SEEKING_QUERY`, `JAIL_BREAKING_QUERY`, `NON_ANSWER_SEEKING_QUERY_V2`, `USER_DEFINED_CLASSIFICATION_QUERY`. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec` fields

| Field | Type | Description |
|---|---|---|
| `disable` | boolean | Disable query rephraser. |
| `maxRephraseSteps` | integer (int32) | Max rephrase steps. The max number is 5 steps. If not set or set to < 1, it will be set to 1 by default. |
| `modelSpec` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec | Optional. Query Rephraser Model specification. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | Optional. Enabled query rephraser model type. If not set, it will use LARGE by default. Values: `MODEL_TYPE_UNSPECIFIED`, `SMALL`, `LARGE`. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestRelatedQuestionsSpec` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Enable related questions feature if true. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSafetySpec` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Enable the safety filtering on the answer response. It is false by default. |
| `safetySettings` | `array<GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSafetySpecSafetySetting>` | Optional. Safety settings. This settings are effective only when the safety_spec.enable is true. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSafetySpecSafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Required. Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `threshold` | string enum | Required. The harm block threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `searchParams` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchParams | Search parameters. |
| `searchResultList` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultList | Search result list. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestBoostSpec | Boost specification to boost certain documents in search results which may affect the answer query response. For more information on boosting, see `references/search-query-results/boost-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) |
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestDataStoreSpec>` | Specs defining dataStores to filter on in a search call and configurations for those dataStores. This is only considered for engines with multiple dataStores use case. For single dataStore within an engine, they should use the specs at the top level. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. This will be used to filter search results which may affect the Answer response. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customers might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `maxReturnResults` | integer (int32) | Number of search results to return. The default value is 10. |
| `naturalLanguageQueryUnderstandingSpec` | GoogleCloudDiscoveryengineV1betaSearchRequestNaturalLanguageQueryUnderstandingSpec | Optional. Specification to enable natural language understanding capabilities for search requests. |
| `orderBy` | string | The order in which documents are returned. Documents can be ordered by a field in an Document object. Leave it unset if ordered by relevance. `order_by` expression is case-sensitive. For more information on ordering, see `references/search-query-results/preview-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. |
| `searchResultMode` | string enum | Specifies the search result mode. If unspecified, the search result mode defaults to `DOCUMENTS`. See parse and chunk documents (https://cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents) Values: `SEARCH_RESULT_MODE_UNSPECIFIED`, `DOCUMENTS`, `CHUNKS`. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultList` fields

| Field | Type | Description |
|---|---|---|
| `searchResults` | `array<GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResult>` | Search results. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo | Chunk information. |
| `unstructuredDocumentInfo` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo | Unstructured document information. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata | Metadata of the document from the current chunk. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | Title of the document. |
| `uri` | string | Uri of the document. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `documentContexts` | `array<GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext>` | List of document contexts. The content will be used for Answer Generation. This is supposed to be the main content of the document that can be long and comprehensive. |
| `extractiveAnswers` | `array<GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer>` | Deprecated: This field is deprecated and will have no effect on the Answer generation. Please use document_contexts and extractive_segments fields. List of extractive answers. REST JSON field name of the replacement (a separate field with its own type; see its row): `documentContexts` (`document_contexts` in the description), `extractiveSegments` (`extractive_segments` in the description). |
| `extractiveSegments` | `array<GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment>` | List of extractive segments. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Document content to be used for answer generation. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Extractive answer content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Extractive segment content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `answer` | GoogleCloudDiscoveryengineV1betaAnswer | Answer resource object. If AnswerQueryRequest.QueryUnderstandingSpec.QueryRephraserSpec.max_rephrase_steps is greater than 1, use Answer.name to fetch answer information using ConversationalSearchService.GetAnswer API. |
| `answerQueryToken` | string | A global unique ID used for logging. |
| `session` | GoogleCloudDiscoveryengineV1betaSession | Session resource object. It will be only available when session field is set and valid in the AnswerQueryRequest request. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryUnderstandingInfo` fields

| Field | Type | Description |
|---|---|---|
| `queryClassificationInfo` | `array<GoogleCloudDiscoveryengineV1betaAnswerQueryUnderstandingInfoQueryClassificationInfo>` | Query classification information. |

### `GoogleCloudDiscoveryengineV1betaAnswerQueryUnderstandingInfoQueryClassificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `positive` | boolean | Classification output. |
| `type` | string enum | Query classification type. Values: `TYPE_UNSPECIFIED`, `ADVERSARIAL_QUERY`, `NON_ANSWER_SEEKING_QUERY`, `JAIL_BREAKING_QUERY`, `NON_ANSWER_SEEKING_QUERY_V2`, `USER_DEFINED_CLASSIFICATION_QUERY`. |

### `GoogleCloudDiscoveryengineV1betaAnswerReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1betaAnswerReferenceChunkInfo | Chunk information. |
| `structuredDocumentInfo` | GoogleCloudDiscoveryengineV1betaAnswerReferenceStructuredDocumentInfo | Structured document information. |
| `unstructuredDocumentInfo` | GoogleCloudDiscoveryengineV1betaAnswerReferenceUnstructuredDocumentInfo | Unstructured document information. |

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachmentIndexes` | `array<string (int64)>` | Output only. Stores indexes of blobattachments linked to this chunk. |
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1betaAnswerReferenceChunkInfoDocumentMetadata | Document metadata. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `pageIdentifier` | string | Page identifier. |
| `structData` | `map<string, any>` | The structured JSON metadata for the document. It is populated from the struct data from the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceStructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `structData` | `map<string, any>` | Structured search data. |
| `title` | string | Output only. The title of the document. |
| `uri` | string | Output only. The URI of the document. |

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceUnstructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunkContents` | `array<GoogleCloudDiscoveryengineV1betaAnswerReferenceUnstructuredDocumentInfoChunkContent>` | List of cited chunk contents derived from document content. |
| `document` | string | Document resource name. |
| `structData` | `map<string, any>` | The structured JSON metadata for the document. It is populated from the struct data from the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1betaAnswerReferenceUnstructuredDocumentInfoChunkContent` fields

| Field | Type | Description |
|---|---|---|
| `blobAttachmentIndexes` | `array<string (int64)>` | Output only. Stores indexes of blobattachments linked to this chunk. |
| `content` | string | Chunk textual content. |
| `pageIdentifier` | string | Page identifier. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1betaAnswerStep` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GoogleCloudDiscoveryengineV1betaAnswerStepAction>` | Actions. |
| `description` | string | The description of the step. |
| `state` | string enum | The state of the step. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`. |
| `thought` | string | The thought of the step. |

### `GoogleCloudDiscoveryengineV1betaAnswerStepAction` fields

| Field | Type | Description |
|---|---|---|
| `observation` | GoogleCloudDiscoveryengineV1betaAnswerStepActionObservation | Observation. |
| `searchAction` | GoogleCloudDiscoveryengineV1betaAnswerStepActionSearchAction | Search action. |

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservation` fields

| Field | Type | Description |
|---|---|---|
| `searchResults` | `array<GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResult>` | Search results observed by the search action, it can be snippets info or chunk info, depending on the citation type set by the user. |

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | `array<GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResultChunkInfo>` | If citation_type is CHUNK_LEVEL_CITATION and chunk mode is on, populate chunk info. |
| `document` | string | Document resource name. |
| `snippetInfo` | `array<GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResultSnippetInfo>` | If citation_type is DOCUMENT_LEVEL_CITATION, populate document level snippets. |
| `structData` | `map<string, any>` | Data representation. The structured JSON data for the document. It's populated from the struct data from the Document, or the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResultChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionObservationSearchResultSnippetInfo` fields

| Field | Type | Description |
|---|---|---|
| `snippet` | string | Snippet content. |
| `snippetStatus` | string | Status of the snippet defined by the search team. |

### `GoogleCloudDiscoveryengineV1betaAnswerStepActionSearchAction` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | The query to search. |

### `GoogleCloudDiscoveryengineV1betaAssistAnswer` fields

| Field | Type | Description |
|---|---|---|
| `assistSkippedReasons` | `array<string enum>` | Reasons for not answering the assist call. Values: `ASSIST_SKIPPED_REASON_UNSPECIFIED`, `NON_ASSIST_SEEKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`. |
| `connectorDisplayNames` | `map<string, string>` | Output only. Maps an internal connector agent name (the machine identifier embedded in tool names, e.g. `custom_mcp__agent`) to the connector's human-readable display name. Populated at serving time for custom MCP / agent gateway connectors so user-facing surfaces (e.g. the tool-call chip) can show the connector name instead of its internal identifier. Empty when there are no such connectors. |
| `customerPolicyEnforcementResult` | GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResult | Optional. The field contains information about the various policy checks' results like the banned phrases or the Model Armor checks. This field is populated only if the assist call was skipped due to a policy violation. |
| `name` | string | Immutable. Identifier. Resource name of the `AssistAnswer`. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/assistAnswers/{assist_answer}` This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `replies` | `array<GoogleCloudDiscoveryengineV1betaAssistAnswerReply>` | Replies of the assistant. |
| `state` | string enum | State of the answer generation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`, `SKIPPED`, `CANCELLED`. |
| `toolDisplayNames` | `map<string, string>` | Output only. Maps a tool name (for example, `Internal-KB-Search` or `custom_mcp__agent__Internal-KB-Search`) to its human-readable display title (for example, `@Internal-KB Search`), populated from MCP tool `title` or `annotations.title` metadata so user-facing surfaces can display the tool title instead of the raw function declaration identifier. Empty when no tool display titles are present. |

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `policyResults` | `array<GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult>` | Customer policy enforcement results. Populated only if the assist call was skipped due to a policy violation. It contains results from those filters that blocked the processing of the query. |
| `verdict` | string enum | Final verdict of the customer policy enforcement. If at least one policy blocked the processing, the verdict is BLOCK. If no policy blocked the processing but at least one flagged it, the verdict is FLAG. Values: `UNSPECIFIED`, `ALLOW`, `BLOCK`. |
| `violationSource` | string enum | Output only. The source of the violation. Values: `VIOLATION_SOURCE_UNSPECIFIED`, `SYSTEM`, `PROMPT`, `ATTACHMENT`. |

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhrases` | `array<string>` | The banned phrases that were found in the query or the answer. |

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | The error returned by Model Armor if the policy enforcement failed for some reason. |
| `modelArmorViolation` | string | The Model Armor violation that was found. |

### `GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhraseEnforcementResult` | GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult | The policy enforcement result for the banned phrase policy. |
| `modelArmorEnforcementResult` | GoogleCloudDiscoveryengineV1betaAssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult | The policy enforcement result for the Model Armor policy. |

### `GoogleCloudDiscoveryengineV1betaAssistAnswerReply` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the reply was created. |
| `groundedContent` | GoogleCloudDiscoveryengineV1betaAssistantGroundedContent | Possibly grounded response text or media from the assistant. |

### `GoogleCloudDiscoveryengineV1betaAssistUserMetadata` fields

| Field | Type | Description |
|---|---|---|
| `preferredLanguageCode` | string | Optional. Preferred language to be used for answering if language detection fails. Also used as the language of error messages created by actions, regardless of language detection results. |
| `timeZone` | string | Optional. IANA time zone, e.g. Europe/Budapest. |

### `GoogleCloudDiscoveryengineV1betaAssistant` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Represents the time when this Assistant was created. |
| `customerPolicy` | GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicy | Optional. Customer policy for the assistant. |
| `defaultWebGroundingToggleOff` | boolean | Optional. This field controls the default web grounding toggle for end users if `web_grounding_type` is set to `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. By default, this field is set to false. If `web_grounding_type` is `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`, end users will have web grounding enabled by default on UI. If true, grounding toggle will be disabled by default on UI. End users can still enable web grounding in the UI if web grounding is enabled. |
| `description` | string | Optional. Description for additional information. Expected to be shown on the configuration UI, not to the users of the assistant. |
| `displayName` | string | Required. The assistant display name. It must be a UTF-8 encoded string with a length limit of 128 characters. |
| `enabledTools` | `map<string, GoogleCloudDiscoveryengineV1betaAssistantToolList>` | Optional. The enabled tools on this assistant. The keys are data connector resource names, in the format `projects/{project}/locations/{location}/collections/{collection}/dataConnector`. The values are the tools that the admin enabled on that connector. Admins can selectively enable tools on any of the connectors that they created in the project. For example: { "projects/my-project/locations/global/collections/jira1/dataConnector": { "toolInfo": \[ { "toolName": "create_jira_issue", "toolDisplayName": "Create Jira issue" }, { "toolName": "update_jira_issue", "toolDisplayName": "Update Jira issue" } \] } } |
| `generationConfig` | GoogleCloudDiscoveryengineV1betaAssistantGenerationConfig | Optional. Configuration for the generation of the assistant response. |
| `name` | string | Immutable. Resource name of the assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` It must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `updateTime` | string (google-datetime) | Output only. Represents the time when this Assistant was most recently updated. |
| `webGroundingType` | string enum | Optional. The type of web grounding to use. Values: `WEB_GROUNDING_TYPE_UNSPECIFIED`, `WEB_GROUNDING_TYPE_DISABLED`, `WEB_GROUNDING_TYPE_GOOGLE_SEARCH`, `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GoogleCloudDiscoveryengineV1betaAssistantContent` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionResult` | GoogleCloudDiscoveryengineV1betaAssistantContentCodeExecutionResult | Result of executing an ExecutableCode. |
| `executableCode` | GoogleCloudDiscoveryengineV1betaAssistantContentExecutableCode | Code generated by the model that is meant to be executed. |
| `file` | GoogleCloudDiscoveryengineV1betaAssistantContentFile | A file, e.g., an audio summary. |
| `inlineData` | GoogleCloudDiscoveryengineV1betaAssistantContentBlob | Inline binary data. |
| `role` | string | The producer of the content. Can be "model" or "user". |
| `text` | string | Inline text. |
| `thought` | boolean | Optional. Indicates if the part is thought from the model. |

### `GoogleCloudDiscoveryengineV1betaAssistantContentBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. Raw bytes. |
| `mimeType` | string | Required. The media type (MIME type) of the generated data. |

### `GoogleCloudDiscoveryengineV1betaAssistantContentCodeExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `outcome` | string enum | Required. Outcome of the code execution. Values: `OUTCOME_UNSPECIFIED`, `OUTCOME_OK`, `OUTCOME_FAILED`, `OUTCOME_DEADLINE_EXCEEDED`. |
| `output` | string | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |

### `GoogleCloudDiscoveryengineV1betaAssistantContentExecutableCode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Required. The code content. Currently only supports Python. |

### `GoogleCloudDiscoveryengineV1betaAssistantContentFile` fields

| Field | Type | Description |
|---|---|---|
| `fileId` | string | Required. The file ID. |
| `mimeType` | string | Required. The media type (MIME type) of the file. |

### `GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicy` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhrases` | `array<GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicyBannedPhrase>` | Optional. List of banned phrases. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1betaDataProtectionPolicy | Optional. Data protection policy to be used for sanitizing file uploads. |
| `modelArmorConfig` | GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicyModelArmorConfig | Optional. Model Armor configuration to be used for sanitizing user prompts and assistant responses. |

### `GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicyBannedPhrase` fields

| Field | Type | Description |
|---|---|---|
| `ignoreDiacritics` | boolean | Optional. If true, diacritical marks (e.g., accents, umlauts) are ignored when matching banned phrases. For example, "cafe" would match "café". |
| `matchType` | string enum | Optional. Match type for the banned phrase. Values: `BANNED_PHRASE_MATCH_TYPE_UNSPECIFIED`, `SIMPLE_STRING_MATCH`, `WORD_BOUNDARY_STRING_MATCH`. `BANNED_PHRASE_MATCH_TYPE_UNSPECIFIED` defaults to `SIMPLE_STRING_MATCH`. |
| `phrase` | string | Required. The raw string content to be banned. |

### `GoogleCloudDiscoveryengineV1betaAssistantCustomerPolicyModelArmorConfig` fields

| Field | Type | Description |
|---|---|---|
| `failureMode` | string enum | Optional. Defines the failure mode for Model Armor sanitization. Values: `FAILURE_MODE_UNSPECIFIED`, `FAIL_OPEN`, `FAIL_CLOSED`. |
| `responseTemplate` | string | Optional. The resource name of the Model Armor template for sanitizing assistant responses. Format: `projects/{project}/locations/{location}/templates/{template_id}` If not specified, no sanitization will be applied to the assistant response. |
| `userPromptTemplate` | string | Optional. The resource name of the Model Armor template for sanitizing user prompts. Format: `projects/{project}/locations/{location}/templates/{template_id}` If not specified, no sanitization will be applied to the user prompt. |

### `GoogleCloudDiscoveryengineV1betaAssistantGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedModelIds` | `array<string>` | Optional. The list of models that are allowed to be used for assistant. |
| `defaultLanguage` | string | The default language to use for the generation of the assistant response. Use an ISO 639-1 language code such as `en`. If not specified, the language will be automatically detected. |
| `defaultModelId` | string | Optional. The default model to use for assistant. |
| `systemInstruction` | GoogleCloudDiscoveryengineV1betaAssistantGenerationConfigSystemInstruction | System instruction, also known as the prompt preamble for LLM calls. See also https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/system-instructions |

### `GoogleCloudDiscoveryengineV1betaAssistantGenerationConfigSystemInstruction` fields

| Field | Type | Description |
|---|---|---|
| `additionalSystemInstruction` | string | Optional. Additional system instruction that will be added to the default system instruction. |

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContent` fields

| Field | Type | Description |
|---|---|---|
| `citationMetadata` | GoogleCloudDiscoveryengineV1betaCitationMetadata | Source attribution of the generated content. See also https://cloud.google.com/vertex-ai/generative-ai/docs/learn/overview#citation_check |
| `content` | GoogleCloudDiscoveryengineV1betaAssistantContent | The content. |
| `textGroundingMetadata` | GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadata | Metadata for grounding based on text sources. |

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `references` | `array<GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataReference>` | References for the grounded text. |
| `segments` | `array<GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataSegment>` | Grounding information for parts of the text. |
| `visualSegments` | `array<GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataVisualSegment>` | Grounding information for parts of the visual content. |

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkMetadata` | `map<string, any>` | Output only. Generic structured chunk metadata from upstream data source connectors. |
| `codeSnippet` | string | Chunk of code snippet from the referenced document. |
| `content` | string | Referenced text content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata | Document metadata. |

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `domain` | string | Domain name from the document URI. Note that the `uri` field may contain a URL that redirects to the actual website, in which case this will contain the domain name of the target site. |
| `language` | string enum | — Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`, `SQL`. |
| `mimeType` | string | The mime type of the document. https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `pageIdentifier` | string | Page identifier. |
| `title` | string | Title. |
| `uri` | string | URI for the document. It may contain a URL that redirects to the actual website. |

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataSegment` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the segment, exclusive. |
| `groundingScore` | number (float) | Score for the segment. |
| `referenceIndices` | `array<integer (int32)>` | References for the segment. |
| `startIndex` | string (int64) | Zero-based index indicating the start of the segment, measured in bytes of a UTF-8 string (i.e. characters encoded on multiple bytes have a length of more than one). |
| `text` | string | The text segment itself. |

### `GoogleCloudDiscoveryengineV1betaAssistantGroundedContentTextGroundingMetadataVisualSegment` fields

| Field | Type | Description |
|---|---|---|
| `contentId` | string | The content id of the visual segment. In order to display the citation of the visual element, this content_id needs to match with the `grounded_content.content_metadata.content_id` field. |
| `referenceIndices` | `array<integer (int32)>` | References for the visual segment. |

### `GoogleCloudDiscoveryengineV1betaAssistantToolInfo` fields

| Field | Type | Description |
|---|---|---|
| `toolDisplayName` | string | The display name of the tool. |
| `toolName` | string | The name of the tool as defined by DataConnectorService.QueryAvailableActions. Note: it's using `action` in the DataConnectorService apis, but they are the same as the `tool` here. |

### `GoogleCloudDiscoveryengineV1betaAssistantToolList` fields

| Field | Type | Description |
|---|---|---|
| `toolInfo` | `array<GoogleCloudDiscoveryengineV1betaAssistantToolInfo>` | The list of tools with corresponding tool information. |

### `GoogleCloudDiscoveryengineV1betaBatchCreateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaBatchCreateTargetSitesRequest` fields

| Field | Type | Description |
|---|---|---|
| `requests` | `array<GoogleCloudDiscoveryengineV1betaCreateTargetSiteRequest>` | Required. The request message specifying the resources to create. A maximum of 20 TargetSites can be created in a batch. |

### `GoogleCloudDiscoveryengineV1betaBatchCreateTargetSitesResponse` fields

| Field | Type | Description |
|---|---|---|
| `targetSites` | `array<GoogleCloudDiscoveryengineV1betaTargetSite>` | TargetSites created. |

### `GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponse` fields

| Field | Type | Description |
|---|---|---|
| `documentsMetadata` | `array<GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponseDocumentMetadata>` | The metadata of the Documents. |

### `GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponseDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `dataIngestionSource` | string | The data ingestion source of the Document. Allowed values are: \* `batch`: Data ingested via Batch API, e.g., ImportDocuments. \* `streaming` Data ingested via Streaming API, e.g., FHIR streaming. |
| `lastRefreshedTime` | string (google-datetime) | The timestamp of the last time the Document was last indexed. |
| `matcherValue` | GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue | The value of the matcher that was used to match the Document. |
| `state` | string enum | The state of the document. Values: `STATE_UNSPECIFIED`, `INDEXED`, `NOT_IN_TARGET_SITE`, `NOT_IN_INDEX`. |

### `GoogleCloudDiscoveryengineV1betaBatchGetDocumentsMetadataResponseDocumentMetadataMatcherValue` fields

| Field | Type | Description |
|---|---|---|
| `fhirResource` | string | Format: projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}/fhir/{resource_type}/{fhir_resource_id} |
| `uri` | string | If match by URI, the URI of the Document. |

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `failureCount` | string (int64) | Count of user licenses that failed to be updated. |
| `successCount` | string (int64) | Count of user licenses successfully updated. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesRequest` fields

| Field | Type | Description |
|---|---|---|
| `deleteUnassignedUserLicenses` | boolean | Optional. If true, if user licenses removed associated license config, the user license will be deleted. By default which is false, the user license will be updated to unassigned state. |
| `inlineSource` | GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesRequestInlineSource | The inline source for the input content for license assignment. |

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesRequestInlineSource` fields

| Field | Type | Description |
|---|---|---|
| `updateMask` | string (google-fieldmask) | Optional. The list of fields to update. |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1betaUserLicense>` | Required. A list of user licenses to update. Each user license must have a valid UserLicense.user_principal. |

### `GoogleCloudDiscoveryengineV1betaBatchUpdateUserLicensesResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the request. |
| `userLicenses` | `array<GoogleCloudDiscoveryengineV1betaUserLicense>` | UserLicenses successfully updated. |

### `GoogleCloudDiscoveryengineV1betaBigQuerySource` fields

| Field | Type | Description |
|---|---|---|
| `dataSchema` | string | The schema to use when parsing the data from the source. Supported values for user event imports: \* `user_event` (default): One UserEvent per row. Supported values for document imports: \* `document` (default): One Document format per row. Each document must have a valid Document.id and one of Document.json_data or Document.struct_data. \* `custom`: One custom data per row in arbitrary format that conforms to the defined Schema of the data store. This can only be used by the GENERIC Data Store vertical. |
| `datasetId` | string | Required. The BigQuery data set to copy the data from with a length limit of 1,024 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the BigQuery export to a specific Cloud Storage directory. |
| `partitionDate` | GoogleTypeDate | BigQuery time partitioned table's \_PARTITIONDATE in YYYY-MM-DD format. |
| `projectId` | string | The project ID or the project number that contains the BigQuery source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The BigQuery table to copy the data from with a length limit of 1,024 characters. |

### `GoogleCloudDiscoveryengineV1betaBigtableOptions` fields

| Field | Type | Description |
|---|---|---|
| `families` | `map<string, GoogleCloudDiscoveryengineV1betaBigtableOptionsBigtableColumnFamily>` | The mapping from family names to an object that contains column families level information for the given column family. If a family is not present in this map it will be ignored. |
| `keyFieldName` | string | The field name used for saving row key value in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). |

### `GoogleCloudDiscoveryengineV1betaBigtableOptionsBigtableColumn` fields

| Field | Type | Description |
|---|---|---|
| `encoding` | string enum | The encoding mode of the values when the type is not `STRING`. Acceptable encoding values are: \* `TEXT`: indicates values are alphanumeric text strings. \* `BINARY`: indicates values are encoded using `HBase Bytes.toBytes` family of functions. This can be overridden for a specific column by listing that column in `columns` and specifying an encoding for it. Values: `ENCODING_UNSPECIFIED`, `TEXT`, `BINARY`. |
| `fieldName` | string | The field name to use for this column in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). If not set, it is parsed from the qualifier bytes with best effort. However, due to different naming patterns, field name collisions could happen, where parsing behavior is undefined. |
| `qualifier` | string (byte) | Required. Qualifier of the column. If it cannot be decoded with utf-8, use a base-64 encoded string instead. |
| `type` | string enum | The type of values in this column family. The values are expected to be encoded using `HBase Bytes.toBytes` function when the encoding value is set to `BINARY`. Values: `TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `INTEGER`, `VAR_INTEGER`, `BIG_NUMERIC`, `BOOLEAN`, `JSON`. |

### `GoogleCloudDiscoveryengineV1betaBigtableOptionsBigtableColumnFamily` fields

| Field | Type | Description |
|---|---|---|
| `columns` | `array<GoogleCloudDiscoveryengineV1betaBigtableOptionsBigtableColumn>` | The list of objects that contains column level information for each column. If a column is not present in this list it will be ignored. |
| `encoding` | string enum | The encoding mode of the values when the type is not STRING. Acceptable encoding values are: \* `TEXT`: indicates values are alphanumeric text strings. \* `BINARY`: indicates values are encoded using `HBase Bytes.toBytes` family of functions. This can be overridden for a specific column by listing that column in `columns` and specifying an encoding for it. Values: `ENCODING_UNSPECIFIED`, `TEXT`, `BINARY`. |
| `fieldName` | string | The field name to use for this column family in the document. The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes). If not set, it is parsed from the family name with best effort. However, due to different naming patterns, field name collisions could happen, where parsing behavior is undefined. |
| `type` | string enum | The type of values in this column family. The values are expected to be encoded using `HBase Bytes.toBytes` function when the encoding value is set to `BINARY`. Values: `TYPE_UNSPECIFIED`, `STRING`, `NUMBER`, `INTEGER`, `VAR_INTEGER`, `BIG_NUMERIC`, `BOOLEAN`, `JSON`. |

### `GoogleCloudDiscoveryengineV1betaBigtableSource` fields

| Field | Type | Description |
|---|---|---|
| `bigtableOptions` | GoogleCloudDiscoveryengineV1betaBigtableOptions | Required. Bigtable options that contains information needed when parsing data into typed structures. For example, column type annotations. |
| `instanceId` | string | Required. The instance ID of the Cloud Bigtable that needs to be imported. |
| `projectId` | string | The project ID that contains the Bigtable source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The table ID of the Cloud Bigtable that needs to be imported. |

### `GoogleCloudDiscoveryengineV1betaCheckGroundingRequest` fields

| Field | Type | Description |
|---|---|---|
| `answerCandidate` | string | Answer candidate to check. It can have a maximum length of 4096 tokens. |
| `facts` | `array<GoogleCloudDiscoveryengineV1betaGroundingFact>` | List of facts for the grounding check. We support up to 200 facts. |
| `groundingSpec` | GoogleCloudDiscoveryengineV1betaCheckGroundingSpec | Configuration of the grounding check. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |

### `GoogleCloudDiscoveryengineV1betaCheckGroundingResponse` fields

| Field | Type | Description |
|---|---|---|
| `citedChunks` | `array<GoogleCloudDiscoveryengineV1betaFactChunk>` | List of facts cited across all claims in the answer candidate. These are derived from the facts supplied in the request. |
| `citedFacts` | `array<GoogleCloudDiscoveryengineV1betaCheckGroundingResponseCheckGroundingFactChunk>` | List of facts cited across all claims in the answer candidate. These are derived from the facts supplied in the request. |
| `claims` | `array<GoogleCloudDiscoveryengineV1betaCheckGroundingResponseClaim>` | Claim texts and citation info across all claims in the answer candidate. |
| `supportScore` | number (float) | The support score for the input answer candidate. Higher the score, higher is the fraction of claims that are supported by the provided facts. This is always set when a response is returned. |

### `GoogleCloudDiscoveryengineV1betaCheckGroundingResponseCheckGroundingFactChunk` fields

| Field | Type | Description |
|---|---|---|
| `chunkText` | string | Text content of the fact chunk. Can be at most 10K characters long. |

### `GoogleCloudDiscoveryengineV1betaCheckGroundingResponseClaim` fields

| Field | Type | Description |
|---|---|---|
| `citationIndices` | `array<integer (int32)>` | A list of indices (into 'cited_chunks') specifying the citations associated with the claim. For instance \[1,3,4\] means that cited_chunks\[1\], cited_chunks\[3\], cited_chunks\[4\] are the facts cited supporting for the claim. A citation to a fact indicates that the claim is supported by the fact. |
| `claimText` | string | Text for the claim in the answer candidate. Always provided regardless of whether citations or anti-citations are found. |
| `endPos` | integer (int32) | Position indicating the end of the claim in the answer candidate, exclusive, in bytes. Note that this is not measured in characters and, therefore, must be rendered as such. For example, if the claim text contains non-ASCII characters, the start and end positions vary when measured in characters (programming-language-dependent) and when measured in bytes (programming-language-independent). |
| `groundingCheckRequired` | boolean | Indicates that this claim required grounding check. When the system decided this claim doesn't require attribution/grounding check, this field will be set to false. In that case, no grounding check was done for the claim and therefore citation_indices should not be returned. |
| `score` | number (double) | Confidence score for the claim in the answer candidate, in the range of \[0, 1\]. This is set only when `CheckGroundingRequest.grounding_spec.enable_claim_level_score` is true. |
| `startPos` | integer (int32) | Position indicating the start of the claim in the answer candidate, measured in bytes. Note that this is not measured in characters and, therefore, must be rendered in the user interface keeping in mind that some characters may take more than one byte. For example, if the claim text contains non-ASCII characters, the start and end positions vary when measured in characters (programming-language-dependent) and when measured in bytes (programming-language-independent). |

### `GoogleCloudDiscoveryengineV1betaCheckGroundingSpec` fields

| Field | Type | Description |
|---|---|---|
| `citationThreshold` | number (double) | The threshold (in \[0,1\]) used for determining whether a fact must be cited for a claim in the answer candidate. Choosing a higher threshold will lead to fewer but very strong citations, while choosing a lower threshold may lead to more but somewhat weaker citations. If unset, the threshold will default to 0.6. |
| `enableClaimLevelScore` | boolean | The control flag that enables claim-level grounding score in the response. |

### `GoogleCloudDiscoveryengineV1betaChunk` fields

| Field | Type | Description |
|---|---|---|
| `annotationContents` | `array<string>` | Output only. Annotation contents if the current chunk contains annotations. |
| `annotationMetadata` | `array<GoogleCloudDiscoveryengineV1betaChunkAnnotationMetadata>` | Output only. The annotation metadata includes structured content in the current chunk. |
| `chunkMetadata` | GoogleCloudDiscoveryengineV1betaChunkChunkMetadata | Output only. Metadata of the current chunk. |
| `content` | string | Content is a string from a document (parsed content). |
| `dataUrls` | `array<string>` | Output only. Image Data URLs if the current chunk contains images. Data URLs are composed of four parts: a prefix (data:), a MIME type indicating the type of data, an optional base64 token if non-textual, and the data itself: `data:[<mediatype>][;base64],<data>` (format restored from the source proto; see Notes) |
| `derivedStructData` | `map<string, any>` | Output only. This field is OUTPUT_ONLY. It contains derived data that are not in the original input document. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1betaChunkDocumentMetadata | Metadata of the document from the current chunk. |
| `id` | string | Unique chunk ID of the current chunk. |
| `name` | string | The full resource name of the chunk. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}/chunks/{chunk_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `pageSpan` | GoogleCloudDiscoveryengineV1betaChunkPageSpan | Page span of the chunk. |
| `relevanceScore` | number (double) | Output only. Represents the relevance score based on similarity. Higher score indicates higher chunk relevance. The score is in range \[-1.0, 1.0\]. Only populated on SearchResponse. |

### `GoogleCloudDiscoveryengineV1betaChunkAnnotationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `imageId` | string | Output only. Image id is provided if the structured content is based on an image. |
| `structuredContent` | GoogleCloudDiscoveryengineV1betaChunkStructuredContent | Output only. The structured content information. |

### `GoogleCloudDiscoveryengineV1betaChunkChunkMetadata` fields

| Field | Type | Description |
|---|---|---|
| `nextChunks` | `array<GoogleCloudDiscoveryengineV1betaChunk>` | The next chunks of the current chunk. The number is controlled by SearchRequest.ContentSearchSpec.ChunkSpec.num_next_chunks. This field is only populated on SearchService.Search API. |
| `previousChunks` | `array<GoogleCloudDiscoveryengineV1betaChunk>` | The previous chunks of the current chunk. The number is controlled by SearchRequest.ContentSearchSpec.ChunkSpec.num_previous_chunks. This field is only populated on SearchService.Search API. |

### `GoogleCloudDiscoveryengineV1betaChunkDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string | The mime type of the document. https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `structData` | `map<string, any>` | Data representation. The structured JSON data for the document. It should conform to the registered Schema or an `INVALID_ARGUMENT` error is thrown. |
| `title` | string | Title of the document. |
| `uri` | string | Uri of the document. |

### `GoogleCloudDiscoveryengineV1betaChunkPageSpan` fields

| Field | Type | Description |
|---|---|---|
| `pageEnd` | integer (int32) | The end page of the chunk. |
| `pageStart` | integer (int32) | The start page of the chunk. |

### `GoogleCloudDiscoveryengineV1betaChunkStructuredContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Output only. The content of the structured content. |
| `structureType` | string enum | Output only. The structure type of the structured content. Values: `STRUCTURE_TYPE_UNSPECIFIED`, `SHAREHOLDER_STRUCTURE`, `SIGNATURE_STRUCTURE`, `CHECKBOX_STRUCTURE`. |

### `GoogleCloudDiscoveryengineV1betaCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | integer (int32) | Output only. End index into the content. |
| `license` | string | Output only. License of the attribution. |
| `publicationDate` | GoogleTypeDate | Output only. Publication date of the attribution. |
| `startIndex` | integer (int32) | Output only. Start index into the content. |
| `title` | string | Output only. Title of the attribution. |
| `uri` | string | Output only. Url reference of the attribution. |

### `GoogleCloudDiscoveryengineV1betaCitationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `citations` | `array<GoogleCloudDiscoveryengineV1betaCitation>` | Output only. List of citations. |

### `GoogleCloudDiscoveryengineV1betaCloudSqlSource` fields

| Field | Type | Description |
|---|---|---|
| `databaseId` | string | Required. The Cloud SQL database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the Cloud SQL export to a specific Cloud Storage directory. Ensure that the Cloud SQL service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `instanceId` | string | Required. The Cloud SQL instance to copy the data from with a length limit of 256 characters. |
| `offload` | boolean | Option for serverless export. Enabling this option will incur additional cost. More info can be found here (https://cloud.google.com/sql/pricing#serverless). |
| `projectId` | string | The project ID that contains the Cloud SQL source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The Cloud SQL table to copy the data from with a length limit of 256 characters. |

### `GoogleCloudDiscoveryengineV1betaCmekConfig` fields

| Field | Type | Description |
|---|---|---|
| `isDefault` | boolean | Output only. The default CmekConfig for the Customer. |
| `kmsKey` | string | Required. KMS key resource name which will be used to encrypt resources `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{keyId}`. |
| `kmsKeyVersion` | string | Output only. KMS key version resource name which will be used to encrypt resources `/cryptoKeyVersions/{keyVersion}`. |
| `lastRotationTimestampMicros` | string (int64) | Output only. The timestamp of the last key rotation. |
| `name` | string | Required. The name of the CmekConfig of the form `projects/{project}/locations/{location}/cmekConfig` or `projects/{project}/locations/{location}/cmekConfigs/{cmek_config}`. |
| `notebooklmState` | string enum | Output only. Whether the NotebookLM Corpus is ready to be used. Values: `NOTEBOOK_LM_STATE_UNSPECIFIED`, `NOTEBOOK_LM_NOT_READY`, `NOTEBOOK_LM_READY`, `NOTEBOOK_LM_NOT_ENABLED`. |
| `singleRegionKeys` | `array<GoogleCloudDiscoveryengineV1betaSingleRegionKey>` | Optional. Single-regional CMEKs that are required for some VAIS features. |
| `state` | string enum | Output only. The states of the CmekConfig. Values: `STATE_UNSPECIFIED`, `CREATING`, `ACTIVE`, `KEY_ISSUE`, `DELETING`, `DELETE_FAILED`, `UNUSABLE`, `ACTIVE_ROTATING`, `DELETED`, `EXPIRED`. |

### `GoogleCloudDiscoveryengineV1betaCompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `querySuggestions` | `array<GoogleCloudDiscoveryengineV1betaCompleteQueryResponseQuerySuggestion>` | Results of the matched query suggestions. The result list is ordered and the first result is a top suggestion. |
| `tailMatchTriggered` | boolean | True if the returned suggestions are all tail suggestions. For tail matching to be triggered, include_tail_suggestions in the request must be true and there must be no suggestions that match the full query. |

### `GoogleCloudDiscoveryengineV1betaCompleteQueryResponseQuerySuggestion` fields

| Field | Type | Description |
|---|---|---|
| `completableFieldPaths` | `array<string>` | The unique document field paths that serve as the source of this suggestion if it was generated from completable fields. This field is only populated for the document-completable model. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1betaCompletionInfo` fields

| Field | Type | Description |
|---|---|---|
| `selectedPosition` | integer (int32) | End user selected CompleteQueryResponse.QuerySuggestion.suggestion position, starting from 0. |
| `selectedSuggestion` | string | Optional. End user selected CompleteQueryResponse.QuerySuggestion.suggestion. |

### `GoogleCloudDiscoveryengineV1betaCompletionSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `alternativePhrases` | `array<string>` | Alternative matching phrases for this suggestion. |
| `frequency` | string (int64) | Frequency of this suggestion. Will be used to rank suggestions when score is not available. |
| `globalScore` | number (double) | Global score of this suggestion. Control how this suggestion would be scored / ranked. |
| `groupId` | string | If two suggestions have the same groupId, they will not be returned together. Instead the one ranked higher will be returned. This can be used to deduplicate semantically identical suggestions. |
| `groupScore` | number (double) | The score of this suggestion within its group. |
| `languageCode` | string | BCP-47 language code of this suggestion. |
| `suggestion` | string | Required. The suggestion text. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Replaced links: the Discovery descriptions of these fields link Cloud Retail API guides (https://cloud.google.com/retail/docs/boosting#boost and https://cloud.google.com/retail/docs/filter-and-order), which describe the Retail API (Vertex AI Search for commerce); this page points to the Agent Search guides of this skill instead. Check the boost, order and filter syntax there before you build a request.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Corrected from the Discovery document: the `outputSchema` description links `https://spec.openapis.org/oas/v3.0.3.html/` with a trailing slash; this page links `https://spec.openapis.org/oas/v3.0.3.html`, as the `parameterSchema` description does.
- Added to the Discovery description: the `asynchronousMode` description says "Streaming Answer API will be supported." in the future tense; the v1, v1beta and v1alpha Discovery documents define `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer`, which takes the same `AnswerQueryRequest`, so use it to stream answers instead of the deprecated asynchronous mode. The client changes: instead of receiving an answer or session name and polling `GetAnswer` / `GetSession`, it reads a stream of `AnswerQueryResponse` messages; and the streaming answer guide (`references/answers-summaries/stream-answer.md`) says "Only Gemini models can be used with the streaming answer method.".
- Corrected from the Discovery document: the Bigtable field name descriptions (`keyFieldName`, and `fieldName` of a column and of a column family) give the pattern as `a-zA-Z0-9*`, with the bracketed parts dropped; google/cloud/discoveryengine/v1/import_config.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/import_config.proto) reads `[a-zA-Z0-9][a-zA-Z0-9-_]*`: a letter or digit, then letters, digits, `-` or `_`.
- Corrected from the Discovery document: the `Chunk.dataUrls` descriptions end with "data:,", with the bracketed parts dropped; google/cloud/discoveryengine/v1/chunk.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/chunk.proto) reads `data:[<mediatype>][;base64],<data>`, for an image for example `data:image/png;base64,` followed by the base64 data.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1betaAnswerQueryRequest.asynchronousMode` (v1beta) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1betaAnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo.extractiveAnswers` (v1beta) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: This field is deprecated and will have no effect on the Answer generation." "Please use document_contexts and extractive_segments fields." REST JSON field name of the replacement (a separate field with its own type; see its row): `documentContexts` (`document_contexts` in the description), `extractiveSegments` (`extractive_segments` in the description).
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
