---
source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1
---

# Contact Center AI Insights API message schemas (contactcenterinsights) (part 5/5)

## Signature / Usage

Message types in the `schemas` of the v1 Discovery document. Not all of them are referenced by the methods listed under `references/rest/contactcenterinsights/`: the `V1alpha1` and `V1main` copies are not, so to look up a request or response, use the full type name in the method entry.

### `GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequest`

- The request to export insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequestBigQueryDestination`

- A BigQuery Table Reference.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainExportInsightsDataResponse`

- Response for an export insights operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainExportIssueModelMetadata`

- Metadata used for export issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainExportIssueModelRequest`

- Request to export an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainExportIssueModelRequestGcsDestination`

- Google Cloud Storage Object URI to save the issue model to.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainExportIssueModelResponse`

- Response from export issue model
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainFaqAnswerData`

- Agent Assist frequently-asked-question answer data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainFeedbackLabel`

- Represents a conversation, resource, and label provided by the user. Can take the form of a string label or a QaAnswer label. QaAnswer labels are used for Quality AI example conversations. String labels are used for Topic Modeling. AgentAssistSummary labels are used for Agent Assist Summarization.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGcsSource`

- A Cloud Storage source of conversation data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscript`

- The conversation transcript for the chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessage`

- The message in the conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessage`

- A message from the system in response to the user. This message can also be a message from the user as historical context for multiturn conversations with the system.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessageTextOutput`

- A text output message from the system.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessages`

- A wrapper for system messages per turn.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageUserMessage`

- The user message.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsMetadata`

- The metadata for generative insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponse`

- The response for generative insights.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponse`

- Wrapper for storing the generative response for a chart.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponseTextOutput`

- Wrapper for text output.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainHoldData`

- The data for a hold annotation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelMetadata`

- Metadata used for import issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelRequest`

- Request to import an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelRequestGcsSource`

- Google Cloud Storage Object URI to get the issue model file from.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelResponse`

- Response from import issue model
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsMetadata`

- The metadata for an IngestConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsMetadataIngestConversationsStats`

- Statistics for IngestConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequest`

- The request to ingest conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestConversationConfig`

- Configuration that applies to all conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestGcsSource`

- Configuration for Cloud Storage bucket sources.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestTranscriptObjectConfig`

- Configuration for processing transcript objects.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsResponse`

- The response to an IngestConversations operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainInitializeEncryptionSpecMetadata`

- Metadata for initializing a location-level encryption specification.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainInitializeEncryptionSpecRequest`

- The request to initialize a location-level encryption specification.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainInitializeEncryptionSpecResponse`

- The response to initialize a location-level encryption specification.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainIntent`

- The data for an intent. Represents a detected intent in the conversation, for example MAKES_PROMISE.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIntentMatchData`

- The data for an intent match. Represents an intent match for a text segment in the conversation. A text segment can be part of a sentence, a complete sentence, or an utterance with multiple sentences.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainInterruptionData`

- The data for an interruption annotation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainIssue`

- The issue resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIssueAssignment`

- Information about the issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIssueMatchData`

- The data for an issue match annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIssueModel`

- The issue model resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIssueModelInputDataConfig`

- Configs for the input data used to create the issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIssueModelLabelStats`

- Aggregated statistics about an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIssueModelLabelStatsIssueStats`

- Aggregated statistics about an issue.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainIssueModelResult`

- Issue Modeling result on a conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainListAllFeedbackLabelsResponse`

- The response for listing all feedback labels.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainListFeedbackLabelsResponse`

- The response for listing feedback labels.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainPhraseMatchData`

- The data for a matched phrase matcher. Represents information identifying a phrase matcher for a given match.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQaAnswer`

- An answer to a QaQuestion.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerSource`

- A question may have multiple answers from varying sources, one of which becomes the "main" answer above. AnswerSource represents each individual answer.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerValue`

- Message for holding the value of a QaAnswer. QaQuestion.AnswerChoice defines the possible answer values for a question.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQaQuestionTag`

- A tag is a resource which aims to categorize a set of questions across multiple scorecards, e.g., "Customer Satisfaction","Billing", etc.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQaScorecardResult`

- The results of scoring a single conversation against a QaScorecard. Contains a collection of QaAnswers and aggregate score.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQaScorecardResultQaTagResult`

- Tags and their corresponding results.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQaScorecardResultScoreSource`

- A scorecard result may have multiple sets of scores from varying sources, one of which becomes the "main" answer above. A ScoreSource represents each individual set of scores.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsMetadata`

- The metadata from querying metrics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponse`

- The response for querying metrics.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSlice`

- A slice contains a total and (if the request specified a time granularity) a time series of metric values. Each slice contains a unique combination of the cardinality of dimensions from the request. For example, if the request specifies a single ISSUE dimension and it has a cardinality of 2 (i.e. the data used to compute the metrics has 2 issues in total), the response will have 2 slices: \* Slice 1 -> dimensions=\[Issue 1\] \* Slice 2 -> dimensions=\[Issue 2\]
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPoint`

- A data point contains the metric values mapped to an interval.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointConversationMeasure`

- The measure related to conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointConversationMeasureQaTagScore`

- Average QA normalized score for the tag.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointDialogflowInteractionMeasure`

- The measure related to dialogflow interactions.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointPercentileResult`

- The percentile result. Currently supported percentiles are 50th, 90th, and 99th.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceTimeSeries`

- A time series of metric values.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainQueryPerformanceOverviewMetadata`

- The metadata for querying performance overview.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainQueryPerformanceOverviewResponse`

- The response for querying performance overview.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainRedactionConfig`

- DLP resources used for redaction while ingesting conversations. DLP settings are applied to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversation coming from CCAI Platform. They are not applied to conversations ingested from the `CreateConversation` endpoint or the Dialogflow / Agent Assist runtime integrations. When using Dialogflow / Agent Assist runtime integrations, redaction should be performed in Dialogflow / Agent Assist.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainRuntimeAnnotation`

- An annotation that was generated during the customer and agent interaction.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainRuntimeAnnotationUserInput`

- Explicit input used for generating the answer
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSampleConversationsMetadata`

- The metadata for an SampleConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSampleConversationsMetadataSampleConversationsStats`

- Statistics for SampleConversations operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSampleConversationsRequest`

- The request to sample conversations to a dataset.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSampleConversationsResponse`

- The response to an SampleConversations operation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainSampleRule`

- Message for sampling conversations.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSentimentData`

- The data for a sentiment annotation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSilenceData`

- The data for a silence annotation.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainSmartComposeSuggestionData`

- Agent Assist Smart Compose suggestion data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSmartReplyData`

- Agent Assist Smart Reply data.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainSpeechConfig`

- Speech-to-Text configuration. Speech-to-Text settings are applied to conversations ingested from the `UploadConversation` and `IngestConversations` endpoints, including conversation coming from CCAI Platform. They are not applied to conversations ingested from the `CreateConversation` endpoint.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadata`

- Metadata for testing correlation config.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadataFullConversationCorrelationStats`

- Statistics for TestCorrelationConfig operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError`

- An error that occurred during correlation for a specific conversation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigResponse`

- The response of testing correlation config.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigResponseDetailedCorrelationResults`

- Wrapper for detailed, step-by-step results.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainUndeployIssueModelMetadata`

- Metadata for undeploying an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainUndeployIssueModelRequest`

- The request to undeploy an issue model.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainUndeployIssueModelResponse`

- The response to undeploy an issue model.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudContactcenterinsightsV1mainUpdateQaQuestionTagMetadata`

- The metadata for updating a QaQuestionTag Resource.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainUpdateQaQuestionTagRequest`

- The request for updating a QaQuestionTag.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainUploadConversationMetadata`

- The metadata for an `UploadConversation` operation.
- Version: v1

### `GoogleCloudContactcenterinsightsV1mainUploadConversationRequest`

- Request to upload a conversation.
- Version: v1

### `GoogleIamV1AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1

Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).

```json
{
  "auditConfigs": [
    {
      "service": "allServices",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ",
          "exemptedMembers": [
            "user:jose@example.com"
          ]
        },
        {
          "logType": "DATA_WRITE"
        },
        {
          "logType": "ADMIN_READ"
        }
      ]
    },
    {
      "service": "sampleservice.googleapis.com",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ"
        },
        {
          "logType": "DATA_WRITE",
          "exemptedMembers": [
            "user:aliya@example.com"
          ]
        }
      ]
    }
  ]
}
```

### `GoogleIamV1AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1

### `GoogleIamV1Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1

### `GoogleIamV1Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `GoogleIamV1SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1

### `GoogleIamV1TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1

### `GoogleIamV1TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `GoogleTypeExpr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### `GoogleTypeInterval`

- Represents a time interval, encoded as a Timestamp start (inclusive) and a Timestamp end (exclusive). The start must be less than or equal to the end. When the start equals the end, the interval is empty (matches no time). When both start and end are unspecified, the interval matches any time.
- Version: v1

### `GoogleTypeMoney`

- Represents an amount of money with its currency type.
- Version: v1

### Shape of `GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequest`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "bigQueryDestination": "GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequestBigQueryDestination",
  "exportSchemaVersion": "string enum",
  "filter": "string",
  "kmsKey": "string",
  "parent": "string",
  "writeDisposition": "string enum"
}
```

### Example `GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequest` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `PARENT`; replace it with your value. `writeDisposition` takes `WRITE_APPEND` rather than `WRITE_TRUNCATE`, which overwrites an existing table; check the default in the table before you omit the field.

```json
{
  "bigQueryDestination": {},
  "exportSchemaVersion": "EXPORT_V1",
  "filter": "",
  "kmsKey": "",
  "parent": "PARENT",
  "writeDisposition": "WRITE_APPEND"
}
```

## Options / Props

### `GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryDestination` | GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequestBigQueryDestination | Specified if sink is a BigQuery table. |
| `exportSchemaVersion` | string enum | Optional. Version of the export schema. To export the v19 schema, set `EXPORT_V19`. Values: `EXPORT_SCHEMA_VERSION_UNSPECIFIED`, `EXPORT_V1`, `EXPORT_V2`, `EXPORT_V3`, `EXPORT_V4`, `EXPORT_V5`, `EXPORT_V6`, `EXPORT_V7`, `EXPORT_V8`, `EXPORT_V9`, `EXPORT_V10`, `EXPORT_V11`, `EXPORT_V12`, `EXPORT_V13`, `EXPORT_V14`, `EXPORT_V15`, `EXPORT_V16`, `EXPORT_V17`, `EXPORT_V18`, `EXPORT_V19`, `EXPORT_VERSION_LATEST_AVAILABLE`. `EXPORT_SCHEMA_VERSION_UNSPECIFIED` defaults to `EXPORT_V3`. |
| `filter` | string | A filter to reduce results to a specific subset. Useful for exporting conversations with specific properties. |
| `kmsKey` | string | A fully qualified KMS key name for BigQuery tables protected by CMEK. Format: projects/{project}/locations/{location}/keyRings/{keyring}/cryptoKeys/{key}/cryptoKeyVersions/{version} |
| `parent` | string | Required. The parent resource to export data from. |
| `writeDisposition` | string enum | Options for what to do if the destination table already exists. `WRITE_TRUNCATE`: "If the table already exists, BigQuery will overwrite the table data and use the schema from the load." `WRITE_APPEND`: "If the table already exists, BigQuery will append data to the table." Set `WRITE_APPEND` to keep existing rows. Values: `WRITE_DISPOSITION_UNSPECIFIED`, `WRITE_TRUNCATE`, `WRITE_APPEND`. `WRITE_DISPOSITION_UNSPECIFIED` defaults to `WRITE_TRUNCATE`. |

### `GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequestBigQueryDestination` fields

| Field | Type | Description |
|---|---|---|
| `dataset` | string | Required. The name of the BigQuery dataset that the snapshot result should be exported to. If this dataset does not exist, the export call returns an INVALID_ARGUMENT error. |
| `projectId` | string | A project ID or number. If specified, then export will attempt to write data to this project instead of the resource project. Otherwise, the resource project will be used. |
| `table` | string | The BigQuery table name to which the insights data should be written. If this table does not exist, the export call returns an INVALID_ARGUMENT error. |

### `GoogleCloudContactcenterinsightsV1mainExportIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainExportIssueModelRequest | The original export request. |

### `GoogleCloudContactcenterinsightsV1mainExportIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `gcsDestination` | GoogleCloudContactcenterinsightsV1mainExportIssueModelRequestGcsDestination | Google Cloud Storage URI to export the issue model to. |
| `name` | string | Required. The issue model to export. |

### `GoogleCloudContactcenterinsightsV1mainExportIssueModelRequestGcsDestination` fields

| Field | Type | Description |
|---|---|---|
| `objectUri` | string | Required. Format: `gs://<bucket-name>/<object-name>` |

### `GoogleCloudContactcenterinsightsV1mainFaqAnswerData` fields

| Field | Type | Description |
|---|---|---|
| `answer` | string | The piece of text from the `source` knowledge base document. |
| `confidenceScore` | number (float) | The system's confidence score that this answer is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the FAQ answer and the document that it originates from. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `question` | string | The corresponding FAQ question. |
| `source` | string | The knowledge document that this answer was extracted from. Format: projects/{project}/knowledgeBases/{knowledge_base}/documents/{document}. |

### `GoogleCloudContactcenterinsightsV1mainFeedbackLabel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Create time of the label. |
| `label` | string | String label used for Topic Modeling. |
| `labeledResource` | string | Name of the resource to be labeled. Supported resources are: \* `projects/{project}/locations/{location}/qaScorecards/{scorecard}/revisions/{revision}/qaQuestions/{question}` \* `projects/{project}/locations/{location}/issueModels/{issue_model}` \* `projects/{project}/locations/{location}/generators/{generator_id}` |
| `name` | string | Immutable. Resource name of the FeedbackLabel. Format: projects/{project}/locations/{location}/conversations/{conversation}/feedbackLabels/{feedback_label} |
| `qaAnswerLabel` | GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerValue | QaAnswer label used for Quality AI example conversations. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. Update time of the label. |

### `GoogleCloudContactcenterinsightsV1mainGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `audioUri` | string | Immutable. Deprecated: Use `audio_uris` instead. Cloud Storage URI that points to a file that contains the conversation audio. REST JSON field name of the replacement (a separate field with its own type; see its row): `audioUris` (`audio_uris` in the description). |
| `audioUris` | `array<string>` | Immutable. Cloud Storage URIs that point to files that contain the conversation audio. Supports both single audio files and multi-leg session recordings (e.g., call transfers, rolling recording buffers). |
| `transcriptUri` | string | Immutable. Cloud Storage URI that points to a file that contains the conversation transcript. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscript` fields

| Field | Type | Description |
|---|---|---|
| `conversationId` | string | The conversation id of the chart. |
| `createTime` | string (google-datetime) | Output only. The create time of the conversation. |
| `messages` | `array<GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessage>` | Ordered list of messages, including user inputs and system responses. |
| `updateTime` | string (google-datetime) | Output only. The update time of the conversation. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessage` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. For user messages, this is the time at which the system received the message. For system messages, this is the time at which the system generated the message. |
| `messageId` | string | The message id of the message. |
| `systemMessageWrapper` | GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessages | A wrapper for system messages per turn. |
| `userMessage` | GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageUserMessage | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessage` fields

| Field | Type | Description |
|---|---|---|
| `chartSpec` | `map<string, any>` | Chart spec from LLM |
| `generatedSqlQuery` | string | Raw SQL from LLM, before templatization |
| `textMessage` | GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessageTextOutput | A direct natural language response to the user message. |
| `userProvidedChartSpec` | `map<string, any>` | Optional. User provided chart spec |
| `userProvidedSqlQuery` | string | Optional. User provided SQL query |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessageTextOutput` fields

| Field | Type | Description |
|---|---|---|
| `text` | `array<string>` | The parts of the message. |
| `textType` | string enum | The type of the text message. Values: `TYPE_UNSPECIFIED`, `THOUGHT`, `FINAL_RESPONSE`, `PROGRESS`. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessages` fields

| Field | Type | Description |
|---|---|---|
| `systemMessages` | `array<GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageSystemMessage>` | A message from the system in response to the user. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscriptMessageUserMessage` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | A message from the user that is interacting with the system. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `errorMessages` | `array<GoogleRpcStatus>` | The error message when the generative insights request fails. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponse` fields

| Field | Type | Description |
|---|---|---|
| `generativeResponses` | `array<GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponse>` | The full list of generative responses. Each response is ordered by time. |
| `timeZone` | string | The time zone name from the IANA Time Zone Database (https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `timeZone` (`time_zone` in the description) when the chart SQL supports time zones, otherwise `"UTC"`. |
| `transcript` | GoogleCloudContactcenterinsightsV1mainGenerativeInsightConversationTranscript | The transcript of the generative insights conversation. |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponse` fields

| Field | Type | Description |
|---|---|---|
| `chartSpec` | `map<string, any>` | The chart spec for the data. This will be specified in the vega-lite or vega format. |
| `generatedSqlQuery` | string | The generated SQL query from the LLM. Will be populated during the chart building phase. The generated SQL will be cached in the corresponding chart resource. |
| `textMessage` | GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponseTextOutput | The text output from the LLM. Will be populated during the chart building phase. For a reloaded chart, this will NOT be populated. May contain THOUGHT or a FINAL response or some in-progress response. |
| `textOutput` | string | The text output from the LLM. Will be populated during the chart building phase. For a reloaded chart, this will NOT be populated. May contain THOUGHT or a FINAL response or some in-progress response. `textMessage` has the same description; the Discovery document does not link the two fields. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponseTextOutput` fields

| Field | Type | Description |
|---|---|---|
| `text` | `array<string>` | The text output from the LLM. |
| `textType` | string enum | The type of text output. Values: `TYPE_UNSPECIFIED`, `THOUGHT`, `FINAL_RESPONSE`, `PROGRESS`. |

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was created. |
| `endTime` | string (google-datetime) | The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainImportIssueModelRequest | The original import request. |

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `createNewModel` | boolean | Optional. If set to true, will create an issue model from the imported file with randomly generated IDs for the issue model and corresponding issues. Otherwise, replaces an existing model with the same ID as the file. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1mainImportIssueModelRequestGcsSource | Google Cloud Storage source message. |
| `parent` | string | Required. The parent resource of the issue model. |

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `objectUri` | string | Required. Format: `gs://<bucket-name>/<object-name>` |

### `GoogleCloudContactcenterinsightsV1mainImportIssueModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | GoogleCloudContactcenterinsightsV1mainIssueModel | The issue model that was imported. |

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `ingestConversationsStats` | GoogleCloudContactcenterinsightsV1mainIngestConversationsMetadataIngestConversationsStats | Output only. Statistics for IngestConversations operation. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during ingest operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1mainIngestConversationsRequest | Output only. The original request for ingest. |
| `sampledConversations` | `array<string>` | Output only. Stores the conversation resources produced by ingest sampling operations. |

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsMetadataIngestConversationsStats` fields

| Field | Type | Description |
|---|---|---|
| `duplicatesSkippedCount` | integer (int32) | Output only. The number of objects skipped because another conversation with the same transcript uri had already been ingested. |
| `failedIngestCount` | integer (int32) | Output only. The number of objects which were unable to be ingested due to errors. The errors are populated in the `partialErrors` of `IngestConversationsMetadata` (`partial_errors` in the description) field. |
| `processedObjectCount` | integer (int32) | Output only. The number of objects processed during the ingest operation. |
| `successfulIngestCount` | integer (int32) | Output only. The number of new conversations added during this ingest operation. |

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversationConfig` | GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestConversationConfig | Configuration that applies to all conversations. |
| `gcsSource` | GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestGcsSource | A cloud storage bucket source. Note that any previously ingested objects from the source will be skipped to avoid duplication. |
| `parent` | string | Required. The parent resource for new conversations. |
| `redactionConfig` | GoogleCloudContactcenterinsightsV1mainRedactionConfig | Optional. DLP settings for transcript redaction. Optional, will default to the config specified in Settings. |
| `sampleSize` | integer (int32) | Optional. If set, this fields indicates the number of objects to ingest from the Cloud Storage bucket. If empty, the entire bucket will be ingested. Unless they are first deleted, conversations produced through sampling won't be ingested by subsequent ingest requests. |
| `speechConfig` | GoogleCloudContactcenterinsightsV1mainSpeechConfig | Optional. Default Speech-to-Text configuration. Optional, will default to the config specified in Settings. |
| `transcriptObjectConfig` | GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestTranscriptObjectConfig | Configuration for when `source` contains conversation transcripts. |

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestConversationConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentChannel` | integer (int32) | Optional. Indicates which of the channels, 1 or 2, contains the agent. Note that this must be set for conversations to be properly displayed and analyzed. |
| `agentId` | string | Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `gcsSource.metadataBucketUri` (`metadata_bucket_uri` in the description). |
| `customerChannel` | integer (int32) | Optional. Indicates which of the channels, 1 or 2, contains the customer (corrected; the Discovery text says "the agent"; see Notes). Note that this must be set for conversations to be properly displayed and analyzed. |

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestGcsSource` fields

| Field | Type | Description |
|---|---|---|
| `audioBucketUri` | string | Optional. The Cloud Storage path to the conversation audio file. Note that: \[1\] Audio files will be transcribed if not already. \[2\] Audio files and transcript files must be in separate buckets / folders. \[3\] A source file and its corresponding audio file must share the same name to be properly ingested, E.g. `gs://bucket/transcript/conversation1.json` and `gs://bucket/audio/conversation1.mp3`. |
| `bucketObjectType` | string enum | Optional. Specifies the type of the objects in `bucketUri` (`bucket_uri` in the description). Avoid passing this. This is inferred from the `transcriptBucketUri` (`transcript_bucket_uri` in the description), `audioBucketUri` (`audio_bucket_uri` in the description). Values: `BUCKET_OBJECT_TYPE_UNSPECIFIED`, `TRANSCRIPT`, `AUDIO`. `BUCKET_OBJECT_TYPE_UNSPECIFIED` defaults to `TRANSCRIPT`. |
| `bucketUri` | string | Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcriptBucketUri` (`transcript_bucket_uri` in the description) or `audioBucketUri` (`audio_bucket_uri` in the description). |
| `customMetadataKeys` | `array<string>` | Optional. Custom keys to extract as conversation labels from metadata files in `metadataBucketUri` (`metadata_bucket_uri` in the description). Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation. |
| `metadataBucketUri` | string | Optional. The Cloud Storage path to the conversation metadata. Note that: \[1\] Metadata files are expected to be in JSON format. \[2\] Metadata and source files (transcripts or audio) must be in separate buckets / folders. \[3\] A source file and its corresponding metadata file must share the same name to be properly ingested, E.g. `gs://bucket/audio/conversation1.mp3` and `gs://bucket/metadata/conversation1.json`. |
| `transcriptBucketUri` | string | Optional. The Cloud Storage path to the conversation transcripts. Note that: \[1\] Transcript files are expected to be in JSON format. \[2\] Transcript, audio, metadata files must be in separate buckets / folders. \[3\] A source file and its corresponding metadata file must share the same name to be properly ingested, E.g. `gs://bucket/audio/conversation1.mp3` and `gs://bucket/metadata/conversation1.json`. |

### `GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestTranscriptObjectConfig` fields

| Field | Type | Description |
|---|---|---|
| `medium` | string enum | Required. The medium transcript objects represent. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |

### `GoogleCloudContactcenterinsightsV1mainInitializeEncryptionSpecMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during initializing operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1mainInitializeEncryptionSpecRequest | Output only. The original request for initialization. |

### `GoogleCloudContactcenterinsightsV1mainInitializeEncryptionSpecRequest` fields

| Field | Type | Description |
|---|---|---|
| `encryptionSpec` | GoogleCloudContactcenterinsightsV1mainEncryptionSpec | Required. The encryption spec used for CMEK encryption. It is required that the kms key is in the same region as the endpoint. The same key will be used for all provisioned resources, if encryption is available. The key field of `EncryptionSpec` is `kmsKey`. Whether this request accepts an empty key is not confirmed; see Notes. |

### `GoogleCloudContactcenterinsightsV1mainIntent` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the intent. |
| `id` | string | The unique identifier of the intent. |

### `GoogleCloudContactcenterinsightsV1mainIntentMatchData` fields

| Field | Type | Description |
|---|---|---|
| `intentUniqueId` | string | The id of the matched intent. Can be used to retrieve the corresponding intent information. |

### `GoogleCloudContactcenterinsightsV1mainIssue` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this issue was created. |
| `displayDescription` | string | Representative description of the issue. |
| `displayName` | string | The representative name for the issue. |
| `name` | string | Immutable. The resource name of the issue. Format: projects/{project}/locations/{location}/issueModels/{issue_model}/issues/{issue} |
| `sampleUtterances` | `array<string>` | Output only. Resource names of the sample representative utterances that match to this issue. |
| `updateTime` | string (google-datetime) | Output only. The most recent time that this issue was updated. |

### `GoogleCloudContactcenterinsightsV1mainIssueAssignment` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Immutable. Display name of the assigned issue. This field is set at time of analysis and immutable since then. |
| `issue` | string | Resource name of the assigned issue. |
| `score` | number (double) | Score indicating the likelihood of the issue assignment. currently bounded on \[0,1\]. |

### `GoogleCloudContactcenterinsightsV1mainIssueMatchData` fields

| Field | Type | Description |
|---|---|---|
| `issueAssignment` | GoogleCloudContactcenterinsightsV1mainIssueAssignment | Information about the issue's assignment. |

### `GoogleCloudContactcenterinsightsV1mainIssueModel` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which this issue model was created. |
| `displayName` | string | The representative name for the issue model. |
| `inputDataConfig` | GoogleCloudContactcenterinsightsV1mainIssueModelInputDataConfig | Configs for the input data that used to create the issue model. |
| `issueCount` | string (int64) | Output only. Number of issues in this issue model. |
| `languageCode` | string | Language of the model. |
| `modelType` | string enum | Type of the model. Values: `MODEL_TYPE_UNSPECIFIED`, `TYPE_V1`, `TYPE_V2`. |
| `name` | string | Immutable. The resource name of the issue model. Format: projects/{project}/locations/{location}/issueModels/{issue_model} |
| `state` | string enum | Output only. State of the model. Values: `STATE_UNSPECIFIED`, `UNDEPLOYED`, `DEPLOYING`, `DEPLOYED`, `UNDEPLOYING`, `DELETING`. |
| `trainingStats` | GoogleCloudContactcenterinsightsV1mainIssueModelLabelStats | Output only. Immutable. The issue model's label statistics on its training data. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the issue model was updated. |

### `GoogleCloudContactcenterinsightsV1mainIssueModelInputDataConfig` fields

| Field | Type | Description |
|---|---|---|
| `filter` | string | A filter to reduce the conversations used for training the model to a specific subset. Refer to https://cloud.google.com/contact-center/insights/docs/filtering for details. |
| `medium` | string enum | Medium of conversations used in training data. This field is being deprecated. To specify the medium to be used in training a new issue model, set the `medium` field on `filter`. `filter` is a string expression, for example `medium="CHAT"`; see Notes. Values: `MEDIUM_UNSPECIFIED`, `PHONE_CALL`, `CHAT`. |
| `trainingConversationsCount` | string (int64) | Output only. Number of conversations used in training. Output only. |

### `GoogleCloudContactcenterinsightsV1mainIssueModelLabelStats` fields

| Field | Type | Description |
|---|---|---|
| `analyzedConversationsCount` | string (int64) | Number of conversations the issue model has analyzed at this point in time. |
| `issueStats` | `map<string, GoogleCloudContactcenterinsightsV1mainIssueModelLabelStatsIssueStats>` | Statistics on each issue. Key is the issue's resource name. |
| `unclassifiedConversationsCount` | string (int64) | Number of analyzed conversations for which no issue was applicable at this point in time. |

### `GoogleCloudContactcenterinsightsV1mainIssueModelLabelStatsIssueStats` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Display name of the issue. |
| `issue` | string | Issue resource. Format: projects/{project}/locations/{location}/issueModels/{issue_model}/issues/{issue} |
| `labeledConversationsCount` | string (int64) | Number of conversations attached to the issue at this point in time. |

### `GoogleCloudContactcenterinsightsV1mainIssueModelResult` fields

| Field | Type | Description |
|---|---|---|
| `issueModel` | string | Issue model that generates the result. Format: projects/{project}/locations/{location}/issueModels/{issue_model} |
| `issues` | `array<GoogleCloudContactcenterinsightsV1mainIssueAssignment>` | All the matched issues. |

### `GoogleCloudContactcenterinsightsV1mainListAllFeedbackLabelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1mainFeedbackLabel>` | The feedback labels that match the request. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudContactcenterinsightsV1mainListFeedbackLabelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `feedbackLabels` | `array<GoogleCloudContactcenterinsightsV1mainFeedbackLabel>` | The feedback labels that match the request. |
| `nextPageToken` | string | The next page token. |

### `GoogleCloudContactcenterinsightsV1mainPhraseMatchData` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The human-readable name of the phrase matcher. |
| `phraseMatcher` | string | The unique identifier (the resource name) of the phrase matcher. |

### `GoogleCloudContactcenterinsightsV1mainQaAnswer` fields

| Field | Type | Description |
|---|---|---|
| `answerSources` | `array<GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerSource>` | Lists all answer sources containing one or more answer values of a specific source type, e.g., all system-generated answer sources, or all manual edit answer sources. |
| `answerValue` | GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerValue | The main answer value, incorporating any manual edits if they exist (corrected from the public proto; see Notes). How multiple answer values are returned is not confirmed; see Notes. |
| `conversation` | string | The conversation the answer applies to. |
| `qaQuestion` | string | The QaQuestion answered by this answer. |
| `questionBody` | string | Question text. E.g., "Did the agent greet the customer?" |
| `tags` | `array<string>` | User-defined list of arbitrary tags. Matches the value from QaScorecard.ScorecardQuestion.tags. Used for grouping/organization and for weighting the score of each answer. |

### `GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerSource` fields

| Field | Type | Description |
|---|---|---|
| `answerValue` | GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerValue | The answer value from this source. How multiple answer values are returned is not confirmed; see Notes. |
| `sourceType` | string enum | What created the answer. Values: `SOURCE_TYPE_UNSPECIFIED`, `SYSTEM_GENERATED`, `MANUAL_EDIT`. |

### `GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerValue` fields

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

### `GoogleCloudContactcenterinsightsV1mainQaQuestionTag` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time at which the question tag was created. |
| `displayName` | string | Required. A user-specified display name for the tag. |
| `name` | string | Identifier. Resource name for the QaQuestionTag Format projects/{project}/locations/{location}/qaQuestionTags/{qa_question_tag} In the above format, the last segment, i.e., qa_question_tag, is a server-generated ID corresponding to the tag resource. |
| `qaQuestionIds` | `array<string>` | Optional. The list of Scorecard Question IDs that the tag applies to. Each QaQuestionId is represented as a full resource name containing the Question ID. Lastly, Since a tag may not necessarily be referenced by any Scorecard Questions, we treat this field as optional. |
| `satisfiesPzi` | boolean | Output only. Whether this resource is zone isolated. |
| `satisfiesPzs` | boolean | Output only. Whether this resource is zone separated. |
| `updateTime` | string (google-datetime) | Output only. The most recent time at which the question tag was updated. |

### `GoogleCloudContactcenterinsightsV1mainQaScorecardResult` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | ID of the agent that handled the conversation. |
| `conversation` | string | The conversation scored by this result. |
| `createTime` | string (google-datetime) | Output only. The timestamp that the revision was created. |
| `name` | string | Identifier. The name of the scorecard result. Format: projects/{project}/locations/{location}/qaScorecardResults/{qa_scorecard_result} |
| `normalizedScore` | number (double) | The normalized score, which is the score divided by the potential score. Any manual edits are included if they exist. |
| `potentialScore` | number (double) | The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation. |
| `qaAnswers` | `array<GoogleCloudContactcenterinsightsV1mainQaAnswer>` | Set of QaAnswers represented in the result. |
| `qaScorecardRevision` | string | The QaScorecardRevision scored by this result. |
| `qaTagResults` | `array<GoogleCloudContactcenterinsightsV1mainQaScorecardResultQaTagResult>` | Collection of tags and their scores. |
| `score` | number (double) | The overall numerical score of the result, incorporating any manual edits if they exist. |
| `scoreSources` | `array<GoogleCloudContactcenterinsightsV1mainQaScorecardResultScoreSource>` | List of all individual score sets. |

### `GoogleCloudContactcenterinsightsV1mainQaScorecardResultQaTagResult` fields

| Field | Type | Description |
|---|---|---|
| `normalizedScore` | number (double) | The normalized score the tag applies to. |
| `potentialScore` | number (double) | The potential score the tag applies to. |
| `score` | number (double) | The score the tag applies to. |
| `tag` | string | The tag the score applies to. |

### `GoogleCloudContactcenterinsightsV1mainQaScorecardResultScoreSource` fields

| Field | Type | Description |
|---|---|---|
| `normalizedScore` | number (double) | The normalized score, which is the score divided by the potential score. |
| `potentialScore` | number (double) | The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation. |
| `qaTagResults` | `array<GoogleCloudContactcenterinsightsV1mainQaScorecardResultQaTagResult>` | Collection of tags and their scores. |
| `score` | number (double) | The overall numerical score of the result. |
| `sourceType` | string enum | What created the score. Values: `SOURCE_TYPE_UNSPECIFIED`, `SYSTEM_GENERATED_ONLY`, `INCLUDES_MANUAL_EDITS`. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `resultIsTruncated` | boolean | Whether the result rows were truncated because the result row size is too large to materialize. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponse` fields

| Field | Type | Description |
|---|---|---|
| `location` | string | Required. The location of the data. "projects/{project}/locations/{location}" |
| `macroAverageSlice` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSlice | The macro average slice contains aggregated averages across all selected dimensions. i.e. if group_by agent and scorecard_id is specified, this field will contain the average across all agents and all scorecards. This field is only populated if the request specifies a Dimension. |
| `slices` | `array<GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSlice>` | A slice contains a total and (if the request specified a time granularity) a time series of metric values. Each slice contains a unique combination of the cardinality of dimensions from the request. |
| `updateTime` | string (google-datetime) | The metrics last update time. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSlice` fields

| Field | Type | Description |
|---|---|---|
| `dimensions` | `array<GoogleCloudContactcenterinsightsV1mainDimension>` | A unique combination of dimensions that this slice represents. |
| `timeSeries` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceTimeSeries | A time series of metric values. This is only populated if the request specifies a time granularity other than NONE. |
| `total` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPoint | The total metric value. The interval of this data point is \[starting create time, ending create time) from the request. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPoint` fields

| Field | Type | Description |
|---|---|---|
| `conversationMeasure` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointConversationMeasure | The measure related to conversations. |
| `dialogflowInteractionMeasure` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointDialogflowInteractionMeasure | The measure related to dialogflow interactions. |
| `interval` | GoogleTypeInterval | The interval that this data point represents. \* If this is the total data point, the interval is \[starting create time, ending create time) from the request. \* If this a data point from the time series, the interval is \[time, time + time granularity from the request). |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointConversationMeasure` fields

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
| `qaTagScores` | `array<GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointConversationMeasureQaTagScore>` | Average QA normalized score for all the tags. |
| `summarizationSuggestionEditRatio` | number (double) | Proportion of summarization suggestions that were manually edited. |
| `summarizationSuggestionResultCount` | integer (int32) | Count of summarization suggestions results. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointConversationMeasureQaTagScore` fields

| Field | Type | Description |
|---|---|---|
| `averageTagNormalizedScore` | number (double) | Average tag normalized score per tag. |
| `tag` | string | Tag name. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointDialogflowInteractionMeasure` fields

| Field | Type | Description |
|---|---|---|
| `percentileAudioInAudioOutLatency` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointPercentileResult | The percentile result for audio in audio out latency in milliseconds per dialogflow interaction level. |
| `percentileEndToEndLatency` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointPercentileResult | The percentile result for end to end chat latency in milliseconds per dialogflow interaction level. |
| `percentileLlmCallLatency` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointPercentileResult | The percentile result for LLM latency in milliseconds per dialogflow interaction level. |
| `percentileToolUseLatency` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointPercentileResult | The percentile result for tool use latency in milliseconds per dialogflow interaction level. |
| `percentileTtsLatency` | GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointPercentileResult | The percentile result for TTS latency in milliseconds per dialogflow interaction level. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPointPercentileResult` fields

| Field | Type | Description |
|---|---|---|
| `p50` | number (double) | The 50th percentile value. |
| `p90` | number (double) | The 90th percentile value. |
| `p99` | number (double) | The 99th percentile value. |

### `GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceTimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `dataPoints` | `array<GoogleCloudContactcenterinsightsV1mainQueryMetricsResponseSliceDataPoint>` | The data points that make up the time series . |

### `GoogleCloudContactcenterinsightsV1mainQueryPerformanceOverviewResponse` fields

| Field | Type | Description |
|---|---|---|
| `summaryText` | string | The summary text of the performance. |

### `GoogleCloudContactcenterinsightsV1mainRedactionConfig` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplate` | string | The fully-qualified DLP deidentify template resource name. Format: `projects/{project}/deidentifyTemplates/{template}` |
| `inspectTemplate` | string | The fully-qualified DLP inspect template resource name. Format: `projects/{project}/locations/{location}/inspectTemplates/{template}` |

### `GoogleCloudContactcenterinsightsV1mainRuntimeAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `annotationId` | string | The unique identifier of the annotation. Format: projects/{project}/locations/{location}/conversationDatasets/{dataset}/conversationDataItems/{data_item}/conversationAnnotations/{annotation} |
| `answerFeedback` | GoogleCloudContactcenterinsightsV1mainAnswerFeedback | The feedback that the customer has about the answer in `data`. |
| `articleSuggestion` | GoogleCloudContactcenterinsightsV1mainArticleSuggestionData | Agent Assist Article Suggestion data. |
| `cesEndSessionAnnotation` | GoogleCloudContactcenterinsightsV1mainCesEndSessionAnnotation | The CES end session annotation. |
| `cesTurnAnnotation` | GoogleCloudContactcenterinsightsV1mainCesTurnAnnotation | The CES turn annotation. |
| `conversationSummarizationSuggestion` | GoogleCloudContactcenterinsightsV1mainConversationSummarizationSuggestionData | Conversation summarization suggestion data. |
| `createTime` | string (google-datetime) | The time at which this annotation was created. |
| `dialogflowInteraction` | GoogleCloudContactcenterinsightsV1mainDialogflowInteractionData | Dialogflow interaction data. |
| `endBoundary` | GoogleCloudContactcenterinsightsV1mainAnnotationBoundary | The boundary in the conversation where the annotation ends, inclusive. |
| `faqAnswer` | GoogleCloudContactcenterinsightsV1mainFaqAnswerData | Agent Assist FAQ answer data. |
| `smartComposeSuggestion` | GoogleCloudContactcenterinsightsV1mainSmartComposeSuggestionData | Agent Assist Smart Compose suggestion data. |
| `smartReply` | GoogleCloudContactcenterinsightsV1mainSmartReplyData | Agent Assist Smart Reply data. |
| `startBoundary` | GoogleCloudContactcenterinsightsV1mainAnnotationBoundary | The boundary in the conversation where the annotation starts, inclusive. |
| `userInput` | GoogleCloudContactcenterinsightsV1mainRuntimeAnnotationUserInput | Explicit input used for generating the answer |

### `GoogleCloudContactcenterinsightsV1mainRuntimeAnnotationUserInput` fields

| Field | Type | Description |
|---|---|---|
| `generatorName` | string | The resource name of associated generator. Format: `projects/<Project ID>/locations/<Location ID>/generators/<Generator ID>` |
| `query` | string | Query text. Article Search uses this to store the input query used to generate the search results. |
| `querySource` | string enum | Query source for the answer. Values: `QUERY_SOURCE_UNSPECIFIED`, `AGENT_QUERY`, `SUGGESTED_QUERY`. |

### `GoogleCloudContactcenterinsightsV1mainSampleConversationsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `partialErrors` | `array<GoogleRpcStatus>` | Output only. Partial errors during sample conversations operation that might cause the operation output to be incomplete. |
| `request` | GoogleCloudContactcenterinsightsV1mainSampleConversationsRequest | Output only. The original request for sample conversations to dataset. |
| `sampleConversationsStats` | GoogleCloudContactcenterinsightsV1mainSampleConversationsMetadataSampleConversationsStats | Output only. Statistics for SampleConversations operation. |

### `GoogleCloudContactcenterinsightsV1mainSampleConversationsMetadataSampleConversationsStats` fields

| Field | Type | Description |
|---|---|---|
| `failedSampleCount` | integer (int32) | Output only. The number of objects which were unable to be sampled due to errors. The errors are populated in the `partialErrors` of `SampleConversationsMetadata` (`partial_errors` in the description) field. |
| `successfulSampleCount` | integer (int32) | Output only. The number of new conversations added during this sample operation. |

### `GoogleCloudContactcenterinsightsV1mainSampleConversationsRequest` fields

| Field | Type | Description |
|---|---|---|
| `destinationDataset` | GoogleCloudContactcenterinsightsV1mainDataset | The dataset resource to copy the sampled conversations to. |
| `parent` | string | Required. The parent resource of the dataset. |
| `sampleRule` | GoogleCloudContactcenterinsightsV1mainSampleRule | Optional. The sample rule used for sampling conversations. |

### `GoogleCloudContactcenterinsightsV1mainSampleRule` fields

| Field | Type | Description |
|---|---|---|
| `conversationFilter` | string | To specify the filter for the conversions that should apply this sample rule. An empty filter means this sample rule applies to all conversations. |
| `dimension` | string | Optional. Group by dimension to sample the conversation. If no dimension is provided, the sampling will be applied to the project level. Current supported dimensions is 'quality_metadata.agent_info.agent_id'. |
| `samplePercentage` | number (double) | Percentage of conversations that we should sample based on the dimension between \[0, 100\]. |
| `sampleRow` | string (int64) | Number of the conversations that we should sample based on the dimension. |

### `GoogleCloudContactcenterinsightsV1mainSentimentData` fields

| Field | Type | Description |
|---|---|---|
| `magnitude` | number (float) | A non-negative number from 0 to infinity which represents the absolute magnitude of sentiment regardless of score. |
| `score` | number (float) | The sentiment score between -1.0 (negative) and 1.0 (positive). |

### `GoogleCloudContactcenterinsightsV1mainSmartComposeSuggestionData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (double) | The system's confidence score that this suggestion is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Smart Compose suggestion and the document from which it originates. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `suggestion` | string | The content of the suggestion. |

### `GoogleCloudContactcenterinsightsV1mainSmartReplyData` fields

| Field | Type | Description |
|---|---|---|
| `confidenceScore` | number (double) | The system's confidence score that this reply is a good match for this conversation, ranging from 0.0 (completely uncertain) to 1.0 (completely certain). |
| `metadata` | `map<string, string>` | Map that contains metadata about the Smart Reply and the document from which it originates. |
| `queryRecord` | string | The name of the answer record. Format: projects/{project}/locations/{location}/answerRecords/{answer_record} |
| `reply` | string | The content of the reply. |

### `GoogleCloudContactcenterinsightsV1mainSpeechConfig` fields

| Field | Type | Description |
|---|---|---|
| `disableWordTimeOffsets` | boolean | Whether to disable word time offsets. If true, the `enable_word_time_offsets` field in the recognition config will be set to false. |
| `speechRecognizer` | string | The fully-qualified Speech Recognizer resource name. Format: `projects/{project}/locations/{location}/recognizers/{recognizer}` (corrected; see Notes) |

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `dataset` | string | The dataset used for sampling conversations. |
| `stats` | GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadataFullConversationCorrelationStats | The statistics for the operation. |

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadataFullConversationCorrelationStats` fields

| Field | Type | Description |
|---|---|---|
| `conversationCorrelationErrors` | `array<GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError>` | A list of errors that occurred during correlation, one for each conversation that failed. |
| `correlatedConversationsCount` | integer (int32) | The number of conversations correlated. |
| `failedConversationsCount` | integer (int32) | The number of conversations that failed correlation. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during test correlation config operation that might cause the operation output to be incomplete. |
| `sampledConversationsCount` | integer (int32) | The number of conversations sampled. |

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigMetadataFullConversationCorrelationStatsConversationCorrelationError` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | string | The conversation resource name that had an error during correlation. |
| `status` | GoogleRpcStatus | The error status. |

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `detailedResults` | GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigResponseDetailedCorrelationResults | Results for the DETAILED_SYNC execution mode. |
| `partialErrors` | `array<GoogleRpcStatus>` | Partial errors during test correlation config operation that might cause the operation output to be incomplete. |

### `GoogleCloudContactcenterinsightsV1mainTestCorrelationConfigResponseDetailedCorrelationResults` fields

| Field | Type | Description |
|---|---|---|
| `constraintResults` | `array<GoogleCloudContactcenterinsightsV1mainConstraintEvaluationResult>` | A list of constraint evaluation results for each pair of conversations. |
| `joinKeyResults` | `array<GoogleCloudContactcenterinsightsV1mainConversationCorrelationResult>` | A list of join key correlation results for each conversation tested. |

### `GoogleCloudContactcenterinsightsV1mainUndeployIssueModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainUndeployIssueModelRequest | The original request for undeployment. |

### `GoogleCloudContactcenterinsightsV1mainUndeployIssueModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. The issue model to undeploy. |

### `GoogleCloudContactcenterinsightsV1mainUpdateQaQuestionTagMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainUpdateQaQuestionTagRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1mainUpdateQaQuestionTagRequest` fields

| Field | Type | Description |
|---|---|---|
| `qaQuestionTag` | GoogleCloudContactcenterinsightsV1mainQaQuestionTag | Required. The QaQuestionTag to update. |
| `updateMask` | string (google-fieldmask) | Optional. The list of fields to be updated. All possible fields can be updated by passing `*`, or a subset of the following updateable fields can be provided: `qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes. |

### `GoogleCloudContactcenterinsightsV1mainUploadConversationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `analysisOperation` | string | Output only. The operation name for a successfully created analysis operation, if any. |
| `appliedRedactionConfig` | GoogleCloudContactcenterinsightsV1mainRedactionConfig | Output only. The redaction config applied to the uploaded conversation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `request` | GoogleCloudContactcenterinsightsV1mainUploadConversationRequest | Output only. The original request. |

### `GoogleCloudContactcenterinsightsV1mainUploadConversationRequest` fields

| Field | Type | Description |
|---|---|---|
| `conversation` | GoogleCloudContactcenterinsightsV1mainConversation | Required. The conversation resource to create. |
| `conversationId` | string | Optional. A unique ID for the new conversation. This ID will become the final component of the conversation's resource name. If no ID is specified, a server-generated ID will be used. This value should be 4-64 characters and must match the regular expression `^[a-z0-9-]{4,64}$`. Valid characters are lowercase letters, digits and `-` (digits restored; see Notes) |
| `parent` | string | Required. The parent resource of the conversation. |
| `redactionConfig` | GoogleCloudContactcenterinsightsV1mainRedactionConfig | Optional. DLP settings for transcript redaction. Will default to the config specified in Settings. |
| `speechConfig` | GoogleCloudContactcenterinsightsV1mainSpeechConfig | Optional. Speech-to-Text configuration. Will default to the config specified in Settings. |

### `GoogleIamV1AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<GoogleIamV1AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `GoogleIamV1AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `GoogleIamV1Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GoogleTypeExpr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `GoogleIamV1Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<GoogleIamV1AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<GoogleIamV1Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `GoogleIamV1SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | GoogleIamV1Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `GoogleIamV1TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `GoogleIamV1TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `GoogleLongrunningListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<GoogleLongrunningOperation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. The REST query parameter is `returnPartialSuccess` on `operations.list`; per its description, it is not supported by default and returns `UNIMPLEMENTED` unless the service documents support for it. For example, when attempting to list all resources across all supported locations. This example is common `google.longrunning` text; whether this API accepts `-` in place of a location is not confirmed. |

### `GoogleLongrunningOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeExpr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `GoogleTypeInterval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `startTime` | string (google-datetime) | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |

### `GoogleTypeMoney` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

## Notes

- Generated from the Discovery document(s) v1 of `contactcenterinsights` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/contactcenterinsights.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/contactcenterinsights.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the Discovery document: `IngestConversationsRequest.ConversationConfig.customerChannel` repeats the `agentChannel` text "contains the agent" (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). `Conversation.CallMetadata.customerChannel` is "The audio channel that contains the customer." (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto).
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- `IssueModelInputDataConfig.filter` is a string, so the medium is part of the filter expression: the [official topic modeling request](https://docs.cloud.google.com/gemini-enterprise-cx/insights/topic-modeling) sends `"filter": "medium=\"CHAT\""`.
- Corrected from the Discovery document: `QaAnswer.answerValue` reads "The answer value from this source.", the text of `QaAnswerAnswerSource.answerValue`. The [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) says "The main answer value, incorporating any manual edits if they exist." `V1alpha1` and `V1main` have the same fields but no public proto.
- Source inconsistency: the `updateMask` description of `UpdateQaQuestionTagRequest` and of `qaQuestionTags.patch` lists "`qa_question_tag_name` - the name of the tag", but `QaQuestionTag` has `name` and `displayName` and no such field. The type is not in the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), so which field it stands for is not confirmed. The other listed path, `qaQuestionIds`, is a field of `QaQuestionTag`. No update was sent to the API, so whether the server accepts either path is not measured.
- Added to the Discovery description of `ListOperationsResponse.unreachable`: the REST name and conditions of `returnPartialSuccess`, from the `operations.list` parameter description.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto): the `objectUri` format of `ExportIssueModelRequest.GcsDestination` and `ImportIssueModelRequest.GcsSource` lost its angle-bracket placeholders in the Discovery document (`gs:///`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto): the format of `RuntimeAnnotationUserInput.generatorName` lost its angle-bracket placeholders in the Discovery document (`projects//locations//generators/`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text.
- Source inconsistency: the `answerValue` descriptions of `QaAnswer` and `QaAnswerAnswerSource` say "This field is populated by default, unless the question has a selection strategy configured to return multiple answer values, in which case `answer_values` will be populated instead.", but no type in the Discovery document defines `answerValues` and the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) have no `answer_values`. The REST JSON key, type and parent object for multiple values are not confirmed.
- Source inconsistency: the Discovery description of `InitializeEncryptionSpecRequest.encryptionSpec` says "If the `kms_key_name` field is left empty, no encryption will be enforced.", but `EncryptionSpec` defines `kmsKey` (`kms_key` in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), which is marked Required and says "If empty, the resource is secured by our default encryption key". The official CMEK page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/cmek) sends `kms_key` with a key name and does not show an empty key.
- Corrected from the Discovery document: `SpeechConfig.speechRecognizer` gives the format `projects/{project_id}/locations/{location}/recognizer/{recognizer}` (singular `recognizer`). The Speech-to-Text v2 proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/speech/v2/cloud_speech.proto) gives `Recognizer.name` as `projects/{project}/locations/{location}/recognizers/{recognizer}`, and the resource pattern in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto is the same.
- Corrected from the Discovery document: the ID descriptions marked "digits restored" read "Valid characters are `a-z-`", which contradicts their own regular expression `^[a-z0-9-]{4,64}$`. The [v1 proto at commit `2ebce05`](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto) has `[a-z][0-9]-` (lowercase letters, digits and `-`) for `conversation_id`, `qa_question_id`, `qa_scorecard_id` and `qa_scorecard_revision_id`; `qaQuestionTagId` and the `V1alpha1` and `V1main` copies of `UploadConversationRequest` are not in that proto, so for them the correction follows the regular expression of the same description.
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the table shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudContactcenterinsightsV1mainGcsSource.audioUri` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `audio_uris` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `audioUris` (`audio_uris` in the description).
- Deprecated: `GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponse.textOutput` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudContactcenterinsightsV1mainIssueModelInputDataConfig.medium` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "To specify the medium to be used in training a new issue model, set the `medium` field on `filter`."
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
