---
source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1
---

# Contact Center AI Insights API message schemas (contactcenterinsights) (part 2/5)

## Signature / Usage

Message types in the `schemas` of the v1 Discovery document. Not all of them are referenced by the methods listed under `references/rest/contactcenterinsights/`: the `V1alpha1` and `V1main` copies are not, so to look up a request or response, use the full type name in the method entry.

### `GoogleCloudContactcenterinsightsV1FaqAnswerData`

- Agent Assist frequently-asked-question answer data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1FeedbackLabel`

- Represents a conversation, resource, and label provided by the user. Can take the form of a string label or a QaAnswer label. QaAnswer labels are used for Quality AI example conversations. String labels are used for Topic Modeling. AgentAssistSummary labels are used for Agent Assist Summarization.
- Version: v1

### `GoogleCloudContactcenterinsightsV1FinalizeAssessmentRequest`

- The message to finalize an assessment. Finalizing makes an assessment and its notes immutable.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1GcsSource`

- A Cloud Storage source of conversation data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerateConversationSignedAudioResponse`

- The response from a GenerateConversationSignedAudio request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscript`

- The conversation transcript for the chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessage`

- The message in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessage`

- A message from the system in response to the user. This message can also be a message from the user as historical context for multiturn conversations with the system.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessageTextOutput`

- A text output message from the system.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessages`

- A wrapper for system messages per turn.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageUserMessage`

- The user message.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsights`

- Request that use natural language query to generate the chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartCheckpoint`

- The current chart checkpoint state.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversation`

- The conversation used to generate the chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessage`

- The message in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageSystemMessage`

- A message from the system in response to the user. This message can also be a message from the user as historical context for multiturn conversations with the system.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageSystemMessageTextOutput`

- A text output message from the system.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageUserMessage`

- The user message.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsMetadata`

- The metadata for generative insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsRequest`

- The request for generative insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsResponse`

- The response for generative insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponse`

- Wrapper for storing the generative response for a chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponseTextOutput`

- Wrapper for text output.
- Version: v1

### `GoogleCloudContactcenterinsightsV1HoldData`

- The data for a hold annotation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1ImportIssueModelMetadata`

- Metadata used for import issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ImportIssueModelRequest`

- Request to import an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ImportIssueModelRequestGcsSource`

- Google Cloud Storage Object URI to get the issue model file from.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ImportIssueModelResponse`

- Response from import issue model
- Version: v1

### `GoogleCloudContactcenterinsightsV1IngestConversationsMetadata`

- The metadata for an IngestConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IngestConversationsMetadataIngestConversationsStats`

- Statistics for IngestConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequest`

- The request to ingest conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequestConversationConfig`

- Configuration that applies to all conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequestGcsSource`

- Configuration for Cloud Storage bucket sources.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequestTranscriptObjectConfig`

- Configuration for processing transcript objects.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IngestConversationsResponse`

- The response to an IngestConversations operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1InitializeEncryptionSpecMetadata`

- Metadata for initializing a location-level encryption specification.
- Version: v1

### `GoogleCloudContactcenterinsightsV1InitializeEncryptionSpecRequest`

- The request to initialize a location-level encryption specification.
- Version: v1

### `GoogleCloudContactcenterinsightsV1InitializeEncryptionSpecResponse`

- The response to initialize a location-level encryption specification.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1Intent`

- The data for an intent. Represents a detected intent in the conversation, for example MAKES_PROMISE.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IntentMatchData`

- The data for an intent match. Represents an intent match for a text segment in the conversation. A text segment can be part of a sentence, a complete sentence, or an utterance with multiple sentences.
- Version: v1

### `GoogleCloudContactcenterinsightsV1InterruptionData`

- The data for an interruption annotation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1Issue`

- The issue resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IssueAssignment`

- Information about the issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IssueMatchData`

- The data for an issue match annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IssueModel`

- The issue model resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IssueModelInputDataConfig`

- Configs for the input data used to create the issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IssueModelLabelStats`

- Aggregated statistics about an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IssueModelLabelStatsIssueStats`

- Aggregated statistics about an issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1IssueModelResult`

- Issue Modeling result on a conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAllFeedbackLabelsResponse`

- The response for listing all feedback labels.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAnalysesResponse`

- The response to list analyses.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAnalysisRulesResponse`

- The response of listing views.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAssessmentRulesResponse`

- The response of listing assessment rules.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAssessmentsResponse`

- The response of listing assessments.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAuthorizedViewSetsResponse`

- The response from a ListAuthorizedViewSet request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAuthorizedViewsResponse`

- The response from a ListAuthorizedViews request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListAutoLabelingRulesResponse`

- The response message for listing auto labeling rules.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListConversationsResponse`

- The response of listing conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListDashboardsResponse`

- The response of listing dashboards.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListDatasetsResponse`

- The response to list datasets.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse`

- The response for listing feedback labels.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListIssueModelsResponse`

- The response of listing issue models.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListIssuesResponse`

- The response of listing issues.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListNotesResponse`

- The response of listing notes.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListPhraseMatchersResponse`

- The response of listing phrase matchers.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListQaQuestionTagsResponse`

- The response from a ListQaQuestionTags request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListQaQuestionsResponse`

- The response from a ListQaQuestions request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListQaScorecardRevisionsResponse`

- The response from a ListQaScorecardRevisions request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListQaScorecardsResponse`

- The response from a ListQaScorecards request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ListViewsResponse`

- The response of listing views.
- Version: v1

### `GoogleCloudContactcenterinsightsV1MetricDefinition`

- A definition for a metric to be calculated during analysis.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Note`

- The conversation assessment note resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1NoteAssessmentNote`

- A note about the entire parent assessment.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1NoteConversationTurnNote`

- A note about a conversation turn.
- Version: v1

### `GoogleCloudContactcenterinsightsV1NoteQaQuestionNote`

- A note about a QA question.
- Version: v1

### `GoogleCloudContactcenterinsightsV1PhraseMatchData`

- The data for a matched phrase matcher. Represents information identifying a phrase matcher for a given match.
- Version: v1

### `GoogleCloudContactcenterinsightsV1PhraseMatchRule`

- The data for a phrase match rule.
- Version: v1

### `GoogleCloudContactcenterinsightsV1PhraseMatchRuleConfig`

- Configuration information of a phrase match rule.
- Version: v1

### `GoogleCloudContactcenterinsightsV1PhraseMatchRuleGroup`

- A message representing a rule in the phrase matcher.
- Version: v1

### `GoogleCloudContactcenterinsightsV1PhraseMatcher`

- The phrase matcher resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1PublishAssessmentRequest`

- The message to publish an assessment. Draft and appealed assessments can be published. Publishing simply changes the state of the assessment to published, allowing the console and authorized views to filter on the state.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1QaAnswer`

- An answer to a QaQuestion.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaAnswerAnswerSource`

- A question may have multiple answers from varying sources, one of which becomes the "main" answer above. AnswerSource represents each individual answer.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaAnswerAnswerValue`

- Message for holding the value of a QaAnswer. QaQuestion.AnswerChoice defines the possible answer values for a question.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaQuestion`

- A single question to be scored by the Insights QA feature.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaQuestionAnswerChoice`

- Message representing a possible answer to the question.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaQuestionMetrics`

- A wrapper representing metrics calculated against a test-set on a LLM that was fine tuned for this question.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaQuestionPredefinedQuestionConfig`

- Configuration for a predefined question. This field will only be set if the Question Type is predefined.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaQuestionQaQuestionDataOptions`

- Options for configuring the data used to generate the QA question.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaQuestionTag`

- A tag is a resource which aims to categorize a set of questions across multiple scorecards, e.g., "Customer Satisfaction","Billing", etc.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaQuestionTuningMetadata`

- Metadata about the tuning operation for the question. Will only be set if a scorecard containing this question has been tuned.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaScorecard`

- A QaScorecard represents a collection of questions to be scored during analysis.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaScorecardResult`

- The results of scoring a single conversation against a QaScorecard. Contains a collection of QaAnswers and aggregate score.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaScorecardResultQaTagResult`

- Tags and their corresponding results.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaScorecardResultScoreSource`

- A scorecard result may have multiple sets of scores from varying sources, one of which becomes the "main" answer above. A ScoreSource represents each individual set of scores.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QaScorecardRevision`

- A revision of a QaScorecard. Modifying published scorecard fields would invalidate existing scorecard results — the questions may have changed, or the score weighting will make existing scores impossible to understand. So changes must create a new revision, rather than modifying the existing resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryInterval`

- A time window for querying conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetrics`

- Request data that use the existing QueryMetrics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsMetadata`

- The metadata from querying metrics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsRequest`

- The request for querying metrics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponse`

- The response for querying metrics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSlice`

- A slice contains a total and (if the request specified a time granularity) a time series of metric values. Each slice contains a unique combination of the cardinality of dimensions from the request. For example, if the request specifies a single ISSUE dimension and it has a cardinality of 2 (i.e. the data used to compute the metrics has 2 issues in total), the response will have 2 slices: \* Slice 1 -> dimensions=\[Issue 1\] \* Slice 2 -> dimensions=\[Issue 2\]
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPoint`

- A data point contains the metric values mapped to an interval.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointConversationMeasure`

- The measure related to conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointConversationMeasureQaTagScore`

- Average QA normalized score for the tag.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointDialogflowInteractionMeasure`

- The measure related to dialogflow interactions.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointPercentileResult`

- The percentile result. Currently supported percentiles are 50th, 90th, and 99th.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceTimeSeries`

- A time series of metric values.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewMetadata`

- The metadata for querying performance overview.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewRequest`

- The request for summarizing performance according to different metrics for conversations over a specified time window.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewRequestAgentSource`

- The entity whose performance is being queried is a single agent.
- Version: v1

### `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewResponse`

- The response for querying performance overview.
- Version: v1

### `GoogleCloudContactcenterinsightsV1RedactionConfig`

- DLP resources used for redaction while ingesting conversations. DLP settings are applied to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversation coming from CCAI Platform. They are not applied to conversations ingested from the `CreateConversation` endpoint or the Dialogflow / Agent Assist runtime integrations. When using Dialogflow / Agent Assist runtime integrations, redaction should be performed in Dialogflow / Agent Assist.
- Version: v1

### `GoogleCloudContactcenterinsightsV1RedirectAction`

- The redirect action to be taken when the chart is clicked.
- Version: v1

### `GoogleCloudContactcenterinsightsV1RegexMatchConfig`

- Regex match configuration.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1RuntimeAnnotation`

- An annotation that was generated during the customer and agent interaction.
- Version: v1

### `GoogleCloudContactcenterinsightsV1RuntimeAnnotationUserInput`

- Explicit input used for generating the answer
- Version: v1

### `GoogleCloudContactcenterinsightsV1SampleConversationsMetadata`

- The metadata for an SampleConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SampleConversationsMetadataSampleConversationsStats`

- Statistics for SampleConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SampleConversationsRequest`

- The request to sample conversations to a dataset.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SampleConversationsResponse`

- The response to an SampleConversations operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1SampleRule`

- Message for sampling conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1ScheduleInfo`

- Message for schedule info.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`

- The response from a ListAuthorizedViews request.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SentimentData`

- The data for a sentiment annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1Settings`

- The CCAI Insights project wide settings. Use these settings to configure the behavior of Insights. View these settings with `getsettings` (https://cloud.google.com/contact-center/insights/docs/reference/rest/v1/projects.locations/getSettings) and change the settings with `updateSettings` (https://cloud.google.com/contact-center/insights/docs/reference/rest/v1/projects.locations/updateSettings).
- Version: v1

### `GoogleCloudContactcenterinsightsV1SettingsAnalysisConfig`

- Default configuration when creating Analyses in Insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SettingsDiagnosticMetricConfig`

- Configuration for diagnostic metrics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SignedAudioUris`

- Signed audio URIs for a conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SilenceData`

- The data for a silence annotation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1SmartComposeSuggestionData`

- Agent Assist Smart Compose suggestion data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SmartReplyData`

- Agent Assist Smart Reply data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1SpeechConfig`

- Speech-to-Text configuration. Speech-to-Text settings are applied to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversation coming from CCAI Platform. They are not applied to conversations ingested from the `CreateConversation` endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestAutoLabelingRuleRequest`

- The request message for testing auto labeling rules.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestAutoLabelingRuleResponse`

- The response message for testing auto labeling rules.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadata`

- Metadata for testing correlation config.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadataFullConversationCorrelationStats`

- Statistics for TestCorrelationConfig operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError`

- An error that occurred during correlation for a specific conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigRequest`

- The request to test correlation config.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigRequestConversations`

- Wrapper for a list of conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigResponse`

- The response of testing correlation config.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigResponseDetailedCorrelationResults`

- Wrapper for detailed, step-by-step results.
- Version: v1

### `GoogleCloudContactcenterinsightsV1TuneQaScorecardRevisionRequest`

- Request for TuneQaScorecardRevision endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1UndeployIssueModelMetadata`

- Metadata for undeploying an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1UndeployIssueModelRequest`

- The request to undeploy an issue model.
- Version: v1

### Shape of `GoogleCloudContactcenterinsightsV1FaqAnswerData`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "answer": "string",
  "confidenceScore": "number (float)",
  "metadata": "map<string, string>",
  "queryRecord": "string",
  "question": "string",
  "source": "string"
}
```

### Example `GoogleCloudContactcenterinsightsV1FaqAnswerData` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "answer": "",
  "confidenceScore": 0,
  "metadata": {},
  "queryRecord": "",
  "question": "",
  "source": ""
}
```

## Options / Props

### `GoogleCloudContactcenterinsightsV1FaqAnswerData` fields

| Field | Type | Description |
|---|---|---|
| `answer` | string | The piece of text from the `source` knowledge base document. |
| `confidenceScore` | number (float) | The system's confidence score that this answer is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the FAQ answer and the document that it originates from. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `question` | string | The corresponding FAQ question. |
| `source` | string | The knowledge document that this answer was extracted from. Format: projects/{project}/knowledgeBases/{knowledge_base}/documents/{document}. |

### `GoogleCloudContactcenterinsightsV1FeedbackLabel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time of the label. |
| `label` | string | String label used for Topic Modeling. |
| `labeledResource` | string | Name of the resource to be labeled. Supported resources are: \* `projects/{project}/locations/{location}/qaScorecards/{scorecard}/revisions/{revision}/qaQuestions/{question}` \* `projects/{project}/locations/{location}/issueModels/{issue_model}` \* `projects/{project}/locations/{location}/generators/{generator_id}` |
| `name` | string | Immutable. Resource name of the FeedbackLabel. Format: projects/{project}/locations/{location}/conversations/{conversation}/feedbackLabels/{feedback_label} |
| `qaAnswerLabel` | GoogleCloudContactcenterinsightsV1QaAnswerAnswerValue | QaAnswer label used for Quality AI example conversations. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. Update time of the label. |

### `GoogleCloudContactcenterinsightsV1GcsSource` fields

| Field | Type | Description |
|---|---|---|
| `audioUri` | string | Immutable. Deprecated: Use `audio_uris` instead. Cloud Storage URI that points to a file that contains the conversation audio. REST JSON field name of the replacement (a separate field with its own type; see its row): `audioUris` (`audio_uris` in the description). |
| `audioUris` | `array<string>` | Immutable. Cloud Storage URIs that point to files that contain the conversation audio. Supports both single audio files and multi-leg session recordings (e.g., call transfers, rolling recording buffers). |
| `transcriptUri` | string | Immutable. Cloud Storage URI that points to a file that contains the conversation transcript. |

### `GoogleCloudContactcenterinsightsV1GenerateConversationSignedAudioResponse` fields

| Field | Type | Description |
|---|---|---|
| `signedAudioUris` | GoogleCloudContactcenterinsightsV1SignedAudioUris | The signed uris for the audio. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscript` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | The conversation id of the chart. |
| `createTime` | string (google-datetime) | Output only. The create time of the conversation. |
| `messages` | `array<GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessage>` | Ordered list of messages, including user inputs and system responses. |
| `updateTime` | string (google-datetime) | Output only. The update time of the conversation. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessage` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. For user messages, this is the time at which the system received the message. For system messages, this is the time at which the system generated the message. |
| `messageId` | string | The message id of the message. |
| `systemMessageWrapper` | GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessages | A wrapper for system messages per turn. |
| `userMessage` | GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageUserMessage | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessage` fields

| Field | Type | Description |
|---|---|---|
| `chartSpec` | `map<string, any>` | Chart spec from LLM |
| `generatedSqlQuery` | string | Raw SQL from LLM, before templatization |
| `textMessage` | GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessageTextOutput | A direct natural language response to the user message. |
| `userProvidedChartSpec` | `map<string, any>` | Optional. User provided chart spec |
| `userProvidedSqlQuery` | string | Optional. User provided SQL query |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessageTextOutput` fields

| Field | Type | Description |
|---|---|---|
| `text` | `array<string>` | The parts of the message. |
| `textType` | string enum | The type of the text message. Values: `TYPE_UNSPECIFIED`, `THOUGHT`, `FINAL_RESPONSE`, `PROGRESS`. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessages` fields

| Field | Type | Description |
|---|---|---|
| `systemMessages` | `array<GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageSystemMessage>` | A message from the system in response to the user. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscriptMessageUserMessage` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsights` fields

| Field | Type | Description |
|---|---|---|
| `chartCheckpoint` | GoogleCloudContactcenterinsightsV1GenerativeInsightsChartCheckpoint | The chart checkpoint used to generate the chart. |
| `chartConversations` | `array<GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversation>` | Output only. The chart conversations used to generate the chart. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `chartSpec` | `map<string, any>` | Chart spec for the chart. |
| `request` | `map<string, any>` | `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `sqlComparisonKey` | string | Optional. For charts with comparison, this key will determine the metric that will be compared between the current and another dataset. |
| `sqlQuery` | string | SQL query used to generate the chart. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartCheckpoint` fields

| Field | Type | Description |
|---|---|---|
| `revisionId` | string | The revision id of the chart. |
| `sessionId` | string | The session id of the chart. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversation` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | The conversation id of the chart. |
| `createTime` | string (google-datetime) | The create time of the conversation. |
| `messages` | `array<GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessage>` | Ordered list of messages, including user inputs and system responses. |
| `updateTime` | string (google-datetime) | The update time of the conversation. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessage` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | For user messages, this is the time at which the system received the message. For system messages, this is the time at which the system generated the message. |
| `messageId` | string | The message id of the message. |
| `systemMessage` | GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageSystemMessage | A message from the system in response to the user. |
| `userMessage` | GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageUserMessage | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageSystemMessage` fields

| Field | Type | Description |
|---|---|---|
| `chartSpec` | `map<string, any>` | Chart spec from LLM |
| `generatedSqlQuery` | string | Raw SQL from LLM, before templatization |
| `textOutput` | GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageSystemMessageTextOutput | A direct natural language response to the user message. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageSystemMessageTextOutput` fields

| Field | Type | Description |
|---|---|---|
| `texts` | `array<string>` | The parts of the message. |
| `type` | string enum | The type of the text message. Values: `TYPE_UNSPECIFIED`, `THOUGHT`, `FINAL_RESPONSE`, `PROGRESS`. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsChartConversationMessageUserMessage` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `errorMessages` | `array<GoogleRpcStatus>` | The error message when the generative insights request fails. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsRequest` fields

| Field | Type | Description |
|---|---|---|
| `chart` | string | The full name of the chart resource this request corresponds to. Format: projects/{project}/locations/{location}/dashboards/{dashboard}/charts/{chart} |
| `comparisonFilter` | string | Optional. Filter for the data that can be specified in addition to the natural language query. This `filter` is specifically used for charts where comparisons are possible. For example, "compare to last month" or "compare to previous quarter". |
| `filter` | string | Filter for the data that can be specified in addition to the natural language query. Users are encouraged to use this field to populate time-windows. |
| `naturalLanguageQuery` | string | The natural language query specified by the user. If this field is specified, `sqlQuery` (`sql_query` in the description) will be ignored. |
| `revisionId` | string | Optional. The revision id that maps to the state of the chart state revision. When specified, the backend will reload the chart with the sql and visual spec from that revision. |
| `sessionId` | string | Optional. The session id of the conversation. If the session id is not specified, backend will generate a random session id. If the session id is specified, will associate user-provided user_query with the provided session id. |
| `sqlComparisonKey` | string | Optional. For charts with comparison, this key will determine the metric that will be compared between the current and another dataset. |
| `sqlQuery` | string | Optional. The SQL query specified by the user. This query must be in BigQuery SQL dialect. The `filter` field will also be ignored, as it is assumed that any filtering is already included in the SQL query. |
| `timeZone` | string | Optional. The time zone name from the IANA Time Zone Database (https://www.iana.org/time-zones) (for example, `"America/Los_Angeles"`) used to group daily time-series results. If empty, or if the name is well-formed but not known to the server, `UTC` is used. Malformed values are rejected with `INVALID_ARGUMENT`. |
| `userProvidedChartSpec` | `map<string, any>` | Optional. The user provided chart spec for the chart. This will be used to override the visual spec generated by the LLM. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeResponses` | `array<GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponse>` | The full list of generative responses. Each response is ordered by time. |
| `timeZone` | string | The time zone name from the IANA Time Zone Database (https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `timeZone` (`time_zone` in the description) when the chart SQL supports time zones, otherwise `"UTC"`. |
| `transcript` | GoogleCloudContactcenterinsightsV1GenerativeInsightConversationTranscript | The transcript of the generative insights conversation. |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponse` fields

| Field | Type | Description |
|---|---|---|
| `chartSpec` | `map<string, any>` | The chart spec for the data. This will be specified in the vega-lite or vega format. |
| `generatedSqlQuery` | string | The generated SQL query from the LLM. Will be populated during the chart building phase. The generated SQL will be cached in the corresponding chart resource. |
| `textMessage` | GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponseTextOutput | The text output from the LLM. Will be populated during the chart building phase. For a reloaded chart, this will NOT be populated. May contain THOUGHT or a FINAL response or some in-progress response. |
| `textOutput` | string | The text output from the LLM. Will be populated during the chart building phase. For a reloaded chart, this will NOT be populated. May contain THOUGHT or a FINAL response or some in-progress response. `textMessage` has the same description; the Discovery document does not link the two fields. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponseTextOutput` fields

| Field | Type | Description |
|---|---|---|
| `text` | `array<string>` | The text output from the LLM. |
| `textType` | string enum | The type of text output. Values: `TYPE_UNSPECIFIED`, `THOUGHT`, `FINAL_RESPONSE`, `PROGRESS`. |

### `GoogleCloudContactcenterinsightsV1ImportIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1ImportIssueModelRequest | The original import request. |

### `GoogleCloudContactcenterinsightsV1ImportIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `createNewModel` | boolean | Optional. If set to true, will create an issue model from the imported file with randomly generated IDs for the issue model and corresponding issues. Otherwise, replaces an existing model with the same ID as the file. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1ImportIssueModelRequestGcsSource | Google Cloud Storage source message. |
| `parent` | string | Required. The parent resource of the issue model. |

### `GoogleCloudContactcenterinsightsV1ImportIssueModelRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `objectUri` | string | Required. Format: `gs://<bucket-name>/<object-name>` |

### `GoogleCloudContactcenterinsightsV1ImportIssueModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | GoogleCloudContactcenterinsightsV1IssueModel | The issue model that was imported. |

### `GoogleCloudContactcenterinsightsV1IngestConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `ingestConversationsStats` | GoogleCloudContactcenterinsightsV1IngestConversationsMetadataIngestConversationsStats | Output only. Statistics for IngestConversations operation. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during ingest operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1IngestConversationsRequest | Output only. The original request for ingest. |
| `sampledConversations` | `array<string>` | Output only. Stores the conversation resources produced by ingest sampling operations. |

### `GoogleCloudContactcenterinsightsV1IngestConversationsMetadataIngestConversationsStats` fields

| Field | Type | Description |
|---|---|---|
| `duplicatesSkippedCount` | integer (int32) | Output only. The number of objects skipped because another conversation with the same transcript uri had already been ingested. |
| `failedIngestCount` | integer (int32) | Output only. The number of objects which were unable to be ingested due to errors. The errors are populated in the `partialErrors` of `IngestConversationsMetadata` (`partial_errors` in the description) field. |
| `processedObjectCount` | integer (int32) | Output only. The number of objects processed during the ingest operation. |
| `successfulIngestCount` | integer (int32) | Output only. The number of new conversations added during this ingest operation. |

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversationConfig` | GoogleCloudContactcenterinsightsV1IngestConversationsRequestConversationConfig | Configuration that applies to all conversations. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1IngestConversationsRequestGcsSource | A cloud storage bucket source. Note that any previously ingested objects from the source will be skipped to avoid duplication. |
| `parent` | string | Required. The parent resource for new conversations. |
| `redactionConfig` | GoogleCloudContactcenterinsightsV1RedactionConfig | Optional. DLP settings for transcript redaction. Optional, will default to the config specified in Settings. |
| `sampleSize` | integer (int32) | Optional. If set, this fields indicates the number of objects to ingest from the Cloud Storage bucket. If empty, the entire bucket will be ingested. Unless they are first deleted, conversations produced through sampling won't be ingested by subsequent ingest requests. |
| `speechConfig` | GoogleCloudContactcenterinsightsV1SpeechConfig | Optional. Default Speech-to-Text configuration. Optional, will default to the config specified in Settings. |
| `transcriptObjectConfig` | GoogleCloudContactcenterinsightsV1IngestConversationsRequestTranscriptObjectConfig | Configuration for when `source` contains conversation transcripts. |

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequestConversationConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentChannel` | integer (int32) | Optional. Indicates which of the channels, 1 or 2, contains the agent. Note that this must be set for conversations to be properly displayed and analyzed. |
| `agentId` | string | Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `gcsSource.metadataBucketUri` (`metadata_bucket_uri` in the description). |
| `customerChannel` | integer (int32) | Optional. Indicates which of the channels, 1 or 2, contains the customer (corrected; the Discovery text says "the agent"; see Notes). Note that this must be set for conversations to be properly displayed and analyzed. |

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `audioBucketUri` | string | Optional. The Cloud Storage path to the conversation audio file. Note that: \[1\] Audio files will be transcribed if not already. \[2\] Audio files and transcript files must be in separate buckets / folders. \[3\] A source file and its corresponding audio file must share the same name to be properly ingested, E.g. `gs://bucket/transcript/conversation1.json` and `gs://bucket/audio/conversation1.mp3`. |
| `bucketObjectType` | string enum | Optional. Specifies the type of the objects in `bucketUri` (`bucket_uri` in the description). Avoid passing this. This is inferred from the `transcriptBucketUri` (`transcript_bucket_uri` in the description), `audioBucketUri` (`audio_bucket_uri` in the description). Values: `BUCKET_OBJECT_TYPE_UNSPECIFIED`, `TRANSCRIPT`, `AUDIO`. `BUCKET_OBJECT_TYPE_UNSPECIFIED` defaults to `TRANSCRIPT`. |
| `bucketUri` | string | Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcriptBucketUri` (`transcript_bucket_uri` in the description) or `audioBucketUri` (`audio_bucket_uri` in the description). |
| `customMetadataKeys` | `array<string>` | Optional. Custom keys to extract as conversation labels from metadata files in `metadataBucketUri` (`metadata_bucket_uri` in the description). Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation. |
| `metadataBucketUri` | string | Optional. The Cloud Storage path to the conversation metadata. Note that: \[1\] Metadata files are expected to be in JSON format. \[2\] Metadata and source files (transcripts or audio) must be in separate buckets / folders. \[3\] A source file and its corresponding metadata file must share the same name to be properly ingested, E.g. `gs://bucket/audio/conversation1.mp3` and `gs://bucket/metadata/conversation1.json`. |
| `transcriptBucketUri` | string | Optional. The Cloud Storage path to the conversation transcripts. Note that: \[1\] Transcript files are expected to be in JSON format. \[2\] Transcript, audio, metadata files must be in separate buckets / folders. \[3\] A source file and its corresponding metadata file must share the same name to be properly ingested, E.g. `gs://bucket/audio/conversation1.mp3` and `gs://bucket/metadata/conversation1.json`. |

### `GoogleCloudContactcenterinsightsV1IngestConversationsRequestTranscriptObjectConfig` fields

| Field | Type | Description |
|---|---|---|
| `medium` | string enum | Required. The medium transcript objects represent. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |

### `GoogleCloudContactcenterinsightsV1InitializeEncryptionSpecMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during initializing operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1InitializeEncryptionSpecRequest | Output only. The original request for initialization. |

### `GoogleCloudContactcenterinsightsV1InitializeEncryptionSpecRequest` fields

| Field | Type | Description |
|---|---|---|
| `encryptionSpec` | GoogleCloudContactcenterinsightsV1EncryptionSpec | Required. The encryption spec used for CMEK encryption. It is required that the kms key is in the same region as the endpoint. The same key will be used for all provisioned resources, if encryption is available. The key field of `EncryptionSpec` is `kmsKey`. Whether this request accepts an empty key is not confirmed; see Notes. |

### `GoogleCloudContactcenterinsightsV1Intent` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the intent. |
| `id` | string | The unique identifier of the intent. |

### `GoogleCloudContactcenterinsightsV1IntentMatchData` fields

| Field | Type | Description |
|---|---|---|
| `intentUniqueId` | string | The id of the matched intent. Can be used to retrieve the corresponding intent information. |

### `GoogleCloudContactcenterinsightsV1Issue` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this issue was created. |
| `displayDescription` | string | Representative description of the issue. |
| `displayName` | string | The representative name for the issue. |
| `name` | string | Immutable. The resource name of the issue. Format: projects/{project}/locations/{location}/issueModels/{issue_model}/issues/{issue} |
| `sampleUtterances` | `array<string>` | Output only. Resource names of the sample representative utterances that match to this issue. |
| `updateTime` | string (google-datetime) | Output only. The most recent time that this issue was updated. |

### `GoogleCloudContactcenterinsightsV1IssueAssignment` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Immutable. Display name of the assigned issue. This field is set at time of analysis and immutable since then. |
| `issue` | string | Resource name of the assigned issue. |
| `score` | number (double) | Score indicating the likelihood of the issue assignment. currently bounded on \[0,1\]. |

### `GoogleCloudContactcenterinsightsV1IssueMatchData` fields

| Field | Type | Description |
|---|---|---|
| `issueAssignment` | GoogleCloudContactcenterinsightsV1IssueAssignment | Information about the issue's assignment. |

### `GoogleCloudContactcenterinsightsV1IssueModel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this issue model was created. |
| `displayName` | string | The representative name for the issue model. |
| `inputDataConfig` | GoogleCloudContactcenterinsightsV1IssueModelInputDataConfig | Configs for the input data that used to create the issue model. |
| `issueCount` | string (int64) | Output only. Number of issues in this issue model. |
| `languageCode` | string | Language of the model. |
| `modelType` | string enum | Type of the model. Values: `MODEL_TYPE_UNSPECIFIED`, `TYPE_V1`, `TYPE_V2`. |
| `name` | string | Immutable. The resource name of the issue model. Format: projects/{project}/locations/{location}/issueModels/{issue_model} |
| `state` | string enum | Output only. State of the model. Values: `STATE_UNSPECIFIED`, `UNDEPLOYED`, `DEPLOYING`, `DEPLOYED`, `UNDEPLOYING`, `DELETING`. |
| `trainingStats` | GoogleCloudContactcenterinsightsV1IssueModelLabelStats | Output only. Immutable. The issue model's label statistics on its training data. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the issue model was updated. |

### `GoogleCloudContactcenterinsightsV1IssueModelInputDataConfig` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter to reduce the conversations used for training the model to a specific subset. Refer to https://cloud.google.com/contact-center/insights/docs/filtering for details. |
| `medium` | string enum | Medium of conversations used in training data. This field is being deprecated. To specify the medium to be used in training a new issue model, set the `medium` field on `filter`. `filter` is a string expression, for example `medium="CHAT"`; see Notes. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |
| `trainingConversationsCount` | string (int64) | Output only. Number of conversations used in training. Output only. |

### `GoogleCloudContactcenterinsightsV1IssueModelLabelStats` fields

| Field | Type | Description |
|---|---|---|
| `analyzedConversationsCount` | string (int64) | Number of conversations the issue model has analyzed at this point in time. |
| `issueStats` | `map<string, GoogleCloudContactcenterinsightsV1IssueModelLabelStatsIssueStats>` | Statistics on each issue. Key is the issue's resource name. |
| `unclassifiedConversationsCount` | string (int64) | Number of analyzed conversations for which no issue was applicable at this point in time. |

### `GoogleCloudContactcenterinsightsV1IssueModelLabelStatsIssueStats` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Display name of the issue. |
| `issue` | string | Issue resource. Format: projects/{project}/locations/{location}/issueModels/{issue_model}/issues/{issue} |
| `labeledConversationsCount` | string (int64) | Number of conversations attached to the issue at this point in time. |

### `GoogleCloudContactcenterinsightsV1IssueModelResult` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | string | Issue model that generates the result. Format: projects/{project}/locations/{location}/issueModels/{issue_model} |
| `issues` | `array<GoogleCloudContactcenterinsightsV1IssueAssignment>` | All the matched issues. |

### `GoogleCloudContactcenterinsightsV1ListAllFeedbackLabelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1FeedbackLabel>` | The feedback labels that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListAnalysesResponse` fields

| Field | Type | Description |
|---|---|---|
| `analyses` | `array<GoogleCloudContactcenterinsightsV1Analysis>` | The analyses that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListAnalysisRulesResponse` fields

| Field | Type | Description |
|---|---|---|
| `analysisRules` | `array<GoogleCloudContactcenterinsightsV1AnalysisRule>` | The analysis_rule that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListAssessmentRulesResponse` fields

| Field | Type | Description |
|---|---|---|
| `assessmentRules` | `array<GoogleCloudContactcenterinsightsV1AssessmentRule>` | The assessment rules that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListAssessmentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `assessments` | `array<GoogleCloudContactcenterinsightsV1Assessment>` | The assessments that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListAuthorizedViewSetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `authorizedViewSets` | `array<GoogleCloudContactcenterinsightsV1AuthorizedViewSet>` | The AuthorizedViewSets under the parent. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListAuthorizedViewsResponse` fields

| Field | Type | Description |
|---|---|---|
| `authorizedViews` | `array<GoogleCloudContactcenterinsightsV1AuthorizedView>` | The AuthorizedViews under the parent. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListAutoLabelingRulesResponse` fields

| Field | Type | Description |
|---|---|---|
| `autoLabelingRules` | `array<GoogleCloudContactcenterinsightsV1AutoLabelingRule>` | The auto labeling rules. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListConversationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<GoogleCloudContactcenterinsightsV1Conversation>` | The conversations that match the request. |
| `nextPageToken` | string | A token which can be sent as `page_token` to retrieve the next page. If this field is set, it means there is another page available. If it is not set, it means no other pages are available. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListDashboardsResponse` fields

| Field | Type | Description |
|---|---|---|
| `dashboards` | `array<GoogleCloudContactcenterinsightsV1Dashboard>` | The dashboards under the parent. |
| `nextPageToken` | string | The value returned by the last `ListDashboardsResponse`. This value indicates that this is a continuation of a prior `ListDashboards` call and that the system should return the next page of data. |

### `GoogleCloudContactcenterinsightsV1ListDatasetsResponse` fields

| Field | Type | Description |
|---|---|---|
| `datasets` | `array<GoogleCloudContactcenterinsightsV1Dataset>` | The datasets that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1ListFeedbackLabelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1FeedbackLabel>` | The feedback labels that match the request. |
| `nextPageToken` | string | The next page token. |

### `GoogleCloudContactcenterinsightsV1ListIssueModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `issueModels` | `array<GoogleCloudContactcenterinsightsV1IssueModel>` | The issue models that match the request. |

### `GoogleCloudContactcenterinsightsV1ListIssuesResponse` fields

| Field | Type | Description |
|---|---|---|
| `issues` | `array<GoogleCloudContactcenterinsightsV1Issue>` | The issues that match the request. |

### `GoogleCloudContactcenterinsightsV1ListNotesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `notes` | `array<GoogleCloudContactcenterinsightsV1Note>` | The notes that match the request. |

### `GoogleCloudContactcenterinsightsV1ListPhraseMatchersResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `phraseMatchers` | `array<GoogleCloudContactcenterinsightsV1PhraseMatcher>` | The phrase matchers that match the request. |

### `GoogleCloudContactcenterinsightsV1ListQaQuestionTagsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. |
| `qaQuestionTags` | `array<GoogleCloudContactcenterinsightsV1QaQuestionTag>` | The parent resource of the questions. |

### `GoogleCloudContactcenterinsightsV1ListQaQuestionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `qaQuestions` | `array<GoogleCloudContactcenterinsightsV1QaQuestion>` | The QaQuestions under the parent. |

### `GoogleCloudContactcenterinsightsV1ListQaScorecardRevisionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `qaScorecardRevisions` | `array<GoogleCloudContactcenterinsightsV1QaScorecardRevision>` | The QaScorecards under the parent. |

### `GoogleCloudContactcenterinsightsV1ListQaScorecardsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `qaScorecards` | `array<GoogleCloudContactcenterinsightsV1QaScorecard>` | The QaScorecards under the parent. |

### `GoogleCloudContactcenterinsightsV1ListViewsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `views` | `array<GoogleCloudContactcenterinsightsV1View>` | The views that match the request. |

### `GoogleCloudContactcenterinsightsV1MetricDefinition` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. The user-visible name of the metric (e.g., "Containment Rate"). |
| `sourceId` | string | Output only. The resource name of the underlying Insights primitive (e.g., Tag or QaQuestion) used to calculate this metric. |

### `GoogleCloudContactcenterinsightsV1Note` fields

| Field | Type | Description |
|---|---|---|
| `assessmentNote` | GoogleCloudContactcenterinsightsV1NoteAssessmentNote | The note is associated to the entire parent assessment. |
| `content` | string | The note content. |
| `conversationTurnNote` | GoogleCloudContactcenterinsightsV1NoteConversationTurnNote | The note is associated with a conversation turn. |
| `createTime` | string (google-datetime) | Output only. The time at which the note was created. |
| `name` | string | Identifier. The resource name of the note. Format: projects/{project}/locations/{location}/conversations/{conversation}/assessments/{assessment}/notes/{note} |
| `noteCreator` | GoogleCloudContactcenterinsightsV1UserInfo | Output only. The user that created the note. |
| `qaQuestionNote` | GoogleCloudContactcenterinsightsV1NoteQaQuestionNote | The note is associated with a QA question in one of the conversation's scorecard results. |
| `updateTime` | string (google-datetime) | Output only. The time at which the note was last updated. |

### `GoogleCloudContactcenterinsightsV1NoteConversationTurnNote` fields

| Field | Type | Description |
|---|---|---|
| `turnIndex` | integer (int32) | The conversation turn index that the note is associated with. |

### `GoogleCloudContactcenterinsightsV1NoteQaQuestionNote` fields

| Field | Type | Description |
|---|---|---|
| `qaQuestion` | string | The question resource that the note is associated with. |

### `GoogleCloudContactcenterinsightsV1PhraseMatchData` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the phrase matcher. |
| `phraseMatcher` | string | The unique identifier (the resource name) of the phrase matcher. |

### `GoogleCloudContactcenterinsightsV1PhraseMatchRule` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudContactcenterinsightsV1PhraseMatchRuleConfig | Provides additional information about the rule that specifies how to apply the rule. |
| `negated` | boolean | Specifies whether the phrase must be missing from the transcript segment or present in the transcript segment. |
| `query` | string | Required. The phrase to be matched. |

### `GoogleCloudContactcenterinsightsV1PhraseMatchRuleConfig` fields

| Field | Type | Description |
|---|---|---|
| `exactMatchConfig` | GoogleCloudContactcenterinsightsV1ExactMatchConfig | The configuration for the exact match rule. |
| `regexMatchConfig` | GoogleCloudContactcenterinsightsV1RegexMatchConfig | The configuration for the regex match rule. |

### `GoogleCloudContactcenterinsightsV1PhraseMatchRuleGroup` fields

| Field | Type | Description |
|---|---|---|
| `phraseMatchRules` | `array<GoogleCloudContactcenterinsightsV1PhraseMatchRule>` | A list of phrase match rules that are included in this group. |
| `type` | string enum | Required. The type of this phrase match rule group. Values: `PHRASE_MATCH_RULE_GROUP_TYPE_UNSPECIFIED`, `ALL_OF`, `ANY_OF`. |

### `GoogleCloudContactcenterinsightsV1PhraseMatcher` fields

| Field | Type | Description |
|---|---|---|
| `activationUpdateTime` | string (google-datetime) | Output only. The most recent time at which the activation status was updated. |
| `active` | boolean | Applies the phrase matcher only when it is active. |
| `displayName` | string | The human-readable name of the phrase matcher. |
| `name` | string | The resource name of the phrase matcher. Format: projects/{project}/locations/{location}/phraseMatchers/{phrase_matcher} |
| `phraseMatchRuleGroups` | `array<GoogleCloudContactcenterinsightsV1PhraseMatchRuleGroup>` | A list of phase match rule groups that are included in this matcher. |
| `revisionCreateTime` | string (google-datetime) | Output only. The timestamp of when the revision was created. It is also the create time when a new matcher is added. |
| `revisionId` | string | Output only. Immutable. The revision ID of the phrase matcher. A new revision is committed whenever the matcher is changed, except when it is activated or deactivated. A server generated random ID will be used. Example: locations/global/phraseMatchers/my-first-matcher@1234567 |
| `roleMatch` | string enum | The role whose utterances the phrase matcher should be matched against. If the role is ROLE_UNSPECIFIED it will be matched against any utterances in the transcript. Values: `ROLE_UNSPECIFIED`, `HUMAN_AGENT`, `AUTOMATED_AGENT`, `END_USER`, `ANY_AGENT`. |
| `type` | string enum | Required. The type of this phrase matcher. Values: `PHRASE_MATCHER_TYPE_UNSPECIFIED`, `ALL_OF`, `ANY_OF`. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the phrase matcher was updated. |
| `versionTag` | string | The customized version tag to use for the phrase matcher. If not specified, it will default to `revisionId` (`revision_id` in the description). |

### `GoogleCloudContactcenterinsightsV1QaAnswer` fields

| Field | Type | Description |
|---|---|---|
| `answerSources` | `array<GoogleCloudContactcenterinsightsV1QaAnswerAnswerSource>` | Lists all answer sources containing one or more answer values of a specific source type, e.g., all system-generated answer sources, or all manual edit answer sources. |
| `answerValue` | GoogleCloudContactcenterinsightsV1QaAnswerAnswerValue | The main answer value, incorporating any manual edits if they exist (corrected from the public proto; see Notes). How multiple answer values are returned is not confirmed; see Notes. |
| `conversation` | string | The conversation the answer applies to. |
| `qaQuestion` | string | The QaQuestion answered by this answer. |
| `questionBody` | string | Question text. E.g., "Did the agent greet the customer?" |
| `tags` | `array<string>` | User-defined list of arbitrary tags. Matches the value from QaScorecard.ScorecardQuestion.tags. Used for grouping/organization and for weighting the score of each answer. |

### `GoogleCloudContactcenterinsightsV1QaAnswerAnswerSource` fields

| Field | Type | Description |
|---|---|---|
| `answerValue` | GoogleCloudContactcenterinsightsV1QaAnswerAnswerValue | The answer value from this source. How multiple answer values are returned is not confirmed; see Notes. |
| `sourceType` | string enum | What created the answer. Values: `SOURCE_TYPE_UNSPECIFIED`, `SYSTEM_GENERATED`, `MANUAL_EDIT`. |

### `GoogleCloudContactcenterinsightsV1QaAnswerAnswerValue` fields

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

### `GoogleCloudContactcenterinsightsV1QaQuestion` fields

| Field | Type | Description |
|---|---|---|
| `abbreviation` | string | Short, descriptive string, used in the UI where it's not practical to display the full question body. E.g., "Greeting". |
| `answerChoices` | `array<GoogleCloudContactcenterinsightsV1QaQuestionAnswerChoice>` | A list of valid answers to the question, which the LLM must choose from. |
| `answerInstructions` | string | Instructions describing how to determine the answer. |
| `createTime` | string (google-datetime) | Output only. The time at which this question was created. |
| `metrics` | GoogleCloudContactcenterinsightsV1QaQuestionMetrics | Metrics of the underlying tuned LLM over a holdout/test set while fine tuning the underlying LLM for the given question. This field will only be populated if and only if the question is part of a scorecard revision that has been tuned. |
| `name` | string | Identifier. The resource name of the question. Format: projects/{project}/locations/{location}/qaScorecards/{qa_scorecard}/revisions/{revision}/qaQuestions/{qa_question} |
| `order` | integer (int32) | Defines the order of the question within its parent scorecard revision. |
| `predefinedQuestionConfig` | GoogleCloudContactcenterinsightsV1QaQuestionPredefinedQuestionConfig | The configuration of the predefined question. This field will only be set if the Question Type is predefined. |
| `qaQuestionDataOptions` | GoogleCloudContactcenterinsightsV1QaQuestionQaQuestionDataOptions | Options for configuring the data used to generate the QA question. |
| `questionBody` | string | Question text. E.g., "Did the agent greet the customer?" |
| `questionType` | string enum | The type of question. Values: `QA_QUESTION_TYPE_UNSPECIFIED`, `CUSTOMIZABLE`, `PREDEFINED`. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `tags` | `array<string>` | Questions are tagged for categorization and scoring. Tags can either be: - Default Tags: These are predefined categories. They are identified by their string value (e.g., "BUSINESS", "COMPLIANCE", and "CUSTOMER"). - Custom Tags: These are user-defined categories. They are identified by their full resource name (e.g., projects/{project}/locations/{location}/qaQuestionTags/{qa_question_tag}). Both default and custom tags are used to group questions and to influence the scoring of each question. |
| `tuningMetadata` | GoogleCloudContactcenterinsightsV1QaQuestionTuningMetadata | Metadata about the tuning operation for the question.This field will only be populated if and only if the question is part of a scorecard revision that has been tuned. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the question was updated. |

### `GoogleCloudContactcenterinsightsV1QaQuestionAnswerChoice` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Boolean value. |
| `key` | string | A short string used as an identifier. |
| `naValue` | boolean | A value of "Not Applicable (N/A)". If provided, this field may only be set to `true`. If a question receives this answer, it will be excluded from any score calculations. |
| `numValue` | number (double) | Numerical value. |
| `score` | number (double) | Numerical score of the answer, used for generating the overall score of a QaScorecardResult. If the answer uses `naValue` (`na_value` in the description), this field is unused. |
| `strValue` | string | String value. |

### `GoogleCloudContactcenterinsightsV1QaQuestionMetrics` fields

| Field | Type | Description |
|---|---|---|
| `accuracy` | number (double) | Output only. Accuracy of the model. Measures the percentage of correct answers the model gave on the test set. |

### `GoogleCloudContactcenterinsightsV1QaQuestionPredefinedQuestionConfig` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | The type of the predefined question. Values: `PREDEFINED_QUESTION_TYPE_UNSPECIFIED`, `CONVERSATION_OUTCOME`, `CONVERSATION_OUTCOME_ESCALATION_INITIATOR_ROLE`, `CONVERSATION_OUTCOME_AI_AVERSION`, `CONVERSATION_OUTCOME_ESCALATION_REASON`. |

### `GoogleCloudContactcenterinsightsV1QaQuestionQaQuestionDataOptions` fields

| Field | Type | Description |
|---|---|---|
| `conversationDataOptions` | GoogleCloudContactcenterinsightsV1ConversationDataOptions | Options for configuring the conversation data used to generate the QA question. |

### `GoogleCloudContactcenterinsightsV1QaQuestionTag` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the question tag was created. |
| `displayName` | string | Required. A user-specified display name for the tag. |
| `name` | string | Identifier. Resource name for the QaQuestionTag Format projects/{project}/locations/{location}/qaQuestionTags/{qa_question_tag} In the above format, the last segment, i.e., qa_question_tag, is a server-generated ID corresponding to the tag resource. |
| `qaQuestionIds` | `array<string>` | Optional. The list of Scorecard Question IDs that the tag applies to. Each QaQuestionId is represented as a full resource name containing the Question ID. Lastly, Since a tag may not necessarily be referenced by any Scorecard Questions, we treat this field as optional. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the question tag was updated. |

### `GoogleCloudContactcenterinsightsV1QaQuestionTuningMetadata` fields

| Field | Type | Description |
|---|---|---|
| `datasetValidationWarnings` | `array<string enum>` | A list of any applicable data validation warnings about the question's feedback labels. Values: `DATASET_VALIDATION_WARNING_UNSPECIFIED`, `TOO_MANY_INVALID_FEEDBACK_LABELS`, `INSUFFICIENT_FEEDBACK_LABELS`, `INSUFFICIENT_FEEDBACK_LABELS_PER_ANSWER`, `ALL_FEEDBACK_LABELS_HAVE_THE_SAME_ANSWER`. |
| `totalValidLabelCount` | string (int64) | Total number of valid labels provided for the question at the time of tuining. |
| `tuningError` | string | Error status of the tuning operation for the question. Will only be set if the tuning operation failed. |

### `GoogleCloudContactcenterinsightsV1QaScorecard` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this scorecard was created. |
| `description` | string | A text description explaining the intent of the scorecard. |
| `displayName` | string | The user-specified display name of the scorecard. |
| `isDefault` | boolean | Whether the scorecard is the default one for the project. A default scorecard cannot be deleted and will always appear first in scorecard selector. |
| `name` | string | Identifier. The scorecard name. Format: projects/{project}/locations/{location}/qaScorecards/{qa_scorecard} |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `source` | string enum | Output only. The source of the scorecard. Values: `QA_SCORECARD_SOURCE_UNSPECIFIED`, `QA_SCORECARD_SOURCE_CUSTOMER_DEFINED`, `QA_SCORECARD_SOURCE_DISCOVERY_ENGINE`, `QA_SCORECARD_SOURCE_INTENT_TAXONOMY`. `QA_SCORECARD_SOURCE_UNSPECIFIED` defaults to `QA_SCORECARD_SOURCE_CUSTOMER_DEFINED`. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the scorecard was updated. |

### `GoogleCloudContactcenterinsightsV1QaScorecardResult` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | ID of the agent that handled the conversation. |
| `conversation` | string | The conversation scored by this result. |
| `createTime` | string (google-datetime) | Output only. The timestamp that the revision was created. |
| `name` | string | Identifier. The name of the scorecard result. Format: projects/{project}/locations/{location}/qaScorecardResults/{qa_scorecard_result} |
| `normalizedScore` | number (double) | The normalized score, which is the score divided by the potential score. Any manual edits are included if they exist. |
| `potentialScore` | number (double) | The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation. |
| `qaAnswers` | `array<GoogleCloudContactcenterinsightsV1QaAnswer>` | Set of QaAnswers represented in the result. |
| `qaScorecardRevision` | string | The QaScorecardRevision scored by this result. |
| `qaTagResults` | `array<GoogleCloudContactcenterinsightsV1QaScorecardResultQaTagResult>` | Collection of tags and their scores. |
| `score` | number (double) | The overall numerical score of the result, incorporating any manual edits if they exist. |
| `scoreSources` | `array<GoogleCloudContactcenterinsightsV1QaScorecardResultScoreSource>` | List of all individual score sets. |

### `GoogleCloudContactcenterinsightsV1QaScorecardResultQaTagResult` fields

| Field | Type | Description |
|---|---|---|
| `normalizedScore` | number (double) | The normalized score the tag applies to. |
| `potentialScore` | number (double) | The potential score the tag applies to. |
| `score` | number (double) | The score the tag applies to. |
| `tag` | string | The tag the score applies to. |

### `GoogleCloudContactcenterinsightsV1QaScorecardResultScoreSource` fields

| Field | Type | Description |
|---|---|---|
| `normalizedScore` | number (double) | The normalized score, which is the score divided by the potential score. |
| `potentialScore` | number (double) | The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation. |
| `qaTagResults` | `array<GoogleCloudContactcenterinsightsV1QaScorecardResultQaTagResult>` | Collection of tags and their scores. |
| `score` | number (double) | The overall numerical score of the result. |
| `sourceType` | string enum | What created the score. Values: `SOURCE_TYPE_UNSPECIFIED`, `SYSTEM_GENERATED_ONLY`, `INCLUDES_MANUAL_EDITS`. |

### `GoogleCloudContactcenterinsightsV1QaScorecardRevision` fields

| Field | Type | Description |
|---|---|---|
| `alternateIds` | `array<string>` | Output only. Alternative IDs for this revision of the scorecard, e.g., `latest`. |
| `createTime` | string (google-datetime) | Output only. The timestamp that the revision was created. |
| `name` | string | Identifier. The name of the scorecard revision. Format: projects/{project}/locations/{location}/qaScorecards/{qa_scorecard}/revisions/{revision} |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `snapshot` | GoogleCloudContactcenterinsightsV1QaScorecard | The snapshot of the scorecard at the time of this revision's creation. |
| `state` | string enum | Output only. State of the scorecard revision, indicating whether it's ready to be used in analysis. Values: `STATE_UNSPECIFIED`, `EDITABLE`, `TRAINING`, `TRAINING_FAILED`, `READY`, `DELETING`, `TRAINING_CANCELLED`. |

### `GoogleCloudContactcenterinsightsV1QueryInterval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Required. The end time of the time window. |
| `startTime` | string (google-datetime) | Required. The start time of the time window. |

### `GoogleCloudContactcenterinsightsV1QueryMetrics` fields

| Field | Type | Description |
|---|---|---|
| `request` | `map<string, any>` | `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `resultIsTruncated` | boolean | Whether the result rows were truncated because the result row size is too large to materialize. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsRequest` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<GoogleCloudContactcenterinsightsV1Dimension>` | The dimensions that determine the grouping key for the query. Defaults to no dimension if this field is unspecified. If a dimension is specified, its key must also be specified. Each dimension's key must be unique. If a time granularity is also specified, metric values in the dimension will be bucketed by this granularity. Up to one dimension is supported for now. |
| `filter` | string | Required. Filter to select a subset of conversations to compute the metrics. Must specify a window of the conversation create time to compute the metrics. The returned metrics will be from the range \[DATE(starting create time), DATE(ending create time)). |
| `measureMask` | string (google-fieldmask) | Measures to return. Defaults to all measures if this field is unspecified. A valid mask should traverse from the `measure` field from the response. The response field for the conversation count is `conversationMeasure.conversationCount`; whether the server accepts it as the mask path is not confirmed; see Notes. |
| `timeGranularity` | string enum | The time granularity of each data point in the time series. Defaults to NONE if this field is unspecified. Values: `TIME_GRANULARITY_UNSPECIFIED`, `NONE`, `DAILY`, `HOURLY`, `PER_MINUTE`, `PER_5_MINUTES`, `MONTHLY`. `TIME_GRANULARITY_UNSPECIFIED` defaults to `NONE`. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Required. The location of the data. "projects/{project}/locations/{location}" |
| `macroAverageSlice` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSlice | The macro average slice contains aggregated averages across all selected dimensions. i.e. if group_by agent and scorecard_id is specified, this field will contain the average across all agents and all scorecards. This field is only populated if the request specifies a Dimension. |
| `slices` | `array<GoogleCloudContactcenterinsightsV1QueryMetricsResponseSlice>` | A slice contains a total and (if the request specified a time granularity) a time series of metric values. Each slice contains a unique combination of the cardinality of dimensions from the request. |
| `updateTime` | string (google-datetime) | The metrics last update time. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSlice` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<GoogleCloudContactcenterinsightsV1Dimension>` | A unique combination of dimensions that this slice represents. |
| `timeSeries` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceTimeSeries | A time series of metric values. This is only populated if the request specifies a time granularity other than NONE. |
| `total` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPoint | The total metric value. The interval of this data point is \[starting create time, ending create time) from the request. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPoint` fields

| Field | Type | Description |
|---|---|---|
| `conversationMeasure` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointConversationMeasure | The measure related to conversations. |
| `dialogflowInteractionMeasure` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointDialogflowInteractionMeasure | The measure related to dialogflow interactions. |
| `interval` | GoogleTypeInterval | The interval that this data point represents. \* If this is the total data point, the interval is \[starting create time, ending create time) from the request. \* If this a data point from the time series, the interval is \[time, time + time granularity from the request). |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointConversationMeasure` fields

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
| `qaTagScores` | `array<GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointConversationMeasureQaTagScore>` | Average QA normalized score for all the tags. |
| `summarizationSuggestionEditRatio` | number (double) | Proportion of summarization suggestions that were manually edited. |
| `summarizationSuggestionResultCount` | integer (int32) | Count of summarization suggestions results. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointConversationMeasureQaTagScore` fields

| Field | Type | Description |
|---|---|---|
| `averageTagNormalizedScore` | number (double) | Average tag normalized score per tag. |
| `tag` | string | Tag name. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointDialogflowInteractionMeasure` fields

| Field | Type | Description |
|---|---|---|
| `percentileAudioInAudioOutLatency` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for audio in audio out latency in milliseconds per dialogflow interaction level. |
| `percentileEndToEndLatency` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for end to end chat latency in milliseconds per dialogflow interaction level. |
| `percentileLlmCallLatency` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for LLM latency in milliseconds per dialogflow interaction level. |
| `percentileToolUseLatency` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for tool use latency in milliseconds per dialogflow interaction level. |
| `percentileTtsLatency` | GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointPercentileResult | The percentile result for TTS latency in milliseconds per dialogflow interaction level. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPointPercentileResult` fields

| Field | Type | Description |
|---|---|---|
| `p50` | number (double) | The 50th percentile value. |
| `p90` | number (double) | The 90th percentile value. |
| `p99` | number (double) | The 99th percentile value. |

### `GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `dataPoints` | `array<GoogleCloudContactcenterinsightsV1QueryMetricsResponseSliceDataPoint>` | The data points that make up the time series . |

### `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewRequest` fields

| Field | Type | Description |
|---|---|---|
| `agentPerformanceSource` | GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewRequestAgentSource | Conversations are from a single agent. |
| `comparisonQueryInterval` | GoogleCloudContactcenterinsightsV1QueryInterval | The time window of the conversations to compare the performance to. |
| `filter` | string | Optional. Filter to select a subset of conversations to compute the performance overview. Supports the same filters as the filter field in QueryMetricsRequest. The source and query interval/comparison query interval should not be included here. |
| `queryInterval` | GoogleCloudContactcenterinsightsV1QueryInterval | Required. The time window of the conversations to derive performance stats from. |

### `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewRequestAgentSource` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Required. Agent id to query performance overview for. |

### `GoogleCloudContactcenterinsightsV1QueryPerformanceOverviewResponse` fields

| Field | Type | Description |
|---|---|---|
| `summaryText` | string | The summary text of the performance. |

### `GoogleCloudContactcenterinsightsV1RedactionConfig` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplate` | string | The fully-qualified DLP deidentify template resource name. Format: `projects/{project}/deidentifyTemplates/{template}` |
| `inspectTemplate` | string | The fully-qualified DLP inspect template resource name. Format: `projects/{project}/locations/{location}/inspectTemplates/{template}` |

### `GoogleCloudContactcenterinsightsV1RedirectAction` fields

| Field | Type | Description |
|---|---|---|
| `queryParams` | `map<string, string>` | The query params to be added to the redirect path. |
| `relativePath` | string | The relative path to redirect to. |

### `GoogleCloudContactcenterinsightsV1RuntimeAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationId` | string | The unique identifier of the annotation. Format: projects/{project}/locations/{location}/conversationDatasets/{dataset}/conversationDataItems/{data_item}/conversationAnnotations/{annotation} |
| `answerFeedback` | GoogleCloudContactcenterinsightsV1AnswerFeedback | The feedback that the customer has about the answer in `data`. |
| `articleSuggestion` | GoogleCloudContactcenterinsightsV1ArticleSuggestionData | Agent Assist Article Suggestion data. |
| `cesEndSessionAnnotation` | GoogleCloudContactcenterinsightsV1CesEndSessionAnnotation | The CES end session annotation. |
| `cesTurnAnnotation` | GoogleCloudContactcenterinsightsV1CesTurnAnnotation | The CES turn annotation. |
| `conversationSummarizationSuggestion` | GoogleCloudContactcenterinsightsV1ConversationSummarizationSuggestionData | Conversation summarization suggestion data. |
| `createTime` | string (google-datetime) | The time at which this annotation was created. |
| `dialogflowInteraction` | GoogleCloudContactcenterinsightsV1DialogflowInteractionData | Dialogflow interaction data. |
| `endBoundary` | GoogleCloudContactcenterinsightsV1AnnotationBoundary | The boundary in the conversation where the annotation ends, inclusive. |
| `faqAnswer` | GoogleCloudContactcenterinsightsV1FaqAnswerData | Agent Assist FAQ answer data. |
| `smartComposeSuggestion` | GoogleCloudContactcenterinsightsV1SmartComposeSuggestionData | Agent Assist Smart Compose suggestion data. |
| `smartReply` | GoogleCloudContactcenterinsightsV1SmartReplyData | Agent Assist Smart Reply data. |
| `startBoundary` | GoogleCloudContactcenterinsightsV1AnnotationBoundary | The boundary in the conversation where the annotation starts, inclusive. |
| `userInput` | GoogleCloudContactcenterinsightsV1RuntimeAnnotationUserInput | Explicit input used for generating the answer |

### `GoogleCloudContactcenterinsightsV1RuntimeAnnotationUserInput` fields

| Field | Type | Description |
|---|---|---|
| `generatorName` | string | The resource name of associated generator. Format: `projects/<Project ID>/locations/<Location ID>/generators/<Generator ID>` |
| `query` | string | Query text. Article Search uses this to store the input query used to generate the search results. |
| `querySource` | string enum | Query source for the answer. Values: `QUERY_SOURCE_UNSPECIFIED`, `AGENT_QUERY`, `SUGGESTED_QUERY`. |

### `GoogleCloudContactcenterinsightsV1SampleConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during sample conversations operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1SampleConversationsRequest | Output only. The original request for sample conversations to dataset. |
| `sampleConversationsStats` | GoogleCloudContactcenterinsightsV1SampleConversationsMetadataSampleConversationsStats | Output only. Statistics for SampleConversations operation. |

### `GoogleCloudContactcenterinsightsV1SampleConversationsMetadataSampleConversationsStats` fields

| Field | Type | Description |
|---|---|---|
| `failedSampleCount` | integer (int32) | Output only. The number of objects which were unable to be sampled due to errors. The errors are populated in the `partialErrors` of `SampleConversationsMetadata` (`partial_errors` in the description) field. |
| `successfulSampleCount` | integer (int32) | Output only. The number of new conversations added during this sample operation. |

### `GoogleCloudContactcenterinsightsV1SampleConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `destinationDataset` | GoogleCloudContactcenterinsightsV1Dataset | The dataset resource to copy the sampled conversations to. |
| `parent` | string | Required. The parent resource of the dataset. |
| `sampleRule` | GoogleCloudContactcenterinsightsV1SampleRule | Optional. The sample rule used for sampling conversations. |

### `GoogleCloudContactcenterinsightsV1SampleRule` fields

| Field | Type | Description |
|---|---|---|
| `conversationFilter` | string | To specify the filter for the conversions that should apply this sample rule. An empty filter means this sample rule applies to all conversations. |
| `dimension` | string | Optional. Group by dimension to sample the conversation. If no dimension is provided, the sampling will be applied to the project level. Current supported dimensions is 'quality_metadata.agent_info.agent_id'. |
| `samplePercentage` | number (double) | Percentage of conversations that we should sample based on the dimension between \[0, 100\]. |
| `sampleRow` | string (int64) | Number of the conversations that we should sample based on the dimension. |

### `GoogleCloudContactcenterinsightsV1ScheduleInfo` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End time of the schedule. If not specified, will keep scheduling new pipelines for execution util the schedule is no longer active or deleted. |
| `schedule` | string | The groc expression. Format: `every number [synchronized]` Time units can be: minutes, hours Synchronized is optional and indicates that the schedule should be synchronized to the start of the interval: every 5 minutes synchronized means 00:00, 00:05 ... Otherwise the start time is random within the interval. Example: `every 5 minutes` could be 00:02, 00:07, 00:12, ... |
| `startTime` | string (google-datetime) | Start time of the schedule. If not specified, will start as soon as the schedule is created. |
| `timeZone` | string | The timezone to use for the groc expression. If not specified, defaults to UTC. |

### `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse` fields

| Field | Type | Description |
|---|---|---|
| `authorizedViews` | `array<GoogleCloudContactcenterinsightsV1AuthorizedView>` | The AuthorizedViews under the parent. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1SentimentData` fields

| Field | Type | Description |
|---|---|---|
| `magnitude` | number (float) | A non-negative number from 0 to infinity which represents the absolute magnitude of sentiment regardless of score. |
| `score` | number (float) | The sentiment score between -1.0 (negative) and 1.0 (positive). |

### `GoogleCloudContactcenterinsightsV1Settings` fields

| Field | Type | Description |
|---|---|---|
| `analysisConfig` | GoogleCloudContactcenterinsightsV1SettingsAnalysisConfig | Default analysis settings. Updates are denied and this configuration is disregarded in favor of analysis rules; see Notes. |
| `conversationTtl` | string (google-duration) | The default TTL for newly-created conversations. If a conversation has a specified expiration, that value will be used instead. Changing this value will not change the expiration of existing conversations. Conversations with no expire time persist until they are deleted. |
| `createTime` | string (google-datetime) | Output only. The time at which the settings was created. |
| `diagnosticMetricConfig` | GoogleCloudContactcenterinsightsV1SettingsDiagnosticMetricConfig | Optional. Configuration for diagnostic metrics. |
| `languageCode` | string | A language code to be applied to each transcript segment unless the segment already specifies a language code. Language code defaults to "en-US" if it is neither specified on the segment nor here. |
| `name` | string | Immutable. The resource name of the settings resource. Format: projects/{project}/locations/{location}/settings |
| `pubsubNotificationSettings` | `map<string, string>` | A map that maps a notification trigger to a Pub/Sub topic. Each time a specified trigger occurs, Insights will notify the corresponding Pub/Sub topic. Keys are notification triggers. Supported keys are: \* "all-triggers": Notify each time any of the supported triggers occurs. \* "create-analysis": Notify each time an analysis is created. \* "create-conversation": Notify each time a conversation is created. \* "export-insights-data": Notify each time an export is complete. \* "ingest-conversations": Notify each time an IngestConversations LRO is complete. \* "update-conversation": Notify each time a conversation is updated via UpdateConversation. \* "upload-conversation": Notify when an UploadConversation LRO is complete. \* "update-or-analyze-conversation": Notify when an analysis for a conversation is completed or when the conversation is updated. The message will contain the conversation with transcript, analysis and other metadata. Values are Pub/Sub topics. The format of each Pub/Sub topic is: projects/{project}/topics/{topic} |
| `redactionConfig` | GoogleCloudContactcenterinsightsV1RedactionConfig | Default DLP redaction resources to be applied while ingesting conversations. This applies to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversations coming from CCAI Platform. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `screenRecordingBucketUri` | string | Optional. The path to a Cloud Storage bucket containing conversation screen recordings. If provided, Insights will search in the bucket for a screen recording file matching the conversation data source object name prefix. If matches are found, these file URIs will be stored in the conversation screen recordings field. |
| `speechConfig` | GoogleCloudContactcenterinsightsV1SpeechConfig | Optional. Default Speech-to-Text resources to use while ingesting audio files. Optional, CCAI Insights will create a default if not provided. This applies to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversations coming from CCAI Platform. |
| `timeZone` | string | Optional. The time zone applied to the project. This is a string representation of the time zone, for example, "America/New_York". This field follows the IANA TZ database format. See https://www.iana.org/time-zones for a list of valid values. If no value is set the user time zone will be used. |
| `updateTime` | string (google-datetime) | Output only. The time at which the settings were last updated. |

### `GoogleCloudContactcenterinsightsV1SettingsAnalysisConfig` fields

| Field | Type | Description |
|---|---|---|
| `annotatorSelector` | GoogleCloudContactcenterinsightsV1AnnotatorSelector | To select the annotators to run and the phrase matchers to use (if any). If not specified, all annotators will be run. |
| `runtimeIntegrationAnalysisPercentage` | number (double) | Percentage of conversations created using Dialogflow runtime integration to analyze automatically, between \[0, 100\]. |
| `uploadConversationAnalysisPercentage` | number (double) | Percentage of conversations created using the UploadConversation endpoint to analyze automatically, between \[0, 100\]. |

### `GoogleCloudContactcenterinsightsV1SettingsDiagnosticMetricConfig` fields

| Field | Type | Description |
|---|---|---|
| `metrics` | `map<string, GoogleCloudContactcenterinsightsV1MetricDefinition>` | Optional. A map of diagnostic metrics. The key is a unique identifier for the metric (e.g., "containment"). |

### `GoogleCloudContactcenterinsightsV1SignedAudioUris` fields

| Field | Type | Description |
|---|---|---|
| `signedDialogflowAudioUri` | string | The signed URI for the audio from the Dialogflow conversation source. |
| `signedGcsAudioUri` | string | The signed URI for the audio from the Cloud Storage conversation source. |
| `signedGcsAudioUris` | `array<string>` | Output only. The signed URIs for the audio from the Cloud Storage conversation source when multiple audio files exist (e.g. multi-leg conversations). |
| `signedTurnLevelAudios` | `array<GoogleCloudContactcenterinsightsV1ConversationDataSourceTurnLevelAudio>` | The signed URI for the audio corresponding to each turn in the conversation. |

### `GoogleCloudContactcenterinsightsV1SmartComposeSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (double) | The system's confidence score that this suggestion is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Smart Compose suggestion and the document from which it originates. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `suggestion` | string | The content of the suggestion. |

### `GoogleCloudContactcenterinsightsV1SmartReplyData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (double) | The system's confidence score that this reply is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Smart Reply and the document from which it originates. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `reply` | string | The content of the reply. |

### `GoogleCloudContactcenterinsightsV1SpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableWordTimeOffsets` | boolean | Whether to disable word time offsets. If true, the `enable_word_time_offsets` field in the recognition config will be set to false. |
| `speechRecognizer` | string | The fully-qualified Speech Recognizer resource name. Format: `projects/{project}/locations/{location}/recognizers/{recognizer}` (corrected; see Notes) |

### `GoogleCloudContactcenterinsightsV1TestAutoLabelingRuleRequest` fields

| Field | Type | Description |
|---|---|---|
| `autoLabelingRule` | GoogleCloudContactcenterinsightsV1AutoLabelingRule | Required. The auto labeling rule to test. |
| `conversation` | GoogleCloudContactcenterinsightsV1Conversation | Required. Conversation data to test rules against. |

### `GoogleCloudContactcenterinsightsV1TestAutoLabelingRuleResponse` fields

| Field | Type | Description |
|---|---|---|
| `labelResult` | string | The result of the test auto labeling rule. |

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `dataset` | string | The dataset used for sampling conversations. |
| `stats` | GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadataFullConversationCorrelationStats | The statistics for the operation. |

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadataFullConversationCorrelationStats` fields

| Field | Type | Description |
|---|---|---|
| `conversationCorrelationErrors` | `array<GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError>` | A list of errors that occurred during correlation, one for each conversation that failed. |
| `correlatedConversationsCount` | integer (int32) | The number of conversations correlated. |
| `failedConversationsCount` | integer (int32) | The number of conversations that failed correlation. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during test correlation config operation that might cause the operation output to be incomplete. |
| `sampledConversationsCount` | integer (int32) | The number of conversations sampled. |

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | string | The conversation resource name that had an error during correlation. |
| `status` | GoogleRpcStatus | The error status. |

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | GoogleCloudContactcenterinsightsV1TestCorrelationConfigRequestConversations | Optional. A list of conversations to test against. |
| `correlationConfig` | GoogleCloudContactcenterinsightsV1CorrelationConfig | Required. The correlation config to test. |
| `filter` | string | Optional. Filter to select conversations to test correlation against. Conversations matching this filter will be sampled based on start time. The most recent `maxSampleCount` (`max_sample_count` in the description) conversations will be selected. If no conversations match the filter, the request will fail with an `INVALID_ARGUMENT` error. |
| `maxSampleCount` | integer (int32) | Optional. The maximum number of conversations to sample when using the `filter`. If not set, defaults to 1000. Values greater than 1000 are coerced to 1000. This field is ignored if `conversations` is provided. |

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigRequestConversations` fields

| Field | Type | Description |
|---|---|---|
| `conversations` | `array<GoogleCloudContactcenterinsightsV1Conversation>` | Optional. The conversations. |

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `detailedResults` | GoogleCloudContactcenterinsightsV1TestCorrelationConfigResponseDetailedCorrelationResults | Results for the DETAILED_SYNC execution mode. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during test correlation config operation that might cause the operation output to be incomplete. |

### `GoogleCloudContactcenterinsightsV1TestCorrelationConfigResponseDetailedCorrelationResults` fields

| Field | Type | Description |
|---|---|---|
| `constraintResults` | `array<GoogleCloudContactcenterinsightsV1ConstraintEvaluationResult>` | A list of constraint evaluation results for each pair of conversations. |
| `joinKeyResults` | `array<GoogleCloudContactcenterinsightsV1ConversationCorrelationResult>` | A list of join key correlation results for each conversation tested. |

### `GoogleCloudContactcenterinsightsV1TuneQaScorecardRevisionRequest` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | Required. Filter for selecting the feedback labels that needs to be used for training. This filter can be used to limit the feedback labels used for tuning to a feedback labels created or updated for a specific time-window etc. |
| `validateOnly` | boolean | Optional. Run in validate only mode, no fine tuning will actually run. Data quality validations like training data distributions will run. Even when set to false, the data quality validations will still run but once the validations complete we will proceed with the fine tune, if applicable. |

### `GoogleCloudContactcenterinsightsV1UndeployIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1UndeployIssueModelRequest | The original request for undeployment. |

### `GoogleCloudContactcenterinsightsV1UndeployIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The issue model to undeploy. |

## Notes

- Generated from the Discovery document(s) v1 of `contactcenterinsights` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/contactcenterinsights.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/contactcenterinsights.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of 17 types (`GoogleCloudContactcenterinsightsV1ListAllFeedbackLabelsResponse` … `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`) end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudContactcenterinsightsV1GcsSource.audioUri` row ends with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Corrected from the Discovery document: `IngestConversationsRequest.ConversationConfig.customerChannel` repeats the `agentChannel` text "contains the agent" (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). `Conversation.CallMetadata.customerChannel` is "The audio channel that contains the customer." (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto).
- Added from the official analysis rules page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/analysis-rule), not in the Discovery document: "CX Insights denies any updates to the old analysis configuration settings, and that configuration is disregarded in favor of the analysis rules." That page links to the `v1` `Settings` resource, so this page does not state it for the `V1alpha1` or `V1main` copies.
- `IssueModelInputDataConfig.filter` is a string, so the medium is part of the filter expression: the [official topic modeling request](https://docs.cloud.google.com/gemini-enterprise-cx/insights/topic-modeling) sends `"filter": "medium=\"CHAT\""`.
- Source inconsistency: the Discovery description of `QueryMetricsRequest.measureMask` says "For example, a path from a measure mask to get the conversation count is "conversation_measure.count"." `ConversationMeasure` has no `count` field; its field is `conversationCount`, and JSON field masks use lowerCamelCase ([field_mask.proto](https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto)).
- Corrected from the Discovery document: `QaAnswer.answerValue` reads "The answer value from this source.", the text of `QaAnswerAnswerSource.answerValue`. The [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) says "The main answer value, incorporating any manual edits if they exist." `V1alpha1` and `V1main` have the same fields but no public proto.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto): the `objectUri` format of `ExportIssueModelRequest.GcsDestination` and `ImportIssueModelRequest.GcsSource` lost its angle-bracket placeholders in the Discovery document (`gs:///`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto): the format of `RuntimeAnnotationUserInput.generatorName` lost its angle-bracket placeholders in the Discovery document (`projects//locations//generators/`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Source inconsistency: the `answerValue` descriptions of `QaAnswer` and `QaAnswerAnswerSource` say "This field is populated by default, unless the question has a selection strategy configured to return multiple answer values, in which case `answer_values` will be populated instead.", but no type in the Discovery document defines `answerValues` and the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) have no `answer_values`. The REST JSON key, type and parent object for multiple values are not confirmed.
- Source inconsistency: the Discovery description of `InitializeEncryptionSpecRequest.encryptionSpec` says "If the `kms_key_name` field is left empty, no encryption will be enforced.", but `EncryptionSpec` defines `kmsKey` (`kms_key` in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), which is marked Required and says "If empty, the resource is secured by our default encryption key". The official CMEK page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/cmek) sends `kms_key` with a key name and does not show an empty key.
- Corrected from the Discovery document: `SpeechConfig.speechRecognizer` gives the format `projects/{project_id}/locations/{location}/recognizer/{recognizer}` (singular `recognizer`). The Speech-to-Text v2 proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/speech/v2/cloud_speech.proto) gives `Recognizer.name` as `projects/{project}/locations/{location}/recognizers/{recognizer}`, and the resource pattern in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto is the same.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `GoogleCloudContactcenterinsightsV1GcsSource.audioUri` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `audio_uris` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `audioUris` (`audio_uris` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1GenerativeInsights.chartConversations` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponse.textOutput` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudContactcenterinsightsV1IssueModelInputDataConfig.medium` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "To specify the medium to be used in training a new issue model, set the `medium` field on `filter`."
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
