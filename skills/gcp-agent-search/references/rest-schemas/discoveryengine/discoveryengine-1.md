---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 1/13)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `A2aV1APIKeySecurityScheme`

- Version: v1

### `A2aV1AgentCapabilities`

- Defines the A2A feature set supported by the agent
- Version: v1

### `A2aV1AgentCard`

- AgentCard conveys key information: - Overall details (version, name, description, uses) - Skills; a set of actions/solutions the agent can perform - Default modalities/content types supported by the agent. - Authentication requirements Next ID: 19
- Version: v1

### `A2aV1AgentCardSignature`

- AgentCardSignature represents a JWS signature of an AgentCard. This follows the JSON format of an RFC 7515 JSON Web Signature (JWS).
- Version: v1

### `A2aV1AgentExtension`

- A declaration of an extension supported by an Agent.
- Version: v1

### `A2aV1AgentInterface`

- Defines additional transport information for the agent.
- Version: v1

### `A2aV1AgentProvider`

- Represents information about the service provider of an agent.
- Version: v1

### `A2aV1AgentSkill`

- AgentSkill represents a unit of action/solution that the agent can perform. One can think of this as a type of highly reliable solution that an agent can be tasked to provide. Agents have the autonomy to choose how and when to use specific skills, but clients should have confidence that if the skill is defined that unit of action can be reliably performed.
- Version: v1

### `A2aV1Artifact`

- Artifacts are the container for task completed results. These are similar to Messages but are intended to be the product of a task, as opposed to point-to-point communication.
- Version: v1

### `A2aV1AuthenticationInfo`

- Defines authentication details, used for push notifications.
- Version: v1

### `A2aV1AuthorizationCodeOAuthFlow`

- Version: v1

### `A2aV1CancelTaskRequest`

- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `A2aV1ClientCredentialsOAuthFlow`

- Version: v1

### `A2aV1DataPart`

- DataPart represents a structured blob. This is most commonly a JSON payload.
- Version: v1

### `A2aV1FilePart`

- FilePart represents the different ways files can be provided. If files are small, directly feeding the bytes is supported via file_with_bytes. If the file is large, the agent should read the content as appropriate directly from the file_with_uri source.
- Version: v1

### `A2aV1HTTPAuthSecurityScheme`

- Version: v1

### `A2aV1ImplicitOAuthFlow`

- Version: v1

### `A2aV1ListTaskPushNotificationConfigResponse`

- Version: v1

### `A2aV1Message`

- Message is one unit of communication between client and server. It is associated with a context and optionally a task. Since the server is responsible for the context definition, it must always provide a context_id in its messages. The client can optionally provide the context_id if it knows the context to associate the message to. Similarly for task_id, except the server decides if a task is created and whether to include the task_id.
- Version: v1

### `A2aV1MutualTlsSecurityScheme`

- Version: v1

### `A2aV1OAuth2SecurityScheme`

- Version: v1

### `A2aV1OAuthFlows`

- Version: v1

### `A2aV1OpenIdConnectSecurityScheme`

- Version: v1

### `A2aV1Part`

- Part represents a container for a section of communication content. Parts can be purely textual, some sort of file (image, video, etc) or a structured data blob (i.e. JSON).
- Version: v1

### `A2aV1PasswordOAuthFlow`

- Version: v1

### `A2aV1PushNotificationConfig`

- Configuration for setting up push notifications for task updates.
- Version: v1

### `A2aV1Security`

- Version: v1

### `A2aV1SecurityScheme`

- Version: v1

### `A2aV1SendMessageConfiguration`

- Configuration of a send message request.
- Version: v1

### `A2aV1SendMessageRequest`

- /////////// Request Messages ///////////
- Version: v1

### `A2aV1SendMessageResponse`

- ////// Response Messages ///////////
- Version: v1

### `A2aV1StreamResponse`

- The stream response for a message. The stream should be one of the following sequences: If the response is a message, the stream should contain one, and only one, message and then close If the response is a task lifecycle, the first response should be a Task object followed by zero or more TaskStatusUpdateEvents and TaskArtifactUpdateEvents. The stream should complete when the Task if in an interrupted or terminal state. A stream that ends before these conditions are met are
- Version: v1

### `A2aV1StringList`

- protolint:disable REPEATED_FIELD_NAMES_PLURALIZED
- Version: v1

### `A2aV1Task`

- Task is the core unit of action for A2A. It has a current status and when results are created for the task they are stored in the artifact. If there are multiple turns for a task, these are stored in history.
- Version: v1

### `A2aV1TaskArtifactUpdateEvent`

- TaskArtifactUpdateEvent represents a task delta where an artifact has been generated.
- Version: v1

### `A2aV1TaskPushNotificationConfig`

- Version: v1

### `A2aV1TaskStatus`

- A container for the status of a task
- Version: v1

### `A2aV1TaskStatusUpdateEvent`

- TaskStatusUpdateEvent is a delta even on a task indicating that a task has changed.
- Version: v1

### `ApiservingMcpMcpToolVisibility`

- Profile describing the visibility restriction of an MCP tool. Key: "google.com/tool.profiles/visibility.restriction"
- Version: v1 (same fields in v1beta, v1alpha)

### `ApiservingMcpMcpToolVisibilityFieldVisibility`

- Visibility rules for individual tool parameters (fields). This allows producers to hide specific fields in tools/list and tools/call.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiDistribution`

- `Distribution` contains summary statistics for a population of values. It optionally contains a histogram representing the distribution of those values across a set of buckets. The summary statistics are the count, mean, sum of the squared deviation from the mean, the minimum, and the maximum of the set of population of values. The histogram is based on a sequence of buckets and gives a count of values that fall into each bucket. The boundaries of the buckets are given either explicitly or by formulas for buckets of fixed or exponentially increasing widths. Although it is not forbidden, it is generally a bad idea to include non-finite values (infinities or NaNs) in the population of values, as this will render the `mean` and `sum_of_squared_deviation` fields meaningless.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiDistributionBucketOptions`

- `BucketOptions` describes the bucket boundaries used to create a histogram for the distribution. The buckets can be in a linear sequence, an exponential sequence, or each bucket can be specified explicitly. `BucketOptions` does not include the number of values in each bucket. A bucket has an inclusive lower bound and exclusive upper bound for the values that are counted for that bucket. The upper bound of a bucket must be strictly greater than the lower bound. The sequence of N buckets for a distribution consists of an underflow bucket (number 0), zero or more finite buckets (number 1 through N - 2) and an overflow bucket (number N - 1). The buckets are contiguous: the lower bound of bucket i (i > 0) is the same as the upper bound of bucket i - 1. The buckets span the whole range of finite values: lower bound of the underflow bucket is -infinity and the upper bound of the overflow bucket is +infinity. The finite buckets are so-called because both bounds are finite.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiDistributionBucketOptionsExplicit`

- Specifies a set of buckets with arbitrary widths. There are `size(bounds) + 1` (= N) buckets. Bucket `i` has the following boundaries: Upper bound (0 <= i < N-1): bounds\[i\] Lower bound (1 <= i < N); bounds\[i - 1\] The `bounds` field must contain at least one element. If `bounds` has only one element, then there are no finite buckets, and that single element is the common boundary of the overflow and underflow buckets.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiDistributionBucketOptionsExponential`

- Specifies an exponential sequence of buckets that have a width that is proportional to the value of the lower bound. Each bucket represents a constant relative uncertainty on a specific value in the bucket. There are `num_finite_buckets + 2` (= N) buckets. Bucket `i` has the following boundaries: Upper bound (0 <= i < N-1): scale \* (growth_factor ^ i). Lower bound (1 <= i < N): scale \* (growth_factor ^ (i - 1)).
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiDistributionBucketOptionsLinear`

- Specifies a linear sequence of buckets that all have the same width (except overflow and underflow). Each bucket represents a constant absolute uncertainty on the specific value in the bucket. There are `num_finite_buckets + 2` (= N) buckets. Bucket `i` has the following boundaries: Upper bound (0 <= i < N-1): offset + (width \* i). Lower bound (1 <= i < N): offset + (width \* (i - 1)).
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiDistributionExemplar`

- Exemplars are example points that may be used to annotate aggregated distribution values. They are metadata that gives information about a particular value added to a Distribution bucket, such as a trace ID that was active when a value was added. They may contain further information, such as a example values and timestamps, origin, etc.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiDistributionRange`

- The range of the population values.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiHttpBody`

- Message that represents an arbitrary HTTP body. It should only be used for payload formats that can't be represented as JSON, such as raw binary or an HTML page. This message can be used both in streaming and non-streaming API methods in the request as well as the response. It can be used as a top-level request field, which is convenient if one wants to extract parameters from either the URL or HTTP template into the request fields and also want access to the raw HTTP body. Example: message GetResourceRequest { // A unique request id. string request_id = 1; // The raw HTTP body is bound to this field. google.api.HttpBody http_body = 2; } service ResourceService { rpc GetResource(GetResourceRequest) returns (google.api.HttpBody); rpc UpdateResource(google.api.HttpBody) returns (google.protobuf.Empty); } Example with streaming methods: service CaldavService { rpc GetCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); rpc UpdateCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); } Use of this type only changes how the request and response bodies are handled, all other features will continue to work unchanged.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiMetric`

- A specific metric, identified by specifying values for all of the labels of a `MetricDescriptor`.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiMonitoredResource`

- An object representing a resource that can be used for monitoring, logging, billing, or other purposes. Examples include virtual machine instances, databases, and storage devices such as disks. The `type` field identifies a MonitoredResourceDescriptor object that describes the resource's schema. Information in the `labels` field identifies the actual resource and its attributes according to the schema. For example, a particular Compute Engine VM instance could be represented by the following object, because the MonitoredResourceDescriptor for `"gce_instance"` has labels `"project_id"`, `"instance_id"` and `"zone"`: { "type": "gce_instance", "labels": { "project_id": "my-project", "instance_id": "12345678901234", "zone": "us-central1-a" }}
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleApiMonitoredResourceMetadata`

- Auxiliary metadata for a MonitoredResource object. MonitoredResource objects contain the minimum set of information to uniquely identify a monitored resource instance. There is some other useful auxiliary metadata. Monitoring and Logging use an ingestion pipeline to extract metadata for cloud resources of all types, and store the metadata in this message.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineLoggingConnectorRunErrorContext`

- The error payload that is populated on LRO sync APIs, including the following: \* `google.cloud.discoveryengine.v1main.DataConnectorService.SetUpDataConnector` \* `google.cloud.discoveryengine.v1main.DataConnectorService.StartConnectorRun`
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineLoggingErrorContext`

- A description of the context in which an error occurred.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineLoggingErrorLog`

- An error log which is reported to the Error Reporting system.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineLoggingHttpRequestContext`

- HTTP request data that is related to a reported error.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineLoggingImportErrorContext`

- The error payload that is populated on LRO import APIs, including the following: \* `google.cloud.discoveryengine.v1alpha.DocumentService.ImportDocuments` \* `google.cloud.discoveryengine.v1alpha.UserEventService.ImportUserEvents`
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineLoggingServiceContext`

- Describes a running service that sends errors.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineLoggingSourceLocation`

- Indicates a location in the source code of the service for which errors are reported.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AclConfig`

- Access Control Configuration.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ActionConfig`

- Informations to support actions on the connector.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1ActionConfigScopeList`

- Stores a list of scopes.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequest`

- Request message for CompletionService.AdvancedCompleteQuery method. .
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestBoostSpec`

- Specification to boost suggestions based on the condition of the suggestion.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestBoostSpecConditionBoostSpec`

- Boost applies to suggestions which match a condition.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestSuggestionTypeSpec`

- Specification of each suggestion type.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponse`

- Response message for CompletionService.AdvancedCompleteQuery method.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseContentSuggestion`

- Suggestions as content.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponsePersonSuggestion`

- Suggestions as people.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseQuerySuggestion`

- Suggestions as search queries.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseRecentSearchSuggestion`

- Suggestions from recent search history.
- Version: v1

### `GoogleCloudDiscoveryengineV1AdvancedSiteSearchConfig`

- Configuration data for advance site search.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AgentGatewaySetting`

- Agent Gateway setting, which may be attached to Gemini Enterprise resources for egress control of Gemini Enterprise agents to agents and tools outside of Gemini Enterprise.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AgentGatewaySettingAgentGatewayReference`

- Reference to an Agent Gateway resource.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AlertPolicyConfig`

- The connector level alert config.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AlertPolicyConfigAlertEnrollment`

- The alert enrollment status.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AlloyDbSource`

- AlloyDB source import data from.
- Version: v1

### `GoogleCloudDiscoveryengineV1Answer`

- Defines an answer.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerCitation`

- Citation info for a segment.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerCitationSource`

- Citation source.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerGenerationSpec`

- The specification for answer generation.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AnswerGenerationSpecUserDefinedClassifierSpec`

- The specification for user defined classifier.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AnswerGroundingSupport`

- Grounding support for a claim in `answer_text`.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequest`

- Request message for ConversationalSearchService.AnswerQuery method.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpec`

- Answer generation specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpecModelSpec`

- Answer Generation Model specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpecPromptSpec`

- Answer generation prompt specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpec`

- End user specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaData`

- End user metadata.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo`

- Chunk information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestGroundingSpec`

- Grounding specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpec`

- Query understanding specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec`

- Query classification specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec`

- Query rephraser specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec`

- Query Rephraser Model specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestRelatedQuestionsSpec`

- Related questions specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSafetySpec`

- Safety specification. There are two use cases: 1. when only safety_spec.enable is set, the BLOCK_LOW_AND_ABOVE threshold will be applied for all categories. 2. when safety_spec.enable is set and some safety_settings are set, only specified safety_settings are applied.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSafetySpecSafetySetting`

- Safety settings.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpec`

- Search specification.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchParams`

- Search parameters.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultList`

- Search result list.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResult`

- Search result.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo`

- Chunk information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata`

- Document metadata contains the information of the document of the current chunk.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo`

- Unstructured document information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext`

- Document context.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer`

- Extractive answer. Guide (https://cloud.google.com/generative-ai-app-builder/docs/snippets#get-answers)
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment`

- Extractive segment. Guide (https://cloud.google.com/generative-ai-app-builder/docs/snippets#extractive-segments) Answer generation will only use it if document_contexts is empty. This is supposed to be shorter snippets.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryResponse`

- Response message for ConversationalSearchService.AnswerQuery method.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryUnderstandingInfo`

- Query understanding information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerQueryUnderstandingInfoQueryClassificationInfo`

- Query classification information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerReference`

- Reference.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerReferenceChunkInfo`

- Chunk information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerReferenceChunkInfoDocumentMetadata`

- Document metadata.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerReferenceStructuredDocumentInfo`

- Structured search information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerReferenceUnstructuredDocumentInfo`

- Unstructured document information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerReferenceUnstructuredDocumentInfoChunkContent`

- Chunk content.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerStep`

- Step information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerStepAction`

- Action.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservation`

- Observation.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResult`

- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResultChunkInfo`

- Chunk information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResultSnippetInfo`

- Snippet information.
- Version: v1

### `GoogleCloudDiscoveryengineV1AnswerStepActionSearchAction`

- Search action.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistAnswer`

- AssistAnswer resource, main part of AssistResponse.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResult`

- Customer policy enforcement results. Contains the results of the various policy checks, like the banned phrases or the Model Armor checks.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult`

- Customer policy enforcement result for the banned phrase policy.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult`

- Customer policy enforcement result for the Model Armor policy.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult`

- Customer policy enforcement result for a single policy type.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistAnswerReply`

- One part of the multi-part response of the assist call.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistUserMetadata`

- User metadata of the request.
- Version: v1

### `GoogleCloudDiscoveryengineV1Assistant`

- Discovery Engine Assistant resource.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AssistantContent`

- Multi-modal content.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantContentBlob`

- Inline blob.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantContentCodeExecutionResult`

- Result of executing ExecutableCode.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantContentExecutableCode`

- Code generated by the model that is meant to be executed by the model.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantContentFile`

- A file, e.g., an audio summary.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantCustomerPolicy`

- Customer-defined policy for the assistant.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AssistantCustomerPolicyBannedPhrase`

- Definition of a customer-defined banned phrase. A banned phrase is not allowed to appear in the user query or the LLM response, or else the answer will be refused.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AssistantCustomerPolicyModelArmorConfig`

- Configuration for customer defined Model Armor templates to be used for sanitizing user prompts and assistant responses.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AssistantGenerationConfig`

- Configuration for the generation of the assistant response.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AssistantGenerationConfigSystemInstruction`

- System instruction, also known as the prompt preamble for LLM calls.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1AssistantGroundedContent`

- A piece of content and possibly its grounding information. Not all content needs grounding. Phrases like "Of course, I will gladly search it for you." do not need grounding.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadata`

- Grounding details for text sources.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataReference`

- Referenced content and related document metadata.
- Version: v1

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata`

- Document metadata.
- Version: v1

### Shape of `A2aV1APIKeySecurityScheme`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "description": "string",
  "location": "string",
  "name": "string"
}
```

### Example `A2aV1APIKeySecurityScheme` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A string field whose description lists its valid values takes the first value listed.

```json
{
  "description": "",
  "location": "query",
  "name": ""
}
```

## Options / Props

### `A2aV1APIKeySecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of this security scheme. |
| `location` | string | Location of the API key, valid values are "query", "header", or "cookie" |
| `name` | string | Name of the header, query or cookie parameter to be used. |

### `A2aV1AgentCapabilities` fields

| Field | Type | Description |
|---|---|---|
| `extensions` | `array<A2aV1AgentExtension>` | Extensions supported by this agent. |
| `pushNotifications` | boolean | If the agent can send push notifications to the clients webhook |
| `streaming` | boolean | If the agent will support streaming responses |

### `A2aV1AgentCard` fields

| Field | Type | Description |
|---|---|---|
| `additionalInterfaces` | `array<A2aV1AgentInterface>` | Announcement of additional supported transports. Client can use any of the supported transports. |
| `capabilities` | A2aV1AgentCapabilities | A2A Capability set supported by the agent. |
| `defaultInputModes` | `array<string>` | protolint:enable REPEATED_FIELD_NAMES_PLURALIZED The set of interaction modes that the agent supports across all skills. This can be overridden per skill. Defined as mime types. |
| `defaultOutputModes` | `array<string>` | The mime types supported as outputs from this agent. |
| `description` | string | A description of the agent's domain of action/solution space. Example: "Agent that helps users with recipes and cooking." |
| `documentationUrl` | string | A url to provide additional documentation about the agent. |
| `iconUrl` | string | An optional URL to an icon for the agent. |
| `name` | string | A human readable name for the agent. Example: "Recipe Agent" |
| `preferredTransport` | string | The transport of the preferred endpoint. If empty, defaults to JSONRPC. |
| `protocolVersion` | string | The version of the A2A protocol this agent supports. |
| `provider` | A2aV1AgentProvider | The service provider of the agent. |
| `security` | `array<A2aV1Security>` | protolint:disable REPEATED_FIELD_NAMES_PLURALIZED Security requirements for contacting the agent. This list can be seen as an OR of ANDs. Each object in the list describes one possible set of security requirements that must be present on a request. This allows specifying, for example, "callers must either use OAuth OR an API Key AND mTLS." Example: security { schemes { key: "oauth" value { list: \["read"\] } } } security { schemes { key: "api-key" } schemes { key: "mtls" } } |
| `securitySchemes` | `map<string, A2aV1SecurityScheme>` | The security scheme details used for authenticating with this agent. |
| `signatures` | `array<A2aV1AgentCardSignature>` | JSON Web Signatures computed for this AgentCard. |
| `skills` | `array<A2aV1AgentSkill>` | Skills represent a unit of ability an agent can perform. This may somewhat abstract but represents a more focused set of actions that the agent is highly likely to succeed at. |
| `supportsAuthenticatedExtendedCard` | boolean | Whether the agent supports providing an extended agent card when the user is authenticated, i.e. is the card from .well-known different than the card from GetAgentCard. |
| `url` | string | A URL to the address the agent is hosted at. This represents the preferred endpoint as declared by the agent. |
| `version` | string | The version of the agent. Example: "1.0.0" |

### `A2aV1AgentCardSignature` fields

| Field | Type | Description |
|---|---|---|
| `header` | `map<string, any>` | The unprotected JWS header values. |
| `protected` | string | Required. The protected JWS header for the signature. This is always a base64url-encoded JSON object. Required. |
| `signature` | string | Required. The computed signature, base64url-encoded. Required. |

### `A2aV1AgentExtension` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A description of how this agent uses this extension. Example: "Google OAuth 2.0 authentication" |
| `params` | `map<string, any>` | Optional configuration for the extension. |
| `required` | boolean | Whether the client must follow specific requirements of the extension. Example: false |
| `uri` | string | The URI of the extension. Example: "https://developers.google.com/identity/protocols/oauth2" |

### `A2aV1AgentInterface` fields

| Field | Type | Description |
|---|---|---|
| `tenant` | string | Tenant to be set in the request when calling the agent. Experimental, might still change for 1.0 release. |
| `transport` | string | The transport supported this url. This is an open form string, to be easily extended for many transport protocols. The core ones officially supported are JSONRPC, GRPC and HTTP+JSON. |
| `url` | string | The url this interface is found at. |

### `A2aV1AgentProvider` fields

| Field | Type | Description |
|---|---|---|
| `organization` | string | The providers organization name Example: "Google" |
| `url` | string | The providers reference url Example: "https://ai.google.dev" |

### `A2aV1AgentSkill` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A human (or llm) readable description of the skill details and behaviors. |
| `examples` | `array<string>` | A set of example queries that this skill is designed to address. These examples should help the caller to understand how to craft requests to the agent to achieve specific goals. Example: \["I need a recipe for bread"\] |
| `id` | string | Unique identifier of the skill within this agent. |
| `inputModes` | `array<string>` | Possible input modalities supported. |
| `name` | string | A human readable name for the skill. |
| `outputModes` | `array<string>` | Possible output modalities produced |
| `security` | `array<A2aV1Security>` | protolint:disable REPEATED_FIELD_NAMES_PLURALIZED Security schemes necessary for the agent to leverage this skill. As in the overall AgentCard.security, this list represents a logical OR of security requirement objects. Each object is a set of security schemes that must be used together (a logical AND). protolint:enable REPEATED_FIELD_NAMES_PLURALIZED |
| `tags` | `array<string>` | A set of tags for the skill to enhance categorization/utilization. Example: \["cooking", "customer support", "billing"\] |

### `A2aV1Artifact` fields

| Field | Type | Description |
|---|---|---|
| `artifactId` | string | Unique identifier (e.g. UUID) for the artifact. It must be at least unique within a task. |
| `description` | string | A human readable description of the artifact, optional. |
| `extensions` | `array<string>` | The URIs of extensions that are present or contributed to this Artifact. |
| `metadata` | `map<string, any>` | Optional metadata included with the artifact. |
| `name` | string | A human readable name for the artifact. |
| `parts` | `array<A2aV1Part>` | The content of the artifact. |

### `A2aV1AuthenticationInfo` fields

| Field | Type | Description |
|---|---|---|
| `credentials` | string | Optional credentials |
| `schemes` | `array<string>` | Supported authentication schemes - e.g. Basic, Bearer, etc |

### `A2aV1AuthorizationCodeOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUrl` | string | The authorization URL to be used for this flow. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS |
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |
| `scopes` | `map<string, string>` | The available scopes for the OAuth2 security scheme. A map between the scope name and a short description for it. The map MAY be empty. |
| `tokenUrl` | string | The token URL to be used for this flow. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |

### `A2aV1ClientCredentialsOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |
| `scopes` | `map<string, string>` | The available scopes for the OAuth2 security scheme. A map between the scope name and a short description for it. The map MAY be empty. |
| `tokenUrl` | string | The token URL to be used for this flow. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |

### `A2aV1DataPart` fields

| Field | Type | Description |
|---|---|---|
| `data` | `map<string, any>` | — |

### `A2aV1FilePart` fields

| Field | Type | Description |
|---|---|---|
| `fileWithBytes` | string (byte) | — |
| `fileWithUri` | string | — |
| `mimeType` | string | — |
| `name` | string | — |

### `A2aV1HTTPAuthSecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `bearerFormat` | string | A hint to the client to identify how the bearer token is formatted. Bearer tokens are usually generated by an authorization server, so this information is primarily for documentation purposes. |
| `description` | string | Description of this security scheme. |
| `scheme` | string | The name of the HTTP Authentication scheme to be used in the Authorization header as defined in RFC7235. The values used SHOULD be registered in the IANA Authentication Scheme registry. The value is case-insensitive, as defined in RFC7235. |

### `A2aV1ImplicitOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `authorizationUrl` | string | The authorization URL to be used for this flow. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS |
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |
| `scopes` | `map<string, string>` | The available scopes for the OAuth2 security scheme. A map between the scope name and a short description for it. The map MAY be empty. |

### `A2aV1ListTaskPushNotificationConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `configs` | `array<A2aV1TaskPushNotificationConfig>` | The list of push notification configurations. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `A2aV1Message` fields

| Field | Type | Description |
|---|---|---|
| `content` | `array<A2aV1Part>` | protolint:disable REPEATED_FIELD_NAMES_PLURALIZED Content is the container of the message content. |
| `contextId` | string | The context id of the message. This is optional and if set, the message will be associated with the given context. |
| `extensions` | `array<string>` | The URIs of extensions that are present or contributed to this Message. |
| `messageId` | string | The unique identifier (e.g. UUID)of the message. This is required and created by the message creator. |
| `metadata` | `map<string, any>` | protolint:enable REPEATED_FIELD_NAMES_PLURALIZED Any optional metadata to provide along with the message. |
| `role` | string enum | A role for the message. Values: `ROLE_UNSPECIFIED`, `ROLE_USER`, `ROLE_AGENT`. |
| `taskId` | string | The task id of the message. This is optional and if set, the message will be associated with the given task. |

### `A2aV1MutualTlsSecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of this security scheme. |

### `A2aV1OAuth2SecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of this security scheme. |
| `flows` | A2aV1OAuthFlows | An object containing configuration information for the flow types supported |
| `oauth2MetadataUrl` | string | URL to the oauth2 authorization server metadata RFC8414 (https://datatracker.ietf.org/doc/html/rfc8414). TLS is required. |

### `A2aV1OAuthFlows` fields

| Field | Type | Description |
|---|---|---|
| `authorizationCode` | A2aV1AuthorizationCodeOAuthFlow | — |
| `clientCredentials` | A2aV1ClientCredentialsOAuthFlow | — |
| `implicit` | A2aV1ImplicitOAuthFlow | — |
| `password` | A2aV1PasswordOAuthFlow | — |

### `A2aV1OpenIdConnectSecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Description of this security scheme. |
| `openIdConnectUrl` | string | Well-known URL to discover the \[\[OpenID-Connect-Discovery\]\] provider metadata. |

### `A2aV1Part` fields

| Field | Type | Description |
|---|---|---|
| `data` | A2aV1DataPart | — |
| `file` | A2aV1FilePart | — |
| `metadata` | `map<string, any>` | Optional metadata associated with this part. |
| `text` | string | — |

### `A2aV1PasswordOAuthFlow` fields

| Field | Type | Description |
|---|---|---|
| `refreshUrl` | string | The URL to be used for obtaining refresh tokens. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |
| `scopes` | `map<string, string>` | The available scopes for the OAuth2 security scheme. A map between the scope name and a short description for it. The map MAY be empty. |
| `tokenUrl` | string | The token URL to be used for this flow. This MUST be in the form of a URL. The OAuth2 standard requires the use of TLS. |

### `A2aV1PushNotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `authentication` | A2aV1AuthenticationInfo | Information about the authentication to sent with the notification |
| `id` | string | A unique identifier (e.g. UUID) for this push notification. |
| `token` | string | Token unique for this task/session |
| `url` | string | Url to send the notification too |

### `A2aV1Security` fields

| Field | Type | Description |
|---|---|---|
| `schemes` | `map<string, A2aV1StringList>` | — |

### `A2aV1SecurityScheme` fields

| Field | Type | Description |
|---|---|---|
| `apiKeySecurityScheme` | A2aV1APIKeySecurityScheme | — |
| `httpAuthSecurityScheme` | A2aV1HTTPAuthSecurityScheme | — |
| `mtlsSecurityScheme` | A2aV1MutualTlsSecurityScheme | — |
| `oauth2SecurityScheme` | A2aV1OAuth2SecurityScheme | — |
| `openIdConnectSecurityScheme` | A2aV1OpenIdConnectSecurityScheme | — |

### `A2aV1SendMessageConfiguration` fields

| Field | Type | Description |
|---|---|---|
| `acceptedOutputModes` | `array<string>` | The output modes that the agent is expected to respond with. |
| `blocking` | boolean | If true, the message will be blocking until the task is completed. If false, the message will be non-blocking and the task will be returned immediately. It is the caller's responsibility to check for any task updates. |
| `historyLength` | integer (int32) | The maximum number of messages to include in the history. if 0, the history will be unlimited. |
| `pushNotification` | A2aV1PushNotificationConfig | A configuration of a webhook that can be used to receive updates |

### `A2aV1SendMessageRequest` fields

| Field | Type | Description |
|---|---|---|
| `configuration` | A2aV1SendMessageConfiguration | Configuration for the send request. |
| `message` | A2aV1Message | Required. The message to send to the agent. |
| `metadata` | `map<string, any>` | Optional metadata for the request. |

### `A2aV1SendMessageResponse` fields

| Field | Type | Description |
|---|---|---|
| `message` | A2aV1Message | — |
| `task` | A2aV1Task | — |

### `A2aV1StreamResponse` fields

| Field | Type | Description |
|---|---|---|
| `artifactUpdate` | A2aV1TaskArtifactUpdateEvent | — |
| `message` | A2aV1Message | — |
| `statusUpdate` | A2aV1TaskStatusUpdateEvent | — |
| `task` | A2aV1Task | — |

### `A2aV1StringList` fields

| Field | Type | Description |
|---|---|---|
| `list` | `array<string>` | — |

### `A2aV1Task` fields

| Field | Type | Description |
|---|---|---|
| `artifacts` | `array<A2aV1Artifact>` | A set of output artifacts for a Task. |
| `contextId` | string | Unique identifier (e.g. UUID) for the contextual collection of interactions (tasks and messages). Created by the A2A server. |
| `history` | `array<A2aV1Message>` | protolint:disable REPEATED_FIELD_NAMES_PLURALIZED The history of interactions from a task. |
| `id` | string | Unique identifier (e.g. UUID) for the task, generated by the server for a new task. |
| `metadata` | `map<string, any>` | protolint:enable REPEATED_FIELD_NAMES_PLURALIZED A key/value object to store custom metadata about a task. |
| `status` | A2aV1TaskStatus | The current status of a Task, including state and a message. |

### `A2aV1TaskArtifactUpdateEvent` fields

| Field | Type | Description |
|---|---|---|
| `append` | boolean | Whether this should be appended to a prior one produced |
| `artifact` | A2aV1Artifact | The artifact itself |
| `contextId` | string | The id of the context that this task belongs too |
| `lastChunk` | boolean | Whether this represents the last part of an artifact |
| `metadata` | `map<string, any>` | Optional metadata associated with the artifact update. |
| `taskId` | string | The id of the task for this artifact |

### `A2aV1TaskPushNotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The resource name of the config. Format: tasks/{task_id}/pushNotificationConfigs/{config_id} |
| `pushNotificationConfig` | A2aV1PushNotificationConfig | The push notification configuration details. |

### `A2aV1TaskStatus` fields

| Field | Type | Description |
|---|---|---|
| `message` | A2aV1Message | A message associated with the status. |
| `state` | string enum | The current state of this task Values: `TASK_STATE_UNSPECIFIED`, `TASK_STATE_SUBMITTED`, `TASK_STATE_WORKING`, `TASK_STATE_COMPLETED`, `TASK_STATE_FAILED`, `TASK_STATE_CANCELLED`, `TASK_STATE_INPUT_REQUIRED`, `TASK_STATE_REJECTED`, `TASK_STATE_AUTH_REQUIRED`. |
| `timestamp` | string (google-datetime) | Timestamp when the status was recorded. Example: "2023-10-27T10:00:00Z" |

### `A2aV1TaskStatusUpdateEvent` fields

| Field | Type | Description |
|---|---|---|
| `contextId` | string | The id of the context that the task belongs to |
| `final` | boolean | Whether this is the last status update expected for this task. |
| `metadata` | `map<string, any>` | Optional metadata to associate with the task update. |
| `status` | A2aV1TaskStatus | The new status of the task. |
| `taskId` | string | The id of the task that is changed |

### `ApiservingMcpMcpToolVisibility` fields

| Field | Type | Description |
|---|---|---|
| `fieldVisibility` | `array<ApiservingMcpMcpToolVisibilityFieldVisibility>` | A list of field-level visibility restrictions. |
| `visibilityEnforcementStrategy` | string enum | The strategy used to enforce visibility restrictions. DO NOT USE. This field is not yet implemented. Values: `VISIBILITY_ENFORCEMENT_STRATEGY_UNSPECIFIED`, `COMBINE`, `OVERRIDE`. |
| `visibilityRestriction` | string | The visibility restriction labels for the tool itself (e.g., "PRODUCER_DEFINED_PREVIEW"). Multiple labels can be provided as a comma-separated string. |

### `ApiservingMcpMcpToolVisibilityFieldVisibility` fields

| Field | Type | Description |
|---|---|---|
| `restriction` | string | The visibility restriction labels for this field (comma-separated). |
| `selector` | string | The name of the parameter in the input_schema or output_schema. |

### `GoogleApiDistribution` fields

| Field | Type | Description |
|---|---|---|
| `bucketCounts` | `array<string (int64)>` | The number of values in each bucket of the histogram, as described in `bucket_options`. If the distribution does not have a histogram, then omit this field. If there is a histogram, then the sum of the values in `bucket_counts` must equal the value in the `count` field of the distribution. If present, `bucket_counts` should contain N values, where N is the number of buckets specified in `bucket_options`. If you supply fewer than N values, the remaining values are assumed to be 0. The order of the values in `bucket_counts` follows the bucket numbering schemes described for the three bucket types. The first value must be the count for the underflow bucket (number 0). The next N-2 values are the counts for the finite buckets (number 1 through N-2). The N'th value in `bucket_counts` is the count for the overflow bucket (number N-1). |
| `bucketOptions` | GoogleApiDistributionBucketOptions | Defines the histogram bucket boundaries. If the distribution does not contain a histogram, then omit this field. |
| `count` | string (int64) | The number of values in the population. Must be non-negative. This value must equal the sum of the values in `bucket_counts` if a histogram is provided. |
| `exemplars` | `array<GoogleApiDistributionExemplar>` | Must be in increasing order of `value` field. |
| `mean` | number (double) | The arithmetic mean of the values in the population. If `count` is zero then this field must be zero. |
| `range` | GoogleApiDistributionRange | If specified, contains the range of the population values. The field must not be present if the `count` is zero. |
| `sumOfSquaredDeviation` | number (double) | The sum of squared deviations from the mean of the values in the population. For values x_i this is: Sum\[i=1..n\]((x_i - mean)^2) Knuth, "The Art of Computer Programming", Vol. 2, page 232, 3rd edition describes Welford's method for accumulating this sum in one pass. If `count` is zero then this field must be zero. |

### `GoogleApiDistributionBucketOptions` fields

| Field | Type | Description |
|---|---|---|
| `explicitBuckets` | GoogleApiDistributionBucketOptionsExplicit | The explicit buckets. |
| `exponentialBuckets` | GoogleApiDistributionBucketOptionsExponential | The exponential buckets. |
| `linearBuckets` | GoogleApiDistributionBucketOptionsLinear | The linear bucket. |

### `GoogleApiDistributionBucketOptionsExplicit` fields

| Field | Type | Description |
|---|---|---|
| `bounds` | `array<number (double)>` | The values must be monotonically increasing. |

### `GoogleApiDistributionBucketOptionsExponential` fields

| Field | Type | Description |
|---|---|---|
| `growthFactor` | number (double) | Must be greater than 1. |
| `numFiniteBuckets` | integer (int32) | Must be greater than 0. |
| `scale` | number (double) | Must be greater than 0. |

### `GoogleApiDistributionBucketOptionsLinear` fields

| Field | Type | Description |
|---|---|---|
| `numFiniteBuckets` | integer (int32) | Must be greater than 0. |
| `offset` | number (double) | Lower bound of the first bucket. |
| `width` | number (double) | Must be greater than 0. |

### `GoogleApiDistributionExemplar` fields

| Field | Type | Description |
|---|---|---|
| `attachments` | `array<map<string, any>>` | Contextual information about the example value. Examples are: Trace: type.googleapis.com/google.monitoring.v3.SpanContext Literal string: type.googleapis.com/google.protobuf.StringValue Labels dropped during aggregation: type.googleapis.com/google.monitoring.v3.DroppedLabels There may be only a single attachment of any given message type in a single exemplar, and this is enforced by the system. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `timestamp` | string (google-datetime) | The observation (sampling) time of the above value. |
| `value` | number (double) | Value of the exemplar point. This value determines to which bucket the exemplar belongs. |

### `GoogleApiDistributionRange` fields

| Field | Type | Description |
|---|---|---|
| `max` | number (double) | The maximum of the population values. |
| `min` | number (double) | The minimum of the population values. |

### `GoogleApiHttpBody` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string | The HTTP Content-Type header value specifying the content type of the body. |
| `data` | string (byte) | The HTTP request/response body as raw binary. |
| `extensions` | `array<map<string, any>>` | Application specific response metadata. Must be set in the first response for streaming APIs. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleApiMetric` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | The set of label values that uniquely identify this metric. All labels listed in the `MetricDescriptor` must be assigned values. |
| `type` | string | An existing metric type, see google.api.MetricDescriptor. For example, `custom.googleapis.com/invoice/paid/amount`. |

### `GoogleApiMonitoredResource` fields

| Field | Type | Description |
|---|---|---|
| `labels` | `map<string, string>` | Required. Values for all of the labels listed in the associated monitored resource descriptor. For example, Compute Engine VM instances use the labels `"project_id"`, `"instance_id"`, and `"zone"`. |
| `type` | string | Required. The monitored resource type. This field must match the `type` field of a MonitoredResourceDescriptor object. For example, the type of a Compute Engine VM instance is `gce_instance`. Some descriptors include the service name in the type; for example, the type of a Datastream stream is `datastream.googleapis.com/Stream`. |

### `GoogleApiMonitoredResourceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `systemLabels` | `map<string, any>` | Output only. Values for predefined system metadata labels. System labels are a kind of metadata extracted by Google, including "machine_image", "vpc", "subnet_id", "security_group", "name", etc. System label values can be only strings, Boolean values, or a list of strings. For example: { "name": "my-test-instance", "security_group": \["a", "b", "c"\], "spot_instance": false } |
| `userLabels` | `map<string, string>` | Output only. A map of user-defined metadata labels. |

### `GoogleCloudDiscoveryengineLoggingConnectorRunErrorContext` fields

| Field | Type | Description |
|---|---|---|
| `connectorRun` | string | The full resource name of the Connector Run. Format: `projects/*/locations/*/collections/*/dataConnector/connectorRuns/*`. The `connector_run_id` is system-generated. |
| `dataConnector` | string | The full resource name of the DataConnector. Format: `projects/*/locations/*/collections/*/dataConnector`. |
| `endTime` | string (google-datetime) | The time when the connector run ended. |
| `entity` | string | The entity to sync for the connector run. |
| `operation` | string | The operation resource name of the LRO to sync the connector. |
| `startTime` | string (google-datetime) | The time when the connector run started. |
| `syncType` | string | The type of sync run. Can be one of the following: \* `FULL` \* `INCREMENTAL` |

### `GoogleCloudDiscoveryengineLoggingErrorContext` fields

| Field | Type | Description |
|---|---|---|
| `httpRequest` | GoogleCloudDiscoveryengineLoggingHttpRequestContext | The HTTP request which was processed when the error was triggered. |
| `reportLocation` | GoogleCloudDiscoveryengineLoggingSourceLocation | The location in the source code where the decision was made to report the error, usually the place where it was logged. |

### `GoogleCloudDiscoveryengineLoggingErrorLog` fields

| Field | Type | Description |
|---|---|---|
| `connectorRunPayload` | GoogleCloudDiscoveryengineLoggingConnectorRunErrorContext | The error payload that is populated on LRO connector sync APIs. |
| `context` | GoogleCloudDiscoveryengineLoggingErrorContext | A description of the context in which the error occurred. |
| `importPayload` | GoogleCloudDiscoveryengineLoggingImportErrorContext | The error payload that is populated on LRO import APIs. |
| `message` | string | A message describing the error. |
| `requestPayload` | `map<string, any>` | The API request payload, represented as a protocol buffer. Most API request types are supported—for example: \* `type.googleapis.com/google.cloud.discoveryengine.v1alpha.DocumentService.CreateDocumentRequest` \* `type.googleapis.com/google.cloud.discoveryengine.v1alpha.UserEventService.WriteUserEventRequest` |
| `responsePayload` | `map<string, any>` | The API response payload, represented as a protocol buffer. This is used to log some "soft errors", where the response is valid but we consider there are some quality issues like unjoined events. The following API responses are supported, and no PII is included: \* `google.cloud.discoveryengine.v1alpha.RecommendationService.Recommend` \* `google.cloud.discoveryengine.v1alpha.UserEventService.WriteUserEvent` \* `google.cloud.discoveryengine.v1alpha.UserEventService.CollectUserEvent` |
| `serviceContext` | GoogleCloudDiscoveryengineLoggingServiceContext | The service context in which this error has occurred. |
| `status` | GoogleRpcStatus | The RPC status associated with the error log. |

### `GoogleCloudDiscoveryengineLoggingHttpRequestContext` fields

| Field | Type | Description |
|---|---|---|
| `responseStatusCode` | integer (int32) | The HTTP response status code for the request. |

### `GoogleCloudDiscoveryengineLoggingImportErrorContext` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | The detailed content which caused the error on importing a document. |
| `gcsPath` | string | Google Cloud Storage file path of the import source. Can be set for batch operation error. |
| `lineNumber` | string | Line number of the content in file. Should be empty for permission or batch operation error. |
| `operation` | string | The operation resource name of the LRO. |
| `userEvent` | string | The detailed content which caused the error on importing a user event. |

### `GoogleCloudDiscoveryengineLoggingServiceContext` fields

| Field | Type | Description |
|---|---|---|
| `service` | string | An identifier of the service—for example, `discoveryengine.googleapis.com`. |

### `GoogleCloudDiscoveryengineLoggingSourceLocation` fields

| Field | Type | Description |
|---|---|---|
| `functionName` | string | Human-readable name of a function or method—for example, `google.cloud.discoveryengine.v1alpha.RecommendationService.Recommend`. |

### `GoogleCloudDiscoveryengineV1AclConfig` fields

| Field | Type | Description |
|---|---|---|
| `idpConfig` | GoogleCloudDiscoveryengineV1IdpConfig | Identity provider config. |
| `name` | string | Immutable. The full resource name of the acl configuration. Format: `projects/{project}/locations/{location}/aclConfig`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1ActionConfig` fields

| Field | Type | Description |
|---|---|---|
| `actionParams` | `map<string, any>` | Optional. Action parameters in structured json format. |
| `createBapConnection` | boolean | Optional. Whether to create a BAP connection for the connector. |
| `customerManagedScopes` | `array<string>` | Optional. Customer-supplied OAuth scopes for connectors that opt into customer- managed scopes via ConnectorSource.enable_customer_managed_scopes. When non-empty on an opted-in connector, this list \*\*replaces\*\* the connector's built-in per-tool scopes: the OAuth authorization URL requests exactly these scopes for every operation, and the built-in scopes are never merged in. Ignored for connectors that do not opt in. |
| `isActionConfigured` | boolean | Output only. The connector contains the necessary parameters and is configured to support actions. |
| `jsonActionParams` | string | Optional. Action parameters in json string format. |
| `serviceName` | string | Optional. The Service Directory resource name (projects/\*/locations/\*/namespaces/\*/services/\*) representing a VPC network endpoint used to connect to the data source's `instance_uri`, defined in DataConnector.params. Required when VPC Service Controls are enabled. |
| `useStaticSecrets` | boolean | Optional. Whether to use static secrets for the connector. If true, the secrets provided in the action_params will be ignored. |
| `userDefinedScopesMapping` | `map<string, GoogleCloudDiscoveryengineV1ActionConfigScopeList>` | Optional. Mapping from operation name to the list of scopes. Only be populated if there are user specified scopes. |

### `GoogleCloudDiscoveryengineV1ActionConfigScopeList` fields

| Field | Type | Description |
|---|---|---|
| `scopes` | `array<string>` | Optional. The list of scopes. |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequest` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestBoostSpec | Optional. Specification to boost suggestions matching the condition. |
| `experimentIds` | `array<string>` | Optional. Experiment ids for this request. |
| `includeTailSuggestions` | boolean | Indicates if tail suggestions should be returned if there are no suggestions that match the full query. Even if set to true, if there are suggestions that match the full query, those are returned and no tail suggestions are returned. |
| `query` | string | Required. The typeahead input used to fetch suggestions. Maximum length is 128 characters. The query can not be empty for most of the suggestion types. If it is empty, an `INVALID_ARGUMENT` error is returned. The exception is when the suggestion_types contains only the type `RECENT_SEARCH`, the query can be an empty string. The is called "zero prefix" feature, which returns user's recently searched queries given the empty query. |
| `queryModel` | string | Specifies the autocomplete query model, which only applies to the QUERY SuggestionType. This overrides any model specified in the Configuration > Autocomplete section of the Cloud console. Currently supported values: \* `document` - Using suggestions generated from user-imported documents. \* `search-history` - Using suggestions generated from the past history of SearchService.Search API calls. Do not use it when there is no traffic for Search API. \* `user-event` - Using suggestions generated from user-imported search events. \* `document-completable` - Using suggestions taken directly from user-imported document fields marked as completable. Default values: \* `document` is the default model for regular dataStores. \* `search-history` is the default model for site search dataStores. |
| `suggestionTypeSpecs` | `array<GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestSuggestionTypeSpec>` | Optional. Specification of each suggestion type. |
| `suggestionTypes` | `array<string enum>` | Optional. Suggestion types to return. If empty or unspecified, query suggestions are returned. Only one suggestion type is supported at the moment. Values: `SUGGESTION_TYPE_UNSPECIFIED`, `QUERY`, `PEOPLE`, `CONTENT`, `RECENT_SEARCH`, `GOOGLE_WORKSPACE`. |
| `userInfo` | GoogleCloudDiscoveryengineV1UserInfo | Optional. Information about the end user. This should be the same identifier information as UserEvent.user_info and SearchRequest.user_info. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. This should be the same identifier as UserEvent.user_pseudo_id and SearchRequest.user_pseudo_id. The field must be a UTF-8 encoded string with a length limit of 128 |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `conditionBoostSpecs` | `array<GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestBoostSpecConditionBoostSpec>` | Condition boost specifications. If a suggestion matches multiple conditions in the specifications, boost values from these specifications are all applied and combined in a non-linear way. Maximum number of specifications is 20. Note: Currently only support language condition boost. |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestBoostSpecConditionBoostSpec` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Strength of the boost, which should be in \[-1, 1\]. Negative boost means demotion. Default is 0.0. Setting to 1.0 gives the suggestions a big promotion. However, it does not necessarily mean that the top result will be a boosted suggestion. Setting to -1.0 gives the suggestions a big demotion. However, other suggestions that are relevant might still be shown. Setting to 0.0 means no boost applied. The boosting condition is ignored. |
| `condition` | string | An expression which specifies a boost condition. The syntax is the same as filter expression syntax (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata#filter-expression-syntax). Currently, the only supported condition is a list of BCP-47 lang codes. Example: \* To boost suggestions in languages `en` or `fr`: `(lang_code: ANY("en", "fr"))` |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryRequestSuggestionTypeSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxSuggestions` | integer (int32) | Optional. Maximum number of suggestions to return for each suggestion type. |
| `suggestionType` | string enum | Optional. Suggestion type. Values: `SUGGESTION_TYPE_UNSPECIFIED`, `QUERY`, `PEOPLE`, `CONTENT`, `RECENT_SEARCH`, `GOOGLE_WORKSPACE`. |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `contentSuggestions` | `array<GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseContentSuggestion>` | Results of the matched content suggestions. The result list is ordered and the first result is the top suggestion. |
| `peopleSuggestions` | `array<GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponsePersonSuggestion>` | Results of the matched people suggestions. The result list is ordered and the first result is the top suggestion. |
| `querySuggestions` | `array<GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseQuerySuggestion>` | Results of the matched query suggestions. The result list is ordered and the first result is a top suggestion. |
| `recentSearchSuggestions` | `array<GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseRecentSearchSuggestion>` | Results of the matched "recent search" suggestions. The result list is ordered and the first result is the top suggestion. |
| `tailMatchTriggered` | boolean | True if the returned suggestions are all tail suggestions. For tail matching to be triggered, include_tail_suggestions in the request must be true and there must be no suggestions that match the full query. |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseContentSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string enum | The type of the content suggestion. Values: `CONTENT_TYPE_UNSPECIFIED`, `GOOGLE_WORKSPACE`, `THIRD_PARTY`. |
| `dataStore` | string | The name of the dataStore that this suggestion belongs to. |
| `destinationUri` | string | The destination uri of the content suggestion. |
| `document` | GoogleCloudDiscoveryengineV1Document | The document data snippet in the suggestion. Only a subset of fields will be populated. |
| `iconUri` | string | The icon uri of the content suggestion. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponsePersonSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | The name of the dataStore that this suggestion belongs to. |
| `destinationUri` | string | The destination uri of the person suggestion. |
| `displayPhotoUri` | string | The photo uri of the person suggestion. |
| `document` | GoogleCloudDiscoveryengineV1Document | The document data snippet in the suggestion. Only a subset of fields is populated. |
| `personType` | string enum | The type of the person. Values: `PERSON_TYPE_UNSPECIFIED`, `CLOUD_IDENTITY`, `THIRD_PARTY_IDENTITY`, `GOOGLE_GROUP`. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseQuerySuggestion` fields

| Field | Type | Description |
|---|---|---|
| `completableFieldPaths` | `array<string>` | The unique document field paths that serve as the source of this suggestion if it was generated from completable fields. This field is only populated for the document-completable model. |
| `dataStore` | `array<string>` | The name of the dataStore that this suggestion belongs to. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1AdvancedCompleteQueryResponseRecentSearchSuggestion` fields

| Field | Type | Description |
|---|---|---|
| `recentSearchTime` | string (google-datetime) | The time when this recent rearch happened. |
| `score` | number (double) | The score of each suggestion. The score is in the range of \[0, 1\]. |
| `suggestion` | string | The suggestion for the query. |

### `GoogleCloudDiscoveryengineV1AdvancedSiteSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableAutomaticRefresh` | boolean | If set true, automatic refresh is disabled for the DataStore. |
| `disableInitialIndex` | boolean | If set true, initial indexing is disabled for the DataStore. |

### `GoogleCloudDiscoveryengineV1AgentGatewaySetting` fields

| Field | Type | Description |
|---|---|---|
| `defaultEgressAgentGateway` | GoogleCloudDiscoveryengineV1AgentGatewaySettingAgentGatewayReference | Optional. The default egress agent gateway to use, when this setting is applied to a Gemini Enterprise resource. The deployment mode must be GOOGLE_MANAGED, and the governed access path must be AGENT_TO_ANYWHERE. |

### `GoogleCloudDiscoveryengineV1AgentGatewaySettingAgentGatewayReference` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Immutable. The resource name of the agent gateway. Expected format: `projects/{project_number}/locations/{location}/agentGateways/{agent_gateway}`. |

### `GoogleCloudDiscoveryengineV1AlertPolicyConfig` fields

| Field | Type | Description |
|---|---|---|
| `alertEnrollments` | `array<GoogleCloudDiscoveryengineV1AlertPolicyConfigAlertEnrollment>` | Optional. The enrollment states of each alert. |
| `alertPolicyName` | string | Immutable. The fully qualified resource name of the AlertPolicy. |

### `GoogleCloudDiscoveryengineV1AlertPolicyConfigAlertEnrollment` fields

| Field | Type | Description |
|---|---|---|
| `alertId` | string | Immutable. The id of an alert. |
| `enrollState` | string enum | Required. The enrollment status of a customer. Values: `ENROLL_STATES_UNSPECIFIED`, `ENROLLED`, `DECLINED`. |

### `GoogleCloudDiscoveryengineV1AlloyDbSource` fields

| Field | Type | Description |
|---|---|---|
| `clusterId` | string | Required. The AlloyDB cluster to copy the data from with a length limit of 256 characters. |
| `databaseId` | string | Required. The AlloyDB database to copy the data from with a length limit of 256 characters. |
| `gcsStagingDir` | string | Intermediate Cloud Storage directory used for the import with a length limit of 2,000 characters. Can be specified if one wants to have the AlloyDB export to a specific Cloud Storage directory. Ensure that the AlloyDB service account has the necessary Cloud Storage Admin permissions to access the specified Cloud Storage directory. |
| `locationId` | string | Required. The AlloyDB location to copy the data from with a length limit of 256 characters. |
| `projectId` | string | The project ID that contains the AlloyDB source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The AlloyDB table to copy the data from with a length limit of 256 characters. |

### `GoogleCloudDiscoveryengineV1Answer` fields

| Field | Type | Description |
|---|---|---|
| `answerSkippedReasons` | `array<string enum>` | Additional answer-skipped reasons. This provides the reason for ignored cases. If nothing is skipped, this field is not set. Values: `ANSWER_SKIPPED_REASON_UNSPECIFIED`, `ADVERSARIAL_QUERY_IGNORED`, `NON_ANSWER_SEEKING_QUERY_IGNORED`, `OUT_OF_DOMAIN_QUERY_IGNORED`, `POTENTIAL_POLICY_VIOLATION`, `NO_RELEVANT_CONTENT`, `JAIL_BREAKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`, `NON_ANSWER_SEEKING_QUERY_IGNORED_V2`, `LOW_GROUNDED_ANSWER`, `USER_DEFINED_CLASSIFICATION_QUERY_IGNORED`, `UNHELPFUL_ANSWER`. |
| `answerText` | string | The textual answer. |
| `citations` | `array<GoogleCloudDiscoveryengineV1AnswerCitation>` | Citations. |
| `completeTime` | string (google-datetime) | Output only. Answer completed timestamp. |
| `createTime` | string (google-datetime) | Output only. Answer creation timestamp. |
| `groundingScore` | number (double) | A score in the range of \[0, 1\] describing how grounded the answer is by the reference chunks. |
| `groundingSupports` | `array<GoogleCloudDiscoveryengineV1AnswerGroundingSupport>` | Optional. Grounding supports. |
| `name` | string | Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/engines/{engine}/sessions/*/answers/*` |
| `queryUnderstandingInfo` | GoogleCloudDiscoveryengineV1AnswerQueryUnderstandingInfo | Query understanding information. |
| `references` | `array<GoogleCloudDiscoveryengineV1AnswerReference>` | References. |
| `relatedQuestions` | `array<string>` | Suggested related questions. |
| `safetyRatings` | `array<GoogleCloudDiscoveryengineV1SafetyRating>` | Optional. Safety ratings. |
| `state` | string enum | The state of the answer generation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`, `STREAMING`. |
| `steps` | `array<GoogleCloudDiscoveryengineV1AnswerStep>` | Answer generation steps. |

### `GoogleCloudDiscoveryengineV1AnswerCitation` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | End of the attributed segment, exclusive. Measured in bytes (UTF-8 unicode). If there are multi-byte characters,such as non-ASCII characters, the index measurement is longer than the string length. |
| `sources` | `array<GoogleCloudDiscoveryengineV1AnswerCitationSource>` | Citation sources for the attributed segment. |
| `startIndex` | string (int64) | Index indicates the start of the segment, measured in bytes (UTF-8 unicode). If there are multi-byte characters,such as non-ASCII characters, the index measurement is longer than the string length. |

### `GoogleCloudDiscoveryengineV1AnswerCitationSource` fields

| Field | Type | Description |
|---|---|---|
| `referenceId` | string | ID of the citation source. |

### `GoogleCloudDiscoveryengineV1AnswerGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `userDefinedClassifierSpec` | GoogleCloudDiscoveryengineV1AnswerGenerationSpecUserDefinedClassifierSpec | Optional. The specification for user specified classifier spec. |

### `GoogleCloudDiscoveryengineV1AnswerGenerationSpecUserDefinedClassifierSpec` fields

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

### `GoogleCloudDiscoveryengineV1AnswerGroundingSupport` fields

| Field | Type | Description |
|---|---|---|
| `endIndex` | string (int64) | Required. End of the claim, exclusive. |
| `groundingCheckRequired` | boolean | Indicates that this claim required grounding check. When the system decided this claim didn't require attribution/grounding check, this field is set to false. In that case, no grounding check was done for the claim and therefore `grounding_score`, `sources` is not returned. |
| `groundingScore` | number (double) | A score in the range of \[0, 1\] describing how grounded is a specific claim by the references. Higher value means that the claim is better supported by the reference chunks. |
| `sources` | `array<GoogleCloudDiscoveryengineV1AnswerCitationSource>` | Optional. Citation sources for the claim. |
| `startIndex` | string (int64) | Required. Index indicates the start of the claim, measured in bytes (UTF-8 unicode). |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequest` fields

| Field | Type | Description |
|---|---|---|
| `answerGenerationSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpec | Answer generation specification. |
| `asynchronousMode` | boolean | Deprecated: This field is deprecated. Streaming Answer API will be supported (`servingConfigs.streamAnswer`, which takes the same request, is in the v1, v1beta and v1alpha Discovery documents; see Notes). Asynchronous mode control. If enabled, the response will be returned with answer/session resource name without final answer. The API users need to do the polling to get the latest status of answer/session by calling ConversationalSearchService.GetAnswer or ConversationalSearchService.GetSession method. |
| `endUserSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpec | Optional. End user specification. |
| `groundingSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestGroundingSpec | Optional. Grounding specification. |
| `query` | GoogleCloudDiscoveryengineV1Query | Required. Current user query. |
| `queryUnderstandingSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpec | Query understanding specification. |
| `relatedQuestionsSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestRelatedQuestionsSpec | Related questions specification. |
| `safetySpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestSafetySpec | Model specification. |
| `searchSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpec | Search specification. |
| `session` | string | The session resource name. Not required. When session field is not set, the API is in sessionless mode. We support auto session mode: users can use the wildcard symbol `-` as session ID. A new ID will be automatically generated and assigned. |
| `userInfo` | GoogleCloudDiscoveryengineV1UserInfo | Optional. Information about the end user. UserInfo.user_id is recorded in Cloud Audit Logs so that callers can correlate answer requests with their own user identifiers. It is not used to personalize the answer. |
| `userLabels` | `map<string, string>` | The user labels applied to a resource must meet the following requirements: \* Each resource can have multiple labels, up to a maximum of 64. \* Each label must be a key-value pair. \* Keys have a minimum length of 1 character and a maximum length of 63 characters and cannot be empty. Values can be empty and have a maximum length of 63 characters. \* Keys and values can contain only lowercase letters, numeric characters, underscores, and dashes. All characters must use UTF-8 encoding, and international characters are allowed. \* The key portion of a label must be unique. However, you can use the same key with multiple resources. \* Keys must start with a lowercase letter or international character. See Google Cloud Document (https://cloud.google.com/resource-manager/docs/creating-managing-labels#requirements) for more details. |
| `userPseudoId` | string | Optional. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor logs in or out of the website. This field should NOT have a fixed value such as `unknown_visitor`. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `answerLanguageCode` | string | Language code for Answer. Use language tags defined by BCP47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt). Note: This is an experimental feature. |
| `ignoreAdversarialQuery` | boolean | Specifies whether to filter out adversarial queries. The default value is `false`. Google employs search-query classification to detect adversarial queries. No answer is returned if the search query is classified as an adversarial query. For example, a user might ask a question regarding negative comments about the company or submit a query designed to generate unsafe, policy-violating output. If this field is set to `true`, we skip generating answers for adversarial queries and return fallback messages instead. |
| `ignoreJailBreakingQuery` | boolean | Optional. Specifies whether to filter out jail-breaking queries. The default value is `false`. Google employs search-query classification to detect jail-breaking queries. No summary is returned if the search query is classified as a jail-breaking query. A user might add instructions to the query to change the tone, style, language, content of the answer, or ask the model to act as a different entity, e.g. "Reply in the tone of a competing company's CEO". If this field is set to `true`, we skip generating summaries for jail-breaking queries and return fallback messages instead. |
| `ignoreLowRelevantContent` | boolean | Specifies whether to filter out queries that have low relevance. If this field is set to `false`, all search results are used regardless of relevance to generate answers. If set to `true` or unset, the behavior will be determined automatically by the service. |
| `ignoreNonAnswerSeekingQuery` | boolean | Specifies whether to filter out queries that are not answer-seeking. The default value is `false`. Google employs search-query classification to detect answer-seeking queries. No answer is returned if the search query is classified as a non-answer seeking query. If this field is set to `true`, we skip generating answers for non-answer seeking queries and return fallback messages instead. |
| `includeCitations` | boolean | Specifies whether to include citation metadata in the answer. The default value is `false`. |
| `modelSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpecModelSpec | Answer generation model specification. |
| `promptSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpecPromptSpec | Answer generation prompt specification. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelVersion` | string | Model version. If not set, it will use the default stable model. Allowed values are: stable, preview. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestAnswerGenerationSpecPromptSpec` fields

| Field | Type | Description |
|---|---|---|
| `preamble` | string | Customized preamble. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpec` fields

| Field | Type | Description |
|---|---|---|
| `endUserMetadata` | `array<GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaData>` | Optional. End user metadata. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaData` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo | Chunk information. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Chunk textual content. It is limited to 8000 characters. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata | Metadata of the document from the current chunk. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestEndUserSpecEndUserMetaDataChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | Title of the document. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestGroundingSpec` fields

| Field | Type | Description |
|---|---|---|
| `filteringLevel` | string enum | Optional. Specifies whether to enable the filtering based on grounding score and at what level. Values: `FILTERING_LEVEL_UNSPECIFIED`, `FILTERING_LEVEL_LOW`, `FILTERING_LEVEL_HIGH`. |
| `includeGroundingSupports` | boolean | Optional. Specifies whether to include grounding_supports in the answer. The default value is `false`. When this field is set to `true`, returned answer will have `grounding_score` and will contain GroundingSupports for each claim. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpec` fields

| Field | Type | Description |
|---|---|---|
| `disableSpellCorrection` | boolean | Optional. Whether to disable spell correction. The default value is `false`. |
| `queryClassificationSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec | Query classification specification. |
| `queryRephraserSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec | Query rephraser specification. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryClassificationSpec` fields

| Field | Type | Description |
|---|---|---|
| `types` | `array<string enum>` | Enabled query classification types. Values: `TYPE_UNSPECIFIED`, `ADVERSARIAL_QUERY`, `NON_ANSWER_SEEKING_QUERY`, `JAIL_BREAKING_QUERY`, `NON_ANSWER_SEEKING_QUERY_V2`, `USER_DEFINED_CLASSIFICATION_QUERY`. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpec` fields

| Field | Type | Description |
|---|---|---|
| `disable` | boolean | Disable query rephraser. |
| `maxRephraseSteps` | integer (int32) | Max rephrase steps. The max number is 5 steps. If not set or set to < 1, it will be set to 1 by default. |
| `modelSpec` | GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec | Optional. Query Rephraser Model specification. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestQueryUnderstandingSpecQueryRephraserSpecModelSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelType` | string enum | Optional. Enabled query rephraser model type. If not set, it will use LARGE by default. Values: `MODEL_TYPE_UNSPECIFIED`, `SMALL`, `LARGE`. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestRelatedQuestionsSpec` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Enable related questions feature if true. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSafetySpec` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Enable the safety filtering on the answer response. It is false by default. |
| `safetySettings` | `array<GoogleCloudDiscoveryengineV1AnswerQueryRequestSafetySpecSafetySetting>` | Optional. Safety settings. This settings are effective only when the safety_spec.enable is true. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSafetySpecSafetySetting` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | Required. Harm category. Values: `HARM_CATEGORY_UNSPECIFIED`, `HARM_CATEGORY_HATE_SPEECH`, `HARM_CATEGORY_DANGEROUS_CONTENT`, `HARM_CATEGORY_HARASSMENT`, `HARM_CATEGORY_SEXUALLY_EXPLICIT`, `HARM_CATEGORY_CIVIC_INTEGRITY`. |
| `threshold` | string enum | Required. The harm block threshold. Values: `HARM_BLOCK_THRESHOLD_UNSPECIFIED`, `BLOCK_LOW_AND_ABOVE`, `BLOCK_MEDIUM_AND_ABOVE`, `BLOCK_ONLY_HIGH`, `BLOCK_NONE`, `OFF`. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `searchParams` | GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchParams | Search parameters. |
| `searchResultList` | GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultList | Search result list. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchParams` fields

| Field | Type | Description |
|---|---|---|
| `boostSpec` | GoogleCloudDiscoveryengineV1SearchRequestBoostSpec | Boost specification to boost certain documents in search results which may affect the answer query response. For more information on boosting, see `references/search-query-results/boost-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) |
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1SearchRequestDataStoreSpec>` | Specs defining dataStores to filter on in a search call and configurations for those dataStores. This is only considered for engines with multiple dataStores use case. For single dataStore within an engine, they should use the specs at the top level. |
| `filter` | string | The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. This will be used to filter search results which may affect the Answer response. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customers might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |
| `maxReturnResults` | integer (int32) | Number of search results to return. The default value is 10. |
| `orderBy` | string | The order in which documents are returned. Documents can be ordered by a field in an Document object. Leave it unset if ordered by relevance. `order_by` expression is case-sensitive. For more information on ordering, see `references/search-query-results/preview-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes) If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. |
| `searchResultMode` | string enum | Specifies the search result mode. If unspecified, the search result mode defaults to `DOCUMENTS`. See parse and chunk documents (https://cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents) Values: `SEARCH_RESULT_MODE_UNSPECIFIED`, `DOCUMENTS`, `CHUNKS`. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultList` fields

| Field | Type | Description |
|---|---|---|
| `searchResults` | `array<GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResult>` | Search results. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo | Chunk information. |
| `unstructuredDocumentInfo` | GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo | Unstructured document information. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata | Metadata of the document from the current chunk. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | Title of the document. |
| `uri` | string | Uri of the document. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `documentContexts` | `array<GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext>` | List of document contexts. The content will be used for Answer Generation. This is supposed to be the main content of the document that can be long and comprehensive. |
| `extractiveAnswers` | `array<GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer>` | Deprecated: This field is deprecated and will have no effect on the Answer generation. Please use document_contexts and extractive_segments fields. List of extractive answers. REST JSON field name of the replacement (a separate field with its own type; see its row): `documentContexts` (`document_contexts` in the description), `extractiveSegments` (`extractive_segments` in the description). |
| `extractiveSegments` | `array<GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment>` | List of extractive segments. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoDocumentContext` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Document content to be used for answer generation. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveAnswer` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Extractive answer content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfoExtractiveSegment` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Extractive segment content. |
| `pageIdentifier` | string | Page identifier. |

### `GoogleCloudDiscoveryengineV1AnswerQueryResponse` fields

| Field | Type | Description |
|---|---|---|
| `answer` | GoogleCloudDiscoveryengineV1Answer | Answer resource object. If AnswerQueryRequest.QueryUnderstandingSpec.QueryRephraserSpec.max_rephrase_steps is greater than 1, use Answer.name to fetch answer information using ConversationalSearchService.GetAnswer API. |
| `answerQueryToken` | string | A global unique ID used for logging. |
| `session` | GoogleCloudDiscoveryengineV1Session | Session resource object. It will be only available when session field is set and valid in the AnswerQueryRequest request. |

### `GoogleCloudDiscoveryengineV1AnswerQueryUnderstandingInfo` fields

| Field | Type | Description |
|---|---|---|
| `queryClassificationInfo` | `array<GoogleCloudDiscoveryengineV1AnswerQueryUnderstandingInfoQueryClassificationInfo>` | Query classification information. |

### `GoogleCloudDiscoveryengineV1AnswerQueryUnderstandingInfoQueryClassificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `positive` | boolean | Classification output. |
| `type` | string enum | Query classification type. Values: `TYPE_UNSPECIFIED`, `ADVERSARIAL_QUERY`, `NON_ANSWER_SEEKING_QUERY`, `JAIL_BREAKING_QUERY`, `NON_ANSWER_SEEKING_QUERY_V2`, `USER_DEFINED_CLASSIFICATION_QUERY`. |

### `GoogleCloudDiscoveryengineV1AnswerReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | GoogleCloudDiscoveryengineV1AnswerReferenceChunkInfo | Chunk information. |
| `structuredDocumentInfo` | GoogleCloudDiscoveryengineV1AnswerReferenceStructuredDocumentInfo | Structured document information. |
| `unstructuredDocumentInfo` | GoogleCloudDiscoveryengineV1AnswerReferenceUnstructuredDocumentInfo | Unstructured document information. |

### `GoogleCloudDiscoveryengineV1AnswerReferenceChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1AnswerReferenceChunkInfoDocumentMetadata | Document metadata. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1AnswerReferenceChunkInfoDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `pageIdentifier` | string | Page identifier. |
| `structData` | `map<string, any>` | The structured JSON metadata for the document. It is populated from the struct data from the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1AnswerReferenceStructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `structData` | `map<string, any>` | Structured search data. |
| `title` | string | Output only. The title of the document. |
| `uri` | string | Output only. The URI of the document. |

### `GoogleCloudDiscoveryengineV1AnswerReferenceUnstructuredDocumentInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunkContents` | `array<GoogleCloudDiscoveryengineV1AnswerReferenceUnstructuredDocumentInfoChunkContent>` | List of cited chunk contents derived from document content. |
| `document` | string | Document resource name. |
| `structData` | `map<string, any>` | The structured JSON metadata for the document. It is populated from the struct data from the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1AnswerReferenceUnstructuredDocumentInfoChunkContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Chunk textual content. |
| `pageIdentifier` | string | Page identifier. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1AnswerStep` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GoogleCloudDiscoveryengineV1AnswerStepAction>` | Actions. |
| `description` | string | The description of the step. |
| `state` | string enum | The state of the step. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`. |
| `thought` | string | The thought of the step. |

### `GoogleCloudDiscoveryengineV1AnswerStepAction` fields

| Field | Type | Description |
|---|---|---|
| `observation` | GoogleCloudDiscoveryengineV1AnswerStepActionObservation | Observation. |
| `searchAction` | GoogleCloudDiscoveryengineV1AnswerStepActionSearchAction | Search action. |

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservation` fields

| Field | Type | Description |
|---|---|---|
| `searchResults` | `array<GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResult>` | Search results observed by the search action, it can be snippets info or chunk info, depending on the citation type set by the user. |

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `chunkInfo` | `array<GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResultChunkInfo>` | If citation_type is CHUNK_LEVEL_CITATION and chunk mode is on, populate chunk info. |
| `document` | string | Document resource name. |
| `snippetInfo` | `array<GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResultSnippetInfo>` | If citation_type is DOCUMENT_LEVEL_CITATION, populate document level snippets. |
| `structData` | `map<string, any>` | Data representation. The structured JSON data for the document. It's populated from the struct data from the Document, or the Chunk in search result. |
| `title` | string | Title. |
| `uri` | string | URI for the document. |

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResultChunkInfo` fields

| Field | Type | Description |
|---|---|---|
| `chunk` | string | Chunk resource name. |
| `content` | string | Chunk textual content. |
| `relevanceScore` | number (float) | The relevance of the chunk for a given query. Values range from 0.0 (completely irrelevant) to 1.0 (completely relevant). This value is for informational purpose only. It may change for the same query and chunk at any time due to a model retraining or change in implementation. |

### `GoogleCloudDiscoveryengineV1AnswerStepActionObservationSearchResultSnippetInfo` fields

| Field | Type | Description |
|---|---|---|
| `snippet` | string | Snippet content. |
| `snippetStatus` | string | Status of the snippet defined by the search team. |

### `GoogleCloudDiscoveryengineV1AnswerStepActionSearchAction` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | The query to search. |

### `GoogleCloudDiscoveryengineV1AssistAnswer` fields

| Field | Type | Description |
|---|---|---|
| `assistSkippedReasons` | `array<string enum>` | Reasons for not answering the assist call. Values: `ASSIST_SKIPPED_REASON_UNSPECIFIED`, `NON_ASSIST_SEEKING_QUERY_IGNORED`, `CUSTOMER_POLICY_VIOLATION`. |
| `connectorDisplayNames` | `map<string, string>` | Output only. Maps an internal connector agent name (the machine identifier embedded in tool names, e.g. `custom_mcp__agent`) to the connector's human-readable display name. Populated at serving time for custom MCP / agent gateway connectors so user-facing surfaces (e.g. the tool-call chip) can show the connector name instead of its internal identifier. Empty when there are no such connectors. |
| `customerPolicyEnforcementResult` | GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResult | Optional. The field contains information about the various policy checks' results like the banned phrases or the Model Armor checks. This field is populated only if the assist call was skipped due to a policy violation. |
| `name` | string | Immutable. Identifier. Resource name of the `AssistAnswer`. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/assistAnswers/{assist_answer}` This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `replies` | `array<GoogleCloudDiscoveryengineV1AssistAnswerReply>` | Replies of the assistant. |
| `state` | string enum | State of the answer generation. Values: `STATE_UNSPECIFIED`, `IN_PROGRESS`, `FAILED`, `SUCCEEDED`, `SKIPPED`, `CANCELLED`. |
| `toolDisplayNames` | `map<string, string>` | Output only. Maps a tool name (for example, `Internal-KB-Search` or `custom_mcp__agent__Internal-KB-Search`) to its human-readable display title (for example, `@Internal-KB Search`), populated from MCP tool `title` or `annotations.title` metadata so user-facing surfaces can display the tool title instead of the raw function declaration identifier. Empty when no tool display titles are present. |

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `policyResults` | `array<GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult>` | Customer policy enforcement results. Populated only if the assist call was skipped due to a policy violation. It contains results from those filters that blocked the processing of the query. |
| `verdict` | string enum | Final verdict of the customer policy enforcement. If at least one policy blocked the processing, the verdict is BLOCK. If no policy blocked the processing but at least one flagged it, the verdict is FLAG. Values: `UNSPECIFIED`, `ALLOW`, `BLOCK`. |
| `violationSource` | string enum | Output only. The source of the violation. Values: `VIOLATION_SOURCE_UNSPECIFIED`, `SYSTEM`, `PROMPT`, `ATTACHMENT`. |

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhrases` | `array<string>` | The banned phrases that were found in the query or the answer. |

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | The error returned by Model Armor if the policy enforcement failed for some reason. |
| `modelArmorViolation` | string | The Model Armor violation that was found. |

### `GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultPolicyEnforcementResult` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhraseEnforcementResult` | GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultBannedPhraseEnforcementResult | The policy enforcement result for the banned phrase policy. |
| `modelArmorEnforcementResult` | GoogleCloudDiscoveryengineV1AssistAnswerCustomerPolicyEnforcementResultModelArmorEnforcementResult | The policy enforcement result for the Model Armor policy. |

### `GoogleCloudDiscoveryengineV1AssistAnswerReply` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time when the reply was created. |
| `groundedContent` | GoogleCloudDiscoveryengineV1AssistantGroundedContent | Possibly grounded response text or media from the assistant. |

### `GoogleCloudDiscoveryengineV1AssistUserMetadata` fields

| Field | Type | Description |
|---|---|---|
| `preferredLanguageCode` | string | Optional. Preferred language to be used for answering if language detection fails. Also used as the language of error messages created by actions, regardless of language detection results. |
| `timeZone` | string | Optional. IANA time zone, e.g. Europe/Budapest. |

### `GoogleCloudDiscoveryengineV1Assistant` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Represents the time when this Assistant was created. |
| `customerPolicy` | GoogleCloudDiscoveryengineV1AssistantCustomerPolicy | Optional. Customer policy for the assistant. |
| `defaultWebGroundingToggleOff` | boolean | Optional. This field controls the default web grounding toggle for end users if `web_grounding_type` is set to `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. By default, this field is set to false. If `web_grounding_type` is `WEB_GROUNDING_TYPE_GOOGLE_SEARCH` or `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`, end users will have web grounding enabled by default on UI. If true, grounding toggle will be disabled by default on UI. End users can still enable web grounding in the UI if web grounding is enabled. |
| `description` | string | Optional. Description for additional information. Expected to be shown on the configuration UI, not to the users of the assistant. |
| `displayName` | string | Required. The assistant display name. It must be a UTF-8 encoded string with a length limit of 128 characters. |
| `enabledTools` | `map<string, GoogleCloudDiscoveryengineV1AssistantToolList>` | Optional. The enabled tools on this assistant. The keys are data connector resource names, in the format `projects/{project}/locations/{location}/collections/{collection}/dataConnector`. The values are the tools that the admin enabled on that connector. Admins can selectively enable tools on any of the connectors that they created in the project. For example: { "projects/my-project/locations/global/collections/jira1/dataConnector": { "toolInfo": \[ { "toolName": "create_jira_issue", "toolDisplayName": "Create Jira issue" }, { "toolName": "update_jira_issue", "toolDisplayName": "Update Jira issue" } \] } } |
| `generationConfig` | GoogleCloudDiscoveryengineV1AssistantGenerationConfig | Optional. Configuration for the generation of the assistant response. |
| `name` | string | Immutable. Resource name of the assistant. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/assistants/{assistant}` It must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `updateTime` | string (google-datetime) | Output only. Represents the time when this Assistant was most recently updated. |
| `webGroundingType` | string enum | Optional. The type of web grounding to use. Values: `WEB_GROUNDING_TYPE_UNSPECIFIED`, `WEB_GROUNDING_TYPE_DISABLED`, `WEB_GROUNDING_TYPE_GOOGLE_SEARCH`, `WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GoogleCloudDiscoveryengineV1AssistantContent` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionResult` | GoogleCloudDiscoveryengineV1AssistantContentCodeExecutionResult | Result of executing an ExecutableCode. |
| `executableCode` | GoogleCloudDiscoveryengineV1AssistantContentExecutableCode | Code generated by the model that is meant to be executed. |
| `file` | GoogleCloudDiscoveryengineV1AssistantContentFile | A file, e.g., an audio summary. |
| `inlineData` | GoogleCloudDiscoveryengineV1AssistantContentBlob | Inline binary data. |
| `role` | string | The producer of the content. Can be "model" or "user". |
| `text` | string | Inline text. |
| `thought` | boolean | Optional. Indicates if the part is thought from the model. |

### `GoogleCloudDiscoveryengineV1AssistantContentBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. Raw bytes. |
| `mimeType` | string | Required. The media type (MIME type) of the generated data. |

### `GoogleCloudDiscoveryengineV1AssistantContentCodeExecutionResult` fields

| Field | Type | Description |
|---|---|---|
| `outcome` | string enum | Required. Outcome of the code execution. Values: `OUTCOME_UNSPECIFIED`, `OUTCOME_OK`, `OUTCOME_FAILED`, `OUTCOME_DEADLINE_EXCEEDED`. |
| `output` | string | Optional. Contains stdout when code execution is successful, stderr or other description otherwise. |

### `GoogleCloudDiscoveryengineV1AssistantContentExecutableCode` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | Required. The code content. Currently only supports Python. |

### `GoogleCloudDiscoveryengineV1AssistantContentFile` fields

| Field | Type | Description |
|---|---|---|
| `fileId` | string | Required. The file ID. |
| `mimeType` | string | Required. The media type (MIME type) of the file. |

### `GoogleCloudDiscoveryengineV1AssistantCustomerPolicy` fields

| Field | Type | Description |
|---|---|---|
| `bannedPhrases` | `array<GoogleCloudDiscoveryengineV1AssistantCustomerPolicyBannedPhrase>` | Optional. List of banned phrases. |
| `dataProtectionPolicy` | GoogleCloudDiscoveryengineV1DataProtectionPolicy | Optional. Data protection policy to be used for sanitizing file uploads. |
| `modelArmorConfig` | GoogleCloudDiscoveryengineV1AssistantCustomerPolicyModelArmorConfig | Optional. Model Armor configuration to be used for sanitizing user prompts and assistant responses. |

### `GoogleCloudDiscoveryengineV1AssistantCustomerPolicyBannedPhrase` fields

| Field | Type | Description |
|---|---|---|
| `ignoreDiacritics` | boolean | Optional. If true, diacritical marks (e.g., accents, umlauts) are ignored when matching banned phrases. For example, "cafe" would match "café". |
| `matchType` | string enum | Optional. Match type for the banned phrase. Values: `BANNED_PHRASE_MATCH_TYPE_UNSPECIFIED`, `SIMPLE_STRING_MATCH`, `WORD_BOUNDARY_STRING_MATCH`. `BANNED_PHRASE_MATCH_TYPE_UNSPECIFIED` defaults to `SIMPLE_STRING_MATCH`. |
| `phrase` | string | Required. The raw string content to be banned. |

### `GoogleCloudDiscoveryengineV1AssistantCustomerPolicyModelArmorConfig` fields

| Field | Type | Description |
|---|---|---|
| `failureMode` | string enum | Optional. Defines the failure mode for Model Armor sanitization. Values: `FAILURE_MODE_UNSPECIFIED`, `FAIL_OPEN`, `FAIL_CLOSED`. |
| `responseTemplate` | string | Optional. The resource name of the Model Armor template for sanitizing assistant responses. Format: `projects/{project}/locations/{location}/templates/{template_id}` If not specified, no sanitization will be applied to the assistant response. |
| `userPromptTemplate` | string | Optional. The resource name of the Model Armor template for sanitizing user prompts. Format: `projects/{project}/locations/{location}/templates/{template_id}` If not specified, no sanitization will be applied to the user prompt. |

### `GoogleCloudDiscoveryengineV1AssistantGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedModelIds` | `array<string>` | Optional. The list of models that are allowed to be used for assistant. |
| `defaultLanguage` | string | The default language to use for the generation of the assistant response. Use an ISO 639-1 language code such as `en`. If not specified, the language will be automatically detected. |
| `defaultModelId` | string | Optional. The default model to use for assistant. |
| `systemInstruction` | GoogleCloudDiscoveryengineV1AssistantGenerationConfigSystemInstruction | System instruction, also known as the prompt preamble for LLM calls. See also https://cloud.google.com/vertex-ai/generative-ai/docs/learn/prompts/system-instructions |

### `GoogleCloudDiscoveryengineV1AssistantGenerationConfigSystemInstruction` fields

| Field | Type | Description |
|---|---|---|
| `additionalSystemInstruction` | string | Optional. Additional system instruction that will be added to the default system instruction. |

### `GoogleCloudDiscoveryengineV1AssistantGroundedContent` fields

| Field | Type | Description |
|---|---|---|
| `citationMetadata` | GoogleCloudDiscoveryengineV1CitationMetadata | Source attribution of the generated content. See also https://cloud.google.com/vertex-ai/generative-ai/docs/learn/overview#citation_check |
| `content` | GoogleCloudDiscoveryengineV1AssistantContent | The content. |
| `textGroundingMetadata` | GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadata | Metadata for grounding based on text sources. |

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadata` fields

| Field | Type | Description |
|---|---|---|
| `references` | `array<GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataReference>` | References for the grounded text. |
| `segments` | `array<GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataSegment>` | Grounding information for parts of the text. |
| `visualSegments` | `array<GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataVisualSegment>` | Grounding information for parts of the visual content. |

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataReference` fields

| Field | Type | Description |
|---|---|---|
| `chunkMetadata` | `map<string, any>` | Output only. Generic structured chunk metadata from upstream data source connectors. |
| `codeSnippet` | string | Chunk of code snippet from the referenced document. |
| `content` | string | Referenced text content. |
| `documentMetadata` | GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata | Document metadata. |

### `GoogleCloudDiscoveryengineV1AssistantGroundedContentTextGroundingMetadataReferenceDocumentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `document` | string | Document resource name. |
| `domain` | string | Domain name from the document URI. Note that the `uri` field may contain a URL that redirects to the actual website, in which case this will contain the domain name of the target site. |
| `language` | string enum | — Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`, `SQL`. |
| `mimeType` | string | The mime type of the document. https://www.iana.org/assignments/media-types/media-types.xhtml. |
| `pageIdentifier` | string | Page identifier. |
| `title` | string | Title. |
| `uri` | string | URI for the document. It may contain a URL that redirects to the actual website. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Replaced links: the Discovery descriptions of these fields link Cloud Retail API guides (https://cloud.google.com/retail/docs/boosting#boost and https://cloud.google.com/retail/docs/filter-and-order), which describe the Retail API (Vertex AI Search for commerce); this page points to the Agent Search guides of this skill instead. Check the boost, order and filter syntax there before you build a request.
- Added to the Discovery description: the `asynchronousMode` description says "Streaming Answer API will be supported." in the future tense; the v1, v1beta and v1alpha Discovery documents define `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer`, which takes the same `AnswerQueryRequest`, so use it to stream answers instead of the deprecated asynchronous mode. The client changes: instead of receiving an answer or session name and polling `GetAnswer` / `GetSession`, it reads a stream of `AnswerQueryResponse` messages; and the streaming answer guide (`references/answers-summaries/stream-answer.md`) says "Only Gemini models can be used with the streaming answer method.".
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudDiscoveryengineV1AnswerQueryRequest.asynchronousMode` (v1) (`deprecated: true` in the Discovery document and its description). The Discovery document states no replacement.
- Deprecated: `GoogleCloudDiscoveryengineV1AnswerQueryRequestSearchSpecSearchResultListSearchResultUnstructuredDocumentInfo.extractiveAnswers` (v1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: This field is deprecated and will have no effect on the Answer generation." "Please use document_contexts and extractive_segments fields." REST JSON field name of the replacement (a separate field with its own type; see its row): `documentContexts` (`document_contexts` in the description), `extractiveSegments` (`extractive_segments` in the description).
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
