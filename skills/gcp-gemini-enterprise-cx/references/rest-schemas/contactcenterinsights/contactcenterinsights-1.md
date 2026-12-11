---
source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1
---

# Contact Center AI Insights API message schemas (contactcenterinsights) (part 1/5)

## Signature / Usage

Message types in the `schemas` of the v1 Discovery document. Not all of them are referenced by the methods listed under `references/rest/contactcenterinsights/`: the `V1alpha1` and `V1main` copies are not, so to look up a request or response, use the full type name in the method entry.

### `GoogleCloudCesV1mainAgentTransfer`

- Represents an event indicating the transfer of a conversation to a different agent.
- Version: v1

### `GoogleCloudCesV1mainBlob`

- Represents a blob input or output in the conversation.
- Version: v1

### `GoogleCloudCesV1mainChunk`

- A chunk of content within a message.
- Version: v1

### `GoogleCloudCesV1mainEndSession`

- Indicates the session has terminated, due to either successful completion (e.g. user says "Good bye!" ) or an agent escalation. The agent will not process any further inputs after session is terminated and the client should half-close and disconnect after receiving all remaining responses from the agent.
- Version: v1

### `GoogleCloudCesV1mainImage`

- Represents an image input or output in the conversation.
- Version: v1

### `GoogleCloudCesV1mainMessage`

- A message within a conversation.
- Version: v1

### `GoogleCloudCesV1mainSpan`

- A span is a unit of work or a single operation during the request processing.
- Version: v1

### `GoogleCloudCesV1mainToolCall`

- Request for the client or the agent to execute the specified tool.
- Version: v1

### `GoogleCloudCesV1mainToolResponse`

- The execution result of a specific tool from the client or the agent.
- Version: v1

### `GoogleCloudCesV1mainToolsetTool`

- A tool that is created from a toolset.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Analysis`

- The analysis resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnalysisResult`

- The result of an analysis.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnalysisResultCallAnalysisMetadata`

- Call-specific metadata created during analysis.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnalysisRule`

- The CCAI Insights project wide analysis rule. This rule will be applied to all conversations that match the filter defined in the rule. For a conversation matches the filter, the annotators specified in the rule will be run. If a conversation matches multiple rules, a union of all the annotators will be run. One project can have multiple analysis rules.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnnotationBoundary`

- A point in a conversation that marks the start or the end of an annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnnotatorSelector`

- Selector of all available annotators and phrase matchers to run.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnnotatorSelectorQaConfig`

- Configuration for the QA feature.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnnotatorSelectorQaConfigScorecardList`

- Container for a list of scorecards.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnnotatorSelectorSummarizationConfig`

- Configuration for summarization.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AnswerFeedback`

- The feedback that the customer has about a certain answer in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AppealAssessmentRequest`

- The message to appeal an assessment.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1ArticleSuggestionData`

- Agent Assist Article Suggestion data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Assessment`

- The assessment resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AssessmentRule`

- The CCAI Insights project wide assessment rule. This assessment rule will be applied to all conversations from the previous sampling cycle that match the sample rule defined in the assessment rule. One project can have multiple assessment rules.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AuthorizedView`

- An AuthorizedView represents a view of accessible Insights resources (for example, Conversation and Scorecard). Who have read access to the AuthorizedView resource will have access to these Insight resources as well.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AuthorizedViewSet`

- An AuthorizedViewSet contains a set of AuthorizedView resources.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AutoLabelingRule`

- Rule for auto-labeling conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1AutoLabelingRuleLabelingCondition`

- Condition for auto-labeling conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsMetadata`

- The metadata for a bulk analyze conversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsRequest`

- The request to analyze conversations in bulk.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsResponse`

- The response for a bulk analyze conversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDeleteConversationsMetadata`

- The metadata for a bulk delete conversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDeleteConversationsRequest`

- The request to delete conversations in bulk.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDeleteConversationsResponse`

- The response for a bulk delete conversations operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsMetadata`

- Metadata for the BulkDeleteFeedbackLabels endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsRequest`

- Request for the BulkDeleteFeedbackLabels endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsResponse`

- Response for the BulkDeleteFeedbackLabels endpoint.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsMetadata`

- Metadata for the BulkDownloadFeedbackLabel endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsMetadataDownloadStats`

- Statistics for BulkDownloadFeedbackLabels operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest`

- Request for the BulkDownloadFeedbackLabel endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequestGcsDestination`

- Google Cloud Storage Object details to write the feedback labels to.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequestSheetsDestination`

- Google Sheets document details to write the feedback labels to.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsResponse`

- Response for the BulkDownloadFeedbackLabel endpoint.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequest`

- The request for bulk uploading feedback labels.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequestGcsSource`

- Google Cloud Storage Object details to get the feedback label file from.
- Version: v1

### `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequestSheetsSource`

- Google Sheets document details to get the feedback label file from.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CalculateIssueModelStatsResponse`

- Response of querying an issue model's statistics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CalculateStatsRequest`

- The request for calculating conversation statistics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CalculateStatsResponse`

- The response for calculating conversation statistics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CalculateStatsResponseTimeSeries`

- A time series representing conversations over time.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CalculateStatsResponseTimeSeriesInterval`

- A single interval in a time series.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CallAnnotation`

- A piece of metadata that applies to a window of a call.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CesEndSessionAnnotation`

- The CES end session annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CesTurnAnnotation`

- The CES diagnostic information.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Chart`

- Configurable dashboard's widget that displays data as a chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ChartAction`

- The action to be taken when the chart is clicked.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ChartDataSource`

- The request data for visualizing the dataset in the chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConstraintEvaluationResult`

- The result of testing a constraint expression on a pair of conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConstraintEvaluationResultRuleConstraintResult`

- The result of a single constraint rule on the pair of conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Container`

- Configurable dashboard's container. Container can contain multiple widgets.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Conversation`

- The conversation resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationCallMetadata`

- Call-specific metadata.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationCorrelationInfo`

- Info for correlating across conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationCorrelationResult`

- The result of testing correlation config on a single conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationCorrelationResultRuleCorrelationResult`

- The result of a single correlation rule.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationDataOptions`

- Options for configuring what metadata is included in the conversation data used in QAI and Discovery Engine.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationDataSource`

- The conversation source, which is a combination of transcript and audio.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationDataSourceTurnLevelAudio`

- A wrapper for holding the audio for any given turn.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationLevelSentiment`

- One channel of conversation-level sentiment data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationLevelSilence`

- Conversation-level silence data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationParticipant`

- The call participant speaking for a given utterance.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationQualityMetadata`

- Conversation metadata related to quality management.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationQualityMetadataAgentInfo`

- Information about an agent involved in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationSummarizationSuggestionData`

- Conversation summarization suggestion data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscript`

- A message representing the transcript of a conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegment`

- A segment of a full transcript.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata`

- Metadata from Dialogflow relating to the current transcript segment.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPart`

- A structured component/part of a transcript segment.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartChip`

- A suggestion chip.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartCitationPart`

- A citation part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart`

- A custom payload part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartLinkPart`

- A link part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartListItem`

- An item in a list.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartListPart`

- A list part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart`

- A media part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartProduct`

- A product in a product collection.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart`

- A product collection part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart`

- A suggestion chips part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTablePart`

- A table part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTableRow`

- A row in a table.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTextPart`

- A text part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart`

- A thought part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentWordInfo`

- Word-level info for words in a transcript.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CorrelationConfig`

- A configuration that defines how to correlate conversations for a given a given project.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CorrelationRule`

- A correlation rule that defines how to join conversations for a given correlation type.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CorrelationTypeConfig`

- A list of correlation rules for a given correlation type.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CreateAnalysisOperationMetadata`

- Metadata for a create analysis operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CreateIssueMetadata`

- Metadata for creating an issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CreateIssueModelMetadata`

- Metadata for creating an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CreateIssueModelRequest`

- The request to create an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1CreateIssueRequest`

- The request to create an issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Dashboard`

- Configurable dashboard
- Version: v1

### `GoogleCloudContactcenterinsightsV1Dataset`

- Dataset resource represents a collection of conversations that may be bounded (Static Dataset, e.g. golden dataset for training), or unbounded (Dynamic Dataset, e.g. live traffic, or agent training traffic)
- Version: v1

### `GoogleCloudContactcenterinsightsV1DateRangeConfig`

- Date range configuration for dashboard charts.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DateRangeConfigRelativeDateRange`

- Relative date range configuration.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DeleteIssueModelMetadata`

- Metadata for deleting an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DeleteIssueModelRequest`

- The request to delete an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DeleteQaQuestionTagMetadata`

- The metadata for deleting a QaQuestionTag Resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DeleteQaQuestionTagRequest`

- The request for deleting a QaQuestionTag.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DeployIssueModelMetadata`

- Metadata for deploying an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DeployIssueModelRequest`

- The request to deploy an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DeployIssueModelResponse`

- The response to deploy an issue model.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1DeployQaScorecardRevisionRequest`

- The request to deploy a QaScorecardRevision
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1DialogflowIntent`

- The data for a Dialogflow intent. Represents a detected intent in the conversation, e.g. MAKES_PROMISE.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DialogflowInteractionData`

- Dialogflow interaction data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DialogflowSource`

- A Dialogflow source of conversation data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Dimension`

- A dimension determines the grouping key for the query. In SQL terms, these would be part of both the "SELECT" and "GROUP BY" clauses.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionAgentDimensionMetadata`

- Metadata about the agent dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionClientSentimentCategoryDimensionMetadata`

- Metadata about the client sentiment category dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionConversationProfileDimensionMetadata`

- Metadata about the conversation profile dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionConversationalAgentsPlaybookDimensionMetadata`

- Metadata about the Conversational Agents playbook dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionConversationalAgentsToolDimensionMetadata`

- Metadata about the Conversational Agents tool dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionIssueDimensionMetadata`

- Metadata about the issue dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionLabelDimensionMetadata`

- Metadata about conversation labels.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionMediumDimensionMetadata`

- Metadata about the conversation medium dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionQaQuestionAnswerDimensionMetadata`

- Metadata about the QA question-answer dimension. This is useful for showing the answer distribution for questions for a given scorecard.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionQaQuestionDimensionMetadata`

- Metadata about the QA question dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1DimensionQaScorecardDimensionMetadata`

- Metadata about the QA scorecard dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1EncryptionSpec`

- A customer-managed encryption key specification that can be applied to all created resources (e.g. `Conversation`).
- Version: v1

### `GoogleCloudContactcenterinsightsV1Entity`

- The data for an entity annotation. Represents a phrase in the conversation that is a known entity, such as a person, an organization, or location.
- Version: v1

### `GoogleCloudContactcenterinsightsV1EntityMentionData`

- The data for an entity mention annotation. This represents a mention of an `Entity` in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExactMatchConfig`

- Exact match configuration.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExportInsightsDataMetadata`

- Metadata for an export insights operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExportInsightsDataRequest`

- The request to export insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExportInsightsDataRequestBigQueryDestination`

- A BigQuery Table Reference.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExportInsightsDataResponse`

- Response for an export insights operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1ExportIssueModelMetadata`

- Metadata used for export issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExportIssueModelRequest`

- Request to export an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExportIssueModelRequestGcsDestination`

- Google Cloud Storage Object URI to save the issue model to.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ExportIssueModelResponse`

- Response from export issue model
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### Shape of `GoogleCloudCesV1mainAgentTransfer`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "displayName": "string",
  "targetAgent": "string"
}
```

### Example `GoogleCloudCesV1mainAgentTransfer` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `TARGET_AGENT`; replace it with your value.

```json
{
  "displayName": "",
  "targetAgent": "TARGET_AGENT"
}
```

## Options / Props

### `GoogleCloudCesV1mainAgentTransfer` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. Display name of the agent. |
| `targetAgent` | string | Required. The agent to which the conversation is being transferred. The agent will handle the conversation from this point forward. Format: `projects/{project}/locations/{location}/apps/{app}/agents/{agent}` |

### `GoogleCloudCesV1mainBlob` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Required. Raw bytes of the blob. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. |

### `GoogleCloudCesV1mainChunk` fields

| Field | Type | Description |
|---|---|---|
| `agentTransfer` | GoogleCloudCesV1mainAgentTransfer | Optional. Agent transfer event. |
| `blob` | GoogleCloudCesV1mainBlob | Optional. Blob data. |
| `defaultVariables` | `map<string, any>` | A struct represents default variables at the start of the conversation, keyed by variable names. |
| `image` | GoogleCloudCesV1mainImage | Optional. Image data. |
| `payload` | `map<string, any>` | Optional. Custom payload data. |
| `text` | string | Optional. Text data. |
| `toolCall` | GoogleCloudCesV1mainToolCall | Optional. Tool execution request. |
| `toolResponse` | GoogleCloudCesV1mainToolResponse | Optional. Tool execution response. |
| `transcript` | string | Optional. Transcript associated with the audio. |
| `updatedVariables` | `map<string, any>` | A struct represents variables that were updated in the conversation, keyed by variable names. |

### `GoogleCloudCesV1mainEndSession` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | `map<string, any>` | Optional. Provides additional information about the end session signal, such as the reason for ending the session. |

### `GoogleCloudCesV1mainImage` fields

| Field | Type | Description |
|---|---|---|
| `altText` | string | Optional. The alternative text for the image. |
| `data` | string (byte) | Required. Raw bytes of the image. |
| `mimeType` | string | Required. The IANA standard MIME type of the source data. Supported image types includes: \* image/png \* image/jpeg \* image/webp |

### `GoogleCloudCesV1mainMessage` fields

| Field | Type | Description |
|---|---|---|
| `chunks` | `array<GoogleCloudCesV1mainChunk>` | Optional. Content of the message as a series of chunks. |
| `eventTime` | string (google-datetime) | Optional. Timestamp when the message was sent or received. Should not be used if the message is part of an example. |
| `role` | string | Optional. The role within the conversation, e.g., user, agent. |

### `GoogleCloudCesV1mainSpan` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, any>` | Output only. Key-value attributes associated with the span. |
| `childSpans` | `array<GoogleCloudCesV1mainSpan>` | Output only. The child spans that are nested under this span. |
| `duration` | string (google-duration) | Output only. The duration of the span. |
| `endTime` | string (google-datetime) | Output only. The end time of the span. |
| `name` | string | Output only. The name of the span. |
| `startTime` | string (google-datetime) | Output only. The start time of the span. |

### `GoogleCloudCesV1mainToolCall` fields

| Field | Type | Description |
|---|---|---|
| `agentName` | string | Output only. Human-readable name of the agent that issued this call, e.g. "Contract Architect". Empty when the root agent issued it. |
| `args` | `map<string, any>` | Optional. The input parameters and values for the tool in JSON object format. |
| `displayName` | string | Output only. Display name of the tool. |
| `id` | string | Optional. The unique identifier of the tool call. If populated, the client should return the execution result with the matching ID in ToolResponse. |
| `parentToolCallId` | string | Output only. The id of the tool call that caused this one, when it was issued by a sub-agent working on behalf of a parent call. Empty for top-level calls. Lets a client group a sub-agent's work under the call that started it instead of rendering every step as a sibling. |
| `targetApp` | string | Output only. The app this call targets, derived by the assistant from the call's resource arguments: an app resource name, `PROJECT` for location-scoped tools, or empty for session-local tools. Set only in project-scoped assistant sessions. |
| `tool` | string | Optional. The name of the tool to execute. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` |
| `toolsetTool` | GoogleCloudCesV1mainToolsetTool | Optional. The toolset tool to execute. |

### `GoogleCloudCesV1mainToolResponse` fields

| Field | Type | Description |
|---|---|---|
| `agentName` | string | Output only. Human-readable name of the agent that issued this call, e.g. "Contract Architect". Empty when the root agent issued it. |
| `displayName` | string | Output only. Display name of the tool. |
| `id` | string | Optional. The matching ID of the tool call the response is for. |
| `parentToolCallId` | string | Output only. The id of the tool call that caused this one, when it was issued by a sub-agent working on behalf of a parent call. Empty for top-level calls. Lets a client group a sub-agent's work under the call that started it instead of rendering every step as a sibling. |
| `response` | `map<string, any>` | Required. The tool execution result in JSON object format. Use "output" key to specify tool response and "error" key to specify error details (if any). If "output" and "error" keys are not specified, then whole "response" is treated as tool execution result. |
| `targetApp` | string | Output only. The app the executed tool targeted; mirrors ToolCall.target_app. |
| `tool` | string | Optional. The name of the tool to execute. Format: `projects/{project}/locations/{location}/apps/{app}/tools/{tool}` |
| `toolsetTool` | GoogleCloudCesV1mainToolsetTool | Optional. The toolset tool that got executed. |

### `GoogleCloudCesV1mainToolsetTool` fields

| Field | Type | Description |
|---|---|---|
| `toolId` | string | Optional. The tool ID to filter the tools to retrieve the schema for. |
| `toolset` | string | Required. The resource name of the Toolset from which this tool is derived. Format: `projects/{project}/locations/{location}/apps/{app}/toolsets/{toolset}` |

### `GoogleCloudContactcenterinsightsV1Analysis` fields

| Field | Type | Description |
|---|---|---|
| `analysisResult` | GoogleCloudContactcenterinsightsV1AnalysisResult | Output only. The result of the analysis, which is populated when the analysis finishes. |
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1AnnotatorSelector | To select the annotators to run and the phrase matchers to use (if any). If not specified, all annotators will be run. |
| `createTime` | string (google-datetime) | Output only. The time at which the analysis was created, which occurs when the long-running operation completes. |
| `name` | string | Immutable. The resource name of the analysis. Format: projects/{project}/locations/{location}/conversations/{conversation}/analyses/{analysis} |
| `requestTime` | string (google-datetime) | Output only. The time at which the analysis was requested. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |

### `GoogleCloudContactcenterinsightsV1AnalysisResult` fields

| Field | Type | Description |
|---|---|---|
| `callAnalysisMetadata` | GoogleCloudContactcenterinsightsV1AnalysisResultCallAnalysisMetadata | Call-specific metadata created by the analysis. |
| `endTime` | string (google-datetime) | The time at which the analysis ended. |

### `GoogleCloudContactcenterinsightsV1AnalysisResultCallAnalysisMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GoogleCloudContactcenterinsightsV1CallAnnotation>` | A list of call annotations that apply to this call. |
| `entities` | `map<string, GoogleCloudContactcenterinsightsV1Entity>` | All the entities in the call. |
| `intents` | `map<string, GoogleCloudContactcenterinsightsV1Intent>` | All the matched intents in the call. |
| `issueModelResult` | GoogleCloudContactcenterinsightsV1IssueModelResult | Overall conversation-level issue modeling result. |
| `phraseMatchers` | `map<string, GoogleCloudContactcenterinsightsV1PhraseMatchData>` | All the matched phrase matchers in the call. |
| `qaScorecardResults` | `array<GoogleCloudContactcenterinsightsV1QaScorecardResult>` | Results of scoring QaScorecards. |
| `sentiments` | `array<GoogleCloudContactcenterinsightsV1ConversationLevelSentiment>` | Overall conversation-level sentiment for each channel of the call. |
| `silence` | GoogleCloudContactcenterinsightsV1ConversationLevelSilence | Overall conversation-level silence during the call. |

### `GoogleCloudContactcenterinsightsV1AnalysisRule` fields

| Field | Type | Description |
|---|---|---|
| `active` | boolean | If true, apply this rule to conversations. Otherwise, this rule is inactive and saved as a draft. |
| `analysisPercentage` | number (double) | Percentage of conversations that we should apply this analysis setting automatically, between \[0, 1\]. For example, 0.1 means 10%. Conversations are sampled in a determenestic way. The original runtime_percentage & upload percentage will be replaced by defining filters on the conversation. |
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1AnnotatorSelector | Selector of annotators to run and the phrase matchers to use for conversations that matches the `conversationFilter` (`conversation_filter` in the description). If not specified, NO annotators will be run. |
| `conversationFilter` | string | Filter for the conversations that should apply this analysis rule. An empty filter means this analysis rule applies to all conversations. Refer to https://cloud.google.com/contact-center/insights/docs/filtering for details. |
| `createTime` | string (google-datetime) | Output only. The time at which this analysis rule was created. |
| `displayName` | string | Display Name of the analysis rule. |
| `name` | string | Identifier. The resource name of the analysis rule. Format: projects/{project}/locations/{location}/analysisRules/{analysis_rule} |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which this analysis rule was updated. |

### `GoogleCloudContactcenterinsightsV1AnnotationBoundary` fields

| Field | Type | Description |
|---|---|---|
| `transcriptIndex` | integer (int32) | The index in the sequence of transcribed pieces of the conversation where the boundary is located. This index starts at zero. |
| `wordIndex` | integer (int32) | The word index of this boundary with respect to the first word in the transcript piece. This index starts at zero. |

### `GoogleCloudContactcenterinsightsV1AnnotatorSelector` fields

| Field | Type | Description |
|---|---|---|
| `issueModels` | `array<string>` | The issue model to run. If not provided, the most recently deployed topic model will be used. The provided issue model will only be used for inference if the issue model is deployed and if `runIssueModelAnnotator` (`run_issue_model_annotator` in the description) is set to true. If more than one issue model is provided, only the first provided issue model will be used for inference. |
| `phraseMatchers` | `array<string>` | The list of phrase matchers to run. If not provided, all active phrase matchers will be used. If inactive phrase matchers are provided, they will not be used. Phrase matchers will be run only if `runPhraseMatcherAnnotator` (`run_phrase_matcher_annotator` in the description) is set to true. Format: projects/{project}/locations/{location}/phraseMatchers/{phrase_matcher} |
| `qaConfig` | GoogleCloudContactcenterinsightsV1AnnotatorSelectorQaConfig | Configuration for the QA annotator. |
| `runAutoLabelingAnnotator` | boolean | Optional. Whether to run the auto-labeling annotator. If true, the auto-labeling annotator will be run. This is a non-billable operation designed for fixing or backfilling custom labels. |
| `runEntityAnnotator` | boolean | Whether to run the entity annotator. |
| `runIntentAnnotator` | boolean | Whether to run the intent annotator. |
| `runInterruptionAnnotator` | boolean | Whether to run the interruption annotator. |
| `runIssueModelAnnotator` | boolean | Whether to run the issue model annotator. A model should have already been deployed for this to take effect. |
| `runPhraseMatcherAnnotator` | boolean | Whether to run the active phrase matcher annotator(s). |
| `runQaAnnotator` | boolean | Whether to run the QA annotator. |
| `runSentimentAnnotator` | boolean | Whether to run the sentiment annotator. |
| `runSilenceAnnotator` | boolean | Whether to run the silence annotator. |
| `runSummarizationAnnotator` | boolean | Whether to run the summarization annotator. |
| `summarizationConfig` | GoogleCloudContactcenterinsightsV1AnnotatorSelectorSummarizationConfig | Configuration for the summarization annotator. |

### `GoogleCloudContactcenterinsightsV1AnnotatorSelectorQaConfig` fields

| Field | Type | Description |
|---|---|---|
| `scorecardList` | GoogleCloudContactcenterinsightsV1AnnotatorSelectorQaConfigScorecardList | A manual list of scorecards to score. |

### `GoogleCloudContactcenterinsightsV1AnnotatorSelectorQaConfigScorecardList` fields

| Field | Type | Description |
|---|---|---|
| `qaScorecardRevisions` | `array<string>` | List of QaScorecardRevisions. |

### `GoogleCloudContactcenterinsightsV1AnnotatorSelectorSummarizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `conversationProfile` | string | Resource name of the Dialogflow conversation profile. Format: projects/{project}/locations/{location}/conversationProfiles/{conversation_profile} |
| `generator` | string | The resource name of the existing created generator. Official example: `projects/PROJECT_ID/locations/global/generators/generator_id` (other locations are not confirmed; see Notes). |
| `summarizationModel` | string enum | Default summarization model to be used. Values: `SUMMARIZATION_MODEL_UNSPECIFIED`, `BASELINE_MODEL` (deprecated; use `generator`, see Notes), `BASELINE_MODEL_V2_0` (deprecated; use `generator`, see Notes). |

### `GoogleCloudContactcenterinsightsV1AnswerFeedback` fields

| Field | Type | Description |
|---|---|---|
| `clicked` | boolean | Indicates whether an answer or item was clicked by the human agent. |
| `correctnessLevel` | string enum | The correctness level of an answer. Values: `CORRECTNESS_LEVEL_UNSPECIFIED`, `NOT_CORRECT`, `PARTIALLY_CORRECT`, `FULLY_CORRECT`. |
| `displayed` | boolean | Indicates whether an answer or item was displayed to the human agent in the agent desktop UI. |

### `GoogleCloudContactcenterinsightsV1ArticleSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (float) | The system's confidence score that this article is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Article Suggestion and the document that it originates from. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `source` | string | The knowledge document that this answer was extracted from. Format: projects/{project}/knowledgeBases/{knowledge_base}/documents/{document} |
| `title` | string | Article title. |
| `uri` | string | Article URI. |

### `GoogleCloudContactcenterinsightsV1Assessment` fields

| Field | Type | Description |
|---|---|---|
| `agentInfo` | GoogleCloudContactcenterinsightsV1ConversationQualityMetadataAgentInfo | Information about the agent the assessment is for. |
| `createTime` | string (google-datetime) | Output only. The time at which the assessment was created. |
| `name` | string | Identifier. The resource name of the assessment. Format: projects/{project}/locations/{location}/conversations/{conversation}/assessments/{assessment} |
| `state` | string enum | Output only. The state of the assessment. Values: `STATE_UNSPECIFIED`, `DRAFT`, `PUBLISHED`, `APPEALED`, `FINALIZED`. |
| `updateTime` | string (google-datetime) | Output only. The time at which the assessment was last updated. |

### `GoogleCloudContactcenterinsightsV1AssessmentRule` fields

| Field | Type | Description |
|---|---|---|
| `active` | boolean | If true, apply this rule to conversations. Otherwise, this rule is inactive. |
| `createTime` | string (google-datetime) | Output only. The time at which this assessment rule was created. |
| `displayName` | string | Display Name of the assessment rule. |
| `name` | string | Identifier. The resource name of the assessment rule. Format: projects/{project}/locations/{location}/assessmentRules/{assessment_rule} |
| `sampleRule` | GoogleCloudContactcenterinsightsV1SampleRule | The sample rule for the assessment rule. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `scheduleInfo` | GoogleCloudContactcenterinsightsV1ScheduleInfo | Schedule info for the assessment rule. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which this assessment rule was updated. |

### `GoogleCloudContactcenterinsightsV1AuthorizedView` fields

| Field | Type | Description |
|---|---|---|
| `conversationFilter` | string | A filter to reduce conversation results to a specific subset. The AuthorizedView's assigned permission (read/write) could be applied to the subset of conversations. If `conversationFilter` (`conversation_filter` in the description) is empty, there is no restriction on the conversations that the AuthorizedView can access. Having \*authorizedViews.get\* access to the AuthorizedView means having the same read/write access to the Conversations (as well as metadata/annotations linked to the conversation) that this AuthorizedView has. |
| `createTime` | string (google-datetime) | Output only. The time at which the authorized view was created. |
| `displayName` | string | Display Name. Limit 64 characters. |
| `name` | string | Identifier. The resource name of the AuthorizedView. Format: projects/{project}/locations/{location}/authorizedViewSets/{authorized_view_set}/authorizedViews/{authorized_view} |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the authorized view was updated. |

### `GoogleCloudContactcenterinsightsV1AuthorizedViewSet` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time. |
| `displayName` | string | Display Name. Limit 64 characters. |
| `name` | string | Identifier. The resource name of the AuthorizedViewSet. Format: projects/{project}/locations/{location}/authorizedViewSets/{authorized_view_set} |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. Update time. |

### `GoogleCloudContactcenterinsightsV1AutoLabelingRule` fields

| Field | Type | Description |
|---|---|---|
| `active` | boolean | Whether the rule is active. |
| `conditions` | `array<GoogleCloudContactcenterinsightsV1AutoLabelingRuleLabelingCondition>` | Conditions to apply for auto-labeling the `labelKey` (`label_key` in the description). Representing sequential block of if .. else if .. else statements. The value of the first matching condition will be used. |
| `createTime` | string (google-datetime) | Output only. The time at which this rule was created. |
| `description` | string | The description of the rule. |
| `displayName` | string | The user-provided display name of the rule. |
| `labelKey` | string | The label key. This is also the {auto_labeling_rule} in the resource name. Only settable if `labelKeyType` (`label_key_type` in the description) is LABEL_KEY_TYPE_CUSTOM. |
| `labelKeyType` | string enum | The type of the label key. Values: `LABEL_KEY_TYPE_UNSPECIFIED`, `LABEL_KEY_TYPE_CUSTOM`. |
| `name` | string | Identifier. The resource name of the auto-labeling rule. Format: projects/{project}/locations/{location}/autoLabelingRules/{auto_labeling_rule} |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the rule was updated. |

### `GoogleCloudContactcenterinsightsV1AutoLabelingRuleLabelingCondition` fields

| Field | Type | Description |
|---|---|---|
| `condition` | string | A optional CEL expression to be evaluated as a boolean value. Once evaluated as true, then we will proceed with the value evaluation. An empty condition will be auto evaluated as true. |
| `value` | string | CEL expression to be evaluated as the value. |

### `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedAnalysesCount` | integer (int32) | The number of requested analyses that have completed successfully so far. |
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `failedAnalysesCount` | integer (int32) | The number of requested analyses that have failed so far. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during bulk analyze operation that might cause the operation output to be incomplete. |
| `relabel` | boolean | Output only. Deprecated: Use `request.annotator_selector.run_auto_labeling_annotator` instead. If true, the labeling rules will be re-evaluated for the conversations. REST JSON path of the replacement: `request.annotatorSelector.runAutoLabelingAnnotator` (`request.annotator_selector.run_auto_labeling_annotator` in the description). |
| `request` | GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsRequest | The original request for bulk analyze. |
| `totalRequestedAnalysesCount` | integer (int32) | Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysisPercentage` (`analysis_percentage` in the description) in the request. |

### `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `analysisPercentage` | number (float) | Required. Percentage of selected conversation to analyze, between \[0, 100\]. |
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1AnnotatorSelector | To select the annotators to run and the phrase matchers to use (if any). If not specified, all annotators will be run. |
| `filter` | string | Required. Filter used to select the subset of conversations to analyze. |
| `parent` | string | Required. The parent resource to create analyses in. |
| `relabel` | boolean | Optional. Deprecated: Use `annotator_selector.run_auto_labeling_annotator` instead. If true, the labeling rules will be re-evaluated for the conversations. REST JSON path of the replacement: `annotatorSelector.runAutoLabelingAnnotator` (`annotator_selector.run_auto_labeling_annotator` in the description). |

### `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `failedAnalysisCount` | integer (int32) | Count of failed analyses. |
| `successfulAnalysisCount` | integer (int32) | Count of successful analyses. |

### `GoogleCloudContactcenterinsightsV1BulkDeleteConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during bulk delete conversations operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1BulkDeleteConversationsRequest | The original request for bulk delete. |

### `GoogleCloudContactcenterinsightsV1BulkDeleteConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter used to select the subset of conversations to delete. |
| `force` | boolean | If set to true, all of this conversation's analyses will also be deleted. Otherwise, the request will only succeed if the conversation has no analyses. |
| `maxDeleteCount` | integer (int32) | Maximum number of conversations to delete. |
| `parent` | string | Required. The parent resource to delete conversations from. Format follows the method route: `projects/{project}/locations/{location}` for `locations.conversations.bulkDelete`, `projects/{project}/locations/{location}/datasets/{dataset}` for `locations.datasets.conversations.bulkDelete` (corrected; see Notes and the method tables in references/rest/contactcenterinsights). |

### `GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during deletion operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsRequest | Output only. The original request for delete. |

### `GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `parent` | string | Required. The parent resource of the existing feedback labels to delete (corrected; see Notes). Its format follows the method route (location or dataset). |

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `downloadStats` | GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsMetadataDownloadStats | Output only. Statistics for BulkDownloadFeedbackLabels operation. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during ingest operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest | Output only. The original request for download. |

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsMetadataDownloadStats` fields

| Field | Type | Description |
|---|---|---|
| `fileNames` | `array<string>` | Output only. Full name of the files written to Cloud storage. |
| `processedObjectCount` | integer (int32) | The number of objects processed during the download operation. |
| `successfulDownloadCount` | integer (int32) | The number of new feedback labels downloaded during this operation. Different from "processed" because some labels might not be downloaded because an error. |
| `totalFilesWritten` | integer (int32) | Total number of files written to the provided Cloud Storage bucket. |

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversationFilter` | string | Optional. Filter parent conversations to download feedback labels for. When specified, the feedback labels will be downloaded for the conversations that match the filter. If `templateQaScorecardId` (`template_qa_scorecard_id` in the description) is set, all the conversations that match the filter will be paired with the questions under the scorecard for labeling. |
| `feedbackLabelType` | string enum | Optional. The type of feedback labels that will be downloaded. Values: `FEEDBACK_LABEL_TYPE_UNSPECIFIED`, `QUALITY_AI`, `TOPIC_MODELING`, `AGENT_ASSIST_SUMMARY`. |
| `filter` | string | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `gcsDestination` | GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequestGcsDestination | A cloud storage bucket destination. |
| `maxDownloadCount` | integer (int32) | Optional. Limits the maximum number of feedback labels that will be downloaded. The first `N` feedback labels will be downloaded. |
| `parent` | string | Required. The parent resource of the existing feedback labels to download (corrected; see Notes). Its format follows the method route (location or dataset). |
| `sheetsDestination` | GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequestSheetsDestination | A sheets document destination. |
| `templateQaScorecardId` | `array<string>` | Optional. If set, a template for labeling conversations and scorecard questions will be created from the `conversationFilter` (`conversation_filter` in the description) and the questions under the scorecard(s). The feedback label `filter` will be ignored. |

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequestGcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `addWhitespace` | boolean | Optional. Add whitespace to the JSON file. Makes easier to read, but increases file size. Only applicable for JSON format. |
| `alwaysPrintEmptyFields` | boolean | Optional. Always print fields with no presence. This is useful for printing fields that are not set, like implicit 0 value or empty lists/maps. Only applicable for JSON format. |
| `format` | string enum | Required. File format in which the labels will be exported. Values: `FORMAT_UNSPECIFIED`, `CSV`, `JSON`. |
| `objectUri` | string | Required. The Google Cloud Storage URI to write the feedback labels to. The file name will be used as a prefix for the files written to the bucket if the output needs to be split across multiple files, otherwise it will be used as is. The file extension will be appended to the file name based on the format selected. E.g. `gs://bucket_name/object_uri_prefix` |
| `recordsPerFileCount` | string (int64) | Optional. The number of records per file. Applicable for either format. |

### `GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequestSheetsDestination` fields

| Field | Type | Description |
|---|---|---|
| `sheetTitle` | string | Optional. The title of the new sheet to write the feedback labels to. |
| `spreadsheetUri` | string | Required. The Google Sheets document to write the feedback labels to. Retrieved from Google Sheets URI. E.g. `https://docs.google.com/spreadsheets/d/1234567890` The spreadsheet must be shared with the Insights P4SA. The spreadsheet ID written to will be returned as `downloadStats.fileNames` (`file_names` in the description) in the BulkDownloadFeedbackLabelsMetadata. |

### `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsSource` | GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequestGcsSource | A cloud storage bucket source. |
| `sheetsSource` | GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequestSheetsSource | A sheets document source. |
| `validateOnly` | boolean | Optional. If set, upload will not happen and the labels will be validated. If not set, then default behavior will be to upload the labels after validation is complete. |

### `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `format` | string enum | Required. File format which will be ingested. Values: `FORMAT_UNSPECIFIED`, `CSV`, `JSON`. |
| `objectUri` | string | Required. The Google Cloud Storage URI of the file to import. Format: `gs://bucket_name/object_name` |

### `GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequestSheetsSource` fields

| Field | Type | Description |
|---|---|---|
| `spreadsheetUri` | string | Required. The Google Sheets document to read the feedback labels from, as the type description says ("to get the feedback label file from"); corrected, see Notes. Retrieved from Google Sheets URI. E.g. `https://docs.google.com/spreadsheets/d/1234567890` The spreadsheet must be shared with the Insights P4SA. |

### `GoogleCloudContactcenterinsightsV1CalculateIssueModelStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `currentStats` | GoogleCloudContactcenterinsightsV1IssueModelLabelStats | The latest label statistics for the queried issue model. Includes results on both training data and data labeled after deployment. |

### `GoogleCloudContactcenterinsightsV1CalculateStatsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter to reduce results to a specific subset. This field is useful for getting statistics about conversations with specific properties. |

### `GoogleCloudContactcenterinsightsV1CalculateStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `averageDuration` | string (google-duration) | The average duration of all conversations. The average is calculated using only conversations that have a time duration. |
| `averageTurnCount` | integer (int32) | The average number of turns per conversation. |
| `conversationCount` | integer (int32) | The total number of conversations. |
| `conversationCountTimeSeries` | GoogleCloudContactcenterinsightsV1CalculateStatsResponseTimeSeries | A time series representing the count of conversations created over time that match that requested filter criteria. |
| `customHighlighterMatches` | `map<string, integer (int32)>` | A map associating each custom highlighter resource name with its respective number of matches in the set of conversations. |
| `issueMatches` | `map<string, integer (int32)>` | A map associating each issue resource name with its respective number of matches in the set of conversations. Key has the format: `projects/<Project-ID>/locations/<Location-ID>/issueModels/<Issue-Model-ID>/issues/<Issue-ID>` Deprecated, use `issue_matches_stats` field instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `issueMatchesStats` (`issue_matches_stats` in the description). |
| `issueMatchesStats` | `map<string, GoogleCloudContactcenterinsightsV1IssueModelLabelStatsIssueStats>` | A map associating each issue resource name with its respective number of matches in the set of conversations. Key has the format: `projects/<Project-ID>/locations/<Location-ID>/issueModels/<Issue-Model-ID>/issues/<Issue-ID>` |
| `smartHighlighterMatches` | `map<string, integer (int32)>` | A map associating each smart highlighter display name with its respective number of matches in the set of conversations. |

### `GoogleCloudContactcenterinsightsV1CalculateStatsResponseTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `intervalDuration` | string (google-duration) | The duration of each interval. |
| `points` | `array<GoogleCloudContactcenterinsightsV1CalculateStatsResponseTimeSeriesInterval>` | An ordered list of intervals from earliest to latest, where each interval represents the number of conversations that transpired during the time window. |

### `GoogleCloudContactcenterinsightsV1CalculateStatsResponseTimeSeriesInterval` fields

| Field | Type | Description |
|---|---|---|
| `conversationCount` | integer (int32) | The number of conversations created in this interval. |
| `startTime` | string (google-datetime) | The start time of this interval. |

### `GoogleCloudContactcenterinsightsV1CallAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationEndBoundary` | GoogleCloudContactcenterinsightsV1AnnotationBoundary | The boundary in the conversation where the annotation ends, inclusive. |
| `annotationStartBoundary` | GoogleCloudContactcenterinsightsV1AnnotationBoundary | The boundary in the conversation where the annotation starts, inclusive. |
| `channelTag` | integer (int32) | The channel of the audio where the annotation occurs. For single-channel audio, this field is not populated. |
| `entityMentionData` | GoogleCloudContactcenterinsightsV1EntityMentionData | Data specifying an entity mention. |
| `holdData` | GoogleCloudContactcenterinsightsV1HoldData | Data specifying a hold. |
| `intentMatchData` | GoogleCloudContactcenterinsightsV1IntentMatchData | Data specifying an intent match. |
| `interruptionData` | GoogleCloudContactcenterinsightsV1InterruptionData | Data specifying an interruption. |
| `issueMatchData` | GoogleCloudContactcenterinsightsV1IssueMatchData | Data specifying an issue match. |
| `phraseMatchData` | GoogleCloudContactcenterinsightsV1PhraseMatchData | Data specifying a phrase match. |
| `sentimentData` | GoogleCloudContactcenterinsightsV1SentimentData | Data specifying sentiment. |
| `silenceData` | GoogleCloudContactcenterinsightsV1SilenceData | Data specifying silence. |

### `GoogleCloudContactcenterinsightsV1CesEndSessionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `endSession` | GoogleCloudCesV1mainEndSession | End session signal from CES. |

### `GoogleCloudContactcenterinsightsV1CesTurnAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `messages` | `array<GoogleCloudCesV1mainMessage>` | The messages in the turn. |
| `rootSpan` | GoogleCloudCesV1mainSpan | The root span of the action processing. |

### `GoogleCloudContactcenterinsightsV1Chart` fields

| Field | Type | Description |
|---|---|---|
| `action` | GoogleCloudContactcenterinsightsV1ChartAction | Optional action to be taken when the chart is clicked. |
| `chartType` | string enum | Output only. Chart type. Values: `CHART_TYPE_UNSPECIFIED`, `SYSTEM_DEFINED`, `USER_DEFINED`. |
| `chartVisualizationType` | string enum | Chart visualization type. Values: `CHART_VISUALIZATION_TYPE_UNSPECIFIED`, `BAR`, `LINE`, `AREA`, `PIE`, `SCATTER`, `TABLE`, `SCORE_CARD`, `SUNBURST`, `GAUGE`, `SANKEY`. |
| `createTime` | string (google-datetime) | Output only. Chart create time. |
| `dataSource` | GoogleCloudContactcenterinsightsV1ChartDataSource | — |
| `dateRangeConfig` | GoogleCloudContactcenterinsightsV1DateRangeConfig | Date range config applied to the chart. |
| `description` | string | Chart description |
| `displayName` | string | User provided display name of the chart. |
| `filter` | string | Filter applied to all charts in the container. Should support scope later. |
| `height` | integer (int32) | The height of the chart in grid units. |
| `name` | string | Identifier. Chart resource name. Format: projects/{project}/locations/{location}/dashboards/{dashboard}/charts/{chart} |
| `updateTime` | string (google-datetime) | Output only. Chart last update time. |
| `width` | integer (int32) | The width of the chart in grid units. |

### `GoogleCloudContactcenterinsightsV1ChartAction` fields

| Field | Type | Description |
|---|---|---|
| `conversationFilter` | string | The conversation filter string. |
| `redirectAction` | GoogleCloudContactcenterinsightsV1RedirectAction | Redirect action. |

### `GoogleCloudContactcenterinsightsV1ChartDataSource` fields

| Field | Type | Description |
|---|---|---|
| `generativeInsights` | GoogleCloudContactcenterinsightsV1GenerativeInsights | Use natural language query to generate the chart. |
| `queryMetrics` | GoogleCloudContactcenterinsightsV1QueryMetrics | Use the existing QueryMetrics to generate the chart. |

### `GoogleCloudContactcenterinsightsV1ConstraintEvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `conversationA` | string | The first conversation resource name. |
| `conversationB` | string | The second conversation resource name. |
| `ruleConstraintResults` | `array<GoogleCloudContactcenterinsightsV1ConstraintEvaluationResultRuleConstraintResult>` | The results for each applicable constraint rule. |

### `GoogleCloudContactcenterinsightsV1ConstraintEvaluationResultRuleConstraintResult` fields

| Field | Type | Description |
|---|---|---|
| `constraintMet` | boolean | Whether the constraint expression evaluated to true for (A, B) or (B, A). |
| `error` | GoogleRpcStatus | The error status if the constraint expression failed to evaluate. |
| `ruleId` | string | The rule ID. |

### `GoogleCloudContactcenterinsightsV1Container` fields

| Field | Type | Description |
|---|---|---|
| `containerId` | string | Output only. Unique ID for the container. |
| `dateRangeConfig` | GoogleCloudContactcenterinsightsV1DateRangeConfig | Date range config applied to all charts in the container. |
| `description` | string | Container description |
| `displayName` | string | User provided display name of the Container. |
| `filter` | string | Filter applied to all charts in the container. Should support scope later. |
| `height` | integer (int32) | The height of the container in grid units. |
| `widgets` | `array<GoogleCloudContactcenterinsightsV1Widget>` | Widgets in the Container. |
| `width` | integer (int32) | The width of the container in grid units. |

### `GoogleCloudContactcenterinsightsV1Conversation` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | An opaque, user-specified string representing the human agent who handled the conversation. |
| `callMetadata` | GoogleCloudContactcenterinsightsV1ConversationCallMetadata | Call-specific metadata. |
| `correlationInfo` | GoogleCloudContactcenterinsightsV1ConversationCorrelationInfo | Output only. Info for correlating across conversations. |
| `createTime` | string (google-datetime) | Output only. The time at which the conversation was created. |
| `dataSource` | GoogleCloudContactcenterinsightsV1ConversationDataSource | The source of the audio and transcription for the conversation. |
| `dialogflowIntents` | `map<string, GoogleCloudContactcenterinsightsV1DialogflowIntent>` | Output only. All the matched Dialogflow intents in the call. The key corresponds to a Dialogflow intent; its format differs between sources and the returned form is not confirmed, see Notes. |
| `duration` | string (google-duration) | Output only. The duration of the conversation. |
| `expireTime` | string (google-datetime) | The time at which this conversation should expire. After this time, the conversation data and any associated analyses will be deleted. |
| `labels` | `map<string, string>` | A map for the user to specify any custom fields. A maximum of 100 labels per conversation is allowed, with a maximum of 256 characters per entry. |
| `languageCode` | string | A user-specified language code for the conversation. |
| `latestAnalysis` | GoogleCloudContactcenterinsightsV1Analysis | Output only. The conversation's latest analysis, if one exists. |
| `latestSummary` | GoogleCloudContactcenterinsightsV1ConversationSummarizationSuggestionData | Output only. Latest summary of the conversation. |
| `medium` | string enum | Immutable. The conversation medium. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |
| `metadataJson` | string | Optional. JSON metadata encoded as a string. This field is primarily used by Insights integrations with various telephony systems and must be in one of Insight's supported formats. |
| `name` | string | Immutable. The resource name of the conversation. Format: projects/{project}/locations/{location}/conversations/{conversation} |
| `obfuscatedUserId` | string | Obfuscated user ID which the customer sent to us. |
| `qualityMetadata` | GoogleCloudContactcenterinsightsV1ConversationQualityMetadata | Conversation metadata related to quality management. |
| `runtimeAnnotations` | `array<GoogleCloudContactcenterinsightsV1RuntimeAnnotation>` | Output only. The annotations that were generated during the customer and agent interaction. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `startTime` | string (google-datetime) | The time at which the conversation started. |
| `transcript` | GoogleCloudContactcenterinsightsV1ConversationTranscript | Output only. The conversation transcript. |
| `ttl` | string (google-duration) | Input only. The TTL for this resource. If specified, then this TTL will be used to calculate the expire time. |
| `turnCount` | integer (int32) | Output only. The number of turns in the conversation. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the conversation was updated. |

### `GoogleCloudContactcenterinsightsV1ConversationCallMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentChannel` | integer (int32) | The audio channel that contains the agent. |
| `customerChannel` | integer (int32) | The audio channel that contains the customer. |

### `GoogleCloudContactcenterinsightsV1ConversationCorrelationInfo` fields

| Field | Type | Description |
|---|---|---|
| `correlationTypes` | `array<string enum>` | Output only. The correlation types of this conversation. A single conversation can have multiple correlation types. For example a conversation that only has a single segment has both `SEGMENT` and `FULL` (corrected; see Notes). Values: `CORRELATION_TYPE_UNSPECIFIED`, `SEGMENT`, `PARTIAL`, `FULL`, `SYNTHETIC`. |
| `fullConversationCorrelationId` | string | Output only. The full conversation correlation id this conversation is a segment of. |
| `mergedFullConversationCorrelationId` | string | Output only. The full conversation correlation id this conversation is a merged conversation of. |

### `GoogleCloudContactcenterinsightsV1ConversationCorrelationResult` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | string | The conversation resource name. |
| `ruleResults` | `array<GoogleCloudContactcenterinsightsV1ConversationCorrelationResultRuleCorrelationResult>` | The results for each correlation rule. |

### `GoogleCloudContactcenterinsightsV1ConversationCorrelationResultRuleCorrelationResult` fields

| Field | Type | Description |
|---|---|---|
| `correlationId` | string | The correlation ID generated by the join key expression. |
| `error` | GoogleRpcStatus | The error status if the join key expression failed to evaluate. |
| `ruleId` | string | The rule ID. |

### `GoogleCloudContactcenterinsightsV1ConversationDataOptions` fields

| Field | Type | Description |
|---|---|---|
| `includeDialogflowInteractionData` | boolean | Whether to include the per turn Dialogflow interaction data in conversation transcript. |

### `GoogleCloudContactcenterinsightsV1ConversationDataSource` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowSource` | GoogleCloudContactcenterinsightsV1DialogflowSource | The source when the conversation comes from Dialogflow. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1GcsSource | A Cloud Storage location specification for the audio and transcript. |
| `metadataUri` | string | Cloud Storage URI that points to a file that contains the conversation metadata. |
| `turnLevelAudios` | `array<GoogleCloudContactcenterinsightsV1ConversationDataSourceTurnLevelAudio>` | Cloud Storage URIs that points to files that contain the conversation audio for each turn. Assume the order of the URIs is the same as the order of the transcript turns. |

### `GoogleCloudContactcenterinsightsV1ConversationDataSourceTurnLevelAudio` fields

| Field | Type | Description |
|---|---|---|
| `audioDuration` | string (google-duration) | The duration of the audio. |
| `audioGcsUri` | string | The Cloud Storage URI of the audio for any given turn. |

### `GoogleCloudContactcenterinsightsV1ConversationLevelSentiment` fields

| Field | Type | Description |
|---|---|---|
| `channelTag` | integer (int32) | The channel of the audio that the data applies to. |
| `sentimentData` | GoogleCloudContactcenterinsightsV1SentimentData | Data specifying sentiment. |

### `GoogleCloudContactcenterinsightsV1ConversationLevelSilence` fields

| Field | Type | Description |
|---|---|---|
| `silenceDuration` | string (google-duration) | Amount of time calculated to be in silence. |
| `silencePercentage` | number (float) | Percentage of the total conversation spent in silence. |

### `GoogleCloudContactcenterinsightsV1ConversationParticipant` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowParticipant` | string | Deprecated. Use `dialogflow_participant_name` instead. The name of the Dialogflow participant. Format: projects/{project}/locations/{location}/conversations/{conversation}/participants/{participant} REST JSON field name of the replacement (a separate field with its own type; see its row): `dialogflowParticipantName` (`dialogflow_participant_name` in the description). |
| `dialogflowParticipantName` | string | The name of the participant provided by Dialogflow. Format: projects/{project}/locations/{location}/conversations/{conversation}/participants/{participant} |
| `obfuscatedExternalUserId` | string | Obfuscated user ID from Dialogflow. |
| `role` | string enum | The role of the participant. Values: `ROLE_UNSPECIFIED`, `HUMAN_AGENT`, `AUTOMATED_AGENT`, `END_USER`, `ANY_AGENT`. |
| `userId` | string | A user-specified ID representing the participant. |

### `GoogleCloudContactcenterinsightsV1ConversationQualityMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentInfo` | `array<GoogleCloudContactcenterinsightsV1ConversationQualityMetadataAgentInfo>` | Information about agents involved in the call. |
| `customerSatisfactionRating` | integer (int32) | An arbitrary integer value indicating the customer's satisfaction rating. |
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1FeedbackLabel>` | Input only. The feedback labels associated with the conversation. |
| `menuPath` | string | An arbitrary string value specifying the menu path the customer took. |
| `waitDuration` | string (google-duration) | The amount of time the customer waited to connect with an agent. |

### `GoogleCloudContactcenterinsightsV1ConversationQualityMetadataAgentInfo` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | A user-specified string representing the agent. |
| `agentType` | string enum | The agent type, e.g. HUMAN_AGENT. Values: `ROLE_UNSPECIFIED`, `HUMAN_AGENT`, `AUTOMATED_AGENT`, `END_USER`, `ANY_AGENT`. |
| `deploymentDisplayName` | string | The agent's deployment display name. Only applicable to automated agents. |
| `deploymentId` | string | The agent's deployment ID. Only applicable to automated agents. |
| `displayName` | string | The agent's name. |
| `dispositionCode` | string | A user-provided string indicating the outcome of the agent's segment of the call. |
| `entrySubagentDisplayName` | string | The entry subagent's display name. |
| `entrySubagentId` | string | The entry subagent's ID. |
| `location` | string | The agent's location. |
| `studyArmId` | string | The study arm ID associated with the conversation. Only applicable to automated agents. |
| `studyId` | string | The study ID associated with the conversation. Only applicable to automated agents. |
| `team` | string | A user-specified string representing the agent's team. Deprecated in favor of the `teams` field. |
| `teams` | `array<string>` | User-specified strings representing the agent's teams. |
| `versionDisplayName` | string | The agent's version display name. Only applicable to automated agents. |
| `versionId` | string | The agent's version ID. Only applicable to automated agents. |

### `GoogleCloudContactcenterinsightsV1ConversationSummarizationSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `answerRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `confidence` | number (float) | The confidence score of the summarization. |
| `conversationModel` | string | The name of the model that generates this summary. Format: projects/{project}/locations/{location}/conversationModels/{conversation_model} |
| `generatorId` | string | Agent Assist generator ID. |
| `metadata` | `map<string, string>` | A map that contains metadata about the summarization and the document from which it originates. |
| `text` | string | The summarization content that is concatenated into one string. |
| `textSections` | `map<string, string>` | The summarization content that is divided into sections. The key is the section's name and the value is the section's content. There is no specific format for the key or value. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscript` fields

| Field | Type | Description |
|---|---|---|
| `transcriptSegments` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegment>` | A list of sequential transcript segments that comprise the conversation. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegment` fields

| Field | Type | Description |
|---|---|---|
| `channelTag` | integer (int32) | For conversations derived from multi-channel audio, this is the channel number corresponding to the audio from that channel. For audioChannelCount = N, its output values can range from '1' to 'N'. A channel tag of 0 indicates that the audio is mono. |
| `confidence` | number (float) | A confidence estimate between 0.0 and 1.0 of the fidelity of this segment. A default value of 0.0 indicates that the value is unset. |
| `dialogflowSegmentMetadata` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata | CCAI metadata relating to the current transcript segment. |
| `languageCode` | string | The language code of this segment as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". |
| `messageTime` | string (google-datetime) | The time that the message occurred, if provided. |
| `parts` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPart>` | Optional. The structured parts that make up this transcript segment. |
| `segmentParticipant` | GoogleCloudContactcenterinsightsV1ConversationParticipant | The participant of this segment. |
| `sentiment` | GoogleCloudContactcenterinsightsV1SentimentData | The sentiment for this transcript segment. |
| `text` | string | The text of this segment. |
| `turnLevelAudio` | GoogleCloudContactcenterinsightsV1ConversationDataSourceTurnLevelAudio | Turn level audio for this transcript segment. |
| `words` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentWordInfo>` | A list of the word-specific information for each word in the segment. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `smartReplyAllowlistCovered` | boolean | Whether the transcript segment was covered under the configured smart reply allowlist in Agent Assist. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPart` fields

| Field | Type | Description |
|---|---|---|
| `citation` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartCitationPart | Optional. Citation or reference to grounding material. |
| `customPayload` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart | Optional. Generic custom structured payload. |
| `image` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart | Optional. Image media. |
| `link` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartLinkPart | Optional. Web link or URL. |
| `list` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartListPart | Optional. Ordered or unordered list. |
| `productCollection` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart | Optional. Product collection or carousel. |
| `suggestionChips` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart | Optional. Suggestion chips or interactive buttons. |
| `table` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTablePart | Optional. Tabular data. |
| `text` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTextPart | Optional. Plain text content. |
| `thought` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart | Optional. Model thought or internal reasoning. |
| `video` | GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart | Optional. Video media. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartChip` fields

| Field | Type | Description |
|---|---|---|
| `actionUri` | string | Optional. Optional action or destination URI triggered by the chip. |
| `text` | string | Optional. The chip label or text. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartCitationPart` fields

| Field | Type | Description |
|---|---|---|
| `snippet` | string | Optional. Snippet of the cited text. |
| `sourceTitle` | string | Optional. The cited source title. |
| `sourceUri` | string | Optional. The cited source URI. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart` fields

| Field | Type | Description |
|---|---|---|
| `payload` | `map<string, any>` | Optional. Arbitrary structured payload. |
| `payloadType` | string | Optional. Type identifier for the payload. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartLinkPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. Anchor or display text. |
| `uri` | string | Optional. Target URI. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartListItem` fields

| Field | Type | Description |
|---|---|---|
| `subItems` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartListItem>` | Optional. Nested sub-items. |
| `text` | string | Optional. The text of the list item. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartListPart` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartListItem>` | Optional. List items. |
| `listType` | string enum | Optional. The type of list. Values: `LIST_TYPE_UNSPECIFIED`, `UNORDERED`, `ORDERED_NUMBER`, `ORDERED_ALPHA`. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart` fields

| Field | Type | Description |
|---|---|---|
| `alternativeText` | string | Optional. Alternative text description. |
| `uri` | string | Optional. URI or URL to the media. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartProduct` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Product description. |
| `displayName` | string | Optional. Product display name. |
| `id` | string | Optional. Product ID. |
| `imageUris` | `array<string>` | Optional. Product image URLs. |
| `price` | GoogleTypeMoney | Optional. Product price. |
| `uri` | string | Optional. Product URL or deep link. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart` fields

| Field | Type | Description |
|---|---|---|
| `products` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartProduct>` | Optional. List of products. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart` fields

| Field | Type | Description |
|---|---|---|
| `chips` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartChip>` | Optional. List of suggestion chips. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTablePart` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `array<string>` | Optional. Table column headers. |
| `rows` | `array<GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTableRow>` | Optional. Table rows. |
| `title` | string | Optional. Optional title for the table. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTableRow` fields

| Field | Type | Description |
|---|---|---|
| `cells` | `array<string>` | Optional. The cell values in the row. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartTextPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. The text content. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. The thought or reasoning text. |

### `GoogleCloudContactcenterinsightsV1ConversationTranscriptTranscriptSegmentWordInfo` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | A confidence estimate between 0.0 and 1.0 of the fidelity of this word. A default value of 0.0 indicates that the value is unset. |
| `endOffset` | string (google-duration) | Time offset of the end of this word relative to the beginning of the total conversation. |
| `startOffset` | string (google-duration) | Time offset of the start of this word relative to the beginning of the total conversation. |
| `word` | string | The word itself. Includes punctuation marks that surround the word. |

### `GoogleCloudContactcenterinsightsV1CorrelationConfig` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the correlation config was created. |
| `fullConversationConfig` | GoogleCloudContactcenterinsightsV1CorrelationTypeConfig | The correlation type config for full conversations. |
| `name` | string | Immutable. Identifier. The resource name of the correlation config. Format: projects/{project}/locations/{location}/correlationConfig |
| `updateTime` | string (google-datetime) | Output only. The time at which the correlation config was last updated. |

### `GoogleCloudContactcenterinsightsV1CorrelationRule` fields

| Field | Type | Description |
|---|---|---|
| `active` | boolean | Optional. Whether the config is active to be evaluated. |
| `constraintExpression` | string | Optional. A cel expression ((internal link)) to be evaluated as a boolean value. Two variables conversation_a and conversation_b will be available for evaluation. This expression should evaluate to true if conversation_a and conversation_b should be joined. This is used as an extra constraint on top of the `joinKeyExpression` (`join_key_expression` in the description) to further refine the group of conversations that are joined together and will be evaluated in both directions. for two conversations c1 and c2 and the result will be OR'd. We will evaluate: f(c1, c2) OR f(c2, c1) |
| `joinKeyExpression` | string | Optional. A cel expression ((internal link)) to be evaluated as a string value. This string value will be used as the join key for the correlation. |
| `ruleId` | string | Required. The unique identifier of the rule. |

### `GoogleCloudContactcenterinsightsV1CorrelationTypeConfig` fields

| Field | Type | Description |
|---|---|---|
| `correlationRules` | `array<GoogleCloudContactcenterinsightsV1CorrelationRule>` | A list of correlation rules to be evaluated for correlation. |

### `GoogleCloudContactcenterinsightsV1CreateAnalysisOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1AnnotatorSelector | Output only. The annotator selector used for the analysis (if any). |
| `conversation` | string | Output only. The Conversation that this Analysis Operation belongs to. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |

### `GoogleCloudContactcenterinsightsV1CreateIssueMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1CreateIssueRequest | The original request for creation. |

### `GoogleCloudContactcenterinsightsV1CreateIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1CreateIssueModelRequest | The original request for creation. |

### `GoogleCloudContactcenterinsightsV1CreateIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | GoogleCloudContactcenterinsightsV1IssueModel | Required. The issue model to create. |
| `parent` | string | Required. The parent resource of the issue model. |

### `GoogleCloudContactcenterinsightsV1CreateIssueRequest` fields

| Field | Type | Description |
|---|---|---|
| `issue` | GoogleCloudContactcenterinsightsV1Issue | Required. The values for the new issue. |
| `parent` | string | Required. The parent resource of the issue. |

### `GoogleCloudContactcenterinsightsV1Dashboard` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Dashboard creation time. |
| `dateRangeConfig` | GoogleCloudContactcenterinsightsV1DateRangeConfig | Date range config applied to all charts in the dashboard. |
| `description` | string | Dashboard description |
| `displayName` | string | User provided display name of the dashboard. |
| `filter` | string | Filter applied to all charts in the dashboard. Should support scope later. |
| `name` | string | Identifier. Dashboard resource name. Format: projects/{project}/locations/{location}/dashboards/{dashboard} |
| `readOnly` | boolean | Output only. Whether the dashboard is read-only. All predefined dashboards are read-only and cannot be modified by the user. |
| `rootContainer` | GoogleCloudContactcenterinsightsV1Container | The dashboard's root widget container. We want to display the dashboard layout in a tree-like structure, where the root container contains other widgets (containers or charts) as children. |
| `updateTime` | string (google-datetime) | Output only. Dashboard last update time. |

### `GoogleCloudContactcenterinsightsV1Dataset` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Dataset create time. |
| `description` | string | Dataset description. |
| `displayName` | string | Display name for the dataaset |
| `name` | string | Immutable. Identifier. Resource name of the dataset. Format: projects/{project}/locations/{location}/datasets/{dataset} |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `ttl` | string (google-duration) | Optional. Option TTL for the dataset. |
| `type` | string enum | Dataset usage type. Values: `TYPE_UNSPECIFIED`, `EVAL`, `LIVE`. |
| `updateTime` | string (google-datetime) | Output only. Dataset update time. |

### `GoogleCloudContactcenterinsightsV1DateRangeConfig` fields

| Field | Type | Description |
|---|---|---|
| `absoluteDateRange` | GoogleCloudContactcenterinsightsV1QueryInterval | An absolute date range. |
| `relativeDateRange` | GoogleCloudContactcenterinsightsV1DateRangeConfigRelativeDateRange | A relative date range. |

### `GoogleCloudContactcenterinsightsV1DateRangeConfigRelativeDateRange` fields

| Field | Type | Description |
|---|---|---|
| `quantity` | string (int64) | Required. The quantity of units in the past. |
| `unit` | string enum | Required. The unit of time. Values: `TIME_UNIT_UNSPECIFIED`, `DAY`, `WEEK`, `MONTH`, `QUARTER`, `YEAR`. |

### `GoogleCloudContactcenterinsightsV1DeleteIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1DeleteIssueModelRequest | The original request for deletion. |

### `GoogleCloudContactcenterinsightsV1DeleteIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the issue model to delete. |

### `GoogleCloudContactcenterinsightsV1DeleteQaQuestionTagMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1DeleteQaQuestionTagRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1DeleteQaQuestionTagRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the QaQuestionTag to delete. |

### `GoogleCloudContactcenterinsightsV1DeployIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1DeployIssueModelRequest | The original request for deployment. |

### `GoogleCloudContactcenterinsightsV1DeployIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The issue model to deploy. |

### `GoogleCloudContactcenterinsightsV1DialogflowIntent` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the intent. |

### `GoogleCloudContactcenterinsightsV1DialogflowInteractionData` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence of the match ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `dialogflowIntentId` | string | The Dialogflow intent resource path. Its format differs between sources and the returned form is not confirmed; see Notes. |

### `GoogleCloudContactcenterinsightsV1DialogflowSource` fields

| Field | Type | Description |
|---|---|---|
| `audioUri` | string | Cloud Storage URI that points to a file that contains the conversation audio. |
| `dialogflowConversation` | string | Output only. The name of the Dialogflow conversation that this conversation resource is derived from. Format: projects/{project}/locations/{location}/conversations/{conversation} |

### `GoogleCloudContactcenterinsightsV1Dimension` fields

| Field | Type | Description |
|---|---|---|
| `agentDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionAgentDimensionMetadata | Output only. Metadata about the agent dimension. |
| `clientSentimentCategoryDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionClientSentimentCategoryDimensionMetadata | Output only. Metadata about the client sentiment category dimension. |
| `conversationProfileDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionConversationProfileDimensionMetadata | Output only. Metadata about the conversation profile dimension. |
| `conversationalAgentsPlaybookDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionConversationalAgentsPlaybookDimensionMetadata | Output only. Metadata about the Conversational Agents playbook dimension. |
| `conversationalAgentsToolDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionConversationalAgentsToolDimensionMetadata | Output only. Metadata about the Conversational Agents tool dimension. |
| `dimensionKey` | string enum | The key of the dimension. Values: `DIMENSION_KEY_UNSPECIFIED`, `ISSUE`, `ISSUE_NAME`, `AGENT`, `AGENT_TEAM`, `QA_QUESTION_ID`, `QA_QUESTION_ANSWER_VALUE`, `QA_SCORECARD_ID`, `CONVERSATION_PROFILE_ID`, `MEDIUM`, `CONVERSATIONAL_AGENTS_PLAYBOOK_ID`, `CONVERSATIONAL_AGENTS_PLAYBOOK_NAME`, `CONVERSATIONAL_AGENTS_TOOL_ID`, `CONVERSATIONAL_AGENTS_TOOL_NAME`, `CLIENT_SENTIMENT_CATEGORY`, `AGENT_VERSION_ID`, `AGENT_DEPLOYMENT_ID`, `AGENT_ASSIST_SUPERVISOR_ID`, `LABEL_KEY`, `LABEL_VALUE`, `LABEL_KEY_AND_VALUE`, `LAST_TRANSFER_SUB_AGENT_NAME`. |
| `issueDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionIssueDimensionMetadata | Output only. Metadata about the issue dimension. |
| `labelDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionLabelDimensionMetadata | Output only. Metadata about conversation labels. |
| `mediumDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionMediumDimensionMetadata | Output only. Metadata about the conversation medium dimension. |
| `qaQuestionAnswerDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionQaQuestionAnswerDimensionMetadata | Output only. Metadata about the QA question-answer dimension. |
| `qaQuestionDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionQaQuestionDimensionMetadata | Output only. Metadata about the QA question dimension. |
| `qaScorecardDimensionMetadata` | GoogleCloudContactcenterinsightsV1DimensionQaScorecardDimensionMetadata | Output only. Metadata about the QA scorecard dimension. |

### `GoogleCloudContactcenterinsightsV1DimensionAgentDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentDeploymentDisplayName` | string | Optional. The agent's deployment display name. Only applicable to automated agents. This will be populated for AGENT_DEPLOYMENT_ID dimensions. |
| `agentDeploymentId` | string | Optional. The agent's deployment ID. Only applicable to automated agents. This will be populated for AGENT and AGENT_DEPLOYMENT_ID dimensions. |
| `agentDisplayName` | string | Optional. The agent's name This will be populated for AGENT, AGENT_TEAM, AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentId` | string | Optional. A user-specified string representing the agent. This will be populated for AGENT, AGENT_TEAM, AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentTeam` | string | Optional. A user-specified string representing the agent's team. |
| `agentVersionDisplayName` | string | Optional. The agent's version display name. Only applicable to automated agents. This will be populated for AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentVersionId` | string | Optional. The agent's version ID. Only applicable to automated agents. This will be populated for AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |

### `GoogleCloudContactcenterinsightsV1DimensionClientSentimentCategoryDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `sentimentCategory` | string | Optional. The client sentiment category. |

### `GoogleCloudContactcenterinsightsV1DimensionConversationProfileDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `conversationProfileId` | string | Optional. The conversation profile ID. |

### `GoogleCloudContactcenterinsightsV1DimensionConversationalAgentsPlaybookDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `playbookDisplayName` | string | Optional. The dialogflow playbook display name. |
| `playbookId` | string | Optional. The dialogflow playbook ID. |

### `GoogleCloudContactcenterinsightsV1DimensionConversationalAgentsToolDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `toolDisplayName` | string | Optional. The dialogflow tool display name. |
| `toolId` | string | Optional. The dialogflow tool ID. |

### `GoogleCloudContactcenterinsightsV1DimensionIssueDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `issueDisplayName` | string | The issue display name. |
| `issueId` | string | The issue ID. |
| `issueModelId` | string | The parent issue model ID. |

### `GoogleCloudContactcenterinsightsV1DimensionLabelDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `labelKey` | string | Optional. The label key. |
| `labelValue` | string | Optional. The label value. |

### `GoogleCloudContactcenterinsightsV1DimensionMediumDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `medium` | string | Optional. The conversation medium. Currently supports : PHONE_CALL, CHAT. |

### `GoogleCloudContactcenterinsightsV1DimensionQaQuestionAnswerDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `answerValue` | string | Optional. What this field holds is not confirmed: its Discovery description repeats `questionBody`; see Notes. |
| `qaQuestionId` | string | Optional. The QA question ID. |
| `qaScorecardId` | string | Optional. The QA scorecard ID. |
| `questionBody` | string | Optional. The full body of the question. |

### `GoogleCloudContactcenterinsightsV1DimensionQaQuestionDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `qaQuestionId` | string | Optional. The QA question ID. |
| `qaScorecardId` | string | Optional. The QA scorecard ID. |
| `questionBody` | string | Optional. The full body of the question. |

### `GoogleCloudContactcenterinsightsV1DimensionQaScorecardDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `qaScorecardId` | string | Optional. The QA scorecard ID. |

### `GoogleCloudContactcenterinsightsV1EncryptionSpec` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. The name of customer-managed encryption key that is used to secure a resource and its sub-resources. If empty, the resource is secured by our default encryption key. Only the key in the same location as this resource is allowed to be used for encryption. Format: `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{key}` |
| `name` | string | Immutable. The resource name of the encryption key specification resource. Format: projects/{project}/locations/{location}/encryptionSpec |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |

### `GoogleCloudContactcenterinsightsV1Entity` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The representative name for the entity. |
| `metadata` | `map<string, string>` | Metadata associated with the entity. For most entity types, the metadata is a Wikipedia URL (`wikipedia_url`) and Knowledge Graph MID (`mid`), if they are available. For the metadata associated with other entity types, see the per-type keys in Notes (this Discovery document does not include the table). |
| `salience` | number (float) | The salience score associated with the entity in the \[0, 1.0\] range. The salience score for an entity provides information about the importance or centrality of that entity to the entire document text. Scores closer to 0 are less salient, while scores closer to 1.0 are highly salient. |
| `sentiment` | GoogleCloudContactcenterinsightsV1SentimentData | The aggregate sentiment expressed for this entity in the conversation. |
| `type` | string enum | The entity type. Values: `TYPE_UNSPECIFIED`, `PERSON`, `LOCATION`, `ORGANIZATION`, `EVENT`, `WORK_OF_ART`, `CONSUMER_GOOD`, `OTHER`, `PHONE_NUMBER`, `ADDRESS`, `DATE`, `NUMBER`, `PRICE`. |

### `GoogleCloudContactcenterinsightsV1EntityMentionData` fields

| Field | Type | Description |
|---|---|---|
| `entityUniqueId` | string | The key of this entity in conversation entities. Can be used to retrieve the exact `Entity` this mention is attached to. |
| `sentiment` | GoogleCloudContactcenterinsightsV1SentimentData | Sentiment expressed for this mention of the entity. |
| `type` | string enum | The type of the entity mention. Values: `MENTION_TYPE_UNSPECIFIED`, `PROPER`, `COMMON`. |

### `GoogleCloudContactcenterinsightsV1ExactMatchConfig` fields

| Field | Type | Description |
|---|---|---|
| `caseSensitive` | boolean | Whether to consider case sensitivity when performing an exact match. |

### `GoogleCloudContactcenterinsightsV1ExportInsightsDataMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedExportCount` | integer (int32) | The number of conversations that were exported successfully. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `failedExportCount` | integer (int32) | The number of conversations that failed to be exported. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during export operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1ExportInsightsDataRequest | The original request for export. |

### `GoogleCloudContactcenterinsightsV1ExportInsightsDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryDestination` | GoogleCloudContactcenterinsightsV1ExportInsightsDataRequestBigQueryDestination | Specified if sink is a BigQuery table. |
| `exportSchemaVersion` | string enum | Optional. Version of the export schema. To export the v19 schema, set `EXPORT_V19`. Values: `EXPORT_SCHEMA_VERSION_UNSPECIFIED`, `EXPORT_V1`, `EXPORT_V2`, `EXPORT_V3`, `EXPORT_V4`, `EXPORT_V5`, `EXPORT_V6`, `EXPORT_V7`, `EXPORT_V8`, `EXPORT_V9`, `EXPORT_V10`, `EXPORT_V11`, `EXPORT_V12`, `EXPORT_V13`, `EXPORT_V14`, `EXPORT_V15`, `EXPORT_V16`, `EXPORT_V17`, `EXPORT_V18`, `EXPORT_V19`, `EXPORT_VERSION_LATEST_AVAILABLE`. `EXPORT_SCHEMA_VERSION_UNSPECIFIED` defaults to `EXPORT_V3`. |
| `filter` | string | A filter to reduce results to a specific subset. Useful for exporting conversations with specific properties. |
| `kmsKey` | string | A fully qualified KMS key name for BigQuery tables protected by CMEK. Format: projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}/cryptoKeyVersions/{version} |
| `parent` | string | Required. The parent resource to export data from. |
| `writeDisposition` | string enum | Options for what to do if the destination table already exists. `WRITE_TRUNCATE`: "If the table already exists, BigQuery will overwrite the table data and use the schema from the load." `WRITE_APPEND`: "If the table already exists, BigQuery will append data to the table." Set `WRITE_APPEND` to keep existing rows. Values: `WRITE_DISPOSITION_UNSPECIFIED`, `WRITE_TRUNCATE`, `WRITE_APPEND`. `WRITE_DISPOSITION_UNSPECIFIED` defaults to `WRITE_TRUNCATE`. |

### `GoogleCloudContactcenterinsightsV1ExportInsightsDataRequestBigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Required. The name of the BigQuery dataset that the snapshot result should be exported to. If this dataset does not exist, the export call returns an INVALID_ARGUMENT error. |
| `projectId` | string | A project ID or number. If specified, then export will attempt to write data to this project instead of the resource project. Otherwise, the resource project will be used. |
| `table` | string | The BigQuery table name to which the insights data should be written. If this table does not exist, the export call returns an INVALID_ARGUMENT error. |

### `GoogleCloudContactcenterinsightsV1ExportIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1ExportIssueModelRequest | The original export request. |

### `GoogleCloudContactcenterinsightsV1ExportIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudContactcenterinsightsV1ExportIssueModelRequestGcsDestination | Google Cloud Storage URI to export the issue model to. |
| `name` | string | Required. The issue model to export. |

### `GoogleCloudContactcenterinsightsV1ExportIssueModelRequestGcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `objectUri` | string | Required. Format: `gs://<bucket-name>/<object-name>` |

## Notes

- Generated from the Discovery document(s) v1 of `contactcenterinsights` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/contactcenterinsights.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/contactcenterinsights.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Source inconsistency: `BulkUploadFeedbackLabelsRequest.SheetsSource.spreadsheetUri` says "The Google Sheets document to write the feedback labels to.", the wording of the download destination, while its type says "Google Sheets document details to get the feedback label file from". The type is not in the public protos.
- Source inconsistency: `QaQuestionAnswerDimensionMetadata.answerValue` has the same description as `questionBody`, "The full body of the question." (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). The message is described as "useful for showing the answer distribution", and what `answerValue` holds is not confirmed.
- Deprecated `summarizationModel` values: the Discovery `enumDescriptions` of `BASELINE_MODEL` and `BASELINE_MODEL_V2_0` say "This model is deprecated and will be removed in the future. We recommend using `generator` instead." `generator` is the field beside `summarizationModel` in this message; the official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) shows a request that sets it.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the `parent` descriptions of `bulkDeleteFeedbackLabels` and `bulkDownloadFeedbackLabels` (location and dataset routes) read "The parent resource for new feedback labels", the same text as `bulkUploadFeedbackLabels`. These two methods act on existing labels, so the table says so.
- Corrected from the Discovery document: `BulkDeleteConversationsRequest.parent` says "Format: projects/{project}/locations/{location}", but the method also has a dataset route, whose `flatPath` is `v1/projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations:bulkDelete`.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto): the map key format of `CalculateStatsResponse.issueMatches` and `issueMatchesStats` lost its angle-bracket placeholders in the Discovery document (`projects//locations//issueModels//issues/`).
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto): the `objectUri` format of `ExportIssueModelRequest.GcsDestination` and `ImportIssueModelRequest.GcsSource` lost its angle-bracket placeholders in the Discovery document (`gs:///`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Format not confirmed: `AnnotatorSelector.SummarizationConfig.generator` is not in the public proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto). Its Discovery format `projects//locations//generators/` lost its placeholders, so the table shows the official example. The official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) sets this field to `projects/PROJECT_ID/locations/global/generators/generator_id`; whether a generator in another location is accepted is not confirmed.
- Source inconsistency: `Conversation.dialogflowIntents` and `DialogflowInteractionData.dialogflowIntentId` give the format `projects/{project}/agent/{agent}/intents/{intent}` (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), while the Dialogflow v2 Discovery document (revision 20261106, https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json) has the method path `v2/projects/{projectsId}/agent/intents/{intentsId}`. The form this API actually returns is not confirmed.
- `Entity.metadata` keys by `type`, from the `Entity.Type` comments of the [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) (the Discovery document leaves them out; `V1alpha1` and `V1main` have the same enum values but no public proto): `PHONE_NUMBER`: `number`, `national_prefix`, `area_code`, `extension`; `ADDRESS`: `street_number`, `locality`, `street_name`, `postal_code`, `country`, `broad_region`, `narrow_region`, `sublocality`; `DATE`: `year`, `month`, `day`; `NUMBER`: the metadata is the number itself; `PRICE`: `value`, `currency`. The proto marks several of these as present only if detected. They are map keys, so they keep their snake_case form.
- Corrected from the Discovery document: the `correlationTypes` description reads "is both a SEGMENT and a FULL_CONVERSATION", but the enum of this field has `FULL` and no `FULL_CONVERSATION`. The type is not in the public v1 proto, so the example is matched to the enum.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsMetadata.relabel` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `request.annotator_selector.run_auto_labeling_annotator` instead." REST JSON path of the replacement: `request.annotatorSelector.runAutoLabelingAnnotator` (`request.annotator_selector.run_auto_labeling_annotator` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsRequest.relabel` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `annotator_selector.run_auto_labeling_annotator` instead." REST JSON path of the replacement: `annotatorSelector.runAutoLabelingAnnotator` (`annotator_selector.run_auto_labeling_annotator` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1CalculateStatsResponse.issueMatches` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Key has the format: `projects/<Project-ID>/locations/<Location-ID>/issueModels/<Issue-Model-ID>/issues/<Issue-ID>` Deprecated, use `issue_matches_stats` field instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `issueMatchesStats` (`issue_matches_stats` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1ConversationParticipant.dialogflowParticipant` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `dialogflow_participant_name` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `dialogflowParticipantName` (`dialogflow_participant_name` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1ConversationQualityMetadataAgentInfo.team` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated in favor of the `teams` field."
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
