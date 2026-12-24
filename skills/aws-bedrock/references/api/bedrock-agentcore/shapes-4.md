---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json
---

# Amazon Bedrock AgentCore data types (bedrock-agentcore) (part 4/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-agentcore`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json#L25274-L25286 (shape `UnauthorizedException`, lines 25274-25286 of the model file, verbatim):

```json
    "com.amazonaws.bedrockagentcore#UnauthorizedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.bedrockagentcore#NonBlankString"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>This exception is thrown when the JWT bearer token is invalid or not found for OAuth bearer token based access</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 401
      }
    },
```

## Options / Props

### ABTestResults

- Kind: structure
- The statistical results of an A/B test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `analysisTimestamp` | timestamp | no |  | The timestamp when the analysis was performed. |
| `evaluatorMetrics` | list<[EvaluatorMetric](shapes-4.md#evaluatormetric)> | yes |  | The per-evaluator metrics comparing control and treatment variants. |

### CodeInterpreterStreamOutput

- Kind: union
- Contains output from a code interpreter stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `result` | [CodeInterpreterResult](shapes-3.md#codeinterpreterresult) | no |  |  |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  |  |
| `conflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  |  |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  |  |
| `resourceNotFoundException` | [ResourceNotFoundException](shapes-3.md#resourcenotfoundexception) | no |  |  |
| `serviceQuotaExceededException` | [ServiceQuotaExceededException](shapes-3.md#servicequotaexceededexception) | no |  |  |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  |  |
| `validationException` | [ValidationException](shapes-4.md#validationexception) | no |  |  |

### EvaluatorMetric

- Kind: structure
- Statistical metrics for a single evaluator comparing control and treatment variants.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorArn` | string | yes |  | The Amazon Resource Name (ARN) of the evaluator. |
| `controlStats` | [ControlStats](shapes-1.md#controlstats) | yes |  | The statistics for the control variant. |
| `variantResults` | list<[VariantResult](shapes-4.md#variantresult)> | yes |  | The results for each treatment variant compared against the control. |

### GenerationFilters

- Kind: structure
- Conditions that a session must meet to be selected. A session must meet every condition you specify. Attribute and turn count filters work with any source. Evaluator filters need a source that has evaluation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributeFilters` | list<[GenerationAttributeFilter](shapes-1.md#generationattributefilter)> | no | length ..5 | Attribute conditions, up to 5. A session must meet all of them. An attribute on a span matches when any span in the session meets the condition. |
| `turnCount` | [TurnCountRange](shapes-4.md#turncountrange) | no |  | The range of turns a session can have. For example, set `max` to 1 for single-turn sessions only, or `min` to 2 for multi-turn sessions only. Sessions with more than 100 turns are never selected. |
| `evaluatorFilters` | list<[EvaluatorFilter](shapes-3.md#evaluatorfilter)> | no | length ..10 | Conditions on evaluation results, up to 10. A session must meet all of them. You can use these only with an `onlineEvaluation` or `batchEvaluation` source. A `cloudWatchLogs` source has no evaluation results. |

### GenerationSelection

- Kind: union
- How a dataset generation chooses sessions. Specify exactly one: filters, to have AgentCore find matching sessions, or identifiers, to name the sessions and traces yourself. Sessions and traces you name aren't filtered further.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | [GenerationFilters](shapes-4.md#generationfilters) | no |  | Conditions that a session must meet to be selected. |
| `identifiers` | [GenerationIdentifiers](shapes-1.md#generationidentifiers) | no |  | The sessions and traces to use. |

### GenerationSelectionRecord

- Kind: union
- How a dataset generation was asked to choose sessions. Filters are returned as submitted. Session and trace IDs are returned as counts, and the IDs themselves are never returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | [GenerationFilters](shapes-4.md#generationfilters) | no |  | The filters the generation was started with. |
| `identifiers` | [GenerationIdentifierCounts](shapes-1.md#generationidentifiercounts) | no |  | The number of session and trace IDs the generation was started with. |

### GenerationSource

- Kind: union
- The source of a dataset generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceGeneration` | [TraceGenerationSource](shapes-4.md#tracegenerationsource) | no |  | Generates examples from your agent's traces. |

### GenerationSourceRecord

- Kind: union
- The source a dataset generation was started with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceGeneration` | [TraceGenerationRecord](shapes-4.md#tracegenerationrecord) | no |  | The trace source the generation was started with. |

### InvokeAgentRuntimeCommandStreamOutput

- Kind: union
- The streaming output union for the `InvokeAgentRuntimeCommand` operation. This union delivers typed events: `contentStart` (first), `contentDelta` (middle), and `contentStop` (last).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunk` | [ResponseChunk](shapes-3.md#responsechunk) | no |  | A response chunk containing command execution events such as content start, content delta, or content stop events. |
| `accessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | Exception events for error streaming. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  |  |
| `resourceNotFoundException` | [ResourceNotFoundException](shapes-3.md#resourcenotfoundexception) | no |  |  |
| `serviceQuotaExceededException` | [ServiceQuotaExceededException](shapes-3.md#servicequotaexceededexception) | no |  |  |
| `throttlingException` | [ThrottlingException](shapes-3.md#throttlingexception) | no |  |  |
| `validationException` | [ValidationException](shapes-4.md#validationexception) | no |  |  |
| `runtimeClientError` | [RuntimeClientError](shapes-3.md#runtimeclienterror) | no |  |  |

### InvokeHarnessStreamOutput

- Kind: union
- The streaming events returned by a harness invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageStart` | [HarnessMessageStartEvent](shapes-1.md#harnessmessagestartevent) | no |  | Indicates the start of a new message from the agent. |
| `contentBlockStart` | [HarnessContentBlockStartEvent](shapes-2.md#harnesscontentblockstartevent) | no |  | Indicates the start of a new content block. |
| `contentBlockDelta` | [HarnessContentBlockDeltaEvent](shapes-2.md#harnesscontentblockdeltaevent) | no |  | A delta update to the current content block. |
| `contentBlockStop` | [HarnessContentBlockStopEvent](shapes-1.md#harnesscontentblockstopevent) | no |  | Indicates the end of the current content block. |
| `messageStop` | [HarnessMessageStopEvent](shapes-1.md#harnessmessagestopevent) | no |  | Indicates the end of the current message. |
| `metadata` | [HarnessMetadataEvent](shapes-1.md#harnessmetadataevent) | no |  | Token usage and latency metrics for the invocation. |
| `internalServerException` | [InternalServerException](shapes-2.md#internalserverexception) | no |  |  |
| `validationException` | [ValidationException](shapes-4.md#validationexception) | no |  |  |
| `runtimeClientError` | [RuntimeClientError](shapes-3.md#runtimeclienterror) | no |  | An error returned by the runtime container during agent execution. |
| `hookEvent` | [HarnessHookEvent](shapes-1.md#harnesshookevent) | no |  | A lifecycle hook event emitted when a configured hook runs. |

### ToolsFileSystemConfiguration

- Kind: union
- Specifies a file system to mount into the session by providing exactly one of the following:<br>- `s3FilesConfiguration` - Mounts an Amazon Simple Storage Service (Amazon S3) Files access point.<br>- `efsConfiguration` - Mounts an Amazon Elastic File System (Amazon EFS) access point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3FilesConfiguration` | [S3FilesConfiguration](shapes-3.md#s3filesconfiguration) | no |  | The configuration for mounting your own Amazon Simple Storage Service (Amazon S3) Files access point into the session. |
| `efsConfiguration` | [EfsConfiguration](shapes-1.md#efsconfiguration) | no |  | The configuration for mounting your own Amazon Elastic File System (Amazon EFS) access point into the session. |

### TraceGenerationRecord

- Kind: structure
- The trace source a dataset generation was started with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfig` | [TraceSourceConfig](shapes-4.md#tracesourceconfig) | no |  | Where the generation reads sessions from, including the resolved time window. |
| `selection` | [GenerationSelectionRecord](shapes-4.md#generationselectionrecord) | no |  | How the generation chooses sessions. Filters are returned as submitted, with the resolved maximum turn count. Session and trace IDs are returned as counts. If this is absent, the request had no selection. |
| `sampling` | [GenerationSamplingConfig](shapes-1.md#generationsamplingconfig) | no |  | How many scenarios the generation produces. |
| `groundTruth` | [GroundTruthConfig](shapes-3.md#groundtruthconfig) | no |  | The reference fields the generation copies into the examples. If the request didn't specify quality filters, the filters the generation applies are returned here. |
| `redactionConfiguration` | [RedactionConfiguration](shapes-3.md#redactionconfiguration) | no |  | The sensitive data the generation masks in the examples. |

### TraceGenerationSource

- Kind: structure
- Settings for generating examples from your agent's traces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceConfig` | [TraceSourceConfig](shapes-4.md#tracesourceconfig) | yes |  | Where to read the sessions from. |
| `selection` | [GenerationSelection](shapes-4.md#generationselection) | no |  | How to choose sessions from the source. If you don't specify a selection, the generation uses every session in the source and time window that has at most 100 turns. |
| `sampling` | [GenerationSamplingConfig](shapes-1.md#generationsamplingconfig) | no |  | How many scenarios to generate from the selected sessions. |
| `groundTruth` | [GroundTruthConfig](shapes-3.md#groundtruthconfig) | no |  | Reference fields to copy from the sessions into the examples. If you don't specify this, the examples have no reference fields. |
| `redactionConfiguration` | [RedactionConfiguration](shapes-3.md#redactionconfiguration) | no |  | Sensitive data to mask in the examples. If you don't specify this, nothing is redacted. |

### TraceSourceConfig

- Kind: union
- Where a dataset generation reads sessions from. Specify exactly one source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cloudWatchLogs` | [CloudWatchLogsSourceConfig](shapes-1.md#cloudwatchlogssourceconfig) | no |  | Reads sessions from CloudWatch Logs log groups. |
| `onlineEvaluation` | [OnlineEvaluationSourceConfig](shapes-2.md#onlineevaluationsourceconfig) | no |  | Reads sessions, with their evaluation results, from an online evaluation configuration. |
| `batchEvaluation` | [BatchEvaluationSourceConfig](shapes-1.md#batchevaluationsourceconfig) | no |  | Reads sessions, with their evaluation results, from a batch evaluation. |

### TurnCountRange

- Kind: structure
- A range of turn counts. Each bound is from 1 to 100, and `min` can't be greater than `max`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | integer | no | range 1..100 | The minimum number of turns. |
| `max` | integer | no | range 1..100 | The maximum number of turns. The default is 100. |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- This exception is thrown when the JWT bearer token is invalid or not found for OAuth bearer token based access

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]+$` |  |

### UserIdentifier

- Kind: union
- The OAuth2.0 token or user ID that was used to generate the workload access token used for initiating the user authorization flow to retrieve OAuth2.0 tokens.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userToken` | string | no | length 1..131072; pattern `^[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+.[A-Za-z0-9-_=]+$`; sensitive | The OAuth2.0 token issued by the user’s identity provider that was used to generate the workload access token |
| `userId` | string | no | length 1..128 | The ID of the user for whom you have retrieved a workload access token for |

### UserIntentAffectedSession

- Kind: structure
- A session associated with a user intent cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes |  | The unique identifier of the session. |
| `userMessages` | list<string> | yes |  | The user messages from this session that contributed to the intent cluster. |

### UserIntentCluster

- Kind: structure
- A cluster of similar user intents identified across sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterId` | integer | yes |  | The unique identifier of the user intent cluster. |
| `name` | string | yes |  | The name of the user intent cluster. |
| `description` | string | yes |  | A description of the user intent pattern. |
| `affectedSessionCount` | integer | yes |  | The number of sessions with this user intent. |
| `affectedSessions` | list<[UserIntentAffectedSession](shapes-4.md#userintentaffectedsession)> | yes | length 0.. | The list of sessions with this user intent. |

### UserIntentClusteringResultContent

- Kind: structure
- The user intent clustering result containing grouped user intents identified across evaluated sessions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userIntents` | list<[UserIntentCluster](shapes-4.md#userintentcluster)> | yes | length 0.. | The list of user intent clusters identified across analyzed sessions. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The exception that occurs when the input fails to satisfy the constraints specified by the service. Check the error message for details about which input parameter is invalid and correct your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-4.md#validationexceptionreason) | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-4.md#validationexceptionfield)> | no |  |  |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field. |
| `message` | string | yes |  | A message describing why this field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CannotParse` |  |
| `FieldValidationFailed` |  |
| `IdempotentParameterMismatchException` |  |
| `EventInOtherSession` |  |
| `ResourceConflict` |  |

### Variant

- Kind: structure
- A variant in an A/B test, representing either the control (C) or treatment (T1) configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..2; pattern `^(C\|T1)$` | The name of the variant. Must be `C` for control or `T1` for treatment. |
| `weight` | integer | yes | range 1..100 | The percentage of traffic to route to this variant. Weights across all variants must sum to 100. |
| `variantConfiguration` | [VariantConfiguration](shapes-4.md#variantconfiguration) | yes |  | The configuration for this variant, including the configuration bundle or target reference. |

### VariantConfiguration

- Kind: structure
- The configuration for an A/B test variant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configurationBundle` | [ConfigurationBundleRef](shapes-1.md#configurationbundleref) | no |  | A reference to a configuration bundle version to use for this variant. |
| `target` | [TargetRef](shapes-3.md#targetref) | no |  | A reference to a gateway target to route traffic to for this variant. |

### VariantResult

- Kind: structure
- Statistical results for a treatment variant compared against the control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variantName` | string | yes |  | The name of the treatment variant. |
| `sampleSize` | integer | yes |  | The number of sessions evaluated for this variant. |
| `mean` | double | yes |  | The mean evaluation score for this variant. |
| `absoluteChange` | double | no |  | The absolute change in mean score compared to the control variant. |
| `percentChange` | double | no |  | The percentage change in mean score compared to the control variant. |
| `pValue` | double | no |  | The p-value indicating the statistical significance of the observed difference. |
| `confidenceInterval` | [ConfidenceInterval](shapes-1.md#confidenceinterval) | no |  | The confidence interval for the observed difference. |
| `isSignificant` | boolean | yes |  | Whether the observed difference is statistically significant. |

### ViewPort

- Kind: structure
- The configuration that defines the dimensions of a browser viewport in a browser session. The viewport determines the visible area of web content and affects how web pages are rendered and displayed. Proper viewport configuration ensures that web content is displayed correctly for the agent's browsing tasks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `width` | integer | yes | range 320..3840 | The width of the viewport in pixels. This value determines the horizontal dimension of the visible area. Valid values range from 800 to 1920 pixels. |
| `height` | integer | yes | range 240..2160 | The height of the viewport in pixels. This value determines the vertical dimension of the visible area. Valid values range from 600 to 1080 pixels. |

### WebSearchFilters

- Kind: structure
- The filters to apply to a web search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainFilter` | [DomainFilter](shapes-1.md#domainfilter) | no |  | The domains to include in or exclude from the results. |
| `publishedDateFilter` | [PublishedDateFilter](shapes-3.md#publisheddatefilter) | no |  | The publication time range of the results. |

### WebSearchResult

- Kind: structure
- A web search result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no |  | The title of the page. |
| `url` | string | no |  | The URL of the page. |
| `text` | string | yes |  | A text extract from the page. |
| `publishedAt` | timestamp | no |  | The time the page was published. This field is absent when the publication time is not known. |

### WebSearchUserLocation

- Kind: structure
- The geographic location to use for the web search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `country` | string | no | length 2..2; pattern `^[A-Za-z]{2}$` | The two-letter ISO 3166-1 alpha-2 country code. The code is case-insensitive. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock-agentcore/service/2024-02-28/bedrock-agentcore-2024-02-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
