---
source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1
---

# Contact Center AI Insights API message schemas (contactcenterinsights) (part 3/5)

## Signature / Usage

Message types in the `schemas` of the v1 Discovery document. Not all of them are referenced by the methods listed under `references/rest/contactcenterinsights/`: the `V1alpha1` and `V1main` copies are not, so to look up a request or response, use the full type name in the method entry.

### `GoogleCloudContactcenterinsightsV1UndeployIssueModelResponse`

- The response to undeploy an issue model.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1UndeployQaScorecardRevisionRequest`

- The request to undeploy a QaScorecardRevision
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagMetadata`

- The metadata for updating a QaQuestionTag Resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagRequest`

- The request for updating a QaQuestionTag.
- Version: v1

### `GoogleCloudContactcenterinsightsV1UploadConversationMetadata`

- The metadata for an `UploadConversation` operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1UploadConversationRequest`

- Request to upload a conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1UserInfo`

- Information about a user.
- Version: v1

### `GoogleCloudContactcenterinsightsV1View`

- The View resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Widget`

- Represents a dashboard element, could be a nested Container or Chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1alpha1Analysis`

- The analysis resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnalysisResult`

- The result of an analysis.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnalysisResultCallAnalysisMetadata`

- Call-specific metadata created during analysis.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnnotationBoundary`

- A point in a conversation that marks the start or the end of an annotation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelector`

- Selector of all available annotators and phrase matchers to run.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorQaConfig`

- Configuration for the QA feature.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorQaConfigScorecardList`

- Container for a list of scorecards.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorSummarizationConfig`

- Configuration for summarization.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1AnswerFeedback`

- The feedback that the customer has about a certain answer in the conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ArticleSuggestionData`

- Agent Assist Article Suggestion data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsMetadata`

- The metadata for a bulk analyze conversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsRequest`

- The request to analyze conversations in bulk.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsResponse`

- The response for a bulk analyze conversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteConversationsMetadata`

- The metadata for a bulk delete conversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteConversationsRequest`

- The request to delete conversations in bulk.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteConversationsResponse`

- The response for a bulk delete conversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteFeedbackLabelsMetadata`

- Metadata for the BulkDeleteFeedbackLabels endpoint.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteFeedbackLabelsRequest`

- Request for the BulkDeleteFeedbackLabels endpoint.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteFeedbackLabelsResponse`

- Response for the BulkDeleteFeedbackLabels endpoint.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1CallAnnotation`

- A piece of metadata that applies to a window of a call.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1CesEndSessionAnnotation`

- The CES end session annotation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1CesTurnAnnotation`

- The CES diagnostic information.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConstraintEvaluationResult`

- The result of testing a constraint expression on a pair of conversations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConstraintEvaluationResultRuleConstraintResult`

- The result of a single constraint rule on the pair of conversations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1Conversation`

- The conversation resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCallMetadata`

- Call-specific metadata.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationInfo`

- Info for correlating across conversations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationResult`

- The result of testing correlation config on a single conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationResultRuleCorrelationResult`

- The result of a single correlation rule.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationDataSource`

- The conversation source, which is a combination of transcript and audio.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationDataSourceTurnLevelAudio`

- A wrapper for holding the audio for any given turn.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationLevelSentiment`

- One channel of conversation-level sentiment data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationLevelSilence`

- Conversation-level silence data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationParticipant`

- The call participant speaking for a given utterance.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationQualityMetadata`

- Conversation metadata related to quality management.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationQualityMetadataAgentInfo`

- Information about an agent involved in the conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationSummarizationSuggestionData`

- Conversation summarization suggestion data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscript`

- A message representing the transcript of a conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegment`

- A segment of a full transcript.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata`

- Metadata from Dialogflow relating to the current transcript segment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPart`

- A structured component/part of a transcript segment.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartChip`

- A suggestion chip.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartCitationPart`

- A citation part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart`

- A custom payload part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartLinkPart`

- A link part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartListItem`

- An item in a list.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartListPart`

- A list part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart`

- A media part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartProduct`

- A product in a product collection.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart`

- A product collection part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart`

- A suggestion chips part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTablePart`

- A table part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTableRow`

- A row in a table.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTextPart`

- A text part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart`

- A thought part.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentWordInfo`

- Word-level info for words in a transcript.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1CreateAnalysisOperationMetadata`

- Metadata for a create analysis operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueMetadata`

- Metadata for creating an issue.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueModelMetadata`

- Metadata for creating an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueModelRequest`

- The request to create an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueRequest`

- The request to create an issue.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1Dataset`

- Dataset resource represents a collection of conversations that may be bounded (Static Dataset, e.g. golden dataset for training), or unbounded (Dynamic Dataset, e.g. live traffic, or agent training traffic)
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DeleteIssueModelMetadata`

- Metadata for deleting an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DeleteIssueModelRequest`

- The request to delete an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DeleteQaQuestionTagMetadata`

- The metadata for deleting a QaQuestionTag Resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DeleteQaQuestionTagRequest`

- The request for deleting a QaQuestionTag.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DeployIssueModelMetadata`

- Metadata for deploying an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DeployIssueModelRequest`

- The request to deploy an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DeployIssueModelResponse`

- The response to deploy an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1DialogflowIntent`

- The data for a Dialogflow intent. Represents a detected intent in the conversation, e.g. MAKES_PROMISE.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DialogflowInteractionData`

- Dialogflow interaction data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DialogflowSource`

- A Dialogflow source of conversation data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1Dimension`

- A dimension determines the grouping key for the query. In SQL terms, these would be part of both the "SELECT" and "GROUP BY" clauses.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionAgentDimensionMetadata`

- Metadata about the agent dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionClientSentimentCategoryDimensionMetadata`

- Metadata about the client sentiment category dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionConversationProfileDimensionMetadata`

- Metadata about the conversation profile dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionConversationalAgentsPlaybookDimensionMetadata`

- Metadata about the Conversational Agents playbook dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionConversationalAgentsToolDimensionMetadata`

- Metadata about the Conversational Agents tool dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionIssueDimensionMetadata`

- Metadata about the issue dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionLabelDimensionMetadata`

- Metadata about conversation labels.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionMediumDimensionMetadata`

- Metadata about the conversation medium dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionQaQuestionAnswerDimensionMetadata`

- Metadata about the QA question-answer dimension. This is useful for showing the answer distribution for questions for a given scorecard.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionQaQuestionDimensionMetadata`

- Metadata about the QA question dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1DimensionQaScorecardDimensionMetadata`

- Metadata about the QA scorecard dimension.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1EncryptionSpec`

- A customer-managed encryption key specification that can be applied to all created resources (e.g. `Conversation`).
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1Entity`

- The data for an entity annotation. Represents a phrase in the conversation that is a known entity, such as a person, an organization, or location.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1EntityMentionData`

- The data for an entity mention annotation. This represents a mention of an `Entity` in the conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataMetadata`

- Metadata for an export insights operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequest`

- The request to export insights.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequestBigQueryDestination`

- A BigQuery Table Reference.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataResponse`

- Response for an export insights operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelMetadata`

- Metadata used for export issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelRequest`

- Request to export an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelRequestGcsDestination`

- Google Cloud Storage Object URI to save the issue model to.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelResponse`

- Response from export issue model
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1FaqAnswerData`

- Agent Assist frequently-asked-question answer data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1FeedbackLabel`

- Represents a conversation, resource, and label provided by the user. Can take the form of a string label or a QaAnswer label. QaAnswer labels are used for Quality AI example conversations. String labels are used for Topic Modeling. AgentAssistSummary labels are used for Agent Assist Summarization.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GcsSource`

- A Cloud Storage source of conversation data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscript`

- The conversation transcript for the chart.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessage`

- The message in the conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessage`

- A message from the system in response to the user. This message can also be a message from the user as historical context for multiturn conversations with the system.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessageTextOutput`

- A text output message from the system.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessages`

- A wrapper for system messages per turn.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageUserMessage`

- The user message.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsMetadata`

- The metadata for generative insights.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponse`

- The response for generative insights.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponse`

- Wrapper for storing the generative response for a chart.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponseTextOutput`

- Wrapper for text output.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1HoldData`

- The data for a hold annotation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelMetadata`

- Metadata used for import issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelRequest`

- Request to import an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelRequestGcsSource`

- Google Cloud Storage Object URI to get the issue model file from.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelResponse`

- Response from import issue model
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsMetadata`

- The metadata for an IngestConversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsMetadataIngestConversationsStats`

- Statistics for IngestConversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequest`

- The request to ingest conversations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestConversationConfig`

- Configuration that applies to all conversations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestGcsSource`

- Configuration for Cloud Storage bucket sources.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestTranscriptObjectConfig`

- Configuration for processing transcript objects.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsResponse`

- The response to an IngestConversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1InitializeEncryptionSpecMetadata`

- Metadata for initializing a location-level encryption specification.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1InitializeEncryptionSpecRequest`

- The request to initialize a location-level encryption specification.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1InitializeEncryptionSpecResponse`

- The response to initialize a location-level encryption specification.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1Intent`

- The data for an intent. Represents a detected intent in the conversation, for example MAKES_PROMISE.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IntentMatchData`

- The data for an intent match. Represents an intent match for a text segment in the conversation. A text segment can be part of a sentence, a complete sentence, or an utterance with multiple sentences.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1InterruptionData`

- The data for an interruption annotation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1Issue`

- The issue resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IssueAssignment`

- Information about the issue.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IssueMatchData`

- The data for an issue match annotation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IssueModel`

- The issue model resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelInputDataConfig`

- Configs for the input data used to create the issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelLabelStats`

- Aggregated statistics about an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelLabelStatsIssueStats`

- Aggregated statistics about an issue.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelResult`

- Issue Modeling result on a conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ListAllFeedbackLabelsResponse`

- The response for listing all feedback labels.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1ListFeedbackLabelsResponse`

- The response for listing feedback labels.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1PhraseMatchData`

- The data for a matched phrase matcher. Represents information identifying a phrase matcher for a given match.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### Shape of `GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagMetadata`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "createTime": "string (google-datetime)",
  "endTime": "string (google-datetime)",
  "request": "GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagRequest"
}
```

### Example `GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagMetadata` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "createTime": "2026-01-01T00:00:00Z",
  "endTime": "2026-01-01T00:00:00Z",
  "request": {}
}
```

## Options / Props

### `GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagRequest` fields

| Field | Type | Description |
|---|---|---|
| `qaQuestionTag` | GoogleCloudContactcenterinsightsV1QaQuestionTag | Required. The QaQuestionTag to update. |
| `updateMask` | string (google-fieldmask) | Optional. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: `qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes. |

### `GoogleCloudContactcenterinsightsV1UploadConversationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `analysisOperation` | string | Output only. The operation name for a successfully created analysis operation, if any. |
| `appliedRedactionConfig` | GoogleCloudContactcenterinsightsV1RedactionConfig | Output only. The redaction config applied to the uploaded conversation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1UploadConversationRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1UploadConversationRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | GoogleCloudContactcenterinsightsV1Conversation | Required. The conversation resource to create. |
| `conversationId` | string | Optional. A unique ID for the new conversation. This ID will become the final component of the conversation's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes) |
| `parent` | string | Required. The parent resource of the conversation. |
| `redactionConfig` | GoogleCloudContactcenterinsightsV1RedactionConfig | Optional. DLP settings for transcript redaction. Will default to the config specified in Settings. |
| `speechConfig` | GoogleCloudContactcenterinsightsV1SpeechConfig | Optional. Speech-to-Text configuration. Will default to the config specified in Settings. |

### `GoogleCloudContactcenterinsightsV1UserInfo` fields

| Field | Type | Description |
|---|---|---|
| `username` | string | The user's username. |

### `GoogleCloudContactcenterinsightsV1View` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this view was created. |
| `displayName` | string | The human-readable display name of the view. |
| `name` | string | Immutable. The resource name of the view. Format: projects/{project}/locations/{location}/views/{view} |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the view was updated. |
| `value` | string | A filter to reduce conversation results to a specific subset. Refer to https://cloud.google.com/contact-center/insights/docs/filtering for details. |

### `GoogleCloudContactcenterinsightsV1Widget` fields

| Field | Type | Description |
|---|---|---|
| `chart` | GoogleCloudContactcenterinsightsV1Chart | A chart widget. |
| `chartReference` | string | A reference to a chart widget. Format: projects/{project}/locations/{location}/dashboards/{dashboard}/charts/{chart} |
| `container` | GoogleCloudContactcenterinsightsV1Container | A container widget. |
| `filter` | string | Filter applied to all charts in the container. Should support scope later. |

### `GoogleCloudContactcenterinsightsV1alpha1Analysis` fields

| Field | Type | Description |
|---|---|---|
| `analysisResult` | GoogleCloudContactcenterinsightsV1alpha1AnalysisResult | Output only. The result of the analysis, which is populated when the analysis finishes. |
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelector | To select the annotators to run and the phrase matchers to use (if any). If not specified, all annotators will be run. |
| `createTime` | string (google-datetime) | Output only. The time at which the analysis was created, which occurs when the long-running operation completes. |
| `name` | string | Immutable. The resource name of the analysis. Format: projects/{project}/locations/{location}/conversations/{conversation}/analyses/{analysis} |
| `requestTime` | string (google-datetime) | Output only. The time at which the analysis was requested. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |

### `GoogleCloudContactcenterinsightsV1alpha1AnalysisResult` fields

| Field | Type | Description |
|---|---|---|
| `callAnalysisMetadata` | GoogleCloudContactcenterinsightsV1alpha1AnalysisResultCallAnalysisMetadata | Call-specific metadata created by the analysis. |
| `endTime` | string (google-datetime) | The time at which the analysis ended. |

### `GoogleCloudContactcenterinsightsV1alpha1AnalysisResultCallAnalysisMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GoogleCloudContactcenterinsightsV1alpha1CallAnnotation>` | A list of call annotations that apply to this call. |
| `entities` | `map<string, GoogleCloudContactcenterinsightsV1alpha1Entity>` | All the entities in the call. |
| `intents` | `map<string, GoogleCloudContactcenterinsightsV1alpha1Intent>` | All the matched intents in the call. |
| `issueModelResult` | GoogleCloudContactcenterinsightsV1alpha1IssueModelResult | Overall conversation-level issue modeling result. |
| `phraseMatchers` | `map<string, GoogleCloudContactcenterinsightsV1alpha1PhraseMatchData>` | All the matched phrase matchers in the call. |
| `qaScorecardResults` | `array<GoogleCloudContactcenterinsightsV1alpha1QaScorecardResult>` | Results of scoring QaScorecards. |
| `sentiments` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationLevelSentiment>` | Overall conversation-level sentiment for each channel of the call. |
| `silence` | GoogleCloudContactcenterinsightsV1alpha1ConversationLevelSilence | Overall conversation-level silence during the call. |

### `GoogleCloudContactcenterinsightsV1alpha1AnnotationBoundary` fields

| Field | Type | Description |
|---|---|---|
| `transcriptIndex` | integer (int32) | The index in the sequence of transcribed pieces of the conversation where the boundary is located. This index starts at zero. |
| `wordIndex` | integer (int32) | The word index of this boundary with respect to the first word in the transcript piece. This index starts at zero. |

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelector` fields

| Field | Type | Description |
|---|---|---|
| `issueModels` | `array<string>` | The issue model to run. If not provided, the most recently deployed topic model will be used. The provided issue model will only be used for inference if the issue model is deployed and if `runIssueModelAnnotator` (`run_issue_model_annotator` in the description) is set to true. If more than one issue model is provided, only the first provided issue model will be used for inference. |
| `phraseMatchers` | `array<string>` | The list of phrase matchers to run. If not provided, all active phrase matchers will be used. If inactive phrase matchers are provided, they will not be used. Phrase matchers will be run only if `runPhraseMatcherAnnotator` (`run_phrase_matcher_annotator` in the description) is set to true. Format: projects/{project}/locations/{location}/phraseMatchers/{phrase_matcher} |
| `qaConfig` | GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorQaConfig | Configuration for the QA annotator. |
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
| `summarizationConfig` | GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorSummarizationConfig | Configuration for the summarization annotator. |

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorQaConfig` fields

| Field | Type | Description |
|---|---|---|
| `scorecardList` | GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorQaConfigScorecardList | A manual list of scorecards to score. |

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorQaConfigScorecardList` fields

| Field | Type | Description |
|---|---|---|
| `qaScorecardRevisions` | `array<string>` | List of QaScorecardRevisions. |

### `GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelectorSummarizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `conversationProfile` | string | Resource name of the Dialogflow conversation profile. Format: projects/{project}/locations/{location}/conversationProfiles/{conversation_profile} |
| `generator` | string | The resource name of the existing created generator. Format: `projects/<Project ID>/locations/<Location ID>/generators/<Generator ID>` (placeholders inferred; the official example uses `global`; see Notes). |
| `summarizationModel` | string enum | Default summarization model to be used. Values: `SUMMARIZATION_MODEL_UNSPECIFIED`, `BASELINE_MODEL` (deprecated; use `generator`, see Notes), `BASELINE_MODEL_V2_0` (deprecated; use `generator`, see Notes). |

### `GoogleCloudContactcenterinsightsV1alpha1AnswerFeedback` fields

| Field | Type | Description |
|---|---|---|
| `clicked` | boolean | Indicates whether an answer or item was clicked by the human agent. |
| `correctnessLevel` | string enum | The correctness level of an answer. Values: `CORRECTNESS_LEVEL_UNSPECIFIED`, `NOT_CORRECT`, `PARTIALLY_CORRECT`, `FULLY_CORRECT`. |
| `displayed` | boolean | Indicates whether an answer or item was displayed to the human agent in the agent desktop UI. |

### `GoogleCloudContactcenterinsightsV1alpha1ArticleSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (float) | The system's confidence score that this article is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Article Suggestion and the document that it originates from. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `source` | string | The knowledge document that this answer was extracted from. Format: projects/{project}/knowledgeBases/{knowledge_base}/documents/{document} |
| `title` | string | Article title. |
| `uri` | string | Article URI. |

### `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedAnalysesCount` | integer (int32) | The number of requested analyses that have completed successfully so far. |
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `failedAnalysesCount` | integer (int32) | The number of requested analyses that have failed so far. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during bulk analyze operation that might cause the operation output to be incomplete. |
| `relabel` | boolean | Output only. Deprecated: Use `request.annotator_selector.run_auto_labeling_annotator` instead. If true, the labeling rules will be re-evaluated for the conversations. REST JSON path of the replacement: `request.annotatorSelector.runAutoLabelingAnnotator` (`request.annotator_selector.run_auto_labeling_annotator` in the description). |
| `request` | GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsRequest | The original request for bulk analyze. |
| `totalRequestedAnalysesCount` | integer (int32) | Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysisPercentage` (`analysis_percentage` in the description) in the request. |

### `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `analysisPercentage` | number (float) | Required. Percentage of selected conversation to analyze, between \[0, 100\]. |
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelector | To select the annotators to run and the phrase matchers to use (if any). If not specified, all annotators will be run. |
| `filter` | string | Required. Filter used to select the subset of conversations to analyze. |
| `parent` | string | Required. The parent resource to create analyses in. |
| `relabel` | boolean | Optional. Deprecated: Use `annotator_selector.run_auto_labeling_annotator` instead. If true, the labeling rules will be re-evaluated for the conversations. REST JSON path of the replacement: `annotatorSelector.runAutoLabelingAnnotator` (`annotator_selector.run_auto_labeling_annotator` in the description). |

### `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `failedAnalysisCount` | integer (int32) | Count of failed analyses. |
| `successfulAnalysisCount` | integer (int32) | Count of successful analyses. |

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during bulk delete conversations operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1BulkDeleteConversationsRequest | The original request for bulk delete. |

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter used to select the subset of conversations to delete. |
| `force` | boolean | If set to true, all of this conversation's analyses will also be deleted. Otherwise, the request will only succeed if the conversation has no analyses. |
| `maxDeleteCount` | integer (int32) | Maximum number of conversations to delete. |
| `parent` | string | Required. The parent resource to delete conversations from. Format follows the method route: `projects/{project}/locations/{location}` for `locations.conversations.bulkDelete`, `projects/{project}/locations/{location}/datasets/{dataset}` for `locations.datasets.conversations.bulkDelete` (corrected; see Notes and the method tables in references/rest/contactcenterinsights). |

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteFeedbackLabelsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during deletion operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1BulkDeleteFeedbackLabelsRequest | Output only. The original request for delete. |

### `GoogleCloudContactcenterinsightsV1alpha1BulkDeleteFeedbackLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `parent` | string | Required. The parent resource of the existing feedback labels to delete (corrected; see Notes). Its format follows the method route (location or dataset). |

### `GoogleCloudContactcenterinsightsV1alpha1CallAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationEndBoundary` | GoogleCloudContactcenterinsightsV1alpha1AnnotationBoundary | The boundary in the conversation where the annotation ends, inclusive. |
| `annotationStartBoundary` | GoogleCloudContactcenterinsightsV1alpha1AnnotationBoundary | The boundary in the conversation where the annotation starts, inclusive. |
| `channelTag` | integer (int32) | The channel of the audio where the annotation occurs. For single-channel audio, this field is not populated. |
| `entityMentionData` | GoogleCloudContactcenterinsightsV1alpha1EntityMentionData | Data specifying an entity mention. |
| `holdData` | GoogleCloudContactcenterinsightsV1alpha1HoldData | Data specifying a hold. |
| `intentMatchData` | GoogleCloudContactcenterinsightsV1alpha1IntentMatchData | Data specifying an intent match. |
| `interruptionData` | GoogleCloudContactcenterinsightsV1alpha1InterruptionData | Data specifying an interruption. |
| `issueMatchData` | GoogleCloudContactcenterinsightsV1alpha1IssueMatchData | Data specifying an issue match. |
| `phraseMatchData` | GoogleCloudContactcenterinsightsV1alpha1PhraseMatchData | Data specifying a phrase match. |
| `sentimentData` | GoogleCloudContactcenterinsightsV1alpha1SentimentData | Data specifying sentiment. |
| `silenceData` | GoogleCloudContactcenterinsightsV1alpha1SilenceData | Data specifying silence. |

### `GoogleCloudContactcenterinsightsV1alpha1CesEndSessionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `endSession` | GoogleCloudCesV1mainEndSession | End session signal from CES. |

### `GoogleCloudContactcenterinsightsV1alpha1CesTurnAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `messages` | `array<GoogleCloudCesV1mainMessage>` | The messages in the turn. |
| `rootSpan` | GoogleCloudCesV1mainSpan | The root span of the action processing. |

### `GoogleCloudContactcenterinsightsV1alpha1ConstraintEvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `conversationA` | string | The first conversation resource name. |
| `conversationB` | string | The second conversation resource name. |
| `ruleConstraintResults` | `array<GoogleCloudContactcenterinsightsV1alpha1ConstraintEvaluationResultRuleConstraintResult>` | The results for each applicable constraint rule. |

### `GoogleCloudContactcenterinsightsV1alpha1ConstraintEvaluationResultRuleConstraintResult` fields

| Field | Type | Description |
|---|---|---|
| `constraintMet` | boolean | Whether the constraint expression evaluated to true for (A, B) or (B, A). |
| `error` | GoogleRpcStatus | The error status if the constraint expression failed to evaluate. |
| `ruleId` | string | The rule ID. |

### `GoogleCloudContactcenterinsightsV1alpha1Conversation` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | An opaque, user-specified string representing the human agent who handled the conversation. |
| `callMetadata` | GoogleCloudContactcenterinsightsV1alpha1ConversationCallMetadata | Call-specific metadata. |
| `correlationInfo` | GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationInfo | Output only. Info for correlating across conversations. |
| `createTime` | string (google-datetime) | Output only. The time at which the conversation was created. |
| `dataSource` | GoogleCloudContactcenterinsightsV1alpha1ConversationDataSource | The source of the audio and transcription for the conversation. |
| `dialogflowIntents` | `map<string, GoogleCloudContactcenterinsightsV1alpha1DialogflowIntent>` | Output only. All the matched Dialogflow intents in the call. The key corresponds to a Dialogflow intent; its format differs between sources and the returned form is not confirmed, see Notes. |
| `duration` | string (google-duration) | Output only. The duration of the conversation. |
| `expireTime` | string (google-datetime) | The time at which this conversation should expire. After this time, the conversation data and any associated analyses will be deleted. |
| `labels` | `map<string, string>` | A map for the user to specify any custom fields. A maximum of 100 labels per conversation is allowed, with a maximum of 256 characters per entry. |
| `languageCode` | string | A user-specified language code for the conversation. |
| `latestAnalysis` | GoogleCloudContactcenterinsightsV1alpha1Analysis | Output only. The conversation's latest analysis, if one exists. |
| `latestSummary` | GoogleCloudContactcenterinsightsV1alpha1ConversationSummarizationSuggestionData | Output only. Latest summary of the conversation. |
| `medium` | string enum | Immutable. The conversation medium. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |
| `metadataJson` | string | Optional. JSON metadata encoded as a string. This field is primarily used by Insights integrations with various telephony systems and must be in one of Insight's supported formats. |
| `name` | string | Immutable. The resource name of the conversation. Format: projects/{project}/locations/{location}/conversations/{conversation} |
| `obfuscatedUserId` | string | Obfuscated user ID which the customer sent to us. |
| `qualityMetadata` | GoogleCloudContactcenterinsightsV1alpha1ConversationQualityMetadata | Conversation metadata related to quality management. |
| `runtimeAnnotations` | `array<GoogleCloudContactcenterinsightsV1alpha1RuntimeAnnotation>` | Output only. The annotations that were generated during the customer and agent interaction. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `startTime` | string (google-datetime) | The time at which the conversation started. |
| `transcript` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscript | Output only. The conversation transcript. |
| `ttl` | string (google-duration) | Input only. The TTL for this resource. If specified, then this TTL will be used to calculate the expire time. |
| `turnCount` | integer (int32) | Output only. The number of turns in the conversation. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the conversation was updated. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCallMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentChannel` | integer (int32) | The audio channel that contains the agent. |
| `customerChannel` | integer (int32) | The audio channel that contains the customer. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationInfo` fields

| Field | Type | Description |
|---|---|---|
| `correlationTypes` | `array<string enum>` | Output only. The correlation types of this conversation. A single conversation can have multiple correlation types. For example a conversation that only has a single segment has both `SEGMENT` and `FULL` (corrected; see Notes). Values: `CORRELATION_TYPE_UNSPECIFIED`, `SEGMENT`, `PARTIAL`, `FULL`, `SYNTHETIC`. |
| `fullConversationCorrelationId` | string | Output only. The full conversation correlation id this conversation is a segment of. |
| `mergedFullConversationCorrelationId` | string | Output only. The full conversation correlation id this conversation is a merged conversation of. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationResult` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | string | The conversation resource name. |
| `ruleResults` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationResultRuleCorrelationResult>` | The results for each correlation rule. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationResultRuleCorrelationResult` fields

| Field | Type | Description |
|---|---|---|
| `correlationId` | string | The correlation ID generated by the join key expression. |
| `error` | GoogleRpcStatus | The error status if the join key expression failed to evaluate. |
| `ruleId` | string | The rule ID. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationDataSource` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowSource` | GoogleCloudContactcenterinsightsV1alpha1DialogflowSource | The source when the conversation comes from Dialogflow. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1alpha1GcsSource | A Cloud Storage location specification for the audio and transcript. |
| `metadataUri` | string | Cloud Storage URI that points to a file that contains the conversation metadata. |
| `turnLevelAudios` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationDataSourceTurnLevelAudio>` | Cloud Storage URIs that points to files that contain the conversation audio for each turn. Assume the order of the URIs is the same as the order of the transcript turns. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationDataSourceTurnLevelAudio` fields

| Field | Type | Description |
|---|---|---|
| `audioDuration` | string (google-duration) | The duration of the audio. |
| `audioGcsUri` | string | The Cloud Storage URI of the audio for any given turn. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationLevelSentiment` fields

| Field | Type | Description |
|---|---|---|
| `channelTag` | integer (int32) | The channel of the audio that the data applies to. |
| `sentimentData` | GoogleCloudContactcenterinsightsV1alpha1SentimentData | Data specifying sentiment. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationLevelSilence` fields

| Field | Type | Description |
|---|---|---|
| `silenceDuration` | string (google-duration) | Amount of time calculated to be in silence. |
| `silencePercentage` | number (float) | Percentage of the total conversation spent in silence. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationParticipant` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowParticipant` | string | Deprecated. Use `dialogflow_participant_name` instead. The name of the Dialogflow participant. Format: projects/{project}/locations/{location}/conversations/{conversation}/participants/{participant} REST JSON field name of the replacement (a separate field with its own type; see its row): `dialogflowParticipantName` (`dialogflow_participant_name` in the description). |
| `dialogflowParticipantName` | string | The name of the participant provided by Dialogflow. Format: projects/{project}/locations/{location}/conversations/{conversation}/participants/{participant} |
| `obfuscatedExternalUserId` | string | Obfuscated user ID from Dialogflow. |
| `role` | string enum | The role of the participant. Values: `ROLE_UNSPECIFIED`, `HUMAN_AGENT`, `AUTOMATED_AGENT`, `END_USER`, `ANY_AGENT`. |
| `userId` | string | A user-specified ID representing the participant. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationQualityMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentInfo` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationQualityMetadataAgentInfo>` | Information about agents involved in the call. |
| `customerSatisfactionRating` | integer (int32) | An arbitrary integer value indicating the customer's satisfaction rating. |
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1alpha1FeedbackLabel>` | Input only. The feedback labels associated with the conversation. |
| `menuPath` | string | An arbitrary string value specifying the menu path the customer took. |
| `waitDuration` | string (google-duration) | The amount of time the customer waited to connect with an agent. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationQualityMetadataAgentInfo` fields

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

### `GoogleCloudContactcenterinsightsV1alpha1ConversationSummarizationSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `answerRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `confidence` | number (float) | The confidence score of the summarization. |
| `conversationModel` | string | The name of the model that generates this summary. Format: projects/{project}/locations/{location}/conversationModels/{conversation_model} |
| `generatorId` | string | Agent Assist generator ID. |
| `metadata` | `map<string, string>` | A map that contains metadata about the summarization and the document from which it originates. |
| `text` | string | The summarization content that is concatenated into one string. |
| `textSections` | `map<string, string>` | The summarization content that is divided into sections. The key is the section's name and the value is the section's content. There is no specific format for the key or value. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscript` fields

| Field | Type | Description |
|---|---|---|
| `transcriptSegments` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegment>` | A list of sequential transcript segments that comprise the conversation. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegment` fields

| Field | Type | Description |
|---|---|---|
| `channelTag` | integer (int32) | For conversations derived from multi-channel audio, this is the channel number corresponding to the audio from that channel. For audioChannelCount = N, its output values can range from '1' to 'N'. A channel tag of 0 indicates that the audio is mono. |
| `confidence` | number (float) | A confidence estimate between 0.0 and 1.0 of the fidelity of this segment. A default value of 0.0 indicates that the value is unset. |
| `dialogflowSegmentMetadata` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata | CCAI metadata relating to the current transcript segment. |
| `languageCode` | string | The language code of this segment as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". |
| `messageTime` | string (google-datetime) | The time that the message occurred, if provided. |
| `parts` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPart>` | Optional. The structured parts that make up this transcript segment. |
| `segmentParticipant` | GoogleCloudContactcenterinsightsV1alpha1ConversationParticipant | The participant of this segment. |
| `sentiment` | GoogleCloudContactcenterinsightsV1alpha1SentimentData | The sentiment for this transcript segment. |
| `text` | string | The text of this segment. |
| `turnLevelAudio` | GoogleCloudContactcenterinsightsV1alpha1ConversationDataSourceTurnLevelAudio | Turn level audio for this transcript segment. |
| `words` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentWordInfo>` | A list of the word-specific information for each word in the segment. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `smartReplyAllowlistCovered` | boolean | Whether the transcript segment was covered under the configured smart reply allowlist in Agent Assist. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPart` fields

| Field | Type | Description |
|---|---|---|
| `citation` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartCitationPart | Optional. Citation or reference to grounding material. |
| `customPayload` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart | Optional. Generic custom structured payload. |
| `image` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart | Optional. Image media. |
| `link` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartLinkPart | Optional. Web link or URL. |
| `list` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartListPart | Optional. Ordered or unordered list. |
| `productCollection` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart | Optional. Product collection or carousel. |
| `suggestionChips` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart | Optional. Suggestion chips or interactive buttons. |
| `table` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTablePart | Optional. Tabular data. |
| `text` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTextPart | Optional. Plain text content. |
| `thought` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart | Optional. Model thought or internal reasoning. |
| `video` | GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart | Optional. Video media. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartChip` fields

| Field | Type | Description |
|---|---|---|
| `actionUri` | string | Optional. Optional action or destination URI triggered by the chip. |
| `text` | string | Optional. The chip label or text. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartCitationPart` fields

| Field | Type | Description |
|---|---|---|
| `snippet` | string | Optional. Snippet of the cited text. |
| `sourceTitle` | string | Optional. The cited source title. |
| `sourceUri` | string | Optional. The cited source URI. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart` fields

| Field | Type | Description |
|---|---|---|
| `payload` | `map<string, any>` | Optional. Arbitrary structured payload. |
| `payloadType` | string | Optional. Type identifier for the payload. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartLinkPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. Anchor or display text. |
| `uri` | string | Optional. Target URI. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartListItem` fields

| Field | Type | Description |
|---|---|---|
| `subItems` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartListItem>` | Optional. Nested sub-items. |
| `text` | string | Optional. The text of the list item. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartListPart` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartListItem>` | Optional. List items. |
| `listType` | string enum | Optional. The type of list. Values: `LIST_TYPE_UNSPECIFIED`, `UNORDERED`, `ORDERED_NUMBER`, `ORDERED_ALPHA`. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartMediaPart` fields

| Field | Type | Description |
|---|---|---|
| `alternativeText` | string | Optional. Alternative text description. |
| `uri` | string | Optional. URI or URL to the media. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartProduct` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Product description. |
| `displayName` | string | Optional. Product display name. |
| `id` | string | Optional. Product ID. |
| `imageUris` | `array<string>` | Optional. Product image URLs. |
| `price` | GoogleTypeMoney | Optional. Product price. |
| `uri` | string | Optional. Product URL or deep link. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart` fields

| Field | Type | Description |
|---|---|---|
| `products` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartProduct>` | Optional. List of products. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart` fields

| Field | Type | Description |
|---|---|---|
| `chips` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartChip>` | Optional. List of suggestion chips. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTablePart` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `array<string>` | Optional. Table column headers. |
| `rows` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTableRow>` | Optional. Table rows. |
| `title` | string | Optional. Optional title for the table. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTableRow` fields

| Field | Type | Description |
|---|---|---|
| `cells` | `array<string>` | Optional. The cell values in the row. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartTextPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. The text content. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. The thought or reasoning text. |

### `GoogleCloudContactcenterinsightsV1alpha1ConversationTranscriptTranscriptSegmentWordInfo` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | A confidence estimate between 0.0 and 1.0 of the fidelity of this word. A default value of 0.0 indicates that the value is unset. |
| `endOffset` | string (google-duration) | Time offset of the end of this word relative to the beginning of the total conversation. |
| `startOffset` | string (google-duration) | Time offset of the start of this word relative to the beginning of the total conversation. |
| `word` | string | The word itself. Includes punctuation marks that surround the word. |

### `GoogleCloudContactcenterinsightsV1alpha1CreateAnalysisOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelector | Output only. The annotator selector used for the analysis (if any). |
| `conversation` | string | Output only. The Conversation that this Analysis Operation belongs to. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1CreateIssueRequest | The original request for creation. |

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1CreateIssueModelRequest | The original request for creation. |

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | GoogleCloudContactcenterinsightsV1alpha1IssueModel | Required. The issue model to create. |
| `parent` | string | Required. The parent resource of the issue model. |

### `GoogleCloudContactcenterinsightsV1alpha1CreateIssueRequest` fields

| Field | Type | Description |
|---|---|---|
| `issue` | GoogleCloudContactcenterinsightsV1alpha1Issue | Required. The values for the new issue. |
| `parent` | string | Required. The parent resource of the issue. |

### `GoogleCloudContactcenterinsightsV1alpha1Dataset` fields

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

### `GoogleCloudContactcenterinsightsV1alpha1DeleteIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1DeleteIssueModelRequest | The original request for deletion. |

### `GoogleCloudContactcenterinsightsV1alpha1DeleteIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the issue model to delete. |

### `GoogleCloudContactcenterinsightsV1alpha1DeleteQaQuestionTagMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1DeleteQaQuestionTagRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1alpha1DeleteQaQuestionTagRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the QaQuestionTag to delete. |

### `GoogleCloudContactcenterinsightsV1alpha1DeployIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1DeployIssueModelRequest | The original request for deployment. |

### `GoogleCloudContactcenterinsightsV1alpha1DeployIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The issue model to deploy. |

### `GoogleCloudContactcenterinsightsV1alpha1DialogflowIntent` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the intent. |

### `GoogleCloudContactcenterinsightsV1alpha1DialogflowInteractionData` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence of the match ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `dialogflowIntentId` | string | The Dialogflow intent resource path. Its format differs between sources and the returned form is not confirmed; see Notes. |

### `GoogleCloudContactcenterinsightsV1alpha1DialogflowSource` fields

| Field | Type | Description |
|---|---|---|
| `audioUri` | string | Cloud Storage URI that points to a file that contains the conversation audio. |
| `dialogflowConversation` | string | Output only. The name of the Dialogflow conversation that this conversation resource is derived from. Format: projects/{project}/locations/{location}/conversations/{conversation} |

### `GoogleCloudContactcenterinsightsV1alpha1Dimension` fields

| Field | Type | Description |
|---|---|---|
| `agentDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionAgentDimensionMetadata | Output only. Metadata about the agent dimension. |
| `clientSentimentCategoryDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionClientSentimentCategoryDimensionMetadata | Output only. Metadata about the client sentiment category dimension. |
| `conversationProfileDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionConversationProfileDimensionMetadata | Output only. Metadata about the conversation profile dimension. |
| `conversationalAgentsPlaybookDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionConversationalAgentsPlaybookDimensionMetadata | Output only. Metadata about the Conversational Agents playbook dimension. |
| `conversationalAgentsToolDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionConversationalAgentsToolDimensionMetadata | Output only. Metadata about the Conversational Agents tool dimension. |
| `dimensionKey` | string enum | The key of the dimension. Values: `DIMENSION_KEY_UNSPECIFIED`, `ISSUE`, `ISSUE_NAME`, `AGENT`, `AGENT_TEAM`, `QA_QUESTION_ID`, `QA_QUESTION_ANSWER_VALUE`, `QA_SCORECARD_ID`, `CONVERSATION_PROFILE_ID`, `MEDIUM`, `CONVERSATIONAL_AGENTS_PLAYBOOK_ID`, `CONVERSATIONAL_AGENTS_PLAYBOOK_NAME`, `CONVERSATIONAL_AGENTS_TOOL_ID`, `CONVERSATIONAL_AGENTS_TOOL_NAME`, `CLIENT_SENTIMENT_CATEGORY`, `AGENT_VERSION_ID`, `AGENT_DEPLOYMENT_ID`, `AGENT_ASSIST_SUPERVISOR_ID`, `LABEL_KEY`, `LABEL_VALUE`, `LABEL_KEY_AND_VALUE`, `LAST_TRANSFER_SUB_AGENT_NAME`. |
| `issueDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionIssueDimensionMetadata | Output only. Metadata about the issue dimension. |
| `labelDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionLabelDimensionMetadata | Output only. Metadata about conversation labels. |
| `mediumDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionMediumDimensionMetadata | Output only. Metadata about the conversation medium dimension. |
| `qaQuestionAnswerDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionQaQuestionAnswerDimensionMetadata | Output only. Metadata about the QA question-answer dimension. |
| `qaQuestionDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionQaQuestionDimensionMetadata | Output only. Metadata about the QA question dimension. |
| `qaScorecardDimensionMetadata` | GoogleCloudContactcenterinsightsV1alpha1DimensionQaScorecardDimensionMetadata | Output only. Metadata about the QA scorecard dimension. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionAgentDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentDeploymentDisplayName` | string | Optional. The agent's deployment display name. Only applicable to automated agents. This will be populated for AGENT_DEPLOYMENT_ID dimensions. |
| `agentDeploymentId` | string | Optional. The agent's deployment ID. Only applicable to automated agents. This will be populated for AGENT and AGENT_DEPLOYMENT_ID dimensions. |
| `agentDisplayName` | string | Optional. The agent's name This will be populated for AGENT, AGENT_TEAM, AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentId` | string | Optional. A user-specified string representing the agent. This will be populated for AGENT, AGENT_TEAM, AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentTeam` | string | Optional. A user-specified string representing the agent's team. |
| `agentVersionDisplayName` | string | Optional. The agent's version display name. Only applicable to automated agents. This will be populated for AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentVersionId` | string | Optional. The agent's version ID. Only applicable to automated agents. This will be populated for AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionClientSentimentCategoryDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `sentimentCategory` | string | Optional. The client sentiment category. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionConversationProfileDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `conversationProfileId` | string | Optional. The conversation profile ID. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionConversationalAgentsPlaybookDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `playbookDisplayName` | string | Optional. The dialogflow playbook display name. |
| `playbookId` | string | Optional. The dialogflow playbook ID. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionConversationalAgentsToolDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `toolDisplayName` | string | Optional. The dialogflow tool display name. |
| `toolId` | string | Optional. The dialogflow tool ID. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionIssueDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `issueDisplayName` | string | The issue display name. |
| `issueId` | string | The issue ID. |
| `issueModelId` | string | The parent issue model ID. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionLabelDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `labelKey` | string | Optional. The label key. |
| `labelValue` | string | Optional. The label value. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionMediumDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `medium` | string | Optional. The conversation medium. Currently supports : PHONE_CALL, CHAT. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionQaQuestionAnswerDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `answerValue` | string | Optional. What this field holds is not confirmed: its Discovery description repeats `questionBody`; see Notes. |
| `qaQuestionId` | string | Optional. The QA question ID. |
| `qaScorecardId` | string | Optional. The QA scorecard ID. |
| `questionBody` | string | Optional. The full body of the question. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionQaQuestionDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `qaQuestionId` | string | Optional. The QA question ID. |
| `qaScorecardId` | string | Optional. The QA scorecard ID. |
| `questionBody` | string | Optional. The full body of the question. |

### `GoogleCloudContactcenterinsightsV1alpha1DimensionQaScorecardDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `qaScorecardId` | string | Optional. The QA scorecard ID. |

### `GoogleCloudContactcenterinsightsV1alpha1EncryptionSpec` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. The name of customer-managed encryption key that is used to secure a resource and its sub-resources. If empty, the resource is secured by our default encryption key. Only the key in the same location as this resource is allowed to be used for encryption. Format: `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{key}` |
| `name` | string | Immutable. The resource name of the encryption key specification resource. Format: projects/{project}/locations/{location}/encryptionSpec |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |

### `GoogleCloudContactcenterinsightsV1alpha1Entity` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The representative name for the entity. |
| `metadata` | `map<string, string>` | Metadata associated with the entity. For most entity types, the metadata is a Wikipedia URL (`wikipedia_url`) and Knowledge Graph MID (`mid`), if they are available. For the metadata associated with other entity types, see the per-type keys in Notes (this Discovery document does not include the table). |
| `salience` | number (float) | The salience score associated with the entity in the \[0, 1.0\] range. The salience score for an entity provides information about the importance or centrality of that entity to the entire document text. Scores closer to 0 are less salient, while scores closer to 1.0 are highly salient. |
| `sentiment` | GoogleCloudContactcenterinsightsV1alpha1SentimentData | The aggregate sentiment expressed for this entity in the conversation. |
| `type` | string enum | The entity type. Values: `TYPE_UNSPECIFIED`, `PERSON`, `LOCATION`, `ORGANIZATION`, `EVENT`, `WORK_OF_ART`, `CONSUMER_GOOD`, `OTHER`, `PHONE_NUMBER`, `ADDRESS`, `DATE`, `NUMBER`, `PRICE`. |

### `GoogleCloudContactcenterinsightsV1alpha1EntityMentionData` fields

| Field | Type | Description |
|---|---|---|
| `entityUniqueId` | string | The key of this entity in conversation entities. Can be used to retrieve the exact `Entity` this mention is attached to. |
| `sentiment` | GoogleCloudContactcenterinsightsV1alpha1SentimentData | Sentiment expressed for this mention of the entity. |
| `type` | string enum | The type of the entity mention. Values: `MENTION_TYPE_UNSPECIFIED`, `PROPER`, `COMMON`. |

### `GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedExportCount` | integer (int32) | The number of conversations that were exported successfully. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `failedExportCount` | integer (int32) | The number of conversations that failed to be exported. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during export operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequest | The original request for export. |

### `GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryDestination` | GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequestBigQueryDestination | Specified if sink is a BigQuery table. |
| `exportSchemaVersion` | string enum | Optional. Version of the export schema. To export the v19 schema, set `EXPORT_V19`. Values: `EXPORT_SCHEMA_VERSION_UNSPECIFIED`, `EXPORT_V1`, `EXPORT_V2`, `EXPORT_V3`, `EXPORT_V4`, `EXPORT_V5`, `EXPORT_V6`, `EXPORT_V7`, `EXPORT_V8`, `EXPORT_V9`, `EXPORT_V10`, `EXPORT_V11`, `EXPORT_V12`, `EXPORT_V13`, `EXPORT_V14`, `EXPORT_V15`, `EXPORT_V16`, `EXPORT_V17`, `EXPORT_V18`, `EXPORT_V19`, `EXPORT_VERSION_LATEST_AVAILABLE`. `EXPORT_SCHEMA_VERSION_UNSPECIFIED` defaults to `EXPORT_V3`. |
| `filter` | string | A filter to reduce results to a specific subset. Useful for exporting conversations with specific properties. |
| `kmsKey` | string | A fully qualified KMS key name for BigQuery tables protected by CMEK. Format: projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}/cryptoKeyVersions/{version} |
| `parent` | string | Required. The parent resource to export data from. |
| `writeDisposition` | string enum | Options for what to do if the destination table already exists. `WRITE_TRUNCATE`: "If the table already exists, BigQuery will overwrite the table data and use the schema from the load." `WRITE_APPEND`: "If the table already exists, BigQuery will append data to the table." Set `WRITE_APPEND` to keep existing rows. Values: `WRITE_DISPOSITION_UNSPECIFIED`, `WRITE_TRUNCATE`, `WRITE_APPEND`. `WRITE_DISPOSITION_UNSPECIFIED` defaults to `WRITE_TRUNCATE`. |

### `GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequestBigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Required. The name of the BigQuery dataset that the snapshot result should be exported to. If this dataset does not exist, the export call returns an INVALID_ARGUMENT error. |
| `projectId` | string | A project ID or number. If specified, then export will attempt to write data to this project instead of the resource project. Otherwise, the resource project will be used. |
| `table` | string | The BigQuery table name to which the insights data should be written. If this table does not exist, the export call returns an INVALID_ARGUMENT error. |

### `GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelRequest | The original export request. |

### `GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelRequestGcsDestination | Google Cloud Storage URI to export the issue model to. |
| `name` | string | Required. The issue model to export. |

### `GoogleCloudContactcenterinsightsV1alpha1ExportIssueModelRequestGcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `objectUri` | string | Required. Format: `gs://<bucket-name>/<object-name>` |

### `GoogleCloudContactcenterinsightsV1alpha1FaqAnswerData` fields

| Field | Type | Description |
|---|---|---|
| `answer` | string | The piece of text from the `source` knowledge base document. |
| `confidenceScore` | number (float) | The system's confidence score that this answer is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the FAQ answer and the document that it originates from. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `question` | string | The corresponding FAQ question. |
| `source` | string | The knowledge document that this answer was extracted from. Format: projects/{project}/knowledgeBases/{knowledge_base}/documents/{document}. |

### `GoogleCloudContactcenterinsightsV1alpha1FeedbackLabel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time of the label. |
| `label` | string | String label used for Topic Modeling. |
| `labeledResource` | string | Name of the resource to be labeled. Supported resources are: \* `projects/{project}/locations/{location}/qaScorecards/{scorecard}/revisions/{revision}/qaQuestions/{question}` \* `projects/{project}/locations/{location}/issueModels/{issue_model}` \* `projects/{project}/locations/{location}/generators/{generator_id}` |
| `name` | string | Immutable. Resource name of the FeedbackLabel. Format: projects/{project}/locations/{location}/conversations/{conversation}/feedbackLabels/{feedback_label} |
| `qaAnswerLabel` | GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerValue | QaAnswer label used for Quality AI example conversations. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. Update time of the label. |

### `GoogleCloudContactcenterinsightsV1alpha1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `audioUri` | string | Immutable. Deprecated: Use `audio_uris` instead. Cloud Storage URI that points to a file that contains the conversation audio. REST JSON field name of the replacement (a separate field with its own type; see its row): `audioUris` (`audio_uris` in the description). |
| `audioUris` | `array<string>` | Immutable. Cloud Storage URIs that point to files that contain the conversation audio. Supports both single audio files and multi-leg session recordings (e.g., call transfers, rolling recording buffers). |
| `transcriptUri` | string | Immutable. Cloud Storage URI that points to a file that contains the conversation transcript. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscript` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | The conversation id of the chart. |
| `createTime` | string (google-datetime) | Output only. The create time of the conversation. |
| `messages` | `array<GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessage>` | Ordered list of messages, including user inputs and system responses. |
| `updateTime` | string (google-datetime) | Output only. The update time of the conversation. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessage` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. For user messages, this is the time at which the system received the message. For system messages, this is the time at which the system generated the message. |
| `messageId` | string | The message id of the message. |
| `systemMessageWrapper` | GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessages | A wrapper for system messages per turn. |
| `userMessage` | GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageUserMessage | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessage` fields

| Field | Type | Description |
|---|---|---|
| `chartSpec` | `map<string, any>` | Chart spec from LLM |
| `generatedSqlQuery` | string | Raw SQL from LLM, before templatization |
| `textMessage` | GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessageTextOutput | A direct natural language response to the user message. |
| `userProvidedChartSpec` | `map<string, any>` | Optional. User provided chart spec |
| `userProvidedSqlQuery` | string | Optional. User provided SQL query |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessageTextOutput` fields

| Field | Type | Description |
|---|---|---|
| `text` | `array<string>` | The parts of the message. |
| `textType` | string enum | The type of the text message. Values: `TYPE_UNSPECIFIED`, `THOUGHT`, `FINAL_RESPONSE`, `PROGRESS`. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessages` fields

| Field | Type | Description |
|---|---|---|
| `systemMessages` | `array<GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageSystemMessage>` | A message from the system in response to the user. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscriptMessageUserMessage` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `errorMessages` | `array<GoogleRpcStatus>` | The error message when the generative insights request fails. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeResponses` | `array<GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponse>` | The full list of generative responses. Each response is ordered by time. |
| `timeZone` | string | The time zone name from the IANA Time Zone Database (https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `timeZone` (`time_zone` in the description) when the chart SQL supports time zones, otherwise `"UTC"`. |
| `transcript` | GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightConversationTranscript | The transcript of the generative insights conversation. |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponse` fields

| Field | Type | Description |
|---|---|---|
| `chartSpec` | `map<string, any>` | The chart spec for the data. This will be specified in the vega-lite or vega format. |
| `generatedSqlQuery` | string | The generated SQL query from the LLM. Will be populated during the chart building phase. The generated SQL will be cached in the corresponding chart resource. |
| `textMessage` | GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponseTextOutput | The text output from the LLM. Will be populated during the chart building phase. For a reloaded chart, this will NOT be populated. May contain THOUGHT or a FINAL response or some in-progress response. |
| `textOutput` | string | The text output from the LLM. Will be populated during the chart building phase. For a reloaded chart, this will NOT be populated. May contain THOUGHT or a FINAL response or some in-progress response. `textMessage` has the same description; the Discovery document does not link the two fields. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponseTextOutput` fields

| Field | Type | Description |
|---|---|---|
| `text` | `array<string>` | The text output from the LLM. |
| `textType` | string enum | The type of text output. Values: `TYPE_UNSPECIFIED`, `THOUGHT`, `FINAL_RESPONSE`, `PROGRESS`. |

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelRequest | The original import request. |

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `createNewModel` | boolean | Optional. If set to true, will create an issue model from the imported file with randomly generated IDs for the issue model and corresponding issues. Otherwise, replaces an existing model with the same ID as the file. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelRequestGcsSource | Google Cloud Storage source message. |
| `parent` | string | Required. The parent resource of the issue model. |

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `objectUri` | string | Required. Format: `gs://<bucket-name>/<object-name>` |

### `GoogleCloudContactcenterinsightsV1alpha1ImportIssueModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | GoogleCloudContactcenterinsightsV1alpha1IssueModel | The issue model that was imported. |

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `ingestConversationsStats` | GoogleCloudContactcenterinsightsV1alpha1IngestConversationsMetadataIngestConversationsStats | Output only. Statistics for IngestConversations operation. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during ingest operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequest | Output only. The original request for ingest. |
| `sampledConversations` | `array<string>` | Output only. Stores the conversation resources produced by ingest sampling operations. |

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsMetadataIngestConversationsStats` fields

| Field | Type | Description |
|---|---|---|
| `duplicatesSkippedCount` | integer (int32) | Output only. The number of objects skipped because another conversation with the same transcript uri had already been ingested. |
| `failedIngestCount` | integer (int32) | Output only. The number of objects which were unable to be ingested due to errors. The errors are populated in the `partialErrors` of `IngestConversationsMetadata` (`partial_errors` in the description) field. |
| `processedObjectCount` | integer (int32) | Output only. The number of objects processed during the ingest operation. |
| `successfulIngestCount` | integer (int32) | Output only. The number of new conversations added during this ingest operation. |

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversationConfig` | GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestConversationConfig | Configuration that applies to all conversations. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestGcsSource | A cloud storage bucket source. Note that any previously ingested objects from the source will be skipped to avoid duplication. |
| `parent` | string | Required. The parent resource for new conversations. |
| `redactionConfig` | GoogleCloudContactcenterinsightsV1alpha1RedactionConfig | Optional. DLP settings for transcript redaction. Optional, will default to the config specified in Settings. |
| `sampleSize` | integer (int32) | Optional. If set, this fields indicates the number of objects to ingest from the Cloud Storage bucket. If empty, the entire bucket will be ingested. Unless they are first deleted, conversations produced through sampling won't be ingested by subsequent ingest requests. |
| `speechConfig` | GoogleCloudContactcenterinsightsV1alpha1SpeechConfig | Optional. Default Speech-to-Text configuration. Optional, will default to the config specified in Settings. |
| `transcriptObjectConfig` | GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestTranscriptObjectConfig | Configuration for when `source` contains conversation transcripts. |

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestConversationConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentChannel` | integer (int32) | Optional. Indicates which of the channels, 1 or 2, contains the agent. Note that this must be set for conversations to be properly displayed and analyzed. |
| `agentId` | string | Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `gcsSource.metadataBucketUri` (`metadata_bucket_uri` in the description). |
| `customerChannel` | integer (int32) | Optional. Indicates which of the channels, 1 or 2, contains the customer (corrected; the Discovery text says "the agent"; see Notes). Note that this must be set for conversations to be properly displayed and analyzed. |

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `audioBucketUri` | string | Optional. The Cloud Storage path to the conversation audio file. Note that: \[1\] Audio files will be transcribed if not already. \[2\] Audio files and transcript files must be in separate buckets / folders. \[3\] A source file and its corresponding audio file must share the same name to be properly ingested, E.g. `gs://bucket/transcript/conversation1.json` and `gs://bucket/audio/conversation1.mp3`. |
| `bucketObjectType` | string enum | Optional. Specifies the type of the objects in `bucketUri` (`bucket_uri` in the description). Avoid passing this. This is inferred from the `transcriptBucketUri` (`transcript_bucket_uri` in the description), `audioBucketUri` (`audio_bucket_uri` in the description). Values: `BUCKET_OBJECT_TYPE_UNSPECIFIED`, `TRANSCRIPT`, `AUDIO`. `BUCKET_OBJECT_TYPE_UNSPECIFIED` defaults to `TRANSCRIPT`. |
| `bucketUri` | string | Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcriptBucketUri` (`transcript_bucket_uri` in the description) or `audioBucketUri` (`audio_bucket_uri` in the description). |
| `customMetadataKeys` | `array<string>` | Optional. Custom keys to extract as conversation labels from metadata files in `metadataBucketUri` (`metadata_bucket_uri` in the description). Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation. |
| `metadataBucketUri` | string | Optional. The Cloud Storage path to the conversation metadata. Note that: \[1\] Metadata files are expected to be in JSON format. \[2\] Metadata and source files (transcripts or audio) must be in separate buckets / folders. \[3\] A source file and its corresponding metadata file must share the same name to be properly ingested, E.g. `gs://bucket/audio/conversation1.mp3` and `gs://bucket/metadata/conversation1.json`. |
| `transcriptBucketUri` | string | Optional. The Cloud Storage path to the conversation transcripts. Note that: \[1\] Transcript files are expected to be in JSON format. \[2\] Transcript, audio, metadata files must be in separate buckets / folders. \[3\] A source file and its corresponding metadata file must share the same name to be properly ingested, E.g. `gs://bucket/audio/conversation1.mp3` and `gs://bucket/metadata/conversation1.json`. |

### `GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestTranscriptObjectConfig` fields

| Field | Type | Description |
|---|---|---|
| `medium` | string enum | Required. The medium transcript objects represent. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |

### `GoogleCloudContactcenterinsightsV1alpha1InitializeEncryptionSpecMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during initializing operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1InitializeEncryptionSpecRequest | Output only. The original request for initialization. |

### `GoogleCloudContactcenterinsightsV1alpha1InitializeEncryptionSpecRequest` fields

| Field | Type | Description |
|---|---|---|
| `encryptionSpec` | GoogleCloudContactcenterinsightsV1alpha1EncryptionSpec | Required. The encryption spec used for CMEK encryption. It is required that the kms key is in the same region as the endpoint. The same key will be used for all provisioned resources, if encryption is available. The key field of `EncryptionSpec` is `kmsKey`. Whether this request accepts an empty key is not confirmed; see Notes. |

### `GoogleCloudContactcenterinsightsV1alpha1Intent` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the intent. |
| `id` | string | The unique identifier of the intent. |

### `GoogleCloudContactcenterinsightsV1alpha1IntentMatchData` fields

| Field | Type | Description |
|---|---|---|
| `intentUniqueId` | string | The id of the matched intent. Can be used to retrieve the corresponding intent information. |

### `GoogleCloudContactcenterinsightsV1alpha1Issue` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this issue was created. |
| `displayDescription` | string | Representative description of the issue. |
| `displayName` | string | The representative name for the issue. |
| `name` | string | Immutable. The resource name of the issue. Format: projects/{project}/locations/{location}/issueModels/{issue_model}/issues/{issue} |
| `sampleUtterances` | `array<string>` | Output only. Resource names of the sample representative utterances that match to this issue. |
| `updateTime` | string (google-datetime) | Output only. The most recent time that this issue was updated. |

### `GoogleCloudContactcenterinsightsV1alpha1IssueAssignment` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Immutable. Display name of the assigned issue. This field is set at time of analysis and immutable since then. |
| `issue` | string | Resource name of the assigned issue. |
| `score` | number (double) | Score indicating the likelihood of the issue assignment. currently bounded on \[0,1\]. |

### `GoogleCloudContactcenterinsightsV1alpha1IssueMatchData` fields

| Field | Type | Description |
|---|---|---|
| `issueAssignment` | GoogleCloudContactcenterinsightsV1alpha1IssueAssignment | Information about the issue's assignment. |

### `GoogleCloudContactcenterinsightsV1alpha1IssueModel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this issue model was created. |
| `displayName` | string | The representative name for the issue model. |
| `inputDataConfig` | GoogleCloudContactcenterinsightsV1alpha1IssueModelInputDataConfig | Configs for the input data that used to create the issue model. |
| `issueCount` | string (int64) | Output only. Number of issues in this issue model. |
| `languageCode` | string | Language of the model. |
| `modelType` | string enum | Type of the model. Values: `MODEL_TYPE_UNSPECIFIED`, `TYPE_V1`, `TYPE_V2`. |
| `name` | string | Immutable. The resource name of the issue model. Format: projects/{project}/locations/{location}/issueModels/{issue_model} |
| `state` | string enum | Output only. State of the model. Values: `STATE_UNSPECIFIED`, `UNDEPLOYED`, `DEPLOYING`, `DEPLOYED`, `UNDEPLOYING`, `DELETING`. |
| `trainingStats` | GoogleCloudContactcenterinsightsV1alpha1IssueModelLabelStats | Output only. Immutable. The issue model's label statistics on its training data. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the issue model was updated. |

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelInputDataConfig` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter to reduce the conversations used for training the model to a specific subset. Refer to https://cloud.google.com/contact-center/insights/docs/filtering for details. |
| `medium` | string enum | Medium of conversations used in training data. This field is being deprecated. To specify the medium to be used in training a new issue model, set the `medium` field on `filter`. `filter` is a string expression, for example `medium="CHAT"`; see Notes. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |
| `trainingConversationsCount` | string (int64) | Output only. Number of conversations used in training. Output only. |

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelLabelStats` fields

| Field | Type | Description |
|---|---|---|
| `analyzedConversationsCount` | string (int64) | Number of conversations the issue model has analyzed at this point in time. |
| `issueStats` | `map<string, GoogleCloudContactcenterinsightsV1alpha1IssueModelLabelStatsIssueStats>` | Statistics on each issue. Key is the issue's resource name. |
| `unclassifiedConversationsCount` | string (int64) | Number of analyzed conversations for which no issue was applicable at this point in time. |

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelLabelStatsIssueStats` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Display name of the issue. |
| `issue` | string | Issue resource. Format: projects/{project}/locations/{location}/issueModels/{issue_model}/issues/{issue} |
| `labeledConversationsCount` | string (int64) | Number of conversations attached to the issue at this point in time. |

### `GoogleCloudContactcenterinsightsV1alpha1IssueModelResult` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | string | Issue model that generates the result. Format: projects/{project}/locations/{location}/issueModels/{issue_model} |
| `issues` | `array<GoogleCloudContactcenterinsightsV1alpha1IssueAssignment>` | All the matched issues. |

### `GoogleCloudContactcenterinsightsV1alpha1ListAllFeedbackLabelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1alpha1FeedbackLabel>` | The feedback labels that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1alpha1ListFeedbackLabelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1alpha1FeedbackLabel>` | The feedback labels that match the request. |
| `nextPageToken` | string | The next page token. |

### `GoogleCloudContactcenterinsightsV1alpha1PhraseMatchData` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the phrase matcher. |
| `phraseMatcher` | string | The unique identifier (the resource name) of the phrase matcher. |

## Notes

- Generated from the Discovery document(s) v1 of `contactcenterinsights` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/contactcenterinsights.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/contactcenterinsights.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the Discovery document: `IngestConversationsRequest.ConversationConfig.customerChannel` repeats the `agentChannel` text "contains the agent" (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). `Conversation.CallMetadata.customerChannel` is "The audio channel that contains the customer." (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto).
- Source inconsistency: `QaQuestionAnswerDimensionMetadata.answerValue` has the same description as `questionBody`, "The full body of the question." (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). The message is described as "useful for showing the answer distribution", and what `answerValue` holds is not confirmed.
- Deprecated `summarizationModel` values: the Discovery `enumDescriptions` of `BASELINE_MODEL` and `BASELINE_MODEL_V2_0` say "This model is deprecated and will be removed in the future. We recommend using `generator` instead." `generator` is the field beside `summarizationModel` in this message; the official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) shows a request that sets it.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the `parent` descriptions of `bulkDeleteFeedbackLabels` and `bulkDownloadFeedbackLabels` (location and dataset routes) read "The parent resource for new feedback labels", the same text as `bulkUploadFeedbackLabels`. These two methods act on existing labels, so the table says so.
- `IssueModelInputDataConfig.filter` is a string, so the medium is part of the filter expression: the [official topic modeling request](https://docs.cloud.google.com/gemini-enterprise-cx/insights/topic-modeling) sends `"filter": "medium=\"CHAT\""`.
- Corrected from the Discovery document: `BulkDeleteConversationsRequest.parent` says "Format: projects/{project}/locations/{location}", but the method also has a dataset route, whose `flatPath` is `v1/projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations:bulkDelete`.
- Source inconsistency: the `updateMask` description of `UpdateQaQuestionTagRequest` and of `qaQuestionTags.patch` lists "`qa_question_tag_name` - the name of the tag", but `QaQuestionTag` has `name` and `displayName` and no such field. The type is not in the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), so which field it stands for is not confirmed. The other listed path, `qaQuestionIds`, is a field of `QaQuestionTag`. No update was sent to the API, so whether the server accepts either path is not measured.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto): the `objectUri` format of `ExportIssueModelRequest.GcsDestination` and `ImportIssueModelRequest.GcsSource` lost its angle-bracket placeholders in the Discovery document (`gs:///`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto): the format of `RuntimeAnnotationUserInput.generatorName` lost its angle-bracket placeholders in the Discovery document (`projects//locations//generators/`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Inferred, not from a source for this field: `AnnotatorSelector.SummarizationConfig.generator` is not in the public proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto). Its Discovery format `projects//locations//generators/` is shown with the placeholders of `RuntimeAnnotationUserInput.generatorName`. The official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) sets this field to `projects/PROJECT_ID/locations/global/generators/generator_id`; whether a generator in another location is accepted is not confirmed.
- Source inconsistency: the Discovery description of `InitializeEncryptionSpecRequest.encryptionSpec` says "If the `kms_key_name` field is left empty, no encryption will be enforced.", but `EncryptionSpec` defines `kmsKey` (`kms_key` in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), which is marked Required and says "If empty, the resource is secured by our default encryption key". The official CMEK page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/cmek) sends `kms_key` with a key name and does not show an empty key.
- Source inconsistency: `Conversation.dialogflowIntents` and `DialogflowInteractionData.dialogflowIntentId` give the format `projects/{project}/agent/{agent}/intents/{intent}` (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), while the Dialogflow v2 Discovery document (revision 20261106, https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json) has the method path `v2/projects/{projectsId}/agent/intents/{intentsId}`. The form this API actually returns is not confirmed.
- `Entity.metadata` keys by `type`, from the `Entity.Type` comments of the [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) (the Discovery document leaves them out; `V1alpha1` and `V1main` have the same enum values but no public proto): `PHONE_NUMBER`: `number`, `national_prefix`, `area_code`, `extension`; `ADDRESS`: `street_number`, `locality`, `street_name`, `postal_code`, `country`, `broad_region`, `narrow_region`, `sublocality`; `DATE`: `year`, `month`, `day`; `NUMBER`: the metadata is the number itself; `PRICE`: `value`, `currency`. The proto marks several of these as present only if detected. They are map keys, so they keep their snake_case form.
- Corrected from the Discovery document: the `correlationTypes` description reads "is both a SEGMENT and a FULL_CONVERSATION", but the enum of this field has `FULL` and no `FULL_CONVERSATION`. The type is not in the public v1 proto, so the example is matched to the enum.
- Corrected from the Discovery document: the ID descriptions marked "digits restored" read "Valid characters are `a-z-`", which contradicts their own regular expression `^[a-z0-9-]{4,64}$`. The [v1 proto at commit `2ebce05`](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto) has `[a-z][0-9]-` (lowercase letters, digits and `-`) for `conversation_id`, `qa_question_id`, `qa_scorecard_id` and `qa_scorecard_revision_id`; `qaQuestionTagId` and the `V1alpha1` and `V1main` copies of `UploadConversationRequest` are not in that proto, so for them the correction follows the regular expression of the same description.
- Deprecated: `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsMetadata.relabel` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `request.annotator_selector.run_auto_labeling_annotator` instead." REST JSON path of the replacement: `request.annotatorSelector.runAutoLabelingAnnotator` (`request.annotator_selector.run_auto_labeling_annotator` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsRequest.relabel` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `annotator_selector.run_auto_labeling_annotator` instead." REST JSON path of the replacement: `annotatorSelector.runAutoLabelingAnnotator` (`annotator_selector.run_auto_labeling_annotator` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1alpha1ConversationParticipant.dialogflowParticipant` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `dialogflow_participant_name` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `dialogflowParticipantName` (`dialogflow_participant_name` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1alpha1ConversationQualityMetadataAgentInfo.team` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated in favor of the `teams` field."
- Deprecated: `GoogleCloudContactcenterinsightsV1alpha1GcsSource.audioUri` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `audio_uris` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `audioUris` (`audio_uris` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponse.textOutput` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudContactcenterinsightsV1alpha1IssueModelInputDataConfig.medium` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "To specify the medium to be used in training a new issue model, set the `medium` field on `filter`."
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
