---
source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1
---

# Contact Center AI Insights API message schemas (contactcenterinsights) (part 4/5)

## Signature / Usage

Message types in the `schemas` of the v1 Discovery document. Not all of them are referenced by the methods listed under `references/rest/contactcenterinsights/`: the `V1alpha1` and `V1main` copies are not, so to look up a request or response, use the full type name in the method entry.

### `GoogleCloudContactcenterinsightsV1alpha1QaAnswer`

- An answer to a QaQuestion.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerSource`

- A question may have multiple answers from varying sources, one of which becomes the "main" answer above. AnswerSource represents each individual answer.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerValue`

- Message for holding the value of a QaAnswer. QaQuestion.AnswerChoice defines the possible answer values for a question.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QaQuestionTag`

- A tag is a resource which aims to categorize a set of questions across multiple scorecards, e.g., "Customer Satisfaction","Billing", etc.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QaScorecardResult`

- The results of scoring a single conversation against a QaScorecard. Contains a collection of QaAnswers and aggregate score.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultQaTagResult`

- Tags and their corresponding results.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultScoreSource`

- A scorecard result may have multiple sets of scores from varying sources, one of which becomes the "main" answer above. A ScoreSource represents each individual set of scores.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsMetadata`

- The metadata from querying metrics.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponse`

- The response for querying metrics.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSlice`

- A slice contains a total and (if the request specified a time granularity) a time series of metric values. Each slice contains a unique combination of the cardinality of dimensions from the request. For example, if the request specifies a single ISSUE dimension and it has a cardinality of 2 (i.e. the data used to compute the metrics has 2 issues in total), the response will have 2 slices: \* Slice 1 -> dimensions=\[Issue 1\] \* Slice 2 -> dimensions=\[Issue 2\]
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPoint`

- A data point contains the metric values mapped to an interval.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointConversationMeasure`

- The measure related to conversations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointConversationMeasureQaTagScore`

- Average QA normalized score for the tag.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointDialogflowInteractionMeasure`

- The measure related to dialogflow interactions.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointPercentileResult`

- The percentile result. Currently supported percentiles are 50th, 90th, and 99th.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceTimeSeries`

- A time series of metric values.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1QueryPerformanceOverviewMetadata`

- The metadata for querying performance overview.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1QueryPerformanceOverviewResponse`

- The response for querying performance overview.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1RedactionConfig`

- DLP resources used for redaction while ingesting conversations. DLP settings are applied to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversation coming from CCAI Platform. They are not applied to conversations ingested from the `CreateConversation` endpoint or the Dialogflow / Agent Assist runtime integrations. When using Dialogflow / Agent Assist runtime integrations, redaction should be performed in Dialogflow / Agent Assist.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1RuntimeAnnotation`

- An annotation that was generated during the customer and agent interaction.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1RuntimeAnnotationUserInput`

- Explicit input used for generating the answer
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SampleConversationsMetadata`

- The metadata for an SampleConversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SampleConversationsMetadataSampleConversationsStats`

- Statistics for SampleConversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SampleConversationsRequest`

- The request to sample conversations to a dataset.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SampleConversationsResponse`

- The response to an SampleConversations operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1SampleRule`

- Message for sampling conversations.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SentimentData`

- The data for a sentiment annotation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SilenceData`

- The data for a silence annotation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1SmartComposeSuggestionData`

- Agent Assist Smart Compose suggestion data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SmartReplyData`

- Agent Assist Smart Reply data.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1SpeechConfig`

- Speech-to-Text configuration. Speech-to-Text settings are applied to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversation coming from CCAI Platform. They are not applied to conversations ingested from the `CreateConversation` endpoint.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadata`

- Metadata for testing correlation config.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadataFullConversationCorrelationStats`

- Statistics for TestCorrelationConfig operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError`

- An error that occurred during correlation for a specific conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigResponse`

- The response of testing correlation config.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigResponseDetailedCorrelationResults`

- Wrapper for detailed, step-by-step results.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1UndeployIssueModelMetadata`

- Metadata for undeploying an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1UndeployIssueModelRequest`

- The request to undeploy an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1UndeployIssueModelResponse`

- The response to undeploy an issue model.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1alpha1UpdateQaQuestionTagMetadata`

- The metadata for updating a QaQuestionTag Resource.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1UpdateQaQuestionTagRequest`

- The request for updating a QaQuestionTag.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1UploadConversationMetadata`

- The metadata for an `UploadConversation` operation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1alpha1UploadConversationRequest`

- Request to upload a conversation.
- Version: v1 (the Discovery document version; the type name carries `V1alpha1`, see Notes)

### `GoogleCloudContactcenterinsightsV1mainAnalysis`

- The analysis resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnalysisResult`

- The result of an analysis.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnalysisResultCallAnalysisMetadata`

- Call-specific metadata created during analysis.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnnotationBoundary`

- A point in a conversation that marks the start or the end of an annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelector`

- Selector of all available annotators and phrase matchers to run.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorQaConfig`

- Configuration for the QA feature.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorQaConfigScorecardList`

- Container for a list of scorecards.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorSummarizationConfig`

- Configuration for summarization.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainAnswerFeedback`

- The feedback that the customer has about a certain answer in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainArticleSuggestionData`

- Agent Assist Article Suggestion data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsMetadata`

- The metadata for a bulk analyze conversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsRequest`

- The request to analyze conversations in bulk.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsResponse`

- The response for a bulk analyze conversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteConversationsMetadata`

- The metadata for a bulk delete conversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteConversationsRequest`

- The request to delete conversations in bulk.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteConversationsResponse`

- The response for a bulk delete conversations operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteFeedbackLabelsMetadata`

- Metadata for the BulkDeleteFeedbackLabels endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteFeedbackLabelsRequest`

- Request for the BulkDeleteFeedbackLabels endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteFeedbackLabelsResponse`

- Response for the BulkDeleteFeedbackLabels endpoint.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsMetadata`

- Metadata for the BulkDownloadFeedbackLabel endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsMetadataDownloadStats`

- Statistics for BulkDownloadFeedbackLabels operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequest`

- Request for the BulkDownloadFeedbackLabel endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequestGcsDestination`

- Google Cloud Storage Object details to write the feedback labels to.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequestSheetsDestination`

- Google Sheets document details to write the feedback labels to.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsResponse`

- Response for the BulkDownloadFeedbackLabel endpoint.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainCallAnnotation`

- A piece of metadata that applies to a window of a call.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainCesEndSessionAnnotation`

- The CES end session annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainCesTurnAnnotation`

- The CES diagnostic information.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConstraintEvaluationResult`

- The result of testing a constraint expression on a pair of conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConstraintEvaluationResultRuleConstraintResult`

- The result of a single constraint rule on the pair of conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversation`

- The conversation resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationCallMetadata`

- Call-specific metadata.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationCorrelationInfo`

- Info for correlating across conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationCorrelationResult`

- The result of testing correlation config on a single conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationCorrelationResultRuleCorrelationResult`

- The result of a single correlation rule.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationDataSource`

- The conversation source, which is a combination of transcript and audio.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationDataSourceTurnLevelAudio`

- A wrapper for holding the audio for any given turn.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationLevelSentiment`

- One channel of conversation-level sentiment data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationLevelSilence`

- Conversation-level silence data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationParticipant`

- The call participant speaking for a given utterance.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationQualityMetadata`

- Conversation metadata related to quality management.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationQualityMetadataAgentInfo`

- Information about an agent involved in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationSummarizationSuggestionData`

- Conversation summarization suggestion data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscript`

- A message representing the transcript of a conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegment`

- A segment of a full transcript.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata`

- Metadata from Dialogflow relating to the current transcript segment.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPart`

- A structured component/part of a transcript segment.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartChip`

- A suggestion chip.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartCitationPart`

- A citation part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart`

- A custom payload part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartLinkPart`

- A link part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartListItem`

- An item in a list.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartListPart`

- A list part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartMediaPart`

- A media part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartProduct`

- A product in a product collection.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart`

- A product collection part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart`

- A suggestion chips part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTablePart`

- A table part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTableRow`

- A row in a table.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTextPart`

- A text part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart`

- A thought part.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentWordInfo`

- Word-level info for words in a transcript.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainCreateAnalysisOperationMetadata`

- Metadata for a create analysis operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainCreateIssueMetadata`

- Metadata for creating an issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainCreateIssueModelMetadata`

- Metadata for creating an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainCreateIssueModelRequest`

- The request to create an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainCreateIssueRequest`

- The request to create an issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDataset`

- Dataset resource represents a collection of conversations that may be bounded (Static Dataset, e.g. golden dataset for training), or unbounded (Dynamic Dataset, e.g. live traffic, or agent training traffic)
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDeleteIssueModelMetadata`

- Metadata for deleting an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDeleteIssueModelRequest`

- The request to delete an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDeleteQaQuestionTagMetadata`

- The metadata for deleting a QaQuestionTag Resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDeleteQaQuestionTagRequest`

- The request for deleting a QaQuestionTag.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDeployIssueModelMetadata`

- Metadata for deploying an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDeployIssueModelRequest`

- The request to deploy an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDeployIssueModelResponse`

- The response to deploy an issue model.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainDialogflowIntent`

- The data for a Dialogflow intent. Represents a detected intent in the conversation, e.g. MAKES_PROMISE.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDialogflowInteractionData`

- Dialogflow interaction data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDialogflowSource`

- A Dialogflow source of conversation data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimension`

- A dimension determines the grouping key for the query. In SQL terms, these would be part of both the "SELECT" and "GROUP BY" clauses.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionAgentDimensionMetadata`

- Metadata about the agent dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionClientSentimentCategoryDimensionMetadata`

- Metadata about the client sentiment category dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionConversationProfileDimensionMetadata`

- Metadata about the conversation profile dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionConversationalAgentsPlaybookDimensionMetadata`

- Metadata about the Conversational Agents playbook dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionConversationalAgentsToolDimensionMetadata`

- Metadata about the Conversational Agents tool dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionIssueDimensionMetadata`

- Metadata about the issue dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionLabelDimensionMetadata`

- Metadata about conversation labels.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionMediumDimensionMetadata`

- Metadata about the conversation medium dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionQaQuestionAnswerDimensionMetadata`

- Metadata about the QA question-answer dimension. This is useful for showing the answer distribution for questions for a given scorecard.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionQaQuestionDimensionMetadata`

- Metadata about the QA question dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainDimensionQaScorecardDimensionMetadata`

- Metadata about the QA scorecard dimension.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainEncryptionSpec`

- A customer-managed encryption key specification that can be applied to all created resources (e.g. `Conversation`).
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainEntity`

- The data for an entity annotation. Represents a phrase in the conversation that is a known entity, such as a person, an organization, or location.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainEntityMentionData`

- The data for an entity mention annotation. This represents a mention of an `Entity` in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainExportInsightsDataMetadata`

- Metadata for an export insights operation.
- Version: v1

### Shape of `GoogleCloudContactcenterinsightsV1alpha1QaAnswer`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "answerSources": "array<GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerSource>",
  "answerValue": "GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerValue",
  "conversation": "string",
  "qaQuestion": "string",
  "questionBody": "string",
  "tags": "array<string>"
}
```

### Example `GoogleCloudContactcenterinsightsV1alpha1QaAnswer` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "answerSources": [],
  "answerValue": {},
  "conversation": "",
  "qaQuestion": "",
  "questionBody": "",
  "tags": []
}
```

## Options / Props

### `GoogleCloudContactcenterinsightsV1alpha1QaAnswer` fields

| Field | Type | Description |
|---|---|---|
| `answerSources` | `array<GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerSource>` | Lists all answer sources containing one or more answer values of a specific source type, e.g., all system-generated answer sources, or all manual edit answer sources. |
| `answerValue` | GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerValue | The main answer value, incorporating any manual edits if they exist (corrected from the public proto; see Notes). How multiple answer values are returned is not confirmed; see Notes. |
| `conversation` | string | The conversation the answer applies to. |
| `qaQuestion` | string | The QaQuestion answered by this answer. |
| `questionBody` | string | Question text. E.g., "Did the agent greet the customer?" |
| `tags` | `array<string>` | User-defined list of arbitrary tags. Matches the value from QaScorecard.ScorecardQuestion.tags. Used for grouping/organization and for weighting the score of each answer. |

### `GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerSource` fields

| Field | Type | Description |
|---|---|---|
| `answerValue` | GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerValue | The answer value from this source. How multiple answer values are returned is not confirmed; see Notes. |
| `sourceType` | string enum | What created the answer. Values: `SOURCE_TYPE_UNSPECIFIED`, `SYSTEM_GENERATED`, `MANUAL_EDIT`. |

### `GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerValue` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Boolean value. |
| `key` | string | A short string used as an identifier. Matches the value used in QaQuestion.AnswerChoice.key. |
| `naValue` | boolean | A value of "Not Applicable (N/A)". Should only ever be `true`. |
| `normalizedScore` | number (double) | Output only. Normalized score of the questions. Calculated as score / `potentialScore` (`potential_score` in the description). |
| `numValue` | number (double) | Numerical value. |
| `potentialScore` | number (double) | Output only. The maximum potential score of the question. |
| `score` | number (double) | Output only. Numerical score of the answer. |
| `skipValue` | boolean | Output only. A value of "Skip". If provided, this field may only be set to `true`. If a question receives this answer, it will be excluded from any score calculations. This would mean that the question was not evaluated. |
| `strValue` | string | String value. |

### `GoogleCloudContactcenterinsightsV1alpha1QaQuestionTag` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the question tag was created. |
| `displayName` | string | Required. A user-specified display name for the tag. |
| `name` | string | Identifier. Resource name for the QaQuestionTag Format projects/{project}/locations/{location}/qaQuestionTags/{qa_question_tag} In the above format, the last segment, i.e., qa_question_tag, is a server-generated ID corresponding to the tag resource. |
| `qaQuestionIds` | `array<string>` | Optional. The list of Scorecard Question IDs that the tag applies to. Each QaQuestionId is represented as a full resource name containing the Question ID. Lastly, Since a tag may not necessarily be referenced by any Scorecard Questions, we treat this field as optional. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the question tag was updated. |

### `GoogleCloudContactcenterinsightsV1alpha1QaScorecardResult` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | ID of the agent that handled the conversation. |
| `conversation` | string | The conversation scored by this result. |
| `createTime` | string (google-datetime) | Output only. The timestamp that the revision was created. |
| `name` | string | Identifier. The name of the scorecard result. Format: projects/{project}/locations/{location}/qaScorecardResults/{qa_scorecard_result} |
| `normalizedScore` | number (double) | The normalized score, which is the score divided by the potential score. Any manual edits are included if they exist. |
| `potentialScore` | number (double) | The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation. |
| `qaAnswers` | `array<GoogleCloudContactcenterinsightsV1alpha1QaAnswer>` | Set of QaAnswers represented in the result. |
| `qaScorecardRevision` | string | The QaScorecardRevision scored by this result. |
| `qaTagResults` | `array<GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultQaTagResult>` | Collection of tags and their scores. |
| `score` | number (double) | The overall numerical score of the result, incorporating any manual edits if they exist. |
| `scoreSources` | `array<GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultScoreSource>` | List of all individual score sets. |

### `GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultQaTagResult` fields

| Field | Type | Description |
|---|---|---|
| `normalizedScore` | number (double) | The normalized score the tag applies to. |
| `potentialScore` | number (double) | The potential score the tag applies to. |
| `score` | number (double) | The score the tag applies to. |
| `tag` | string | The tag the score applies to. |

### `GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultScoreSource` fields

| Field | Type | Description |
|---|---|---|
| `normalizedScore` | number (double) | The normalized score, which is the score divided by the potential score. |
| `potentialScore` | number (double) | The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation. |
| `qaTagResults` | `array<GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultQaTagResult>` | Collection of tags and their scores. |
| `score` | number (double) | The overall numerical score of the result. |
| `sourceType` | string enum | What created the score. Values: `SOURCE_TYPE_UNSPECIFIED`, `SYSTEM_GENERATED_ONLY`, `INCLUDES_MANUAL_EDITS`. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `resultIsTruncated` | boolean | Whether the result rows were truncated because the result row size is too large to materialize. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Required. The location of the data. "projects/{project}/locations/{location}" |
| `macroAverageSlice` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSlice | The macro average slice contains aggregated averages across all selected dimensions. i.e. if group_by agent and scorecard_id is specified, this field will contain the average across all agents and all scorecards. This field is only populated if the request specifies a Dimension. |
| `slices` | `array<GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSlice>` | A slice contains a total and (if the request specified a time granularity) a time series of metric values. Each slice contains a unique combination of the cardinality of dimensions from the request. |
| `updateTime` | string (google-datetime) | The metrics last update time. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSlice` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<GoogleCloudContactcenterinsightsV1alpha1Dimension>` | A unique combination of dimensions that this slice represents. |
| `timeSeries` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceTimeSeries | A time series of metric values. This is only populated if the request specifies a time granularity other than NONE. |
| `total` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPoint | The total metric value. The interval of this data point is \[starting create time, ending create time) from the request. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPoint` fields

| Field | Type | Description |
|---|---|---|
| `conversationMeasure` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointConversationMeasure | The measure related to conversations. |
| `dialogflowInteractionMeasure` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointDialogflowInteractionMeasure | The measure related to dialogflow interactions. |
| `interval` | GoogleTypeInterval | The interval that this data point represents. \* If this is the total data point, the interval is \[starting create time, ending create time) from the request. \* If this a data point from the time series, the interval is \[time, time + time granularity from the request). |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointConversationMeasure` fields

| Field | Type | Description |
|---|---|---|
| `aaSupervisorAssignedConversationsCount` | integer (int32) | The number of conversations that were assigned to an AA human supervisor. |
| `aaSupervisorDroppedConversationsCount` | integer (int32) | The number of conversations that were dropped, i.e. escalated but not assigned to an AA human supervisor. |
| `aaSupervisorEscalatedConversationsCount` | integer (int32) | The number of conversations that were escalated to an AA human supervisor for intervention. |
| `aaSupervisorMonitoredConversationsCount` | integer (int32) | The number of conversations scanned by the AA human supervisor. |
| `aaSupervisorTransferredToHumanAgentConvCount` | integer (int32) | The number of conversations transferred to a human agent. |
| `aiCoachSuggestionAgentMessageTriggerCount` | integer (int32) | Count of agent messages that triggered an Ai Coach Suggestion. |
| `aiCoachSuggestionAgentUsageCount` | integer (int32) | Count of Ai Coach Suggestion that has been used by agents. |
| `aiCoachSuggestionAgentUsageRatio` | number (double) | Proportion of Ai Coach Suggestion that has been used by agents. |
| `aiCoachSuggestionCustomerMessageTriggerCount` | integer (int32) | Count of customer messages that triggered an Ai Coach Suggestion. |
| `aiCoachSuggestionCustomerMessageTriggerRatio` | number (double) | Proportion of customer messages that triggered an Ai Coach Suggestion. |
| `aiCoachSuggestionMessageTriggerCount` | integer (int32) | Count of end_of_utterance trigger event messages that triggered an Ai Coach Suggestion. |
| `aiCoachSuggestionMessageTriggerRatio` | number (double) | Proportion of end_of_utterance trigger event messages that triggered an Ai Coach Suggestion. |
| `averageAgentSentimentScore` | number (float) | The average agent's sentiment score. |
| `averageClientSentimentScore` | number (float) | The average client's sentiment score. |
| `averageCustomerSatisfactionRating` | number (double) | The average customer satisfaction rating. |
| `averageDuration` | string (google-duration) | The average duration. |
| `averageQaNormalizedScore` | number (double) | The average normalized QA score for a scorecard. When computing the average across a set of conversations, if a conversation has been evaluated with multiple revisions of a scorecard, only the latest revision results will be used. Will exclude 0's in average calculation. Will be only populated if the request specifies a dimension of QA_SCORECARD_ID. |
| `averageQaQuestionNormalizedScore` | number (double) | Average QA normalized score averaged for questions averaged across all revisions of the parent scorecard. Will be only populated if the request specifies a dimension of QA_QUESTION_ID. |
| `averageSilencePercentage` | number (float) | The average silence percentage. |
| `averageSummarizationSuggestionEditDistance` | number (double) | Average edit distance of the summarization suggestions. Edit distance (also called as levenshtein distance) is calculated by summing up number of insertions, deletions and substitutions required to transform the summization feedback to the original summary suggestion. |
| `averageSummarizationSuggestionNormalizedEditDistance` | number (double) | Normalized Average edit distance of the summarization suggestions. Edit distance (also called as levenshtein distance) is calculated by summing up number of insertions, deletions and substitutions required to transform the summization feedback to the original summary suggestion. Normalized edit distance is the average of (edit distance / summary length). |
| `averageTurnCount` | number (float) | The average turn count. |
| `avgConversationClientTurnSentimentEma` | number (double) | The exponential moving average of the sentiment score of client turns in the conversation. |
| `containedConversationCount` | integer (int32) | The number of conversations that were contained. |
| `containedConversationRatio` | number (double) | The percentage of conversations that were contained. |
| `conversationAiCoachSuggestionCount` | integer (int32) | Count of conversations that has Ai Coach Suggestions. |
| `conversationAiCoachSuggestionRatio` | number (double) | Proportion of conversations that has Ai Coach Suggestions. |
| `conversationCount` | integer (int32) | The conversation count. |
| `conversationSuggestedSummaryRatio` | number (double) | Proportion of conversations that had a suggested summary. |
| `conversationTotalAgentMessageCount` | integer (int32) | The agent message count. |
| `conversationTotalCustomerMessageCount` | integer (int32) | The customer message count. |
| `conversationalAgentsAverageAudioInAudioOutLatency` | number (double) | The average latency of conversational agents' audio in audio out latency per interaction. This is computed as the average of the all the interactions' audio in audio out latencies in a conversation and averaged across conversations. |
| `conversationalAgentsAverageEndToEndLatency` | number (double) | The average latency of conversational agents' latency per interaction. This is computed as the average of the all the iteractions' end to end latencies in a conversation and averaged across conversations. The e2e latency is the time between the end of the user utterance and the start of the agent utterance on the interaction level. |
| `conversationalAgentsAverageLlmCallLatency` | number (double) | The average latency of conversational agents' LLM call latency per interaction. This is computed as the average of the all the interactions LLM call latencies in a conversation and averaged across conversations. |
| `conversationalAgentsAverageTtsLatency` | number (double) | The macro average latency of conversational agents' TTS latency per interaction. This is computed as the average of the all the interactions' TTS latencies in a conversation and averaged across conversations. |
| `dialogflowAverageWebhookLatency` | number (double) | Average latency of dialogflow webhook calls. |
| `dialogflowConversationsEscalationCount` | number (double) | count of conversations that was handed off from virtual agent to human agent. |
| `dialogflowConversationsEscalationRatio` | number (double) | Proportion of conversations that was handed off from virtual agent to human agent. |
| `dialogflowInteractionsNoInputRatio` | number (double) | Proportion of dialogflow interactions that has empty input. |
| `dialogflowInteractionsNoMatchRatio` | number (double) | Proportion of dialogflow interactions that has no intent match for the input. |
| `dialogflowWebhookFailureRatio` | number (double) | Proportion of dialogflow webhook calls that failed. |
| `dialogflowWebhookTimeoutRatio` | number (double) | Proportion of dialogflow webhook calls that timed out. |
| `knowledgeAssistNegativeFeedbackRatio` | number (double) | Proportion of knowledge assist (Proactive Generative Knowledge Assist) queries that had negative feedback. |
| `knowledgeAssistPositiveFeedbackRatio` | number (double) | Proportion of knowledge assist (Proactive Generative Knowledge Assist) queries that had positive feedback. |
| `knowledgeAssistResultCount` | integer (int32) | Count of knowledge assist results (Proactive Generative Knowledge Assist) shown to the user. |
| `knowledgeAssistUriClickRatio` | number (double) | Proportion of knowledge assist (Proactive Generative Knowledge Assist) queries that had a URL clicked. |
| `knowledgeSearchAgentQuerySourceRatio` | number (double) | Proportion of knowledge search (Generative Knowledge Assist) queries made by the agent compared to the total number of knowledge search queries made. |
| `knowledgeSearchNegativeFeedbackRatio` | number (double) | Proportion of knowledge search (Generative Knowledge Assist) queries that had negative feedback. |
| `knowledgeSearchPositiveFeedbackRatio` | number (double) | Proportion of knowledge search (Generative Knowledge Assist) queries that had positive feedback. |
| `knowledgeSearchResultCount` | integer (int32) | Count of knowledge search results (Generative Knowledge Assist) shown to the user. |
| `knowledgeSearchSuggestedQuerySourceRatio` | number (double) | Proportion of knowledge search (Generative Knowledge Assist) queries suggested compared to the total number of knowledge search queries made. |
| `knowledgeSearchUriClickRatio` | number (double) | Proportion of knowledge search (Generative Knowledge Assist) queries that had a URL clicked. |
| `qaTagScores` | `array<GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointConversationMeasureQaTagScore>` | Average QA normalized score for all the tags. |
| `summarizationSuggestionEditRatio` | number (double) | Proportion of summarization suggestions that were manually edited. |
| `summarizationSuggestionResultCount` | integer (int32) | Count of summarization suggestions results. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointConversationMeasureQaTagScore` fields

| Field | Type | Description |
|---|---|---|
| `averageTagNormalizedScore` | number (double) | Average tag normalized score per tag. |
| `tag` | string | Tag name. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointDialogflowInteractionMeasure` fields

| Field | Type | Description |
|---|---|---|
| `percentileAudioInAudioOutLatency` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for audio in audio out latency in milliseconds per dialogflow interaction level. |
| `percentileEndToEndLatency` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for end to end chat latency in milliseconds per dialogflow interaction level. |
| `percentileLlmCallLatency` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for LLM latency in milliseconds per dialogflow interaction level. |
| `percentileToolUseLatency` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for tool use latency in milliseconds per dialogflow interaction level. |
| `percentileTtsLatency` | GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for TTS latency in milliseconds per dialogflow interaction level. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPointPercentileResult` fields

| Field | Type | Description |
|---|---|---|
| `p50` | number (double) | The 50th percentile value. |
| `p90` | number (double) | The 90th percentile value. |
| `p99` | number (double) | The 99th percentile value. |

### `GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `dataPoints` | `array<GoogleCloudContactcenterinsightsV1alpha1QueryMetricsResponseSliceDataPoint>` | The data points that make up the time series . |

### `GoogleCloudContactcenterinsightsV1alpha1QueryPerformanceOverviewResponse` fields

| Field | Type | Description |
|---|---|---|
| `summaryText` | string | The summary text of the performance. |

### `GoogleCloudContactcenterinsightsV1alpha1RedactionConfig` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplate` | string | The fully-qualified DLP deidentify template resource name. Format: `projects/{project}/deidentifyTemplates/{template}` |
| `inspectTemplate` | string | The fully-qualified DLP inspect template resource name. Format: `projects/{project}/locations/{location}/inspectTemplates/{template}` |

### `GoogleCloudContactcenterinsightsV1alpha1RuntimeAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationId` | string | The unique identifier of the annotation. Format: projects/{project}/locations/{location}/conversationDatasets/{dataset}/conversationDataItems/{data_item}/conversationAnnotations/{annotation} |
| `answerFeedback` | GoogleCloudContactcenterinsightsV1alpha1AnswerFeedback | The feedback that the customer has about the answer in `data`. |
| `articleSuggestion` | GoogleCloudContactcenterinsightsV1alpha1ArticleSuggestionData | Agent Assist Article Suggestion data. |
| `cesEndSessionAnnotation` | GoogleCloudContactcenterinsightsV1alpha1CesEndSessionAnnotation | The CES end session annotation. |
| `cesTurnAnnotation` | GoogleCloudContactcenterinsightsV1alpha1CesTurnAnnotation | The CES turn annotation. |
| `conversationSummarizationSuggestion` | GoogleCloudContactcenterinsightsV1alpha1ConversationSummarizationSuggestionData | Conversation summarization suggestion data. |
| `createTime` | string (google-datetime) | The time at which this annotation was created. |
| `dialogflowInteraction` | GoogleCloudContactcenterinsightsV1alpha1DialogflowInteractionData | Dialogflow interaction data. |
| `endBoundary` | GoogleCloudContactcenterinsightsV1alpha1AnnotationBoundary | The boundary in the conversation where the annotation ends, inclusive. |
| `faqAnswer` | GoogleCloudContactcenterinsightsV1alpha1FaqAnswerData | Agent Assist FAQ answer data. |
| `smartComposeSuggestion` | GoogleCloudContactcenterinsightsV1alpha1SmartComposeSuggestionData | Agent Assist Smart Compose suggestion data. |
| `smartReply` | GoogleCloudContactcenterinsightsV1alpha1SmartReplyData | Agent Assist Smart Reply data. |
| `startBoundary` | GoogleCloudContactcenterinsightsV1alpha1AnnotationBoundary | The boundary in the conversation where the annotation starts, inclusive. |
| `userInput` | GoogleCloudContactcenterinsightsV1alpha1RuntimeAnnotationUserInput | Explicit input used for generating the answer |

### `GoogleCloudContactcenterinsightsV1alpha1RuntimeAnnotationUserInput` fields

| Field | Type | Description |
|---|---|---|
| `generatorName` | string | The resource name of associated generator. Format: `projects/<Project ID>/locations/<Location ID>/generators/<Generator ID>` |
| `query` | string | Query text. Article Search uses this to store the input query used to generate the search results. |
| `querySource` | string enum | Query source for the answer. Values: `QUERY_SOURCE_UNSPECIFIED`, `AGENT_QUERY`, `SUGGESTED_QUERY`. |

### `GoogleCloudContactcenterinsightsV1alpha1SampleConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during sample conversations operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1SampleConversationsRequest | Output only. The original request for sample conversations to dataset. |
| `sampleConversationsStats` | GoogleCloudContactcenterinsightsV1alpha1SampleConversationsMetadataSampleConversationsStats | Output only. Statistics for SampleConversations operation. |

### `GoogleCloudContactcenterinsightsV1alpha1SampleConversationsMetadataSampleConversationsStats` fields

| Field | Type | Description |
|---|---|---|
| `failedSampleCount` | integer (int32) | Output only. The number of objects which were unable to be sampled due to errors. The errors are populated in the `partialErrors` of `SampleConversationsMetadata` (`partial_errors` in the description) field. |
| `successfulSampleCount` | integer (int32) | Output only. The number of new conversations added during this sample operation. |

### `GoogleCloudContactcenterinsightsV1alpha1SampleConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `destinationDataset` | GoogleCloudContactcenterinsightsV1alpha1Dataset | The dataset resource to copy the sampled conversations to. |
| `parent` | string | Required. The parent resource of the dataset. |
| `sampleRule` | GoogleCloudContactcenterinsightsV1alpha1SampleRule | Optional. The sample rule used for sampling conversations. |

### `GoogleCloudContactcenterinsightsV1alpha1SampleRule` fields

| Field | Type | Description |
|---|---|---|
| `conversationFilter` | string | To specify the filter for the conversions that should apply this sample rule. An empty filter means this sample rule applies to all conversations. |
| `dimension` | string | Optional. Group by dimension to sample the conversation. If no dimension is provided, the sampling will be applied to the project level. Current supported dimensions is 'quality_metadata.agent_info.agent_id'. |
| `samplePercentage` | number (double) | Percentage of conversations that we should sample based on the dimension between \[0, 100\]. |
| `sampleRow` | string (int64) | Number of the conversations that we should sample based on the dimension. |

### `GoogleCloudContactcenterinsightsV1alpha1SentimentData` fields

| Field | Type | Description |
|---|---|---|
| `magnitude` | number (float) | A non-negative number from 0 to infinity which represents the absolute magnitude of sentiment regardless of score. |
| `score` | number (float) | The sentiment score between -1.0 (negative) and 1.0 (positive). |

### `GoogleCloudContactcenterinsightsV1alpha1SmartComposeSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (double) | The system's confidence score that this suggestion is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Smart Compose suggestion and the document from which it originates. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `suggestion` | string | The content of the suggestion. |

### `GoogleCloudContactcenterinsightsV1alpha1SmartReplyData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (double) | The system's confidence score that this reply is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Smart Reply and the document from which it originates. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `reply` | string | The content of the reply. |

### `GoogleCloudContactcenterinsightsV1alpha1SpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableWordTimeOffsets` | boolean | Whether to disable word time offsets. If true, the `enable_word_time_offsets` field in the recognition config will be set to false. |
| `speechRecognizer` | string | The fully-qualified Speech Recognizer resource name. Format: `projects/{project}/locations/{location}/recognizers/{recognizer}` (corrected; see Notes) |

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `dataset` | string | The dataset used for sampling conversations. |
| `stats` | GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadataFullConversationCorrelationStats | The statistics for the operation. |

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadataFullConversationCorrelationStats` fields

| Field | Type | Description |
|---|---|---|
| `conversationCorrelationErrors` | `array<GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError>` | A list of errors that occurred during correlation, one for each conversation that failed. |
| `correlatedConversationsCount` | integer (int32) | The number of conversations correlated. |
| `failedConversationsCount` | integer (int32) | The number of conversations that failed correlation. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during test correlation config operation that might cause the operation output to be incomplete. |
| `sampledConversationsCount` | integer (int32) | The number of conversations sampled. |

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | string | The conversation resource name that had an error during correlation. |
| `status` | GoogleRpcStatus | The error status. |

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `detailedResults` | GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigResponseDetailedCorrelationResults | Results for the DETAILED_SYNC execution mode. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during test correlation config operation that might cause the operation output to be incomplete. |

### `GoogleCloudContactcenterinsightsV1alpha1TestCorrelationConfigResponseDetailedCorrelationResults` fields

| Field | Type | Description |
|---|---|---|
| `constraintResults` | `array<GoogleCloudContactcenterinsightsV1alpha1ConstraintEvaluationResult>` | A list of constraint evaluation results for each pair of conversations. |
| `joinKeyResults` | `array<GoogleCloudContactcenterinsightsV1alpha1ConversationCorrelationResult>` | A list of join key correlation results for each conversation tested. |

### `GoogleCloudContactcenterinsightsV1alpha1UndeployIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1UndeployIssueModelRequest | The original request for undeployment. |

### `GoogleCloudContactcenterinsightsV1alpha1UndeployIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The issue model to undeploy. |

### `GoogleCloudContactcenterinsightsV1alpha1UpdateQaQuestionTagMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1UpdateQaQuestionTagRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1alpha1UpdateQaQuestionTagRequest` fields

| Field | Type | Description |
|---|---|---|
| `qaQuestionTag` | GoogleCloudContactcenterinsightsV1alpha1QaQuestionTag | Required. The QaQuestionTag to update. |
| `updateMask` | string (google-fieldmask) | Optional. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: `qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes. |

### `GoogleCloudContactcenterinsightsV1alpha1UploadConversationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `analysisOperation` | string | Output only. The operation name for a successfully created analysis operation, if any. |
| `appliedRedactionConfig` | GoogleCloudContactcenterinsightsV1alpha1RedactionConfig | Output only. The redaction config applied to the uploaded conversation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1alpha1UploadConversationRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1alpha1UploadConversationRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | GoogleCloudContactcenterinsightsV1alpha1Conversation | Required. The conversation resource to create. |
| `conversationId` | string | Optional. A unique ID for the new conversation. This ID will become the final component of the conversation's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes) |
| `parent` | string | Required. The parent resource of the conversation. |
| `redactionConfig` | GoogleCloudContactcenterinsightsV1alpha1RedactionConfig | Optional. DLP settings for transcript redaction. Will default to the config specified in Settings. |
| `speechConfig` | GoogleCloudContactcenterinsightsV1alpha1SpeechConfig | Optional. Speech-to-Text configuration. Will default to the config specified in Settings. |

### `GoogleCloudContactcenterinsightsV1mainAnalysis` fields

| Field | Type | Description |
|---|---|---|
| `analysisResult` | GoogleCloudContactcenterinsightsV1mainAnalysisResult | Output only. The result of the analysis, which is populated when the analysis finishes. |
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1mainAnnotatorSelector | To select the annotators to run and the phrase matchers to use (if any). If not specified, all annotators will be run. |
| `createTime` | string (google-datetime) | Output only. The time at which the analysis was created, which occurs when the long-running operation completes. |
| `name` | string | Immutable. The resource name of the analysis. Format: projects/{project}/locations/{location}/conversations/{conversation}/analyses/{analysis} |
| `requestTime` | string (google-datetime) | Output only. The time at which the analysis was requested. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |

### `GoogleCloudContactcenterinsightsV1mainAnalysisResult` fields

| Field | Type | Description |
|---|---|---|
| `callAnalysisMetadata` | GoogleCloudContactcenterinsightsV1mainAnalysisResultCallAnalysisMetadata | Call-specific metadata created by the analysis. |
| `endTime` | string (google-datetime) | The time at which the analysis ended. |

### `GoogleCloudContactcenterinsightsV1mainAnalysisResultCallAnalysisMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GoogleCloudContactcenterinsightsV1mainCallAnnotation>` | A list of call annotations that apply to this call. |
| `entities` | `map<string, GoogleCloudContactcenterinsightsV1mainEntity>` | All the entities in the call. |
| `intents` | `map<string, GoogleCloudContactcenterinsightsV1mainIntent>` | All the matched intents in the call. |
| `issueModelResult` | GoogleCloudContactcenterinsightsV1mainIssueModelResult | Overall conversation-level issue modeling result. |
| `phraseMatchers` | `map<string, GoogleCloudContactcenterinsightsV1mainPhraseMatchData>` | All the matched phrase matchers in the call. |
| `qaScorecardResults` | `array<GoogleCloudContactcenterinsightsV1mainQaScorecardResult>` | Results of scoring QaScorecards. |
| `sentiments` | `array<GoogleCloudContactcenterinsightsV1mainConversationLevelSentiment>` | Overall conversation-level sentiment for each channel of the call. |
| `silence` | GoogleCloudContactcenterinsightsV1mainConversationLevelSilence | Overall conversation-level silence during the call. |

### `GoogleCloudContactcenterinsightsV1mainAnnotationBoundary` fields

| Field | Type | Description |
|---|---|---|
| `transcriptIndex` | integer (int32) | The index in the sequence of transcribed pieces of the conversation where the boundary is located. This index starts at zero. |
| `wordIndex` | integer (int32) | The word index of this boundary with respect to the first word in the transcript piece. This index starts at zero. |

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelector` fields

| Field | Type | Description |
|---|---|---|
| `issueModels` | `array<string>` | The issue model to run. If not provided, the most recently deployed topic model will be used. The provided issue model will only be used for inference if the issue model is deployed and if `runIssueModelAnnotator` (`run_issue_model_annotator` in the description) is set to true. If more than one issue model is provided, only the first provided issue model will be used for inference. |
| `phraseMatchers` | `array<string>` | The list of phrase matchers to run. If not provided, all active phrase matchers will be used. If inactive phrase matchers are provided, they will not be used. Phrase matchers will be run only if `runPhraseMatcherAnnotator` (`run_phrase_matcher_annotator` in the description) is set to true. Format: projects/{project}/locations/{location}/phraseMatchers/{phrase_matcher} |
| `qaConfig` | GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorQaConfig | Configuration for the QA annotator. |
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
| `summarizationConfig` | GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorSummarizationConfig | Configuration for the summarization annotator. |

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorQaConfig` fields

| Field | Type | Description |
|---|---|---|
| `scorecardList` | GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorQaConfigScorecardList | A manual list of scorecards to score. |

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorQaConfigScorecardList` fields

| Field | Type | Description |
|---|---|---|
| `qaScorecardRevisions` | `array<string>` | List of QaScorecardRevisions. |

### `GoogleCloudContactcenterinsightsV1mainAnnotatorSelectorSummarizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `conversationProfile` | string | Resource name of the Dialogflow conversation profile. Format: projects/{project}/locations/{location}/conversationProfiles/{conversation_profile} |
| `generator` | string | The resource name of the existing created generator. Format: `projects/<Project ID>/locations/<Location ID>/generators/<Generator ID>` (placeholders inferred; the official example uses `global`; see Notes). |
| `summarizationModel` | string enum | Default summarization model to be used. Values: `SUMMARIZATION_MODEL_UNSPECIFIED`, `BASELINE_MODEL` (deprecated; use `generator`, see Notes), `BASELINE_MODEL_V2_0` (deprecated; use `generator`, see Notes). |

### `GoogleCloudContactcenterinsightsV1mainAnswerFeedback` fields

| Field | Type | Description |
|---|---|---|
| `clicked` | boolean | Indicates whether an answer or item was clicked by the human agent. |
| `correctnessLevel` | string enum | The correctness level of an answer. Values: `CORRECTNESS_LEVEL_UNSPECIFIED`, `NOT_CORRECT`, `PARTIALLY_CORRECT`, `FULLY_CORRECT`. |
| `displayed` | boolean | Indicates whether an answer or item was displayed to the human agent in the agent desktop UI. |

### `GoogleCloudContactcenterinsightsV1mainArticleSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (float) | The system's confidence score that this article is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Article Suggestion and the document that it originates from. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `source` | string | The knowledge document that this answer was extracted from. Format: projects/{project}/knowledgeBases/{knowledge_base}/documents/{document} |
| `title` | string | Article title. |
| `uri` | string | Article URI. |

### `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedAnalysesCount` | integer (int32) | The number of requested analyses that have completed successfully so far. |
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `failedAnalysesCount` | integer (int32) | The number of requested analyses that have failed so far. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during bulk analyze operation that might cause the operation output to be incomplete. |
| `relabel` | boolean | Output only. Deprecated: Use `request.annotator_selector.run_auto_labeling_annotator` instead. If true, the labeling rules will be re-evaluated for the conversations. REST JSON path of the replacement: `request.annotatorSelector.runAutoLabelingAnnotator` (`request.annotator_selector.run_auto_labeling_annotator` in the description). |
| `request` | GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsRequest | The original request for bulk analyze. |
| `totalRequestedAnalysesCount` | integer (int32) | Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysisPercentage` (`analysis_percentage` in the description) in the request. |

### `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `analysisPercentage` | number (float) | Required. Percentage of selected conversation to analyze, between \[0, 100\]. |
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1mainAnnotatorSelector | To select the annotators to run and the phrase matchers to use (if any). If not specified, all annotators will be run. |
| `filter` | string | Required. Filter used to select the subset of conversations to analyze. |
| `parent` | string | Required. The parent resource to create analyses in. |
| `relabel` | boolean | Optional. Deprecated: Use `annotator_selector.run_auto_labeling_annotator` instead. If true, the labeling rules will be re-evaluated for the conversations. REST JSON path of the replacement: `annotatorSelector.runAutoLabelingAnnotator` (`annotator_selector.run_auto_labeling_annotator` in the description). |

### `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `failedAnalysisCount` | integer (int32) | Count of failed analyses. |
| `successfulAnalysisCount` | integer (int32) | Count of successful analyses. |

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during bulk delete conversations operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1mainBulkDeleteConversationsRequest | The original request for bulk delete. |

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Filter used to select the subset of conversations to delete. |
| `force` | boolean | If set to true, all of this conversation's analyses will also be deleted. Otherwise, the request will only succeed if the conversation has no analyses. |
| `maxDeleteCount` | integer (int32) | Maximum number of conversations to delete. |
| `parent` | string | Required. The parent resource to delete conversations from. Format follows the method route: `projects/{project}/locations/{location}` for `locations.conversations.bulkDelete`, `projects/{project}/locations/{location}/datasets/{dataset}` for `locations.datasets.conversations.bulkDelete` (corrected; see Notes and the method tables in references/rest/contactcenterinsights). |

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteFeedbackLabelsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during deletion operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1mainBulkDeleteFeedbackLabelsRequest | Output only. The original request for delete. |

### `GoogleCloudContactcenterinsightsV1mainBulkDeleteFeedbackLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `parent` | string | Required. The parent resource of the existing feedback labels to delete (corrected; see Notes). Its format follows the method route (location or dataset). |

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `downloadStats` | GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsMetadataDownloadStats | Output only. Statistics for BulkDownloadFeedbackLabels operation. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during ingest operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequest | Output only. The original request for download. |

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsMetadataDownloadStats` fields

| Field | Type | Description |
|---|---|---|
| `fileNames` | `array<string>` | Output only. Full name of the files written to Cloud storage. |
| `processedObjectCount` | integer (int32) | The number of objects processed during the download operation. |
| `successfulDownloadCount` | integer (int32) | The number of new feedback labels downloaded during this operation. Different from "processed" because some labels might not be downloaded because an error. |
| `totalFilesWritten` | integer (int32) | Total number of files written to the provided Cloud Storage bucket. |

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversationFilter` | string | Optional. Filter parent conversations to download feedback labels for. When specified, the feedback labels will be downloaded for the conversations that match the filter. If `templateQaScorecardId` (`template_qa_scorecard_id` in the description) is set, all the conversations that match the filter will be paired with the questions under the scorecard for labeling. |
| `feedbackLabelType` | string enum | Optional. The type of feedback labels that will be downloaded. Values: `FEEDBACK_LABEL_TYPE_UNSPECIFIED`, `QUALITY_AI`, `TOPIC_MODELING`, `AGENT_ASSIST_SUMMARY`. |
| `filter` | string | Optional. A filter to reduce results to a specific subset. Supports disjunctions (OR) and conjunctions (AND). Supported fields: \* `issue_model_id` \* `qa_question_id` \* `qa_scorecard_id` \* `min_create_time` \* `max_create_time` \* `min_update_time` \* `max_update_time` \* `feedback_label_type`: QUALITY_AI, TOPIC_MODELING |
| `gcsDestination` | GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequestGcsDestination | A cloud storage bucket destination. |
| `maxDownloadCount` | integer (int32) | Optional. Limits the maximum number of feedback labels that will be downloaded. The first `N` feedback labels will be downloaded. |
| `parent` | string | Required. The parent resource of the existing feedback labels to download (corrected; see Notes). Its format follows the method route (location or dataset). |
| `sheetsDestination` | GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequestSheetsDestination | A sheets document destination. |
| `templateQaScorecardId` | `array<string>` | Optional. If set, a template for labeling conversations and scorecard questions will be created from the `conversationFilter` (`conversation_filter` in the description) and the questions under the scorecard(s). The feedback label `filter` will be ignored. |

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequestGcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `addWhitespace` | boolean | Optional. Add whitespace to the JSON file. Makes easier to read, but increases file size. Only applicable for JSON format. |
| `alwaysPrintEmptyFields` | boolean | Optional. Always print fields with no presence. This is useful for printing fields that are not set, like implicit 0 value or empty lists/maps. Only applicable for JSON format. |
| `format` | string enum | Required. File format in which the labels will be exported. Values: `FORMAT_UNSPECIFIED`, `CSV`, `JSON`. |
| `objectUri` | string | Required. The Google Cloud Storage URI to write the feedback labels to. The file name will be used as a prefix for the files written to the bucket if the output needs to be split across multiple files, otherwise it will be used as is. The file extension will be appended to the file name based on the format selected. E.g. `gs://bucket_name/object_uri_prefix` |
| `recordsPerFileCount` | string (int64) | Optional. The number of records per file. Applicable for either format. |

### `GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequestSheetsDestination` fields

| Field | Type | Description |
|---|---|---|
| `sheetTitle` | string | Optional. The title of the new sheet to write the feedback labels to. |
| `spreadsheetUri` | string | Required. The Google Sheets document to write the feedback labels to. Retrieved from Google Sheets URI. E.g. `https://docs.google.com/spreadsheets/d/1234567890` The spreadsheet must be shared with the Insights P4SA. The spreadsheet ID written to will be returned as `downloadStats.fileNames` (`file_names` in the description) in the BulkDownloadFeedbackLabelsMetadata. |

### `GoogleCloudContactcenterinsightsV1mainCallAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationEndBoundary` | GoogleCloudContactcenterinsightsV1mainAnnotationBoundary | The boundary in the conversation where the annotation ends, inclusive. |
| `annotationStartBoundary` | GoogleCloudContactcenterinsightsV1mainAnnotationBoundary | The boundary in the conversation where the annotation starts, inclusive. |
| `channelTag` | integer (int32) | The channel of the audio where the annotation occurs. For single-channel audio, this field is not populated. |
| `entityMentionData` | GoogleCloudContactcenterinsightsV1mainEntityMentionData | Data specifying an entity mention. |
| `holdData` | GoogleCloudContactcenterinsightsV1mainHoldData | Data specifying a hold. |
| `intentMatchData` | GoogleCloudContactcenterinsightsV1mainIntentMatchData | Data specifying an intent match. |
| `interruptionData` | GoogleCloudContactcenterinsightsV1mainInterruptionData | Data specifying an interruption. |
| `issueMatchData` | GoogleCloudContactcenterinsightsV1mainIssueMatchData | Data specifying an issue match. |
| `phraseMatchData` | GoogleCloudContactcenterinsightsV1mainPhraseMatchData | Data specifying a phrase match. |
| `sentimentData` | GoogleCloudContactcenterinsightsV1mainSentimentData | Data specifying sentiment. |
| `silenceData` | GoogleCloudContactcenterinsightsV1mainSilenceData | Data specifying silence. |

### `GoogleCloudContactcenterinsightsV1mainCesEndSessionAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `endSession` | GoogleCloudCesV1mainEndSession | End session signal from CES. |

### `GoogleCloudContactcenterinsightsV1mainCesTurnAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `messages` | `array<GoogleCloudCesV1mainMessage>` | The messages in the turn. |
| `rootSpan` | GoogleCloudCesV1mainSpan | The root span of the action processing. |

### `GoogleCloudContactcenterinsightsV1mainConstraintEvaluationResult` fields

| Field | Type | Description |
|---|---|---|
| `conversationA` | string | The first conversation resource name. |
| `conversationB` | string | The second conversation resource name. |
| `ruleConstraintResults` | `array<GoogleCloudContactcenterinsightsV1mainConstraintEvaluationResultRuleConstraintResult>` | The results for each applicable constraint rule. |

### `GoogleCloudContactcenterinsightsV1mainConstraintEvaluationResultRuleConstraintResult` fields

| Field | Type | Description |
|---|---|---|
| `constraintMet` | boolean | Whether the constraint expression evaluated to true for (A, B) or (B, A). |
| `error` | GoogleRpcStatus | The error status if the constraint expression failed to evaluate. |
| `ruleId` | string | The rule ID. |

### `GoogleCloudContactcenterinsightsV1mainConversation` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | An opaque, user-specified string representing the human agent who handled the conversation. |
| `callMetadata` | GoogleCloudContactcenterinsightsV1mainConversationCallMetadata | Call-specific metadata. |
| `correlationInfo` | GoogleCloudContactcenterinsightsV1mainConversationCorrelationInfo | Output only. Info for correlating across conversations. |
| `createTime` | string (google-datetime) | Output only. The time at which the conversation was created. |
| `dataSource` | GoogleCloudContactcenterinsightsV1mainConversationDataSource | The source of the audio and transcription for the conversation. |
| `dialogflowIntents` | `map<string, GoogleCloudContactcenterinsightsV1mainDialogflowIntent>` | Output only. All the matched Dialogflow intents in the call. The key corresponds to a Dialogflow intent; its format differs between sources and the returned form is not confirmed, see Notes. |
| `duration` | string (google-duration) | Output only. The duration of the conversation. |
| `expireTime` | string (google-datetime) | The time at which this conversation should expire. After this time, the conversation data and any associated analyses will be deleted. |
| `labels` | `map<string, string>` | A map for the user to specify any custom fields. A maximum of 100 labels per conversation is allowed, with a maximum of 256 characters per entry. |
| `languageCode` | string | A user-specified language code for the conversation. |
| `latestAnalysis` | GoogleCloudContactcenterinsightsV1mainAnalysis | Output only. The conversation's latest analysis, if one exists. |
| `latestSummary` | GoogleCloudContactcenterinsightsV1mainConversationSummarizationSuggestionData | Output only. Latest summary of the conversation. |
| `medium` | string enum | Immutable. The conversation medium. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |
| `metadataJson` | string | Optional. JSON metadata encoded as a string. This field is primarily used by Insights integrations with various telephony systems and must be in one of Insight's supported formats. |
| `name` | string | Immutable. The resource name of the conversation. Format: projects/{project}/locations/{location}/conversations/{conversation} |
| `obfuscatedUserId` | string | Obfuscated user ID which the customer sent to us. |
| `qualityMetadata` | GoogleCloudContactcenterinsightsV1mainConversationQualityMetadata | Conversation metadata related to quality management. |
| `runtimeAnnotations` | `array<GoogleCloudContactcenterinsightsV1mainRuntimeAnnotation>` | Output only. The annotations that were generated during the customer and agent interaction. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `startTime` | string (google-datetime) | The time at which the conversation started. |
| `transcript` | GoogleCloudContactcenterinsightsV1mainConversationTranscript | Output only. The conversation transcript. |
| `ttl` | string (google-duration) | Input only. The TTL for this resource. If specified, then this TTL will be used to calculate the expire time. |
| `turnCount` | integer (int32) | Output only. The number of turns in the conversation. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the conversation was updated. |

### `GoogleCloudContactcenterinsightsV1mainConversationCallMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentChannel` | integer (int32) | The audio channel that contains the agent. |
| `customerChannel` | integer (int32) | The audio channel that contains the customer. |

### `GoogleCloudContactcenterinsightsV1mainConversationCorrelationInfo` fields

| Field | Type | Description |
|---|---|---|
| `correlationTypes` | `array<string enum>` | Output only. The correlation types of this conversation. A single conversation can have multiple correlation types. For example a conversation that only has a single segment has both `SEGMENT` and `FULL` (corrected; see Notes). Values: `CORRELATION_TYPE_UNSPECIFIED`, `SEGMENT`, `PARTIAL`, `FULL`, `SYNTHETIC`. |
| `fullConversationCorrelationId` | string | Output only. The full conversation correlation id this conversation is a segment of. |
| `mergedFullConversationCorrelationId` | string | Output only. The full conversation correlation id this conversation is a merged conversation of. |

### `GoogleCloudContactcenterinsightsV1mainConversationCorrelationResult` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | string | The conversation resource name. |
| `ruleResults` | `array<GoogleCloudContactcenterinsightsV1mainConversationCorrelationResultRuleCorrelationResult>` | The results for each correlation rule. |

### `GoogleCloudContactcenterinsightsV1mainConversationCorrelationResultRuleCorrelationResult` fields

| Field | Type | Description |
|---|---|---|
| `correlationId` | string | The correlation ID generated by the join key expression. |
| `error` | GoogleRpcStatus | The error status if the join key expression failed to evaluate. |
| `ruleId` | string | The rule ID. |

### `GoogleCloudContactcenterinsightsV1mainConversationDataSource` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowSource` | GoogleCloudContactcenterinsightsV1mainDialogflowSource | The source when the conversation comes from Dialogflow. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1mainGcsSource | A Cloud Storage location specification for the audio and transcript. |
| `metadataUri` | string | Cloud Storage URI that points to a file that contains the conversation metadata. |
| `turnLevelAudios` | `array<GoogleCloudContactcenterinsightsV1mainConversationDataSourceTurnLevelAudio>` | Cloud Storage URIs that points to files that contain the conversation audio for each turn. Assume the order of the URIs is the same as the order of the transcript turns. |

### `GoogleCloudContactcenterinsightsV1mainConversationDataSourceTurnLevelAudio` fields

| Field | Type | Description |
|---|---|---|
| `audioDuration` | string (google-duration) | The duration of the audio. |
| `audioGcsUri` | string | The Cloud Storage URI of the audio for any given turn. |

### `GoogleCloudContactcenterinsightsV1mainConversationLevelSentiment` fields

| Field | Type | Description |
|---|---|---|
| `channelTag` | integer (int32) | The channel of the audio that the data applies to. |
| `sentimentData` | GoogleCloudContactcenterinsightsV1mainSentimentData | Data specifying sentiment. |

### `GoogleCloudContactcenterinsightsV1mainConversationLevelSilence` fields

| Field | Type | Description |
|---|---|---|
| `silenceDuration` | string (google-duration) | Amount of time calculated to be in silence. |
| `silencePercentage` | number (float) | Percentage of the total conversation spent in silence. |

### `GoogleCloudContactcenterinsightsV1mainConversationParticipant` fields

| Field | Type | Description |
|---|---|---|
| `dialogflowParticipant` | string | Deprecated. Use `dialogflow_participant_name` instead. The name of the Dialogflow participant. Format: projects/{project}/locations/{location}/conversations/{conversation}/participants/{participant} REST JSON field name of the replacement (a separate field with its own type; see its row): `dialogflowParticipantName` (`dialogflow_participant_name` in the description). |
| `dialogflowParticipantName` | string | The name of the participant provided by Dialogflow. Format: projects/{project}/locations/{location}/conversations/{conversation}/participants/{participant} |
| `obfuscatedExternalUserId` | string | Obfuscated user ID from Dialogflow. |
| `role` | string enum | The role of the participant. Values: `ROLE_UNSPECIFIED`, `HUMAN_AGENT`, `AUTOMATED_AGENT`, `END_USER`, `ANY_AGENT`. |
| `userId` | string | A user-specified ID representing the participant. |

### `GoogleCloudContactcenterinsightsV1mainConversationQualityMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentInfo` | `array<GoogleCloudContactcenterinsightsV1mainConversationQualityMetadataAgentInfo>` | Information about agents involved in the call. |
| `customerSatisfactionRating` | integer (int32) | An arbitrary integer value indicating the customer's satisfaction rating. |
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1mainFeedbackLabel>` | Input only. The feedback labels associated with the conversation. |
| `menuPath` | string | An arbitrary string value specifying the menu path the customer took. |
| `waitDuration` | string (google-duration) | The amount of time the customer waited to connect with an agent. |

### `GoogleCloudContactcenterinsightsV1mainConversationQualityMetadataAgentInfo` fields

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

### `GoogleCloudContactcenterinsightsV1mainConversationSummarizationSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `answerRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `confidence` | number (float) | The confidence score of the summarization. |
| `conversationModel` | string | The name of the model that generates this summary. Format: projects/{project}/locations/{location}/conversationModels/{conversation_model} |
| `generatorId` | string | Agent Assist generator ID. |
| `metadata` | `map<string, string>` | A map that contains metadata about the summarization and the document from which it originates. |
| `text` | string | The summarization content that is concatenated into one string. |
| `textSections` | `map<string, string>` | The summarization content that is divided into sections. The key is the section's name and the value is the section's content. There is no specific format for the key or value. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscript` fields

| Field | Type | Description |
|---|---|---|
| `transcriptSegments` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegment>` | A list of sequential transcript segments that comprise the conversation. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegment` fields

| Field | Type | Description |
|---|---|---|
| `channelTag` | integer (int32) | For conversations derived from multi-channel audio, this is the channel number corresponding to the audio from that channel. For audioChannelCount = N, its output values can range from '1' to 'N'. A channel tag of 0 indicates that the audio is mono. |
| `confidence` | number (float) | A confidence estimate between 0.0 and 1.0 of the fidelity of this segment. A default value of 0.0 indicates that the value is unset. |
| `dialogflowSegmentMetadata` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata | CCAI metadata relating to the current transcript segment. |
| `languageCode` | string | The language code of this segment as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". |
| `messageTime` | string (google-datetime) | The time that the message occurred, if provided. |
| `parts` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPart>` | Optional. The structured parts that make up this transcript segment. |
| `segmentParticipant` | GoogleCloudContactcenterinsightsV1mainConversationParticipant | The participant of this segment. |
| `sentiment` | GoogleCloudContactcenterinsightsV1mainSentimentData | The sentiment for this transcript segment. |
| `text` | string | The text of this segment. |
| `turnLevelAudio` | GoogleCloudContactcenterinsightsV1mainConversationDataSourceTurnLevelAudio | Turn level audio for this transcript segment. |
| `words` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentWordInfo>` | A list of the word-specific information for each word in the segment. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentDialogflowSegmentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `smartReplyAllowlistCovered` | boolean | Whether the transcript segment was covered under the configured smart reply allowlist in Agent Assist. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPart` fields

| Field | Type | Description |
|---|---|---|
| `citation` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartCitationPart | Optional. Citation or reference to grounding material. |
| `customPayload` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart | Optional. Generic custom structured payload. |
| `image` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartMediaPart | Optional. Image media. |
| `link` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartLinkPart | Optional. Web link or URL. |
| `list` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartListPart | Optional. Ordered or unordered list. |
| `productCollection` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart | Optional. Product collection or carousel. |
| `suggestionChips` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart | Optional. Suggestion chips or interactive buttons. |
| `table` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTablePart | Optional. Tabular data. |
| `text` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTextPart | Optional. Plain text content. |
| `thought` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart | Optional. Model thought or internal reasoning. |
| `video` | GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartMediaPart | Optional. Video media. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartChip` fields

| Field | Type | Description |
|---|---|---|
| `actionUri` | string | Optional. Optional action or destination URI triggered by the chip. |
| `text` | string | Optional. The chip label or text. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartCitationPart` fields

| Field | Type | Description |
|---|---|---|
| `snippet` | string | Optional. Snippet of the cited text. |
| `sourceTitle` | string | Optional. The cited source title. |
| `sourceUri` | string | Optional. The cited source URI. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartCustomPayloadPart` fields

| Field | Type | Description |
|---|---|---|
| `payload` | `map<string, any>` | Optional. Arbitrary structured payload. |
| `payloadType` | string | Optional. Type identifier for the payload. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartLinkPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. Anchor or display text. |
| `uri` | string | Optional. Target URI. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartListItem` fields

| Field | Type | Description |
|---|---|---|
| `subItems` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartListItem>` | Optional. Nested sub-items. |
| `text` | string | Optional. The text of the list item. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartListPart` fields

| Field | Type | Description |
|---|---|---|
| `items` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartListItem>` | Optional. List items. |
| `listType` | string enum | Optional. The type of list. Values: `LIST_TYPE_UNSPECIFIED`, `UNORDERED`, `ORDERED_NUMBER`, `ORDERED_ALPHA`. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartMediaPart` fields

| Field | Type | Description |
|---|---|---|
| `alternativeText` | string | Optional. Alternative text description. |
| `uri` | string | Optional. URI or URL to the media. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartProduct` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Product description. |
| `displayName` | string | Optional. Product display name. |
| `id` | string | Optional. Product ID. |
| `imageUris` | `array<string>` | Optional. Product image URLs. |
| `price` | GoogleTypeMoney | Optional. Product price. |
| `uri` | string | Optional. Product URL or deep link. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartProductCollectionPart` fields

| Field | Type | Description |
|---|---|---|
| `products` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartProduct>` | Optional. List of products. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartSuggestionChipsPart` fields

| Field | Type | Description |
|---|---|---|
| `chips` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartChip>` | Optional. List of suggestion chips. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTablePart` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `array<string>` | Optional. Table column headers. |
| `rows` | `array<GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTableRow>` | Optional. Table rows. |
| `title` | string | Optional. Optional title for the table. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTableRow` fields

| Field | Type | Description |
|---|---|---|
| `cells` | `array<string>` | Optional. The cell values in the row. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartTextPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. The text content. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentTranscriptPartThoughtPart` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | Optional. The thought or reasoning text. |

### `GoogleCloudContactcenterinsightsV1mainConversationTranscriptTranscriptSegmentWordInfo` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | A confidence estimate between 0.0 and 1.0 of the fidelity of this word. A default value of 0.0 indicates that the value is unset. |
| `endOffset` | string (google-duration) | Time offset of the end of this word relative to the beginning of the total conversation. |
| `startOffset` | string (google-duration) | Time offset of the start of this word relative to the beginning of the total conversation. |
| `word` | string | The word itself. Includes punctuation marks that surround the word. |

### `GoogleCloudContactcenterinsightsV1mainCreateAnalysisOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1mainAnnotatorSelector | Output only. The annotator selector used for the analysis (if any). |
| `conversation` | string | Output only. The Conversation that this Analysis Operation belongs to. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |

### `GoogleCloudContactcenterinsightsV1mainCreateIssueMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainCreateIssueRequest | The original request for creation. |

### `GoogleCloudContactcenterinsightsV1mainCreateIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainCreateIssueModelRequest | The original request for creation. |

### `GoogleCloudContactcenterinsightsV1mainCreateIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | GoogleCloudContactcenterinsightsV1mainIssueModel | Required. The issue model to create. |
| `parent` | string | Required. The parent resource of the issue model. |

### `GoogleCloudContactcenterinsightsV1mainCreateIssueRequest` fields

| Field | Type | Description |
|---|---|---|
| `issue` | GoogleCloudContactcenterinsightsV1mainIssue | Required. The values for the new issue. |
| `parent` | string | Required. The parent resource of the issue. |

### `GoogleCloudContactcenterinsightsV1mainDataset` fields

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

### `GoogleCloudContactcenterinsightsV1mainDeleteIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainDeleteIssueModelRequest | The original request for deletion. |

### `GoogleCloudContactcenterinsightsV1mainDeleteIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the issue model to delete. |

### `GoogleCloudContactcenterinsightsV1mainDeleteQaQuestionTagMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainDeleteQaQuestionTagRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1mainDeleteQaQuestionTagRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The name of the QaQuestionTag to delete. |

### `GoogleCloudContactcenterinsightsV1mainDeployIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainDeployIssueModelRequest | The original request for deployment. |

### `GoogleCloudContactcenterinsightsV1mainDeployIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The issue model to deploy. |

### `GoogleCloudContactcenterinsightsV1mainDialogflowIntent` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the intent. |

### `GoogleCloudContactcenterinsightsV1mainDialogflowInteractionData` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence of the match ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `dialogflowIntentId` | string | The Dialogflow intent resource path. Its format differs between sources and the returned form is not confirmed; see Notes. |

### `GoogleCloudContactcenterinsightsV1mainDialogflowSource` fields

| Field | Type | Description |
|---|---|---|
| `audioUri` | string | Cloud Storage URI that points to a file that contains the conversation audio. |
| `dialogflowConversation` | string | Output only. The name of the Dialogflow conversation that this conversation resource is derived from. Format: projects/{project}/locations/{location}/conversations/{conversation} |

### `GoogleCloudContactcenterinsightsV1mainDimension` fields

| Field | Type | Description |
|---|---|---|
| `agentDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionAgentDimensionMetadata | Output only. Metadata about the agent dimension. |
| `clientSentimentCategoryDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionClientSentimentCategoryDimensionMetadata | Output only. Metadata about the client sentiment category dimension. |
| `conversationProfileDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionConversationProfileDimensionMetadata | Output only. Metadata about the conversation profile dimension. |
| `conversationalAgentsPlaybookDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionConversationalAgentsPlaybookDimensionMetadata | Output only. Metadata about the Conversational Agents playbook dimension. |
| `conversationalAgentsToolDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionConversationalAgentsToolDimensionMetadata | Output only. Metadata about the Conversational Agents tool dimension. |
| `dimensionKey` | string enum | The key of the dimension. Values: `DIMENSION_KEY_UNSPECIFIED`, `ISSUE`, `ISSUE_NAME`, `AGENT`, `AGENT_TEAM`, `QA_QUESTION_ID`, `QA_QUESTION_ANSWER_VALUE`, `QA_SCORECARD_ID`, `CONVERSATION_PROFILE_ID`, `MEDIUM`, `CONVERSATIONAL_AGENTS_PLAYBOOK_ID`, `CONVERSATIONAL_AGENTS_PLAYBOOK_NAME`, `CONVERSATIONAL_AGENTS_TOOL_ID`, `CONVERSATIONAL_AGENTS_TOOL_NAME`, `CLIENT_SENTIMENT_CATEGORY`, `AGENT_VERSION_ID`, `AGENT_DEPLOYMENT_ID`, `AGENT_ASSIST_SUPERVISOR_ID`, `LABEL_KEY`, `LABEL_VALUE`, `LABEL_KEY_AND_VALUE`, `LAST_TRANSFER_SUB_AGENT_NAME`. |
| `issueDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionIssueDimensionMetadata | Output only. Metadata about the issue dimension. |
| `labelDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionLabelDimensionMetadata | Output only. Metadata about conversation labels. |
| `mediumDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionMediumDimensionMetadata | Output only. Metadata about the conversation medium dimension. |
| `qaQuestionAnswerDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionQaQuestionAnswerDimensionMetadata | Output only. Metadata about the QA question-answer dimension. |
| `qaQuestionDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionQaQuestionDimensionMetadata | Output only. Metadata about the QA question dimension. |
| `qaScorecardDimensionMetadata` | GoogleCloudContactcenterinsightsV1mainDimensionQaScorecardDimensionMetadata | Output only. Metadata about the QA scorecard dimension. |

### `GoogleCloudContactcenterinsightsV1mainDimensionAgentDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentDeploymentDisplayName` | string | Optional. The agent's deployment display name. Only applicable to automated agents. This will be populated for AGENT_DEPLOYMENT_ID dimensions. |
| `agentDeploymentId` | string | Optional. The agent's deployment ID. Only applicable to automated agents. This will be populated for AGENT and AGENT_DEPLOYMENT_ID dimensions. |
| `agentDisplayName` | string | Optional. The agent's name This will be populated for AGENT, AGENT_TEAM, AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentId` | string | Optional. A user-specified string representing the agent. This will be populated for AGENT, AGENT_TEAM, AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentTeam` | string | Optional. A user-specified string representing the agent's team. |
| `agentVersionDisplayName` | string | Optional. The agent's version display name. Only applicable to automated agents. This will be populated for AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |
| `agentVersionId` | string | Optional. The agent's version ID. Only applicable to automated agents. This will be populated for AGENT_VERSION_ID, and AGENT_DEPLOYMENT_ID dimensions. |

### `GoogleCloudContactcenterinsightsV1mainDimensionClientSentimentCategoryDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `sentimentCategory` | string | Optional. The client sentiment category. |

### `GoogleCloudContactcenterinsightsV1mainDimensionConversationProfileDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `conversationProfileId` | string | Optional. The conversation profile ID. |

### `GoogleCloudContactcenterinsightsV1mainDimensionConversationalAgentsPlaybookDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `playbookDisplayName` | string | Optional. The dialogflow playbook display name. |
| `playbookId` | string | Optional. The dialogflow playbook ID. |

### `GoogleCloudContactcenterinsightsV1mainDimensionConversationalAgentsToolDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `toolDisplayName` | string | Optional. The dialogflow tool display name. |
| `toolId` | string | Optional. The dialogflow tool ID. |

### `GoogleCloudContactcenterinsightsV1mainDimensionIssueDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `issueDisplayName` | string | The issue display name. |
| `issueId` | string | The issue ID. |
| `issueModelId` | string | The parent issue model ID. |

### `GoogleCloudContactcenterinsightsV1mainDimensionLabelDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `labelKey` | string | Optional. The label key. |
| `labelValue` | string | Optional. The label value. |

### `GoogleCloudContactcenterinsightsV1mainDimensionMediumDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `medium` | string | Optional. The conversation medium. Currently supports : PHONE_CALL, CHAT. |

### `GoogleCloudContactcenterinsightsV1mainDimensionQaQuestionAnswerDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `answerValue` | string | Optional. What this field holds is not confirmed: its Discovery description repeats `questionBody`; see Notes. |
| `qaQuestionId` | string | Optional. The QA question ID. |
| `qaScorecardId` | string | Optional. The QA scorecard ID. |
| `questionBody` | string | Optional. The full body of the question. |

### `GoogleCloudContactcenterinsightsV1mainDimensionQaQuestionDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `qaQuestionId` | string | Optional. The QA question ID. |
| `qaScorecardId` | string | Optional. The QA scorecard ID. |
| `questionBody` | string | Optional. The full body of the question. |

### `GoogleCloudContactcenterinsightsV1mainDimensionQaScorecardDimensionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `qaScorecardId` | string | Optional. The QA scorecard ID. |

### `GoogleCloudContactcenterinsightsV1mainEncryptionSpec` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. The name of customer-managed encryption key that is used to secure a resource and its sub-resources. If empty, the resource is secured by our default encryption key. Only the key in the same location as this resource is allowed to be used for encryption. Format: `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{key}` |
| `name` | string | Immutable. The resource name of the encryption key specification resource. Format: projects/{project}/locations/{location}/encryptionSpec |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |

### `GoogleCloudContactcenterinsightsV1mainEntity` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The representative name for the entity. |
| `metadata` | `map<string, string>` | Metadata associated with the entity. For most entity types, the metadata is a Wikipedia URL (`wikipedia_url`) and Knowledge Graph MID (`mid`), if they are available. For the metadata associated with other entity types, see the per-type keys in Notes (this Discovery document does not include the table). |
| `salience` | number (float) | The salience score associated with the entity in the \[0, 1.0\] range. The salience score for an entity provides information about the importance or centrality of that entity to the entire document text. Scores closer to 0 are less salient, while scores closer to 1.0 are highly salient. |
| `sentiment` | GoogleCloudContactcenterinsightsV1mainSentimentData | The aggregate sentiment expressed for this entity in the conversation. |
| `type` | string enum | The entity type. Values: `TYPE_UNSPECIFIED`, `PERSON`, `LOCATION`, `ORGANIZATION`, `EVENT`, `WORK_OF_ART`, `CONSUMER_GOOD`, `OTHER`, `PHONE_NUMBER`, `ADDRESS`, `DATE`, `NUMBER`, `PRICE`. |

### `GoogleCloudContactcenterinsightsV1mainEntityMentionData` fields

| Field | Type | Description |
|---|---|---|
| `entityUniqueId` | string | The key of this entity in conversation entities. Can be used to retrieve the exact `Entity` this mention is attached to. |
| `sentiment` | GoogleCloudContactcenterinsightsV1mainSentimentData | Sentiment expressed for this mention of the entity. |
| `type` | string enum | The type of the entity mention. Values: `MENTION_TYPE_UNSPECIFIED`, `PROPER`, `COMMON`. |

### `GoogleCloudContactcenterinsightsV1mainExportInsightsDataMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedExportCount` | integer (int32) | The number of conversations that were exported successfully. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `failedExportCount` | integer (int32) | The number of conversations that failed to be exported. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during export operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequest | The original request for export. |

## Notes

- Generated from the Discovery document(s) v1 of `contactcenterinsights` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/contactcenterinsights.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/contactcenterinsights.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Source inconsistency: `QaQuestionAnswerDimensionMetadata.answerValue` has the same description as `questionBody`, "The full body of the question." (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). The message is described as "useful for showing the answer distribution", and what `answerValue` holds is not confirmed.
- Deprecated `summarizationModel` values: the Discovery `enumDescriptions` of `BASELINE_MODEL` and `BASELINE_MODEL_V2_0` say "This model is deprecated and will be removed in the future. We recommend using `generator` instead." `generator` is the field beside `summarizationModel` in this message; the official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) shows a request that sets it.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the Discovery document: the `parent` descriptions of `bulkDeleteFeedbackLabels` and `bulkDownloadFeedbackLabels` (location and dataset routes) read "The parent resource for new feedback labels", the same text as `bulkUploadFeedbackLabels`. These two methods act on existing labels, so the table says so.
- Corrected from the Discovery document: `BulkDeleteConversationsRequest.parent` says "Format: projects/{project}/locations/{location}", but the method also has a dataset route, whose `flatPath` is `v1/projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations:bulkDelete`.
- Corrected from the Discovery document: `QaAnswer.answerValue` reads "The answer value from this source.", the text of `QaAnswerAnswerSource.answerValue`. The [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) says "The main answer value, incorporating any manual edits if they exist." `V1alpha1` and `V1main` have the same fields but no public proto.
- Source inconsistency: the `updateMask` description of `UpdateQaQuestionTagRequest` and of `qaQuestionTags.patch` lists "`qa_question_tag_name` - the name of the tag", but `QaQuestionTag` has `name` and `displayName` and no such field. The type is not in the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), so which field it stands for is not confirmed. The other listed path, `qaQuestionIds`, is a field of `QaQuestionTag`. No update was sent to the API, so whether the server accepts either path is not measured.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto): the format of `RuntimeAnnotationUserInput.generatorName` lost its angle-bracket placeholders in the Discovery document (`projects//locations//generators/`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Inferred, not from a source for this field: `AnnotatorSelector.SummarizationConfig.generator` is not in the public proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto). Its Discovery format `projects//locations//generators/` is shown with the placeholders of `RuntimeAnnotationUserInput.generatorName`. The official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) sets this field to `projects/PROJECT_ID/locations/global/generators/generator_id`; whether a generator in another location is accepted is not confirmed.
- Source inconsistency: the `answerValue` descriptions of `QaAnswer` and `QaAnswerAnswerSource` say "This field is populated by default, unless the question has a selection strategy configured to return multiple answer values, in which case `answer_values` will be populated instead.", but no type in the Discovery document defines `answerValues` and the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) have no `answer_values`. The REST JSON key, type and parent object for multiple values are not confirmed.
- Corrected from the Discovery document: `SpeechConfig.speechRecognizer` gives the format `projects/{project_id}/locations/{location}/recognizer/{recognizer}` (singular `recognizer`). The Speech-to-Text v2 proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/speech/v2/cloud_speech.proto) gives `Recognizer.name` as `projects/{project}/locations/{location}/recognizers/{recognizer}`, and the resource pattern in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto is the same.
- Source inconsistency: `Conversation.dialogflowIntents` and `DialogflowInteractionData.dialogflowIntentId` give the format `projects/{project}/agent/{agent}/intents/{intent}` (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), while the Dialogflow v2 Discovery document (revision 20261106, https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json) has the method path `v2/projects/{projectsId}/agent/intents/{intentsId}`. The form this API actually returns is not confirmed.
- `Entity.metadata` keys by `type`, from the `Entity.Type` comments of the [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) (the Discovery document leaves them out; `V1alpha1` and `V1main` have the same enum values but no public proto): `PHONE_NUMBER`: `number`, `national_prefix`, `area_code`, `extension`; `ADDRESS`: `street_number`, `locality`, `street_name`, `postal_code`, `country`, `broad_region`, `narrow_region`, `sublocality`; `DATE`: `year`, `month`, `day`; `NUMBER`: the metadata is the number itself; `PRICE`: `value`, `currency`. The proto marks several of these as present only if detected. They are map keys, so they keep their snake_case form.
- Corrected from the Discovery document: the `correlationTypes` description reads "is both a SEGMENT and a FULL_CONVERSATION", but the enum of this field has `FULL` and no `FULL_CONVERSATION`. The type is not in the public v1 proto, so the example is matched to the enum.
- Corrected from the Discovery document: the ID descriptions marked "digits restored" read "Valid characters are `a-z-`", which contradicts their own regular expression `^[a-z0-9-]{4,64}$`. The [v1 proto at commit `2ebce05`](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto) has `[a-z][0-9]-` (lowercase letters, digits and `-`) for `conversation_id`, `qa_question_id`, `qa_scorecard_id` and `qa_scorecard_revision_id`; `qaQuestionTagId` and the `V1alpha1` and `V1main` copies of `UploadConversationRequest` are not in that proto, so for them the correction follows the regular expression of the same description.
- Deprecated: `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsMetadata.relabel` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `request.annotator_selector.run_auto_labeling_annotator` instead." REST JSON path of the replacement: `request.annotatorSelector.runAutoLabelingAnnotator` (`request.annotator_selector.run_auto_labeling_annotator` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsRequest.relabel` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `annotator_selector.run_auto_labeling_annotator` instead." REST JSON path of the replacement: `annotatorSelector.runAutoLabelingAnnotator` (`annotator_selector.run_auto_labeling_annotator` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1mainConversationParticipant.dialogflowParticipant` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use `dialogflow_participant_name` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `dialogflowParticipantName` (`dialogflow_participant_name` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1mainConversationQualityMetadataAgentInfo.team` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Deprecated in favor of the `teams` field."
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
