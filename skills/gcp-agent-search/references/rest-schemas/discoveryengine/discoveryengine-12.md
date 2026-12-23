---
source:
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta
  - https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha
---

# Discovery Engine API message schemas (discoveryengine) (part 12/12)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/discoveryengine/`.

### `GoogleCloudDiscoveryengineV1betaSpannerSource`

- The Spanner source for importing data
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequest`

- Request for the AssistantService.StreamAssist method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestAgentsSpec`

- Specification of agents that are used to serve the request.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestAgentsSpecAgentSpec`

- Specification of an agent.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestGenerationSpec`

- Assistant generation specification for the request. This allows to override the default generation configuration at the engine level.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpec`

- Specification of tools that are used to serve the request.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecImageGenerationSpec`

- Specification of the image generation tool.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecVertexAiSearchSpec`

- Specification of the Vertex AI Search tool.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecVideoGenerationSpec`

- Specification of the video generation tool.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecWebGroundingSpec`

- Specification of the web grounding tool.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponse`

- Response for the AssistantService.StreamAssist method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponseConnectorAuthError`

- Describes an authentication error for a specific data connector.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponseInvokedSkill`

- Represents a skill used during the assist call.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponseSessionInfo`

- Information about the session.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaSuggestionDenyListEntry`

- Suggestion deny list entry identifying the phrase to block from suggestions and the applied operation for the phrase.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaTargetSite`

- A target site for the SiteSearchEngine.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaTargetSiteFailureReason`

- Site search indexing failure reasons.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaTargetSiteFailureReasonQuotaFailure`

- Failed due to insufficient quota.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaTextInput`

- Defines text input.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelMetadata`

- Metadata related to the progress of the TrainCustomModel operation. This is returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelRequest`

- Request message for SearchTuningService.TrainCustomModel method.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelRequestGcsTrainingInput`

- Cloud Storage training data input.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelResponse`

- Response of the TrainCustomModelRequest. This message is returned by the google.longrunning.Operations.response field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaTransactionInfo`

- A transaction represents the entire purchase transaction.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaTuneEngineMetadata`

- Metadata associated with a tune operation.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaTuneEngineRequest`

- Request to manually start a tuning process now (instead of waiting for the periodically scheduled tuning to happen).
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaTuneEngineResponse`

- Response associated with a tune operation.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudDiscoveryengineV1betaUpdateSchemaMetadata`

- Metadata for UpdateSchema LRO.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaUpdateTargetSiteMetadata`

- Metadata related to the progress of the SiteSearchEngineService.UpdateTargetSite operation. This will be returned by the google.longrunning.Operation.metadata field.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaUserEvent`

- UserEvent captures all metadata information Discovery Engine API needs to know about how end users interact with your website.
- Version: v1beta

### `GoogleCloudDiscoveryengineV1betaUserInfo`

- Information of an end user.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaUserInfoPreciseLocation`

- Precise location info with multiple representation options.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaUserLicense`

- User License information assigned by the admin.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaUserStore`

- Configures metadata that is used for End User entities.
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudDiscoveryengineV1betaWorkspaceConfig`

- Config to store data store type configuration for workspace data
- Version: v1 (the Discovery document version; the type name carries `V1beta`, see Notes) (same fields in v1beta, v1alpha)

### `GoogleCloudNotebooklmV1alphaAccountAndRole`

- Account and role information.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaAgentspaceMetadata`

- Metadata about an agentspace source.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaAudioOverview`

- An audio overview of a notebook. This is a summary of the notebook in audio format.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaAudioOverviewGenerationOptions`

- Options used during audio overview generation.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaBatchCreateSourcesRequest`

- Request for SourceService.BatchCreateSources method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaBatchCreateSourcesResponse`

- Response for SourceService.BatchCreateSources method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaBatchDeleteNotebooksRequest`

- Request for NotebookService.BatchDeleteNotebooks method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaBatchDeleteSourcesRequest`

- Request for BatchDeleteSourcesRequest method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaCmekConfig`

- Customer-managed encryption configuration for Notebooks.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaCreateAudioOverviewRequest`

- Request for AudioOverviewService.CreateAudioOverview method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaCreateAudioOverviewResponse`

- Response for AudioOverviewService.CreateAudioOverview method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaFailureReason`

- Failure reason containing details about why a source failed to ingest.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaFailureReasonAudioTranscriptionError`

- An audio file transcription specific error.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaFailureReasonAudioTranscriptionErrorLanguageDetectionFailed`

- Could not detect language of the file (it may not be speech).
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonAudioTranscriptionErrorNoAudioDetected`

- No audio was detected in the input file.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonDomainBlocked`

- Error to indicate that the source was removed because the domain was blocked.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonGoogleDriveError`

- A google drive specific error.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaFailureReasonGoogleDriveErrorDownloadPrevented`

- The user was prevented from downloading the file.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonIngestionError`

- Indicates an error occurred while ingesting the source.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonMimeTypeBlocked`

- Indicates that the source MIME type is blocked.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonPaywallError`

- Indicates that the source is paywalled and cannot be ingested.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonPolicyCheckFailed`

- Indicates that the policy check failed.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonSourceEmpty`

- Indicates that the source is empty.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonSourceLimitExceeded`

- Indicates that the user does not have space for this source.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonSourceTooLong`

- Indicates source word count exceeded the user's limit.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaFailureReasonSourceUnreachable`

- Indicates that the source is unreachable. This is primarily used for sources that are added via URL.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaFailureReasonUnknown`

- Indicates an unknown error occurred.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonUploadError`

- Indicates an error occurred while uploading the source.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaFailureReasonYoutubeError`

- A youtube specific error.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaFailureReasonYoutubeErrorVideoDeleted`

- Error to indicate that the source was removed because the video was deleted.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaGoogleDocsSourceMetadata`

- Metadata about a google doc source.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaListRecentlyViewedNotebooksResponse`

- Response for NotebookService.ListRecentlyViewedNotebooks method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaNotebook`

- Notebook is a resource where users can store their content (as sources) and interacts with the content.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaNotebookMetadata`

- Metadata for a notebook.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaShareNotebookRequest`

- Request for NotebookService.ShareNotebook method.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaShareNotebookResponse`

- Response for NotebookService.ShareNotebook method.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudNotebooklmV1alphaSource`

- Source represents a single source of content.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaSourceId`

- SourceId is the last segment of the source's resource name.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaSourceMetadata`

- Represents the metadata of a source and some additional information.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaSourceSettings`

- Allows extension of Source Settings in the BatchCreateSources (Formerly AddSource request).
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaUserContent`

- The "Content" messages refer to data the user wants to upload.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaUserContentAgentspaceContent`

- Agentspace content uploaded as source.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaUserContentGoogleDriveContent`

- The content from Google Drive.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaUserContentTextContent`

- The text content uploaded as source.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaUserContentVideoContent`

- Video content uploaded as source.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaUserContentWebContent`

- The web content uploaded as source.
- Version: v1alpha

### `GoogleCloudNotebooklmV1alphaYoutubeMetadata`

- Metadata about a youtube video source.
- Version: v1alpha

### `GoogleIamV1Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleIamV1Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1beta, v1alpha)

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
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleLongrunningCancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleMonitoringV3Point`

- A single data point in a time series.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleMonitoringV3TimeInterval`

- A time interval extending just after a start time through an end time. If the start time is the same as the end time, then the interval represents a single point in time.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleMonitoringV3TimeSeries`

- A collection of data points that describes the time-varying values of a metric. A time series is identified by a combination of a fully-specified monitored resource and a fully-specified metric. This type is used for both listing and creating time series.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleMonitoringV3TypedValue`

- A single strongly-typed value.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleTypeDate`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleTypeDateTime`

- Represents civil time (or occasionally physical time). This type can represent a civil time in one of a few possible ways: \* When utc_offset is set and time_zone is unset: a civil time on a calendar day with a particular offset from UTC. \* When time_zone is set and utc_offset is unset: a civil time on a calendar day in a particular time zone. \* When neither time_zone nor utc_offset is set: a civil time on a calendar day in local time. The date is relative to the Proleptic Gregorian Calendar. If year, month, or day are 0, the DateTime is considered not to have a specific year, month, or day respectively. This type may also be used to represent a physical time if all the date and time fields are set and either case of the `time_offset` oneof is set. Consider using `Timestamp` message for physical time instead. If your use case also would like to store the user's timezone, that can be done in another field. This type is more flexible than some applications may want. Make sure to document and validate your application's limitations.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleTypeExpr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleTypeLatLng`

- An object that represents a latitude/longitude pair. This is expressed as a pair of doubles to represent degrees latitude and degrees longitude. Unless specified otherwise, this object must conform to the WGS84 standard. Values must be within normalized ranges.
- Version: v1 (same fields in v1beta, v1alpha)

### `GoogleTypeTimeZone`

- Represents a time zone from the IANA Time Zone Database (https://www.iana.org/time-zones).
- Version: v1 (same fields in v1beta, v1alpha)

### Shape of `GoogleCloudDiscoveryengineV1betaSpannerSource`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "databaseId": "string",
  "enableDataBoost": "boolean",
  "instanceId": "string",
  "projectId": "string",
  "tableId": "string"
}
```

### Example `GoogleCloudDiscoveryengineV1betaSpannerSource` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `DATABASE_ID`; replace it with your value.

```json
{
  "databaseId": "DATABASE_ID",
  "enableDataBoost": false,
  "instanceId": "INSTANCE_ID",
  "projectId": "",
  "tableId": "TABLE_ID"
}
```

## Options / Props

### `GoogleCloudDiscoveryengineV1betaSpannerSource` fields

| Field | Type | Description |
|---|---|---|
| `databaseId` | string | Required. The database ID of the source Spanner table. |
| `enableDataBoost` | boolean | Whether to apply data boost on Spanner export. Enabling this option will incur additional cost. More info can be found here (https://cloud.google.com/spanner/docs/databoost/databoost-overview#billing_and_quotas). |
| `instanceId` | string | Required. The instance ID of the source Spanner table. |
| `projectId` | string | The project ID that contains the Spanner source. Has a length limit of 128 characters. If not specified, inherits the project ID from the parent request. |
| `tableId` | string | Required. The table name of the Spanner database that needs to be imported. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequest` fields

| Field | Type | Description |
|---|---|---|
| `agentsSpec` | GoogleCloudDiscoveryengineV1betaStreamAssistRequestAgentsSpec | Optional. Specification of agents that are used to serve the request. |
| `generationSpec` | GoogleCloudDiscoveryengineV1betaStreamAssistRequestGenerationSpec | Optional. Specification of the generation configuration for the request. |
| `query` | GoogleCloudDiscoveryengineV1betaQuery | Optional. Current user query. Empty query is only supported if `file_ids` are provided (no `file_ids` or `fileIds` field appears in the `StreamAssistRequest` or `Query` schemas of this Discovery document, so how to provide them is not stated; see Notes). In this case, the answer will be generated based on those context files. |
| `session` | string | Optional. The session to use for the request. If specified, the assistant has access to the session history, and the query and the answer are stored there. If `-` is specified as the session ID, or it is left empty, then a new session is created with an automatically generated ID. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}` |
| `toolsSpec` | GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpec | Optional. Specification of tools that are used to serve the request. |
| `userMetadata` | GoogleCloudDiscoveryengineV1betaAssistUserMetadata | Optional. Information about the user initiating the query. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestAgentsSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentSpecs` | `array<GoogleCloudDiscoveryengineV1betaStreamAssistRequestAgentsSpecAgentSpec>` | Optional. Specification of agents that are used to serve the request. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestAgentsSpecAgentSpec` fields

| Field | Type | Description |
|---|---|---|
| `agentId` | string | Required. ID to identify the agent resource serving the request. This field must conform to RFC-1034 (https://tools.ietf.org/html/rfc1034) with a length limit of 63 characters. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestGenerationSpec` fields

| Field | Type | Description |
|---|---|---|
| `modelId` | string | Optional. The Vertex AI model_id used for the generative model. If not set, the default Assistant model will be used. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpec` fields

| Field | Type | Description |
|---|---|---|
| `imageGenerationSpec` | GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecImageGenerationSpec | Optional. Specification of the image generation tool. |
| `vertexAiSearchSpec` | GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecVertexAiSearchSpec | Optional. Specification of the Vertex AI Search tool. |
| `videoGenerationSpec` | GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecVideoGenerationSpec | Optional. Specification of the video generation tool. |
| `webGroundingSpec` | GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecWebGroundingSpec | Optional. Specification of the web grounding tool. If field is present, enables grounding with web search. Works only if Assistant.web_grounding_type is WEB_GROUNDING_TYPE_GOOGLE_SEARCH or WEB_GROUNDING_TYPE_ENTERPRISE_WEB_SEARCH. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistRequestToolsSpecVertexAiSearchSpec` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreSpecs` | `array<GoogleCloudDiscoveryengineV1betaSearchRequestDataStoreSpec>` | Optional. Specs defining DataStores to filter on in a search call and configurations for those data stores. This is only considered for Engines with multiple data stores. |
| `filter` | string | Optional. The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. Filter expression is case-sensitive. If this field is unrecognizable, an `INVALID_ARGUMENT` is returned. Filtering in Vertex AI Search is done by mapping the LHS filter key to a key property defined in the Vertex AI Search backend -- this mapping is defined by the customer in their schema. For example a media customer might have a field 'name' in their schema. In this case the filter would look like this: filter --> name: ANY("king kong") (quoting corrected; see Notes) For more information about filtering including syntax and filter operators, see Filter (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponse` fields

| Field | Type | Description |
|---|---|---|
| `answer` | GoogleCloudDiscoveryengineV1betaAssistAnswer | Assist answer resource object containing parts of the assistant's final answer for the user's query. Not present if the current response doesn't add anything to previously sent AssistAnswer.replies. Observe AssistAnswer.state to see if more parts are to be expected. While the state is `IN_PROGRESS`, the AssistAnswer.replies field in each response will contain replies (reply fragments) to be appended to the ones received in previous responses. AssistAnswer.name won't be filled. If the state is `SUCCEEDED`, `FAILED` or `SKIPPED`, the response is the last response and AssistAnswer.name will have a value. |
| `assistToken` | string | A global unique ID that identifies the current pair of request and stream of responses. Used for feedback and support. |
| `connectorAuthErrors` | `array<GoogleCloudDiscoveryengineV1betaStreamAssistResponseConnectorAuthError>` | Per-connector authentication errors encountered during the request. Present when one or more connectors failed authentication but the request proceeded with the remaining connectors. |
| `invocationTools` | `array<string>` | The tool names of the tools that were invoked. |
| `invokedSkills` | `array<GoogleCloudDiscoveryengineV1betaStreamAssistResponseInvokedSkill>` | The skills executed during the turn. |
| `sessionInfo` | GoogleCloudDiscoveryengineV1betaStreamAssistResponseSessionInfo | Session information. Only included in the final StreamAssistResponse of the response stream. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponseConnectorAuthError` fields

| Field | Type | Description |
|---|---|---|
| `dataConnector` | string | Resource name of the data connector that failed authentication. |
| `errorMessage` | string | Human-readable error message describing the auth failure. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponseInvokedSkill` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The display name of the skill. |
| `name` | string | The resource name of the skill. |

### `GoogleCloudDiscoveryengineV1betaStreamAssistResponseSessionInfo` fields

| Field | Type | Description |
|---|---|---|
| `session` | string | Name of the newly generated or continued session. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}`. |

### `GoogleCloudDiscoveryengineV1betaSuggestionDenyListEntry` fields

| Field | Type | Description |
|---|---|---|
| `blockPhrase` | string | Required. Phrase to block from suggestions served. Can be maximum 125 characters. |
| `matchOperator` | string enum | Required. The match operator to apply for this phrase. Whether to block the exact phrase, or block any suggestions containing this phrase. Values: `MATCH_OPERATOR_UNSPECIFIED`, `EXACT_MATCH`, `CONTAINS`. |

### `GoogleCloudDiscoveryengineV1betaTargetSite` fields

| Field | Type | Description |
|---|---|---|
| `exactMatch` | boolean | Immutable. If set to false, a uri_pattern is generated to include all pages whose address contains the provided_uri_pattern. If set to true, an uri_pattern is generated to try to be an exact match of the provided_uri_pattern or just the specific page if the provided_uri_pattern is a specific one. provided_uri_pattern is always normalized to generate the URI pattern to be used by the search engine. |
| `failureReason` | GoogleCloudDiscoveryengineV1betaTargetSiteFailureReason | Output only. Failure reason. |
| `generatedUriPattern` | string | Output only. This is system-generated based on the provided_uri_pattern. |
| `indexingStatus` | string enum | Output only. Indexing status. Values: `INDEXING_STATUS_UNSPECIFIED`, `PENDING`, `FAILED`, `SUCCEEDED`, `DELETING`, `CANCELLABLE`, `CANCELLED`. `INDEXING_STATUS_UNSPECIFIED` defaults to `SUCCEEDED`. |
| `name` | string | Output only. The fully qualified resource name of the target site. `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/siteSearchEngine/targetSites/{target_site}` The `target_site_id` is system-generated. |
| `providedUriPattern` | string | Required. Input only. The user provided URI pattern from which the `generated_uri_pattern` is generated. |
| `rootDomainUri` | string | Output only. Root domain of the provided_uri_pattern. |
| `siteVerificationInfo` | GoogleCloudDiscoveryengineV1betaSiteVerificationInfo | Output only. Site ownership and validity verification status. |
| `type` | string enum | The type of the target site, e.g., whether the site is to be included or excluded. Values: `TYPE_UNSPECIFIED`, `INCLUDE`, `EXCLUDE`. |
| `updateTime` | string (google-datetime) | Output only. The target site's last updated time. |

### `GoogleCloudDiscoveryengineV1betaTargetSiteFailureReason` fields

| Field | Type | Description |
|---|---|---|
| `quotaFailure` | GoogleCloudDiscoveryengineV1betaTargetSiteFailureReasonQuotaFailure | Failed due to insufficient quota. |

### `GoogleCloudDiscoveryengineV1betaTargetSiteFailureReasonQuotaFailure` fields

| Field | Type | Description |
|---|---|---|
| `totalRequiredQuota` | string (int64) | This number is an estimation on how much total quota this project needs to successfully complete indexing. |

### `GoogleCloudDiscoveryengineV1betaTextInput` fields

| Field | Type | Description |
|---|---|---|
| `context` | GoogleCloudDiscoveryengineV1betaConversationContext | Conversation context of the input. |
| `input` | string | Text input. |

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | The desired location of errors incurred during the data ingestion and training. |
| `gcsTrainingInput` | GoogleCloudDiscoveryengineV1betaTrainCustomModelRequestGcsTrainingInput | Cloud Storage training input. |
| `modelId` | string | If not provided, a UUID will be generated. |
| `modelType` | string | Model to be trained. Supported values are: \* \*\*search-tuning\*\*: Fine tuning the search system based on data provided. |

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelRequestGcsTrainingInput` fields

| Field | Type | Description |
|---|---|---|
| `corpusDataPath` | string | The Cloud Storage corpus data which could be associated in train data. The data path format is `gs://<bucket_to_data>/<jsonl_file_name>` (placeholders restored from the source proto; see Notes). A newline delimited jsonl/ndjson file. For search-tuning model, each line should have the \_id, title and text. Example: `{"_id": "doc1", "title": "relevant doc", "text": "relevant text"}` (key `title` quoted; corrected, see Notes) |
| `queryDataPath` | string | The gcs query data which could be associated in train data. The data path format is `gs://<bucket_to_data>/<jsonl_file_name>` (placeholders restored from the source proto; see Notes). A newline delimited jsonl/ndjson file. For search-tuning model, each line should have the \_id and text. Example: {"\_id": "query1", "text": "example query"} |
| `testDataPath` | string | Cloud Storage test data. Same format as train_data_path. If not provided, a random 80/20 train/test split will be performed on train_data_path. |
| `trainDataPath` | string | Cloud Storage training data path whose format should be `gs://<bucket_to_data>/<tsv_file_name>` (placeholders restored from the source proto; see Notes). The file should be in tsv format. Each line should have the doc_id and query_id and score (number) (this order differs from the header and the example below, which put the query ID first; see Notes). For search-tuning model, it should have the query-id corpus-id score as tsv file header. The score should be a number in `[0, inf+)`. The larger the number is, the more relevant the pair is. Example: \* `query-id\tcorpus-id\tscore` \* `query1\tdoc1\t1` |

### `GoogleCloudDiscoveryengineV1betaTrainCustomModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `errorConfig` | GoogleCloudDiscoveryengineV1betaImportErrorConfig | Echoes the destination for the complete errors in the request if set. |
| `errorSamples` | `array<GoogleRpcStatus>` | A sample of errors encountered while processing the data. |
| `metrics` | `map<string, number (double)>` | The metrics of the trained model. |
| `modelName` | string | Fully qualified name of the CustomTuningModel. |
| `modelStatus` | string | The trained model status. Possible values are: \* \*\*bad-data\*\*: The training data quality is bad. \* \*\*no-improvement\*\*: Tuning didn't improve performance. Won't deploy. \* \*\*in-progress\*\*: Model training job creation is in progress. \* \*\*training\*\*: Model is actively training. \* \*\*evaluating\*\*: The model is evaluating trained metrics. \* \*\*indexing\*\*: The model trained metrics are indexing. \* \*\*ready\*\*: The model is ready for serving. |

### `GoogleCloudDiscoveryengineV1betaTransactionInfo` fields

| Field | Type | Description |
|---|---|---|
| `cost` | number (float) | All the costs associated with the products. These can be manufacturing costs, shipping expenses not borne by the end user, or any other costs, such that: \* Profit = value - tax - cost |
| `currency` | string | Required. Currency code. Use three-character ISO-4217 code. |
| `discountValue` | number (float) | The total discount(s) value applied to this transaction. This figure should be excluded from TransactionInfo.value For example, if a user paid TransactionInfo.value amount, then nominal (pre-discount) value of the transaction is the sum of TransactionInfo.value and TransactionInfo.discount_value This means that profit is calculated the same way, regardless of the discount value, and that TransactionInfo.discount_value can be larger than TransactionInfo.value: \* Profit = value - tax - cost |
| `tax` | number (float) | All the taxes associated with the transaction. |
| `transactionId` | string | The transaction ID with a length limit of 128 characters. |
| `value` | number (float) | Required. Total non-zero value associated with the transaction. This value may include shipping, tax, or other adjustments to the total value that you want to include. |

### `GoogleCloudDiscoveryengineV1betaTuneEngineMetadata` fields

| Field | Type | Description |
|---|---|---|
| `engine` | string | Required. The resource name of the engine that this tune applies to. Format: `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}` |

### `GoogleCloudDiscoveryengineV1betaUpdateSchemaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaUpdateTargetSiteMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Operation create time. |
| `updateTime` | string (google-datetime) | Operation last update time. If the operation is done, this is also the finish time. |

### `GoogleCloudDiscoveryengineV1betaUserEvent` fields

| Field | Type | Description |
|---|---|---|
| `attributes` | `map<string, GoogleCloudDiscoveryengineV1betaCustomAttribute>` | Optional. Extra user event features to include in the recommendation model. These attributes must NOT contain data that needs to be parsed or processed further, e.g. JSON or other encodings. If you provide custom attributes for ingested user events, also include them in the user events that you associate with prediction requests. Custom attribute formatting must be consistent between imported events and events provided with prediction requests. This lets the Discovery Engine API use those custom attributes when training models and serving predictions, which helps improve recommendation quality. This field needs to pass all below criteria, otherwise an `INVALID_ARGUMENT` error is returned: \* The key must be a UTF-8 encoded string with a length limit of 5,000 characters. \* For text attributes, at most 400 values are allowed. Empty values are not allowed. Each value must be a UTF-8 encoded string with a length limit of 256 characters. \* For number attributes, at most 400 values are allowed. For product recommendations, an example of extra user information is `traffic_channel`, which is how a user arrives at the site. Users can arrive at the site by coming to the site directly, coming through Google search, or in other ways. |
| `attributionToken` | string | Token to attribute an API response to user action(s) to trigger the event. Highly recommended for user events that are the result of RecommendationService.Recommend. This field enables accurate attribution of recommendation model performance. The value must be one of: \* RecommendResponse.attribution_token for events that are the result of RecommendationService.Recommend. \* SearchResponse.attribution_token for events that are the result of SearchService.Search. This token enables us to accurately attribute page view or conversion completion back to the event and the particular predict response containing this clicked/purchased product. If user clicks on product K in the recommendation results, pass RecommendResponse.attribution_token as a URL parameter to product K's page. When recording events on product K's page, log the RecommendResponse.attribution_token to this field. |
| `completionInfo` | GoogleCloudDiscoveryengineV1betaCompletionInfo | CompletionService.CompleteQuery details related to the event. This field should be set for `search` event when autocomplete function is enabled and the user clicks a suggestion for search. |
| `conversionType` | string | Optional. Conversion type. Required if UserEvent.event_type is `conversion`. This is a customer-defined conversion name in lowercase letters or numbers separated by "-", such as "watch", "good-visit" etc. Do not set the field if UserEvent.event_type is not `conversion`. This mixes the custom conversion event with predefined events like `search`, `view-item` etc. |
| `dataStore` | string | The DataStore resource full name, of the form `projects/{project}/locations/{location}/collections/{collection_id}/dataStores/{data_store_id}`. Optional. Only required for user events whose data store can't by determined by UserEvent.engine or UserEvent.documents. If data store is set in the parent of write/import/collect user event requests, this field can be omitted. |
| `directUserRequest` | boolean | Should set to true if the request is made directly from the end user, in which case the UserEvent.user_info.user_agent can be populated from the HTTP request. This flag should be set only if the API request is made directly from the end user such as a mobile app (and not if a gateway or a server is processing and pushing the user events). This should not be set when using the JavaScript tag in UserEventService.CollectUserEvent. |
| `documents` | `array<GoogleCloudDiscoveryengineV1betaDocumentInfo>` | List of Documents associated with this user event. This field is optional except for the following event types: \* `view-item` \* `add-to-cart` \* `purchase` \* `media-play` \* `media-complete` In a `search` event, this field represents the documents returned to the end user on the current page (the end user may have not finished browsing the whole page yet). When a new page is returned to the end user, after pagination/filtering/ordering even for the same query, a new `search` event with different UserEvent.documents is desired. |
| `engine` | string | The Engine resource name, in the form of `projects/{project}/locations/{location}/collections/{collection_id}/engines/{engine_id}`. Optional. Only required for Engine produced user events. For example, user events from blended search. |
| `entity` | string | Optional. Represents the entity for customers that may run multiple different entities, domains, sites or regions, for example, `Google US`, `Google Ads`, `Waymo`, `google.com`, `youtube.com`, etc. We recommend that you set `entity` to get better per-entity search, completion, and prediction results. |
| `eventTime` | string (google-datetime) | Only required for UserEventService.ImportUserEvents method. Timestamp of when the user event happened. |
| `eventType` | string | Required. User event type. Allowed values are: Generic values: \* `search`: Search for Documents. \* `view-item`: Detailed page view of a Document. \* `view-item-list`: View of a panel or ordered list of Documents. \* `view-home-page`: View of the home page. \* `view-category-page`: View of a category page, e.g. Home > Men > Jeans Retail-related values: \* `add-to-cart`: Add an item(s) to cart, e.g. in Retail online shopping \* `purchase`: Purchase an item(s) Media-related values: \* `media-play`: Start/resume watching a video, playing a song, etc. \* `media-complete`: Finished or stopped midway through a video, song, etc. Custom conversion value: \* `conversion`: Customer defined conversion event. |
| `feedback` | GoogleCloudDiscoveryengineV1betaFeedback | Optional. This field is optional except for the `add-feedback` event types (`add-feedback` is not among the `eventType` values this schema lists, and whether the API accepts it is unconfirmed; see Notes). |
| `filter` | string | Optional. The filter syntax consists of an expression language for constructing a predicate from one or more fields of the documents being filtered. One example is for `search` events, the associated SearchRequest may contain a filter expression in SearchRequest.filter conforming to https://google.aip.dev/160#filtering. Similarly, for `view-item-list` events that are generated from a RecommendRequest, this field may be populated directly from RecommendRequest.filter conforming to https://google.aip.dev/160#filtering. The value must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. |
| `mediaInfo` | GoogleCloudDiscoveryengineV1betaMediaInfo | Media-specific info. |
| `pageInfo` | GoogleCloudDiscoveryengineV1betaPageInfo | Page metadata such as categories and other critical information for certain event types such as `view-category-page`. |
| `panel` | GoogleCloudDiscoveryengineV1betaPanelInfo | Panel metadata associated with this user event. |
| `panels` | `array<GoogleCloudDiscoveryengineV1betaPanelInfo>` | Optional. List of panels associated with this event. Used for page-level impression data. |
| `promotionIds` | `array<string>` | The promotion IDs if this is an event associated with promotions. Currently, this field is restricted to at most one ID. |
| `searchInfo` | GoogleCloudDiscoveryengineV1betaSearchInfo | SearchService.Search details related to the event. This field should be set for `search` event. |
| `sessionId` | string | A unique identifier for tracking a visitor session with a length limit of 128 bytes. A session is an aggregation of an end user behavior in a time span. A general guideline to populate the session_id: 1. If user has no activity for 30 min, a new session_id should be assigned. 2. The session_id should be unique across users, suggest use uuid or add UserEvent.user_pseudo_id as prefix. |
| `tagIds` | `array<string>` | A list of identifiers for the independent experiment groups this user event belongs to. This is used to distinguish between user events associated with different experiment setups. |
| `transactionInfo` | GoogleCloudDiscoveryengineV1betaTransactionInfo | The transaction metadata (if any) associated with this user event. |
| `userInfo` | GoogleCloudDiscoveryengineV1betaUserInfo | Information about the end user. |
| `userPseudoId` | string | Required. A unique identifier for tracking visitors. For example, this could be implemented with an HTTP cookie, which should be able to uniquely identify a visitor on a single device. This unique identifier should not change if the visitor log in/out of the website. Do not set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. The field should not contain PII or user-data. We recommend to use Google Analytics Client ID (https://developers.google.com/analytics/devguides/collection/analyticsjs/field-reference#clientId) for this field. |

### `GoogleCloudDiscoveryengineV1betaUserInfo` fields

| Field | Type | Description |
|---|---|---|
| `preciseLocation` | GoogleCloudDiscoveryengineV1betaUserInfoPreciseLocation | Optional. Input only. Precise location of the user. It is used in Custom Ranking to calculate the distance between the user and the relevant documents. |
| `timeZone` | string | Optional. IANA time zone, e.g. Europe/Budapest. |
| `userAgent` | string | User agent as included in the HTTP header. The field must be a UTF-8 encoded string with a length limit of 1,000 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. This should not be set when using the client side event reporting with GTM or JavaScript tag in UserEventService.CollectUserEvent or if UserEvent.direct_user_request is set. |
| `userId` | string | Highly recommended for logged-in users. Unique identifier for logged-in user, such as a user name. Don't set for anonymous users. Always use a hashed value for this ID. Don't set the field to the same fixed ID for different users. This mixes the event history of those users together, which results in degraded model quality. The field must be a UTF-8 encoded string with a length limit of 128 characters. Otherwise, an `INVALID_ARGUMENT` error is returned. Represents an opaque ID to the Search API. The Search API doesn't interpret the value in any way. This field is used to associate events with a user across sessions if the events are being uploaded. |

### `GoogleCloudDiscoveryengineV1betaUserInfoPreciseLocation` fields

| Field | Type | Description |
|---|---|---|
| `address` | string | Location represented by a natural language address. Will later be geocoded and converted to either a point or a polygon. |
| `point` | GoogleTypeLatLng | Optional. Location represented by a latitude/longitude point. |

### `GoogleCloudDiscoveryengineV1betaUserLicense` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. User created timestamp. |
| `lastLoginTime` | string (google-datetime) | Output only. User last logged in time. If the user has not logged in yet, this field will be empty. |
| `licenseAssignmentState` | string enum | Output only. License assignment state of the user. If the user is assigned with a license config, the user login will be assigned with the license; If the user's license assignment state is unassigned or unspecified, no license config will be associated to the user; Values: `LICENSE_ASSIGNMENT_STATE_UNSPECIFIED`, `ASSIGNED`, `UNASSIGNED`, `NO_LICENSE`, `NO_LICENSE_ATTEMPTED_LOGIN`, `BLOCKED`. |
| `licenseConfig` | string | Optional. The full resource name of the Subscription(LicenseConfig) assigned to the user. |
| `updateTime` | string (google-datetime) | Output only. User update timestamp. |
| `userPrincipal` | string | Required. Immutable. The user principal of the User, could be email address or other prinical identifier. This field is immutable. Admin assign licenses based on the user principal. |
| `userProfile` | string | Optional. The user profile. We user user full name(First name + Last name) as user profile. |

### `GoogleCloudDiscoveryengineV1betaUserStore` fields

| Field | Type | Description |
|---|---|---|
| `defaultLicenseConfig` | string | Optional. The default subscription LicenseConfig for the UserStore, if UserStore.enable_license_auto_register is true, new users will automatically register under the default subscription. If default LicenseConfig doesn't have remaining license seats left, new users will not be assigned with license and will be blocked for Vertex AI Search features. This is used if `license_assignment_tier_rules` is not configured. |
| `displayName` | string | The display name of the User Store. |
| `enableExpiredLicenseAutoUpdate` | boolean | Optional. Whether to enable license auto update for users in this User Store. If true, users with expired licenses will automatically be updated to use the default license config as long as the default license config has seats left. |
| `enableLicenseAutoRegister` | boolean | Optional. Whether to enable license auto register for users in this User Store. If true, new users will automatically register under the default license config as long as the default license config has seats left. |
| `name` | string | Immutable. The full resource name of the User Store, in the format of `projects/{project}/locations/{location}/userStores/{user_store}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |

### `GoogleCloudDiscoveryengineV1betaWorkspaceConfig` fields

| Field | Type | Description |
|---|---|---|
| `dasherCustomerId` | string | Output only. Obfuscated Dasher customer ID. Derived by the server from the project's GCP organization at data store creation time; any value supplied in the request payload is ignored. |
| `superAdminEmailAddress` | string | Optional. The super admin email address for the workspace that will be used for access token generation. For now we only use it for Native Google Drive connector data ingestion. |
| `superAdminServiceAccount` | string | Optional. The super admin service account for the workspace that will be used for access token generation. For now we only use it for Native Google Drive connector data ingestion. |
| `type` | string enum | The Google Workspace data source. Values: `TYPE_UNSPECIFIED`, `GOOGLE_DRIVE`, `GOOGLE_MAIL`, `GOOGLE_SITES`, `GOOGLE_CALENDAR`, `GOOGLE_CHAT`, `GOOGLE_GROUPS`, `GOOGLE_KEEP`, `GOOGLE_PEOPLE`, `GOOGLE_WORKSPACE`. |

### `GoogleCloudNotebooklmV1alphaAccountAndRole` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Required. The email address associated with the account. |
| `role` | string enum | Required. The role in the notebook. Values: `PROJECT_ROLE_UNKNOWN`, `PROJECT_ROLE_OWNER`, `PROJECT_ROLE_WRITER`, `PROJECT_ROLE_READER`, `PROJECT_ROLE_NOT_SHARED`. |

### `GoogleCloudNotebooklmV1alphaAgentspaceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `documentName` | string | Output only. The full document name in Agentspace. |
| `documentTitle` | string | Output only. The title of the document. |

### `GoogleCloudNotebooklmV1alphaAudioOverview` fields

| Field | Type | Description |
|---|---|---|
| `audioOverviewId` | string | Output only. Unique ID of the audio overview. |
| `generationOptions` | GoogleCloudNotebooklmV1alphaAudioOverviewGenerationOptions | The options used to generate the audio overview. |
| `languageCode` | string | The language code of the generated audio overview. Use the BCP 47 language code (e.g. "en", "es", "hi", etc.). |
| `mimeType` | string enum | The mime type of the audio overview. Values: `MIME_TYPE_UNKNOWN`, `MIME_TYPE_WAV`, `MIME_TYPE_MP4`. |
| `name` | string | Identifier. The full resource name of the notebook. Format: `projects/{project}/locations/{location}/notebooks/{notebook}/audioOverviews/{audio_overview_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `status` | string enum | The status of the audio overview. Values: `AUDIO_OVERVIEW_STATUS_UNSPECIFIED`, `AUDIO_OVERVIEW_STATUS_NOT_STARTED`, `AUDIO_OVERVIEW_STATUS_IN_PROGRESS`, `AUDIO_OVERVIEW_STATUS_COMPLETE`, `AUDIO_OVERVIEW_STATUS_FAILED`. |

### `GoogleCloudNotebooklmV1alphaAudioOverviewGenerationOptions` fields

| Field | Type | Description |
|---|---|---|
| `episodeFocus` | string | What the hosts of the show should focus on. |
| `languageCode` | string | The language that the audio overview was requested in. |
| `sourceIds` | `array<GoogleCloudNotebooklmV1alphaSourceId>` | Optional. The sources in which the audio overview is grounded. |

### `GoogleCloudNotebooklmV1alphaBatchCreateSourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `userContents` | `array<GoogleCloudNotebooklmV1alphaUserContent>` | Required. The UserContents to be uploaded. |

### `GoogleCloudNotebooklmV1alphaBatchCreateSourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `sources` | `array<GoogleCloudNotebooklmV1alphaSource>` | The Sources. |

### `GoogleCloudNotebooklmV1alphaBatchDeleteNotebooksRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. Full resource names of Notebook, such as `projects/{project}/locations/{location}/notebooks/{notebook_id}`. |

### `GoogleCloudNotebooklmV1alphaBatchDeleteSourcesRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. Names of sources to be deleted. Format: projects/{project}/locations/{location}/notebooks/{notebook}/sources/{source} |

### `GoogleCloudNotebooklmV1alphaCmekConfig` fields

| Field | Type | Description |
|---|---|---|
| `kmsKey` | string | Required. KMS key resource name which will be used to encrypt resources `projects/{project}/locations/{location}/keyRings/{keyRing}/cryptoKeys/{keyId}`. |

### `GoogleCloudNotebooklmV1alphaCreateAudioOverviewRequest` fields

| Field | Type | Description |
|---|---|---|
| `generationOptions` | GoogleCloudNotebooklmV1alphaAudioOverviewGenerationOptions | Options for the audio overview generation. |

### `GoogleCloudNotebooklmV1alphaCreateAudioOverviewResponse` fields

| Field | Type | Description |
|---|---|---|
| `audioOverview` | GoogleCloudNotebooklmV1alphaAudioOverview | The generated audio overview. |

### `GoogleCloudNotebooklmV1alphaFailureReason` fields

| Field | Type | Description |
|---|---|---|
| `audioTranscriptionError` | GoogleCloudNotebooklmV1alphaFailureReasonAudioTranscriptionError | An audio file transcription specific error. |
| `domainBlocked` | GoogleCloudNotebooklmV1alphaFailureReasonDomainBlocked | Error if the user tries to add a source from a blocked domain. |
| `googleDriveError` | GoogleCloudNotebooklmV1alphaFailureReasonGoogleDriveError | A google drive specific error. |
| `ingestionError` | GoogleCloudNotebooklmV1alphaFailureReasonIngestionError | Indicates an error occurred while ingesting the source. |
| `mimeTypeBlocked` | GoogleCloudNotebooklmV1alphaFailureReasonMimeTypeBlocked | Indicates that the source MIME type is blocked. |
| `paywallError` | GoogleCloudNotebooklmV1alphaFailureReasonPaywallError | Indicates that the source is paywalled and cannot be ingested. |
| `policyCheckFailed` | GoogleCloudNotebooklmV1alphaFailureReasonPolicyCheckFailed | Indicates that the policy check failed. |
| `sourceEmpty` | GoogleCloudNotebooklmV1alphaFailureReasonSourceEmpty | Indicates that the source is empty. |
| `sourceLimitExceeded` | GoogleCloudNotebooklmV1alphaFailureReasonSourceLimitExceeded | Error if the user tries to update beyond their limits. |
| `sourceTooLong` | GoogleCloudNotebooklmV1alphaFailureReasonSourceTooLong | Indicates source word count exceeded the user's limit. |
| `sourceUnreachable` | GoogleCloudNotebooklmV1alphaFailureReasonSourceUnreachable | Indicates that the source is unreachable. |
| `unknown` | GoogleCloudNotebooklmV1alphaFailureReasonUnknown | Indicates an unknown error occurred. |
| `uploadError` | GoogleCloudNotebooklmV1alphaFailureReasonUploadError | Indicates an error occurred while uploading the source. |
| `youtubeError` | GoogleCloudNotebooklmV1alphaFailureReasonYoutubeError | A youtube specific error. |

### `GoogleCloudNotebooklmV1alphaFailureReasonAudioTranscriptionError` fields

| Field | Type | Description |
|---|---|---|
| `languageDetectionFailed` | GoogleCloudNotebooklmV1alphaFailureReasonAudioTranscriptionErrorLanguageDetectionFailed | Could not detect language of the file (it may not be speech). |
| `noAudioDetected` | GoogleCloudNotebooklmV1alphaFailureReasonAudioTranscriptionErrorNoAudioDetected | No audio was detected in the input file (it may have been a video). |

### `GoogleCloudNotebooklmV1alphaFailureReasonGoogleDriveError` fields

| Field | Type | Description |
|---|---|---|
| `downloadPrevented` | GoogleCloudNotebooklmV1alphaFailureReasonGoogleDriveErrorDownloadPrevented | The user was prevented from downloading the file. |

### `GoogleCloudNotebooklmV1alphaFailureReasonSourceTooLong` fields

| Field | Type | Description |
|---|---|---|
| `wordCount` | integer (int32) | The number of words in the source. |
| `wordLimit` | integer (int32) | The word count limit for the current user at the time of the upload. |

### `GoogleCloudNotebooklmV1alphaFailureReasonSourceUnreachable` fields

| Field | Type | Description |
|---|---|---|
| `errorDetails` | string enum | Describes why the source is unreachable. Values: `ERROR_REASON_UNSPECIFIED`, `ERROR_REASON_INVALID_URL`, `ERROR_REASON_NOT_ACCESSIBLE`, `ERROR_REASON_NOT_REACHABLE`, `ERROR_REASON_URL_NOT_FOUND`, `ERROR_REASON_TRANSIENT_ERROR`, `ERROR_REASON_FETCH_FAILED`, `ERROR_REASON_NOT_SUPPORTED`. |

### `GoogleCloudNotebooklmV1alphaFailureReasonYoutubeError` fields

| Field | Type | Description |
|---|---|---|
| `videoDeleted` | GoogleCloudNotebooklmV1alphaFailureReasonYoutubeErrorVideoDeleted | Error to indicate that the source was removed because the video was deleted. |

### `GoogleCloudNotebooklmV1alphaGoogleDocsSourceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | string | Output only. The document id of the google doc. |
| `revisionId` | string | Output only. Revision id for the doc. |

### `GoogleCloudNotebooklmV1alphaListRecentlyViewedNotebooksResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The page token, provide this to retrieve the subsequent page. |
| `notebooks` | `array<GoogleCloudNotebooklmV1alphaNotebook>` | The list of recently viewed notebooks. |

### `GoogleCloudNotebooklmV1alphaNotebook` fields

| Field | Type | Description |
|---|---|---|
| `cmekConfig` | GoogleCloudNotebooklmV1alphaCmekConfig | Output only. CMEK-related information for the Notebook. |
| `emoji` | string | Output only. The emoji of the notebook. |
| `metadata` | GoogleCloudNotebooklmV1alphaNotebookMetadata | Output only. The metadata of the notebook. |
| `name` | string | Identifier. The identifier of the notebook. Format: `projects/{project}/locations/{location}/notebooks/{notebook_id}`. This field must be a UTF-8 encoded string. |
| `notebookId` | string | Output only. Notebook id, which is the last segment of the notebook's resource name. |
| `sources` | `array<GoogleCloudNotebooklmV1alphaSource>` | Output only. List of sources in the notebook. This is an output only field. |
| `title` | string | Optional. The title of the notebook. |
| `webUri` | string | Output only. The web URI for opening the notebook in the NotebookLM Enterprise UI. |

### `GoogleCloudNotebooklmV1alphaNotebookMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time at which this project was created. |
| `isShareable` | boolean | True if the project is shareable. |
| `isShared` | boolean | True if this project is currently shared with other people, false otherwise. |
| `lastViewed` | string (google-datetime) | A timestamp indicating the time that the current in session user has last viewed the project. |

### `GoogleCloudNotebooklmV1alphaShareNotebookRequest` fields

| Field | Type | Description |
|---|---|---|
| `accountAndRoles` | `array<GoogleCloudNotebooklmV1alphaAccountAndRole>` | Required. The list of accounts and roles to share the notebook with. |
| `notifyViaEmail` | boolean | Required. Whether to notify the shared users via email. |

### `GoogleCloudNotebooklmV1alphaSource` fields

| Field | Type | Description |
|---|---|---|
| `metadata` | GoogleCloudNotebooklmV1alphaSourceMetadata | Output only. Metadata about the source. |
| `name` | string | Identifier. The full resource name of the source. Format: `projects/{project}/locations/{location}/notebooks/{notebook}/sources/{source_id}`. This field must be a UTF-8 encoded string with a length limit of 1024 characters. |
| `settings` | GoogleCloudNotebooklmV1alphaSourceSettings | Output only. Status of the source, and any failure reasons. |
| `sourceId` | GoogleCloudNotebooklmV1alphaSourceId | Optional. Output only. Source id, which is the last segment of the source's resource name. |
| `title` | string | Optional. Title of the source. |

### `GoogleCloudNotebooklmV1alphaSourceId` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The id of the source. |

### `GoogleCloudNotebooklmV1alphaSourceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `agentspaceMetadata` | GoogleCloudNotebooklmV1alphaAgentspaceMetadata | Metadata for an agentspace source. |
| `googleDocsMetadata` | GoogleCloudNotebooklmV1alphaGoogleDocsSourceMetadata | Metadata for a google doc source. |
| `sourceAddedTimestamp` | string (google-datetime) | The timestamp the source was added. |
| `tokenCount` | integer (int32) | The number of tokens in the source. |
| `wordCount` | integer (int32) | The word count of the source. |
| `youtubeMetadata` | GoogleCloudNotebooklmV1alphaYoutubeMetadata | Metadata for a youtube video source. |

### `GoogleCloudNotebooklmV1alphaSourceSettings` fields

| Field | Type | Description |
|---|---|---|
| `failureReason` | GoogleCloudNotebooklmV1alphaFailureReason | Failure reason containing details about why a source failed to ingest. |
| `status` | string enum | Status of the source. Values: `SOURCE_STATUS_UNSPECIFIED`, `SOURCE_STATUS_PENDING`, `SOURCE_STATUS_COMPLETE`, `SOURCE_STATUS_ERROR`, `SOURCE_STATUS_PENDING_DELETION`, `SOURCE_STATUS_TENTATIVE`. |

### `GoogleCloudNotebooklmV1alphaUserContent` fields

| Field | Type | Description |
|---|---|---|
| `agentspaceContent` | GoogleCloudNotebooklmV1alphaUserContentAgentspaceContent | Agentspace content uploaded as source. |
| `googleDriveContent` | GoogleCloudNotebooklmV1alphaUserContentGoogleDriveContent | The content from Google Drive. |
| `textContent` | GoogleCloudNotebooklmV1alphaUserContentTextContent | The text content uploaded as source. |
| `videoContent` | GoogleCloudNotebooklmV1alphaUserContentVideoContent | The video content uploaded as source. |
| `webContent` | GoogleCloudNotebooklmV1alphaUserContentWebContent | The web content uploaded as source. |

### `GoogleCloudNotebooklmV1alphaUserContentAgentspaceContent` fields

| Field | Type | Description |
|---|---|---|
| `documentName` | string | Optional. The full resource name of the Agentspace document. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document_id}`. |
| `engineName` | string | Optional. Engine to verify the permission of the document. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`. |
| `ideaforgeIdeaName` | string | Optional. Resource name of the idea forge instance. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/sessions/{session}/ideaForgeInstances/{instance}` |

### `GoogleCloudNotebooklmV1alphaUserContentGoogleDriveContent` fields

| Field | Type | Description |
|---|---|---|
| `documentId` | string | The document id of the selected document. |
| `mimeType` | string | The mime type of the selected document. This can be used to differentiate type of content selected in the drive picker. Use application/vnd.google-apps.document for Google Docs or application/vnd.google-apps.presentation for Google Slides. |
| `sourceName` | string | The name to be displayed for the source. |

### `GoogleCloudNotebooklmV1alphaUserContentTextContent` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The text to upload as the source (rewritten from the Discovery document, which describes `content` as the name to be displayed; `sourceName` is the display name; see Notes). |
| `sourceName` | string | The display name of the text source. |

### `GoogleCloudNotebooklmV1alphaUserContentVideoContent` fields

| Field | Type | Description |
|---|---|---|
| `youtubeUrl` | string | The youtube url of the video content. |

### `GoogleCloudNotebooklmV1alphaUserContentWebContent` fields

| Field | Type | Description |
|---|---|---|
| `sourceName` | string | The name to be displayed for the source. |
| `url` | string | If URL is supplied, will fetch the webpage in the backend. |

### `GoogleCloudNotebooklmV1alphaYoutubeMetadata` fields

| Field | Type | Description |
|---|---|---|
| `channelName` | string | Output only. The channel name of the youtube video. |
| `videoId` | string | Output only. The id of the youtube video. |

### `GoogleIamV1Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GoogleTypeExpr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `GoogleIamV1Policy` fields

| Field | Type | Description |
|---|---|---|
| `bindings` | `array<GoogleIamV1Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `GoogleIamV1SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | GoogleIamV1Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |

### `GoogleLongrunningListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<GoogleLongrunningOperation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `GoogleLongrunningOperation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleMonitoringV3Point` fields

| Field | Type | Description |
|---|---|---|
| `interval` | GoogleMonitoringV3TimeInterval | The time interval to which the data point applies. For `GAUGE` metrics, the start time is optional, but if it is supplied, it must equal the end time. For `DELTA` metrics, the start and end time should specify a non-zero interval, with subsequent points specifying contiguous and non-overlapping intervals. For `CUMULATIVE` metrics, the start and end time should specify a non-zero interval, with subsequent points specifying the same start time and increasing end times, until an event resets the cumulative value to zero and sets a new start time for the following points. |
| `value` | GoogleMonitoringV3TypedValue | The value of the data point. |

### `GoogleMonitoringV3TimeInterval` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Required. The end of the time interval. |
| `startTime` | string (google-datetime) | Optional. The beginning of the time interval. The default value for the start time is the end time. The start time must not be later than the end time. |

### `GoogleMonitoringV3TimeSeries` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Input only. A detailed description of the time series that will be associated with the google.api.MetricDescriptor for the metric. Once set, this field cannot be changed through CreateTimeSeries. |
| `metadata` | GoogleApiMonitoredResourceMetadata | Output only. The associated monitored resource metadata. When reading a time series, this field will include metadata labels that are explicitly named in the reduction. When creating a time series, this field is ignored. |
| `metric` | GoogleApiMetric | The associated metric. A fully-specified metric used to identify the time series. |
| `metricKind` | string enum | The metric kind of the time series. When listing time series, this metric kind might be different from the metric kind of the associated metric if this time series is an alignment or reduction of other time series. When creating a time series, this field is optional. If present, it must be the same as the metric kind of the associated metric. If the associated metric's descriptor must be auto-created, then this field specifies the metric kind of the new descriptor and must be either `GAUGE` (the default) or `CUMULATIVE`. Values: `METRIC_KIND_UNSPECIFIED`, `GAUGE`, `DELTA`, `CUMULATIVE`. |
| `points` | `array<GoogleMonitoringV3Point>` | The data points of this time series. When listing time series, points are returned in reverse time order. When creating a time series, this field must contain exactly one point and the point's type must be the same as the value type of the associated metric. If the associated metric's descriptor must be auto-created, then the value type of the descriptor is determined by the point's type, which must be `BOOL`, `INT64`, `DOUBLE`, or `DISTRIBUTION`. |
| `resource` | GoogleApiMonitoredResource | The associated monitored resource. Custom metrics can use only certain monitored resource types in their time series data. For more information, see Monitored resources for custom metrics (https://cloud.google.com/monitoring/custom-metrics/creating-metrics#custom-metric-resources). |
| `unit` | string | The units in which the metric value is reported. It is only applicable if the `value_type` is `INT64`, `DOUBLE`, or `DISTRIBUTION`. The `unit` defines the representation of the stored metric values. This field can only be changed through CreateTimeSeries when it is empty. |
| `valueType` | string enum | The value type of the time series. When listing time series, this value type might be different from the value type of the associated metric if this time series is an alignment or reduction of other time series. When creating a time series, this field is optional. If present, it must be the same as the type of the data in the `points` field. Values: `VALUE_TYPE_UNSPECIFIED`, `BOOL`, `INT64`, `DOUBLE`, `STRING`, `DISTRIBUTION`, `MONEY`. |

### `GoogleMonitoringV3TypedValue` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | A Boolean value: `true` or `false`. Mutually exclusive with `int64Value`, `doubleValue`, `stringValue`, `distributionValue` (proto `oneof value`; set at most one; see Notes). |
| `distributionValue` | GoogleApiDistribution | A distribution value. Mutually exclusive with `boolValue`, `int64Value`, `doubleValue`, `stringValue` (proto `oneof value`; set at most one; see Notes). |
| `doubleValue` | number (double) | A 64-bit double-precision floating-point number. Its magnitude is approximately ±10^±300 (superscript restored from the source proto; not in the official docs: as an IEEE 754 binary64 value, a finite value lies between `-1.7976931348623157e308` and `1.7976931348623157e308`; see Notes) and it has 16 significant digits of precision. Mutually exclusive with `boolValue`, `int64Value`, `stringValue`, `distributionValue` (proto `oneof value`; set at most one; see Notes). |
| `int64Value` | string (int64) | A 64-bit integer. Its range is approximately ±9.2x10^18 (superscript restored from the source proto; see Notes). Mutually exclusive with `boolValue`, `doubleValue`, `stringValue`, `distributionValue` (proto `oneof value`; set at most one; see Notes). |
| `stringValue` | string | A variable-length string value. Mutually exclusive with `boolValue`, `int64Value`, `doubleValue`, `distributionValue` (proto `oneof value`; set at most one; see Notes). |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeDate` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `GoogleTypeDateTime` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Optional. Day of month. Must be from 1 to 31 and valid for the year and month, or 0 if specifying a datetime without a day. |
| `hours` | integer (int32) | Optional. Hours of day in 24 hour format. Should be from 0 to 23, defaults to 0 (midnight). An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Optional. Minutes of hour of day. Must be from 0 to 59, defaults to 0. |
| `month` | integer (int32) | Optional. Month of year. Must be from 1 to 12, or 0 if specifying a datetime without a month. |
| `nanos` | integer (int32) | Optional. Fractions of seconds in nanoseconds. Must be from 0 to 999,999,999, defaults to 0. |
| `seconds` | integer (int32) | Optional. Seconds of minutes of the time. Must normally be from 0 to 59, defaults to 0. An API may allow the value 60 if it allows leap-seconds. |
| `timeZone` | GoogleTypeTimeZone | Time zone. Mutually exclusive with `utcOffset` (proto `oneof time_offset`; set at most one; see Notes). |
| `utcOffset` | string (google-duration) | UTC offset. Must be whole seconds, between -18 hours and +18 hours. For example, a UTC offset of -4:00 would be represented as { seconds: -14400 } (in REST JSON, the string `"-14400s"`; see Notes). Mutually exclusive with `timeZone` (proto `oneof time_offset`; set at most one; see Notes). |
| `year` | integer (int32) | Optional. Year of date. Must be from 1 to 9999, or 0 if specifying a datetime without a year. |

### `GoogleTypeExpr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `GoogleTypeLatLng` fields

| Field | Type | Description |
|---|---|---|
| `latitude` | number (double) | The latitude in degrees. It must be in the range \[-90.0, +90.0\]. |
| `longitude` | number (double) | The longitude in degrees. It must be in the range \[-180.0, +180.0\]. |

### `GoogleTypeTimeZone` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | IANA Time Zone Database time zone. For example "America/New_York". |
| `version` | string | Optional. IANA Time Zone Database version number. For example "2019a". |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `discoveryengine` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/discoveryengine.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1.json, v1beta (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1beta.json, v1alpha (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/discoveryengine.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. A method uses the exact type name its request or response names in the REST reference; search this category's pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method.
- Rewritten from the Discovery document: the `content` field of `GoogleCloudNotebooklmV1alphaUserContentTextContent` reads "The name to be displayed for the source.", which repeats its sibling `sourceName` ("The display name of the text source."), while the type itself and the parent field `textContent` are "The text content uploaded as source."; this page describes `content` as the text of the source, an inference from those descriptions that the Discovery document does not state.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Source inconsistency: the `feedback` field of the `UserEvent` schemas is described as "optional except for the `add-feedback` event types", but the `eventType` description of the same schemas, which lists the allowed values, does not include `add-feedback`; the source proto has the same two comments (google/cloud/discoveryengine/v1beta/user_event.proto, googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/user_event.proto). Neither says whether `add-feedback` is accepted, so check it against the current user event documentation before you send or validate it.
- Source inconsistency: the `trainDataPath` description first lists the columns as "the doc_id and query_id and score", then gives the header and the example in the order query ID, corpus ID, score (`query-id\tcorpus-id\tscore`, `query1\tdoc1\t1`); the source proto has the same text (google/cloud/discoveryengine/v1beta/search_tuning_service.proto, googleapis commit 56eddd2). In the example, `\t` stands for the tab character that separates the columns of a TSV file, not the two characters `\` and `t`.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Source inconsistency: the `query` description of the `StreamAssistRequest` schemas says "Empty query is only supported if `file_ids` are provided", but the `StreamAssistRequest` and `Query` schemas of the v1, v1alpha and v1beta Discovery documents have no `file_ids` / `fileIds` field; do not send an empty `query` relying on this sentence until you find where the API takes the file IDs.
- Corrected from the Discovery document: the `doubleValue` description of `TypedValue` reads "approximately ±10±300", with the superscript markup dropped; google/monitoring/v3/common.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/monitoring/v3/common.proto) writes `&plusmn;10<sup>&plusmn;300</sup>`, shown here as `±10^±300`. Not in the official docs: the largest finite double (IEEE 754 binary64) is about `1.7976931348623157e308`.
- Corrected from the Discovery document: the `int64Value` description of `TypedValue` reads "approximately ±9.2x1018", with the superscript markup dropped; google/monitoring/v3/common.proto (googleapis commit 56eddd2) writes `&plusmn;9.2x10<sup>18</sup>`, shown here as `±9.2x10^18`. Not in the official docs: a signed 64-bit integer ranges from `-9223372036854775808` to `9223372036854775807`.
- Adapted from the Discovery document: `utcOffset` of `DateTime` is a `google.protobuf.Duration` (`format: google-duration`); the example `{ seconds: -14400 }` is the proto message form, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"-14400s"`.
- Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:'ANY("king kong")'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\"persona_A\")"` on that page).
- Corrected from the Discovery document: the `corpusDataPath` and `queryDataPath` descriptions (`GcsTrainingInput`) give the data path format as `gs:///`, with the placeholders dropped; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) both comments read "The data path format is `gs://<bucket_to_data>/<jsonl_file_name>`.", which this page shows.
- Corrected from the Discovery document: the `trainDataPath` description (`GcsTrainingInput`) gives the format as `gs:///`; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) the comment reads "`gs://<bucket_to_data>/<tsv_file_name>`", which this page shows.
- Corrected from the Discovery document: the `corpusDataPath` example line reads `{"_id": "doc1", title: "relevant doc", "text": "relevant text"}`, with the key `title` unquoted (the source proto comment is the same); a JSONL line must be valid JSON, where object keys are strings in double quotes, so this page quotes it.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Mutually exclusive fields of `GoogleMonitoringV3TypedValue`: `boolValue`, `int64Value`, `doubleValue`, `stringValue`, `distributionValue` are the members of `oneof value` in the proto (`google/monitoring/v3/common.proto`, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/monitoring/v3/common.proto, commit `56eddd2`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Mutually exclusive fields of `GoogleTypeDateTime`: `utcOffset`, `timeZone` are the members of `oneof time_offset` in the proto (`google/type/datetime.proto`, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/type/datetime.proto, commit `56eddd2`), so a message contains at most one of them (for output-only fields, the response contains at most one). The Discovery document has no notation for `oneof` and lists them as independent fields.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1, https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta, https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
