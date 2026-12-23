---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 26/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue`

- TrajectorySingleToolUse metric value for an instance.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseResults`

- Results for TrajectorySingleToolUse metric.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseSpec`

- Spec for TrajectorySingleToolUse metric - returns 1 if tool is present in the predicted trajectory, else 0.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Transcription`

- Audio transcription in Server Content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TranslationConfig`

- Config for translation features.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Trial`

- A message representing a Trial. A Trial contains a unique set of Parameters that has been or will be evaluated, along with the objective metrics got by running the Trial.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrialContext`

- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrialParameter`

- A message representing a parameter to be tuned.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TrustedParticipant`

- A participant granted access to a CollaborativeProject.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TunedModel`

- The Model Registry Model and Online Prediction Endpoint associated with this TuningJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TunedModelCheckpoint`

- TunedModelCheckpoint for the Tuned Model of a Tuning Job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TunedModelRef`

- TunedModel Reference for legacy model migration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TuningDataStats`

- The tuning data statistic values for TuningJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TuningJob`

- Represents a TuningJob that runs with Google owned models.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1TuningJobMetadata`

- Tuning job metadata.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeleteCollaborativeProjectMemoryRequest`

- Request message for CollaborativeProjectService.UndeleteCollaborativeProjectMemory.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployIndexOperationMetadata`

- Runtime operation information for IndexEndpointService.UndeployIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployIndexRequest`

- Request message for IndexEndpointService.UndeployIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployIndexResponse`

- Response message for IndexEndpointService.UndeployIndex.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1UndeployModelOperationMetadata`

- Runtime operation information for EndpointService.UndeployModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployModelRequest`

- Request message for EndpointService.UndeployModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UndeployModelResponse`

- Response message for EndpointService.UndeployModel.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1UnmanagedContainerModel`

- Contains model information necessary to perform batch prediction without requiring a full model import.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateCollaborativeProjectMemoryRequest`

- Request message for CollaborativeProjectService.UpdateCollaborativeProjectMemory.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateDeploymentResourcePoolOperationMetadata`

- Runtime operation information for UpdateDeploymentResourcePool method.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateEndpointLongRunningRequest`

- Request message for EndpointService.UpdateEndpointLongRunning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateExplanationDatasetOperationMetadata`

- Runtime operation information for ModelService.UpdateExplanationDataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateExplanationDatasetRequest`

- Request message for ModelService.UpdateExplanationDataset.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateExplanationDatasetResponse`

- Response message of ModelService.UpdateExplanationDataset operation.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1UpdateFeatureGroupOperationMetadata`

- Details of operations that perform update FeatureGroup.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateFeatureOnlineStoreOperationMetadata`

- Details of operations that perform update FeatureOnlineStore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateFeatureOperationMetadata`

- Details of operations that perform update Feature.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateFeatureViewOperationMetadata`

- Details of operations that perform update FeatureView.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateFeaturestoreOperationMetadata`

- Details of operations that perform update Featurestore.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateIndexOperationMetadata`

- Runtime operation information for IndexService.UpdateIndex.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateModelDeploymentMonitoringJobOperationMetadata`

- Runtime operation information for JobService.UpdateModelDeploymentMonitoringJob.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateModelMonitorOperationMetadata`

- Runtime operation information for ModelMonitoringService.UpdateModelMonitor.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateOnlineEvaluatorOperationMetadata`

- Metadata for the UpdateOnlineEvaluator operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdatePersistentResourceOperationMetadata`

- Details of operations that perform update PersistentResource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateSpecialistPoolOperationMetadata`

- Runtime operation metadata for SpecialistPoolService.UpdateSpecialistPool.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpdateTensorboardOperationMetadata`

- Details of operations that perform update Tensorboard.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpgradeNotebookRuntimeOperationMetadata`

- Metadata information for NotebookService.UpgradeNotebookRuntime.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpgradeNotebookRuntimeRequest`

- Request message for NotebookService.UpgradeNotebookRuntime.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1UploadArtifactRequest`

- Request for ArtifactService.UploadArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UploadArtifactResponse`

- Response for ArtifactService.UploadArtifact.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UploadModelOperationMetadata`

- Details of ModelService.UploadModel operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UploadModelRequest`

- Request message for ModelService.UploadModel.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UploadModelResponse`

- Response message of ModelService.UploadModel operation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UploadRagFileConfig`

- Config for uploading RagFile.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UploadRagFileRequest`

- Request message for VertexRagDataService.UploadRagFile.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UploadRagFileResponse`

- Response message for VertexRagDataService.UploadRagFile.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpsertDatapointsRequest`

- Request message for IndexService.UpsertDatapoints
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpsertDatapointsResponse`

- Response message for IndexService.UpsertDatapoints
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1UpsertExamplesRequest`

- Request message for ExampleStoreService.UpsertExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpsertExamplesResponse`

- Response message for ExampleStoreService.UpsertExamples.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UpsertExamplesResponseUpsertResult`

- The result for creating/updating a single example.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UrlContext`

- Tool to support URL context.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1UrlContextMetadata`

- Metadata returned when the model uses the `url_context` tool to get information from a user-provided URL.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UrlMetadata`

- The metadata for a single URL retrieval.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UsageMetadata`

- Usage metadata about the content generation request and response. This message provides a detailed breakdown of token usage and other relevant metrics.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UserActionReference`

- References an API call. It contains more information about long running operation and Jobs that are triggered by the API call.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UserContext`

- Context about the end user who produced a TaskClientEvent. Every field is optional and independent; leave unknown fields unset rather than guessing. When present, the user context is appended to the harness model input for the turn this input starts, so the model can take it into account when interpreting the input and writing its reply. It is not echoed back on TaskServerEvents. The user's device type is intentionally omitted to keep this first version simple; it can be added later if agents need it.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UserScenario`

- Output of user scenario generation.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UserScenarioGenerationConfig`

- User scenario generation configuration.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1UserSpecifiedMetadata`

- Metadata provided by users.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardRequest`

- Request message for GenAiTuningService.ValidateReinforcementTuningReward.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse`

- Response message for GenAiTuningService.ValidateReinforcementTuningReward.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Value`

- Value is the value of the field.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VeoHyperParameters`

- Hyperparameters for Veo.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VeoLoraTuningSpec`

- Tuning Spec for Veo LoRA Model Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VeoTuningSpec`

- Tuning Spec for Veo Model Tuning.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1Verifier`

- A declarative success criterion for a goal. Harness-agnostic: the runtime follows the description to decide pass/fail and to repair on failure. A criterion may be checked automatically (`auto_verification`, `nl_criteria`, `command_check`) or by a human (`human_check`, resolved via a HITL elicitation at verification time). If `kind` is unset the Verifier carries no criterion and is ignored. On a Task with a local environment, verifiers do not access the environment: `nl_criteria` and `auto_verification` are judged on the record of the agent's work in the current turn, and `command_check` is not allowed.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VertexAISearch`

- Retrieve from Vertex AI Search datastore or engine for grounding. datastore and engine are mutually exclusive. See https://cloud.google.com/products/agent-builder
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VertexAISearchDataStoreSpec`

- Define data stores within engine to filter on in a search call and configurations for those data stores. For more information, see https://cloud.google.com/generative-ai-app-builder/docs/reference/rpc/google.cloud.discoveryengine.v1#datastorespec
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VertexAiSearchConfig`

- Config for the Vertex AI Search.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VertexMultimodalDatasetDestination`

- The details for a Vertex Multimodal Dataset output.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VertexMultimodalDatasetSource`

- The Vertex Multimodal Dataset for the input content.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VertexRagStore`

- Retrieve from Vertex RAG Store for grounding.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VertexRagStoreRagResource`

- The definition of the Rag resource.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VideoMetadata`

- Provides metadata for a video, including the start and end offsets for clipping and the frame rate.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VideoResponseFormat`

- Configuration for video-specific output formatting.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1VoiceConfig`

- Configuration for a voice.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1WorkerPoolSpec`

- Represents the spec of a worker pool in a job.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1WorkspaceArtifact`

- An artifact listed by ArtifactService.ListWorkspaceArtifacts: a file or directory in the workspace, or a link to an entity in a first-party or third-party store.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1WriteFeatureValuesPayload`

- Contains Feature values to be written for a specific entity.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1WriteFeatureValuesRequest`

- Request message for FeaturestoreOnlineServingService.WriteFeatureValues.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1WriteFeatureValuesResponse`

- Response message for FeaturestoreOnlineServingService.WriteFeatureValues.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataRequest`

- Request message for TensorboardService.WriteTensorboardExperimentData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataResponse`

- Response message for TensorboardService.WriteTensorboardExperimentData.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1WriteTensorboardRunDataRequest`

- Request message for TensorboardService.WriteTensorboardRunData.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1WriteTensorboardRunDataResponse`

- Response message for TensorboardService.WriteTensorboardRunData.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudAiplatformV1beta1XmanagerAuthConfig`

- Controls who may use an XmanagerInstance, and the OAuth client they sign in with.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1XmanagerAuthConfigOAuthClient`

- An OAuth 2.0 client of type "Web application" in the project of the ModelDevelopmentCluster.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1XmanagerInstance`

- XmanagerInstance represents a managed Xmanager on Cloud deployment.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1XprofConfig`

- XprofConfig contains the configuration for managed XProf.
- Version: v1beta1

### `GoogleCloudAiplatformV1beta1XraiAttribution`

- An explanation method that redistributes Integrated Gradients attributions to segmented regions, taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 Supported only by image Models.
- Version: v1beta1

### `GoogleCloudLocationListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1beta1)

### `GoogleCloudLocationLocation`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1beta1)

### `GoogleIamV1Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1 (same fields in v1beta1)

### `GoogleIamV1GetIamPolicyRequest`

- Request message for `GetIamPolicy` method.
- Version: v1beta1

### `GoogleIamV1GetPolicyOptions`

- Encapsulates settings provided to GetIamPolicy.
- Version: v1beta1

### `GoogleIamV1Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1beta1)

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
- Version: v1 (same fields in v1beta1)

### `GoogleIamV1TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1beta1

### `GoogleIamV1TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta1)

### `GoogleLearningVertexApiInteractionsV1CreateVoiceHttpTranscoderRequest`

- Request for creating a voice.
- Version: v1

### `GoogleLearningVertexApiInteractionsV1CreateVoiceRequest`

- Request for creating a voice.
- Version: v1

### `GoogleLearningVertexApiInteractionsV1DeleteVoiceResponse`

- Response for deleting a voice.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleLearningVertexApiInteractionsV1ListVoicesResponse`

- Response for listing voices.
- Version: v1

### `GoogleLearningVertexApiInteractionsV1beta1CreateVoiceHttpTranscoderRequest`

- Request for creating a voice.
- Version: v1beta1

### `GoogleLearningVertexApiInteractionsV1beta1CreateVoiceRequest`

- Request for creating a voice.
- Version: v1beta1

### `GoogleLearningVertexApiInteractionsV1beta1DeleteVoiceResponse`

- Response for deleting a voice.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponse`

- Response for listing voices.
- Version: v1beta1

### `GoogleLongrunningListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1beta1)

### `GoogleLongrunningOperation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta1)

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1)

### `GoogleTypeColor`

- Represents a color in the RGBA color space. This representation is designed for simplicity of conversion to and from color representations in various languages over compactness. For example, the fields of this representation can be trivially provided to the constructor of `java.awt.Color` in Java; it can also be trivially provided to UIColor's `+colorWithRed:green:blue:alpha` method in iOS; and, with just a little work, it can be easily formatted into a CSS `rgba()` string in JavaScript. This reference page doesn't have information about the absolute color space that should be used to interpret the RGB value—for example, sRGB, Adobe RGB, DCI-P3, and BT.2020. By default, applications should assume the sRGB color space. When color equality needs to be decided, implementations, unless documented otherwise, treat two colors as equal if all their red, green, blue, and alpha values each differ by at most `1e-5`. Example (Java): import com.google.type.Color; // ... public static java.awt.Color fromProto(Color protocolor) { float alpha = protocolor.hasAlpha() ? protocolor.getAlpha().getValue() : 1.0; return new java.awt.Color( protocolor.getRed(), protocolor.getGreen(), protocolor.getBlue(), alpha); } public static Color toProto(java.awt.Color color) { float red = (float) color.getRed(); float green = (float) color.getGreen(); float blue = (float) color.getBlue(); float denominator = 255.0; Color.Builder resultBuilder = Color .newBuilder() .setRed(red / denominator) .setGreen(green / denominator) .setBlue(blue / denominator); int alpha = color.getAlpha(); if (alpha != 255) { result.setAlpha( FloatValue .newBuilder() .setValue(((float) alpha) / denominator) .build()); } return resultBuilder.build(); } // ... Example (iOS / Obj-C): // ... static UIColor\* fromProto(Color\* protocolor) { float red = \[protocolor red\]; float green = \[protocolor green\]; float blue = \[protocolor blue\]; FloatValue\* alpha_wrapper = \[protocolor alpha\]; float alpha = 1.0; if (alpha_wrapper != nil) { alpha = \[alpha_wrapper value\]; } return \[UIColor colorWithRed:red green:green blue:blue alpha:alpha\]; } static Color\* toProto(UIColor\* color) { CGFloat red, green, blue, alpha; if (!\[color getRed:&red green:&green blue:&blue alpha:&alpha\]) { return nil; } Color\* result = \[\[Color alloc\] init\]; \[result setRed:red\]; \[result setGreen:green\]; \[result setBlue:blue\]; if (alpha <= 0.9999) { \[result setAlpha:floatWrapperWithValue(alpha)\]; } \[result autorelease\]; return result; } // ... Example (JavaScript): // ... var protoToCssColor = function(rgb_color) { var redFrac = rgb_color.red || 0.0; var greenFrac = rgb_color.green || 0.0; var blueFrac = rgb_color.blue || 0.0; var red = Math.floor(redFrac \* 255); var green = Math.floor(greenFrac \* 255); var blue = Math.floor(blueFrac \* 255); if (!('alpha' in rgb_color)) { return rgbToCssColor(red, green, blue); } var alphaFrac = rgb_color.alpha.value || 0.0; var rgbParams = \[red, green, blue\].join(','); return \['rgba(', rgbParams, ',', alphaFrac, ')'\].join(''); }; var rgbToCssColor = function(red, green, blue) { var rgbNumber = new Number((red << 16) | (green << 8) | blue); var hexString = rgbNumber.toString(16); var missingZeros = 6 - hexString.length; var resultBuilder = \['#'\]; for (var i = 0; i < missingZeros; i++) { resultBuilder.push('0'); } resultBuilder.push(hexString); return resultBuilder.join(''); }; // ...
- Version: v1 (same fields in v1beta1)

### `GoogleTypeDate`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1 (same fields in v1beta1)

### `GoogleTypeExpr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1 (same fields in v1beta1)

### `GoogleTypeInterval`

- Represents a time interval, encoded as a Timestamp start (inclusive) and a Timestamp end (exclusive). The start must be less than or equal to the end. When the start equals the end, the interval is empty (matches no time). When both start and end are unspecified, the interval matches any time.
- Version: v1 (same fields in v1beta1)

### `GoogleTypeLatLng`

- An object that represents a latitude/longitude pair. This is expressed as a pair of doubles to represent degrees latitude and degrees longitude. Unless specified otherwise, this object must conform to the WGS84 standard. Values must be within normalized ranges.
- Version: v1 (same fields in v1beta1)

### `GoogleTypeMoney`

- Represents an amount of money with its currency type.
- Version: v1 (same fields in v1beta1)

### Shape of `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "score": "number (float)"
}
```

### Example `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "score": 0
}
```

## Options / Props

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue` fields

| Field | Type | Description |
|---|---|---|
| `score` | number (float) | Output only. TrajectorySingleToolUse score. |

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseResults` fields

| Field | Type | Description |
|---|---|---|
| `trajectorySingleToolUseMetricValues` | `array<GoogleCloudAiplatformV1beta1TrajectorySingleToolUseMetricValue>` | Output only. TrajectorySingleToolUse metric values. |

### `GoogleCloudAiplatformV1beta1TrajectorySingleToolUseSpec` fields

| Field | Type | Description |
|---|---|---|
| `toolName` | string | Required. Spec for tool name to be checked for in the predicted trajectory. |

### `GoogleCloudAiplatformV1beta1Transcription` fields

| Field | Type | Description |
|---|---|---|
| `finished` | boolean | Optional. The bool indicates the end of the transcription. |
| `text` | string | Optional. Transcription text. |

### `GoogleCloudAiplatformV1beta1TranslationConfig` fields

| Field | Type | Description |
|---|---|---|
| `echoTargetLanguage` | boolean | Optional. If `true`, the model will generate audio when the target language is spoken, essentially it will parrot the input. If `false`, we will not produce audio for the target language. |
| `targetLanguageCode` | string | Required. The target language for translation. Supported values are BCP-47 language codes (e.g. "en", "es", "fr"). |

### `GoogleCloudAiplatformV1beta1Trial` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Output only. The identifier of the client that originally requested this Trial. Each client is identified by a unique client_id. When a client asks for a suggestion, Vertex AI Vizier will assign it a Trial. The client should evaluate the Trial, complete it, and report back to Vertex AI Vizier. If suggestion is asked again by same client_id before the Trial is completed, the same Trial will be returned. Multiple clients with different client_ids can ask for suggestions simultaneously, each of them will get their own Trial. |
| `customJob` | string | Output only. The CustomJob name linked to the Trial. It's set for a HyperparameterTuningJob's Trial. |
| `endTime` | string (google-datetime) | Output only. Time when the Trial's status changed to `SUCCEEDED` or `INFEASIBLE`. |
| `finalMeasurement` | GoogleCloudAiplatformV1beta1Measurement | Output only. The final measurement containing the objective value. |
| `id` | string | Output only. The identifier of the Trial assigned by the service. |
| `infeasibleReason` | string | Output only. A human readable string describing why the Trial is infeasible. This is set only if Trial state is `INFEASIBLE`. |
| `measurements` | `array<GoogleCloudAiplatformV1beta1Measurement>` | Output only. A list of measurements that are strictly lexicographically ordered by their induced tuples (steps, elapsed_duration). These are used for early stopping computations. |
| `name` | string | Output only. Resource name of the Trial assigned by the service. |
| `parameters` | `array<GoogleCloudAiplatformV1beta1TrialParameter>` | Output only. The parameters of the Trial. |
| `startTime` | string (google-datetime) | Output only. Time when the Trial was started. |
| `state` | string enum | Output only. The detailed state of the Trial. Values: `STATE_UNSPECIFIED`, `REQUESTED`, `ACTIVE`, `STOPPING`, `SUCCEEDED`, `INFEASIBLE`. |
| `webAccessUris` | `map<string, string>` | Output only. URIs for accessing interactive shells (https://cloud.google.com/vertex-ai/docs/training/monitor-debug-interactive-shell) (one URI for each training node). Only available if this trial is part of a HyperparameterTuningJob and the job's trial_job_spec.enable_web_access field is `true`. The keys are names of each node used for the trial; for example, `workerpool0-0` for the primary node, `workerpool1-0` for the first node in the second worker pool, and `workerpool1-1` for the second node in the second worker pool. The values are the URIs for each node's interactive shell. |

### `GoogleCloudAiplatformV1beta1TrialContext` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | A human-readable field which can store a description of this context. This will become part of the resulting Trial's description field. |
| `parameters` | `array<GoogleCloudAiplatformV1beta1TrialParameter>` | If/when a Trial is generated or selected from this Context, its Parameters will match any parameters specified here. (I.e. if this context specifies parameter name:'a' int_value:3, then a resulting Trial will have int_value:3 for its parameter named 'a'.) Note that we first attempt to match existing REQUESTED Trials with contexts, and if there are no matches, we generate suggestions in the subspace defined by the parameters specified here. NOTE: a Context without any Parameters matches the entire feasible search space. |

### `GoogleCloudAiplatformV1beta1TrialParameter` fields

| Field | Type | Description |
|---|---|---|
| `parameterId` | string | Output only. The ID of the parameter. The parameter should be defined in StudySpec's Parameters. |
| `value` | any | Output only. The value of the parameter. `number_value` will be set if a parameter defined in StudySpec is in type 'INTEGER', 'DOUBLE' or 'DISCRETE'. `string_value` will be set if a parameter defined in StudySpec is in type 'CATEGORICAL'. |

### `GoogleCloudAiplatformV1beta1TrustedParticipant` fields

| Field | Type | Description |
|---|---|---|
| `identifier` | string | Required. The participant's identity. For `AGENT`, the agent's SPIFFE ID without the `principal://` prefix, the same value as the agent's `effective_identity`. |
| `participantType` | string enum | Required. The type of the participant. Values: `PARTICIPANT_TYPE_UNSPECIFIED`, `AGENT`. |

### `GoogleCloudAiplatformV1beta1TunedModel` fields

| Field | Type | Description |
|---|---|---|
| `checkpoints` | `array<GoogleCloudAiplatformV1beta1TunedModelCheckpoint>` | Output only. The checkpoints associated with this TunedModel. This field is only populated for tuning jobs that enable intermediate checkpoints. |
| `endpoint` | string | Output only. A resource name of an Endpoint. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. |
| `model` | string | Output only. The resource name of the TunedModel. Format: `projects/{project}/locations/{location}/models/{model}@{version_id}` When tuning from a base model, the version ID will be 1. For continuous tuning, if the provided tuned_model_display_name is set and different from parent model's display name, the tuned model will have a new parent model with version 1. Otherwise the version id will be incremented by 1 from the last version ID in the parent model. E.g., `projects/{project}/locations/{location}/models/{model}@{last_version_id + 1}` |

### `GoogleCloudAiplatformV1beta1TunedModelCheckpoint` fields

| Field | Type | Description |
|---|---|---|
| `checkpointId` | string | The ID of the checkpoint. |
| `endpoint` | string | The Endpoint resource name that the checkpoint is deployed to. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}`. |
| `epoch` | string (int64) | The epoch of the checkpoint. |
| `step` | string (int64) | The step of the checkpoint. |

### `GoogleCloudAiplatformV1beta1TunedModelRef` fields

| Field | Type | Description |
|---|---|---|
| `pipelineJob` | string | Support migration from tuning job list page, from bison model to gemini model. |
| `tunedModel` | string | Support migration from model registry. |
| `tuningJob` | string | Support migration from tuning job list page, from gemini-1.0-pro-002 to 1.5 and above. |

### `GoogleCloudAiplatformV1beta1TuningDataStats` fields

| Field | Type | Description |
|---|---|---|
| `distillationDataStats` | GoogleCloudAiplatformV1beta1DistillationDataStats | Output only. Statistics for distillation prompt dataset. These statistics do not include the responses sampled from the teacher model. |
| `preferenceOptimizationDataStats` | GoogleCloudAiplatformV1beta1PreferenceOptimizationDataStats | Output only. Statistics for preference optimization. |
| `reinforcementTuningDataStats` | GoogleCloudAiplatformV1beta1DatasetStats | Output only. Statistics for reinforcement tuning. |
| `supervisedTuningDataStats` | GoogleCloudAiplatformV1beta1SupervisedTuningDataStats | The SFT Tuning data stats. |

### `GoogleCloudAiplatformV1beta1TuningJob` fields

| Field | Type | Description |
|---|---|---|
| `baseModel` | string | The base model that is being tuned. See Supported models (https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/tuning#supported_models). |
| `createTime` | string (google-datetime) | Output only. Time when the TuningJob was created. |
| `customBaseModel` | string | Optional. The user-provided path to custom model weights. Set this field to tune a custom model. The path must be a Cloud Storage directory that contains the model weights in .safetensors format along with associated model metadata files. If this field is set, the base_model field must still be set to indicate which base model the custom model is derived from. This feature is only available for open source models. |
| `description` | string | Optional. The description of the TuningJob. |
| `distillationSpec` | GoogleCloudAiplatformV1beta1DistillationSpec | Tuning Spec for Distillation. |
| `encryptionSpec` | GoogleCloudAiplatformV1beta1EncryptionSpec | Customer-managed encryption key options for a TuningJob. If this is set, then all resources created by the TuningJob will be encrypted with the provided encryption key. |
| `endTime` | string (google-datetime) | Output only. Time when the TuningJob entered any of the following JobStates: `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLED`, `JOB_STATE_EXPIRED`. |
| `error` | GoogleRpcStatus | Output only. Only populated when job's state is `JOB_STATE_FAILED` or `JOB_STATE_CANCELLED`. |
| `evaluateDatasetRuns` | `array<GoogleCloudAiplatformV1beta1EvaluateDatasetRun>` | Output only. Evaluation runs for the Tuning Job. |
| `experiment` | string | Output only. The Experiment associated with this TuningJob. |
| `fullFineTuningSpec` | GoogleCloudAiplatformV1beta1FullFineTuningSpec | Tuning Spec for Full Fine Tuning. |
| `gcsMetricsUri` | string | Output only. The Cloud Storage metrics URI associated with this TuningJob. |
| `labels` | `map<string, string>` | Optional. The labels with user-defined metadata to organize TuningJob and generated resources such as Model and Endpoint. Label keys and values can be no longer than 64 characters (Unicode codepoints), can only contain lowercase letters, numeric characters, underscores and dashes. International characters are allowed. See https://goo.gl/xmQnxf for more information and examples of labels. |
| `name` | string | Output only. Identifier. Resource name of a TuningJob. Format: `projects/{project}/locations/{location}/tuningJobs/{tuning_job}` |
| `omniLoraTuningSpec` | GoogleCloudAiplatformV1beta1OmniLoraTuningSpec | Optional. Tuning Spec for Omni LoRA Tuning. |
| `outputUri` | string | Optional. Cloud Storage path to the directory where tuning job outputs are written to. This field is only available and required for open source models. |
| `partnerModelTuningSpec` | GoogleCloudAiplatformV1beta1PartnerModelTuningSpec | Tuning Spec for open sourced and third party Partner models. |
| `pipelineJob` | string | Output only. The resource name of the PipelineJob associated with the TuningJob. Format: `projects/{project}/locations/{location}/pipelineJobs/{pipeline_job}`. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `preTunedModel` | GoogleCloudAiplatformV1beta1PreTunedModel | The pre-tuned model for continuous tuning. |
| `preferenceOptimizationSpec` | GoogleCloudAiplatformV1beta1PreferenceOptimizationSpec | Tuning Spec for Preference Optimization. |
| `reinforcementTuningSpec` | GoogleCloudAiplatformV1beta1ReinforcementTuningSpec | Tuning Spec for Reinforcement Tuning. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `serviceAccount` | string | The service account that the tuningJob workload runs as. If not specified, the Vertex AI Secure Fine-Tuned Service Agent in the project will be used. See https://cloud.google.com/iam/docs/service-agents#vertex-ai-secure-fine-tuning-service-agent Users starting the pipeline must have the `iam.serviceAccounts.actAs` permission on this service account. |
| `startTime` | string (google-datetime) | Output only. Time when the TuningJob for the first time entered the `JOB_STATE_RUNNING` state. |
| `state` | string enum | Output only. The detailed state of the job. Values: `JOB_STATE_UNSPECIFIED`, `JOB_STATE_QUEUED`, `JOB_STATE_PENDING`, `JOB_STATE_RUNNING`, `JOB_STATE_SUCCEEDED`, `JOB_STATE_FAILED`, `JOB_STATE_CANCELLING`, `JOB_STATE_CANCELLED`, `JOB_STATE_PAUSED`, `JOB_STATE_EXPIRED`, `JOB_STATE_UPDATING`, `JOB_STATE_PARTIALLY_SUCCEEDED`. |
| `supervisedTuningSpec` | GoogleCloudAiplatformV1beta1SupervisedTuningSpec | Tuning Spec for Supervised Fine Tuning. |
| `tunedModel` | GoogleCloudAiplatformV1beta1TunedModel | Output only. The tuned model resources associated with this TuningJob. |
| `tunedModelDisplayName` | string | Optional. The display name of the TunedModel. The name can be up to 128 characters long and can consist of any UTF-8 characters. For continuous tuning, tuned_model_display_name will by default use the same display name as the pre-tuned model. If a new display name is provided, the tuning job will create a new model instead of a new version. |
| `tuningDataStats` | GoogleCloudAiplatformV1beta1TuningDataStats | Output only. The tuning data statistics associated with this TuningJob. |
| `tuningJobMetadata` | GoogleCloudAiplatformV1beta1TuningJobMetadata | Output only. Tuning Job metadata. |
| `tuningJobState` | string enum | Output only. The detail state of the tuning job (while the overall `JobState` is running). Values: `TUNING_JOB_STATE_UNSPECIFIED`, `TUNING_JOB_STATE_WAITING_FOR_QUOTA`, `TUNING_JOB_STATE_PROCESSING_DATASET`, `TUNING_JOB_STATE_WAITING_FOR_CAPACITY`, `TUNING_JOB_STATE_TUNING`, `TUNING_JOB_STATE_POST_PROCESSING`. |
| `updateTime` | string (google-datetime) | Output only. Time when the TuningJob was most recently updated. |
| `veoLoraTuningSpec` | GoogleCloudAiplatformV1beta1VeoLoraTuningSpec | Tuning Spec for Veo LoRA Tuning. |
| `veoTuningSpec` | GoogleCloudAiplatformV1beta1VeoTuningSpec | Tuning Spec for Veo Tuning. |

### `GoogleCloudAiplatformV1beta1TuningJobMetadata` fields

| Field | Type | Description |
|---|---|---|
| `completedEpochCount` | string (int64) | Output only. The number of epochs that have been completed. |
| `completedStepCount` | string (int64) | Output only. The number of steps that have been completed. Set for Multi-Step RL. |

### `GoogleCloudAiplatformV1beta1UndeleteCollaborativeProjectMemoryRequest` fields

| Field | Type | Description |
|---|---|---|
| `etag` | string | Optional. If set, the request fails with `ABORTED` unless this matches the stored memory's `etag`. |

### `GoogleCloudAiplatformV1beta1UndeployIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1UndeployIndexRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedIndexId` | string | Required. The ID of the DeployedIndex to be undeployed from the IndexEndpoint. |

### `GoogleCloudAiplatformV1beta1UndeployModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1UndeployModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `deployedModelId` | string | Required. The ID of the DeployedModel to be undeployed from the Endpoint. |
| `trafficSplit` | `map<string, integer (int32)>` | If this field is provided, then the Endpoint's traffic_split will be overwritten with it. If last DeployedModel is being undeployed from the Endpoint, the \[Endpoint.traffic_split\] will always end up empty when this call returns. A DeployedModel will be successfully undeployed only if it doesn't have any traffic assigned to it when this method executes, or if this field unassigns any traffic to it. |

### `GoogleCloudAiplatformV1beta1UnmanagedContainerModel` fields

| Field | Type | Description |
|---|---|---|
| `artifactUri` | string | The path to the directory containing the Model artifact and any of its supporting files. |
| `containerSpec` | GoogleCloudAiplatformV1beta1ModelContainerSpec | Input only. The specification of the container that is to be used when deploying this Model. |
| `predictSchemata` | GoogleCloudAiplatformV1beta1PredictSchemata | Contains the schemata used in Model's predictions and explanations |

### `GoogleCloudAiplatformV1beta1UpdateCollaborativeProjectMemoryRequest` fields

| Field | Type | Description |
|---|---|---|
| `collaborativeProjectMemory` | GoogleCloudAiplatformV1beta1CollaborativeProjectMemory | Required. The memory to update. Its `name` selects the memory. Only `content`, `title` and `summary` can be updated. If `etag` is set, the update fails with `ABORTED` unless it matches the stored memory's `etag`. |
| `updateMask` | string (google-fieldmask) | Optional. The fields to update: any of `content`, `title` and `summary`, or `*` to replace all three. If not set, every mutable field populated on `collaborative_project_memory` is updated (AIP-134). An empty mask changes nothing. A path naming `category` or `path` is ignored if the value is unchanged and fails with `INVALID_ARGUMENT` otherwise; output-only paths are ignored. |

### `GoogleCloudAiplatformV1beta1UpdateDeploymentResourcePoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1UpdateEndpointLongRunningRequest` fields

| Field | Type | Description |
|---|---|---|
| `endpoint` | GoogleCloudAiplatformV1beta1Endpoint | Required. The Endpoint which replaces the resource on the server. Currently we only support updating the `client_connection_config` field, all the other fields' update will be blocked. |

### `GoogleCloudAiplatformV1beta1UpdateExplanationDatasetOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1UpdateExplanationDatasetRequest` fields

| Field | Type | Description |
|---|---|---|
| `examples` | GoogleCloudAiplatformV1beta1Examples | The example config containing the location of the dataset. |

### `GoogleCloudAiplatformV1beta1UpdateFeatureGroupOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for FeatureGroup. |

### `GoogleCloudAiplatformV1beta1UpdateFeatureOnlineStoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for FeatureOnlineStore. |

### `GoogleCloudAiplatformV1beta1UpdateFeatureOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Feature Update. |

### `GoogleCloudAiplatformV1beta1UpdateFeatureViewOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for FeatureView Update. |

### `GoogleCloudAiplatformV1beta1UpdateFeaturestoreOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Featurestore. |

### `GoogleCloudAiplatformV1beta1UpdateIndexOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |
| `nearestNeighborSearchOperationMetadata` | GoogleCloudAiplatformV1beta1NearestNeighborSearchOperationMetadata | The operation metadata with regard to Matching Engine Index operation. |

### `GoogleCloudAiplatformV1beta1UpdateModelDeploymentMonitoringJobOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1UpdateModelMonitorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |

### `GoogleCloudAiplatformV1beta1UpdateOnlineEvaluatorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Generic operation metadata. |

### `GoogleCloudAiplatformV1beta1UpdatePersistentResourceOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for PersistentResource. |
| `progressMessage` | string | Progress Message for Update LRO |

### `GoogleCloudAiplatformV1beta1UpdateSpecialistPoolOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |
| `specialistPool` | string | Output only. The name of the SpecialistPool to which the specialists are being added. Format: `projects/{project_id}/locations/{location_id}/specialistPools/{specialist_pool}` |

### `GoogleCloudAiplatformV1beta1UpdateTensorboardOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | Operation metadata for Tensorboard. |

### `GoogleCloudAiplatformV1beta1UpgradeNotebookRuntimeOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The operation generic information. |
| `progressMessage` | string | A human-readable message that shows the intermediate progress details of NotebookRuntime. |

### `GoogleCloudAiplatformV1beta1UploadArtifactRequest` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | Required. Absolute destination path in the task's workspace, e.g. `/workspace/userdata/input.csv`, or, for a collaborative project, under `/workspace/project`, e.g. `/workspace/project/report.md`. Must be under `/workspace` and at most 1024 characters; relative paths and paths containing a `..` segment are rejected with `INVALID_ARGUMENT`. |

### `GoogleCloudAiplatformV1beta1UploadArtifactResponse` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | The file's path in the task's workspace. |

### `GoogleCloudAiplatformV1beta1UploadModelOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `genericMetadata` | GoogleCloudAiplatformV1beta1GenericOperationMetadata | The common part of the operation metadata. |

### `GoogleCloudAiplatformV1beta1UploadModelRequest` fields

| Field | Type | Description |
|---|---|---|
| `model` | GoogleCloudAiplatformV1beta1Model | Required. The Model to create. |
| `modelId` | string | Optional. The ID to use for the uploaded Model, which will become the final component of the model resource name. This value may be up to 63 characters, and valid characters are `[a-z0-9_-]`. The first character cannot be a number or hyphen. |
| `parentModel` | string | Optional. The resource name of the model into which to upload the version. Only specify this field when uploading a new version. |
| `serviceAccount` | string | Optional. The user-provided custom service account to use to do the model upload. If empty, Vertex AI Service Agent (https://cloud.google.com/vertex-ai/docs/general/access-control#service-agents) will be used to access resources needed to upload the model. This account must belong to the target project where the model is uploaded to, i.e., the project specified in the `parent` field of this request and have necessary read permissions (to Google Cloud Storage, Artifact Registry, etc.). |

### `GoogleCloudAiplatformV1beta1UploadModelResponse` fields

| Field | Type | Description |
|---|---|---|
| `model` | string | The name of the uploaded Model resource. Format: `projects/{project}/locations/{location}/models/{model}` |
| `modelVersionId` | string | Output only. The version ID of the model that is uploaded. |

### `GoogleCloudAiplatformV1beta1UploadRagFileConfig` fields

| Field | Type | Description |
|---|---|---|
| `ragFileChunkingConfig` | GoogleCloudAiplatformV1beta1RagFileChunkingConfig | Specifies the size and overlap of chunks after uploading RagFile. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `ragFileMetadataConfig` | GoogleCloudAiplatformV1beta1RagFileMetadataConfig | Optional. Specifies the metadata config for RagFiles. Including paths for metadata schema and metadata. Alteratively, inline metadata schema and metadata can be provided. Deprecated: Not in use. |
| `ragFileParsingConfig` | GoogleCloudAiplatformV1beta1RagFileParsingConfig | Optional. Specifies the parsing config for RagFiles. RAG will use the default parser if this field is not set. |
| `ragFileTransformationConfig` | GoogleCloudAiplatformV1beta1RagFileTransformationConfig | Specifies the transformation config for RagFiles. |

### `GoogleCloudAiplatformV1beta1UploadRagFileRequest` fields

| Field | Type | Description |
|---|---|---|
| `ragFile` | GoogleCloudAiplatformV1beta1RagFile | Required. The RagFile to upload. |
| `uploadRagFileConfig` | GoogleCloudAiplatformV1beta1UploadRagFileConfig | Required. The config for the RagFiles to be uploaded into the RagCorpus. VertexRagDataService.UploadRagFile. |

### `GoogleCloudAiplatformV1beta1UploadRagFileResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | The error that occurred while processing the RagFile. |
| `ragFile` | GoogleCloudAiplatformV1beta1RagFile | The RagFile that had been uploaded into the RagCorpus. |

### `GoogleCloudAiplatformV1beta1UpsertDatapointsRequest` fields

| Field | Type | Description |
|---|---|---|
| `datapoints` | `array<GoogleCloudAiplatformV1beta1IndexDatapoint>` | A list of datapoints to be created/updated. |
| `updateMask` | string (google-fieldmask) | Optional. Update mask is used to specify the fields to be overwritten in the datapoints by the update. The fields specified in the update_mask are relative to each IndexDatapoint inside datapoints, not the full request. Updatable fields: \* Use `all_restricts` to update both restricts and numeric_restricts. |

### `GoogleCloudAiplatformV1beta1UpsertExamplesRequest` fields

| Field | Type | Description |
|---|---|---|
| `examples` | `array<GoogleCloudAiplatformV1beta1Example>` | Required. A list of examples to be created/updated. |
| `overwrite` | boolean | Optional. A flag indicating whether an example can be overwritten if it already exists. If False (default) and the example already exists, the example will not be updated. This does not affect behavior if the example does not exist already. |

### `GoogleCloudAiplatformV1beta1UpsertExamplesResponse` fields

| Field | Type | Description |
|---|---|---|
| `results` | `array<GoogleCloudAiplatformV1beta1UpsertExamplesResponseUpsertResult>` | A list of results for creating/updating. It's either a successfully created/updated example or a status with an error message. |

### `GoogleCloudAiplatformV1beta1UpsertExamplesResponseUpsertResult` fields

| Field | Type | Description |
|---|---|---|
| `example` | GoogleCloudAiplatformV1beta1Example | The example created/updated successfully. |
| `status` | GoogleRpcStatus | The error message of the example that was not created/updated successfully. |

### `GoogleCloudAiplatformV1beta1UrlContextMetadata` fields

| Field | Type | Description |
|---|---|---|
| `urlMetadata` | `array<GoogleCloudAiplatformV1beta1UrlMetadata>` | Output only. A list of URL metadata, with one entry for each URL retrieved by the tool. |

### `GoogleCloudAiplatformV1beta1UrlMetadata` fields

| Field | Type | Description |
|---|---|---|
| `retrievedUrl` | string | The URL retrieved by the tool. |
| `urlRetrievalStatus` | string enum | The status of the URL retrieval. Values: `URL_RETRIEVAL_STATUS_UNSPECIFIED`, `URL_RETRIEVAL_STATUS_SUCCESS`, `URL_RETRIEVAL_STATUS_ERROR`. |

### `GoogleCloudAiplatformV1beta1UsageMetadata` fields

| Field | Type | Description |
|---|---|---|
| `cacheTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown of the token count for each modality in the cached content. |
| `cachedContentTokenCount` | integer (int32) | Output only. The number of tokens in the cached content that was used for this request. |
| `candidatesTokenCount` | integer (int32) | The total number of tokens in the generated candidates. |
| `candidatesTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown of the token count for each modality in the generated candidates. |
| `promptTokenCount` | integer (int32) | The total number of tokens in the prompt. This includes any text, images, or other media provided in the request. When `cached_content` is set, this also includes the number of tokens in the cached content. |
| `promptTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown of the token count for each modality in the prompt. |
| `thoughtsTokenCount` | integer (int32) | Output only. The number of tokens that were part of the model's generated "thoughts" output, if applicable. |
| `toolUsePromptTokenCount` | integer (int32) | Output only. The number of tokens in the results from tool executions, which are provided back to the model as input, if applicable. |
| `toolUsePromptTokensDetails` | `array<GoogleCloudAiplatformV1beta1ModalityTokenCount>` | Output only. A detailed breakdown by modality of the token counts from the results of tool executions, which are provided back to the model as input. |
| `totalTokenCount` | integer (int32) | The total number of tokens for the entire request. This is the sum of `prompt_token_count`, `candidates_token_count`, `tool_use_prompt_token_count`, and `thoughts_token_count`. |
| `trafficType` | string enum | Output only. The traffic type for this request. Values: `TRAFFIC_TYPE_UNSPECIFIED`, `ON_DEMAND`, `ON_DEMAND_PRIORITY`, `ON_DEMAND_FLEX`, `ON_DEMAND_OFFPEAK`, `PROVISIONED_THROUGHPUT`. |

### `GoogleCloudAiplatformV1beta1UserActionReference` fields

| Field | Type | Description |
|---|---|---|
| `dataLabelingJob` | string | For API calls that start a LabelingJob. Resource name of the LabelingJob. Format: `projects/{project}/locations/{location}/dataLabelingJobs/{data_labeling_job}` |
| `method` | string | The method name of the API RPC call. For example, "/google.cloud.aiplatform.{apiVersion}.DatasetService.CreateDataset" |
| `operation` | string | For API calls that return a long running operation. Resource name of the long running operation. Format: `projects/{project}/locations/{location}/operations/{operation}` |

### `GoogleCloudAiplatformV1beta1UserContext` fields

| Field | Type | Description |
|---|---|---|
| `channel` | string enum | Optional. How the user's input reached the agent. Leave unset when the user talks to the agent directly in an AI-native interface. Values: `CHANNEL_UNSPECIFIED`, `CHAT`, `EMAIL`. |
| `location` | string | Optional. The user's coarse, human-readable location, e.g. "Mountain View, CA, US". Must be no more precise than city level; never send street addresses, postal codes, or coordinates. The agent uses it for location-dependent requests, e.g. weather or nearby places. |
| `timeZone` | string | Optional. The user's IANA time zone name, e.g. "America/Los_Angeles". The agent uses it to interpret and present dates and times, e.g. to resolve "tomorrow morning". |

### `GoogleCloudAiplatformV1beta1UserScenario` fields

| Field | Type | Description |
|---|---|---|
| `conversationPlan` | string | Conversation plan to drive multi-turn agent run and get simulated agent eval dataset. |
| `startingPrompt` | string | Starting prompt for the conversation between simulated user and agent under the test. |
| `testCaseTitle` | string | Represents a short 3-5 word title for eval test case. |

### `GoogleCloudAiplatformV1beta1UserScenarioGenerationConfig` fields

| Field | Type | Description |
|---|---|---|
| `environmentData` | string | Optional. Environment data in string type. |
| `modelName` | string | Optional. The model name to use for generation. It can be model name, e.g. "gemini-3-pro-preview". or the fully qualified name of the publisher model or endpoint. Publisher model format: `projects/{project}/locations/{location}/publishers/*/models/*` Endpoint format: `projects/{project}/locations/{location}/endpoints/{endpoint}` |
| `simulationInstruction` | string | Optional. Simulation instruction to guide the user scenario generation. |
| `userScenarioCount` | string (int64) | Required. The number of user scenarios to generate. The maximum number of scenarios that can be generated is 100. |

### `GoogleCloudAiplatformV1beta1UserSpecifiedMetadata` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Required. Key of the metadata. The key must be set with type by CreateRagDataSchema. |
| `value` | GoogleCloudAiplatformV1beta1MetadataValue | Value of the metadata. The value must be able to convert to the type according to the data schema. |

### `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardRequest` fields

| Field | Type | Description |
|---|---|---|
| `compositeRewardConfig` | GoogleCloudAiplatformV1beta1CompositeReinforcementTuningRewardConfig | Optional. Composite reward function configuration for reinforcement tuning. |
| `example` | GoogleCloudAiplatformV1beta1ReinforcementTuningExample | Required. The example to validate the reward configuration. |
| `sampleResponse` | GoogleCloudAiplatformV1beta1Content | Required. The sample response for validating the reward configuration. |
| `singleRewardConfig` | GoogleCloudAiplatformV1beta1SingleReinforcementTuningRewardConfig | Optional. Single Reward function configuration for reinforcement tuning. |

### `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse` fields

| Field | Type | Description |
|---|---|---|
| `error` | string | Output only. Deprecated: Use error_status instead. In case of an error, this field will be populated with a detailed error message to help with debugging. REST JSON field name of the replacement (a separate field with its own type; see its row): `errorStatus` (`error_status` in the description). |
| `errorStatus` | GoogleRpcStatus | Output only. In case of an error, this field will be populated with a detailed error message for overall rewards to help with debugging. |
| `overallReward` | number (float) | Output only. The overall weighted reward. For a CompositeReinforcementTuningRewardConfig, this is the weighted average of all rewards. For a SingleReinforcementTuningRewardConfig, this will be the value of the single reward. |
| `rewardDetails` | `map<string, number (float)>` | Output only. Deprecated: Use reward_info_details instead. A map from reward name to the calculated reward for the reward function. This field will only be populated when a CompositeReinforcementTuningRewardConfig is provided in the request. It will not be set for a SingleReinforcementTuningRewardConfig. REST JSON field name of the replacement (a separate field with its own type; see its row): `rewardInfoDetails` (`reward_info_details` in the description). |
| `rewardInfoDetails` | `map<string, GoogleCloudAiplatformV1beta1ReinforcementTuningRewardInfo>` | A map from reward name to reward info. |

### `GoogleCloudAiplatformV1beta1Value` fields

| Field | Type | Description |
|---|---|---|
| `doubleValue` | number (double) | A double value. |
| `intValue` | string (int64) | An integer value. |
| `stringValue` | string | A string value. |

### `GoogleCloudAiplatformV1beta1VeoHyperParameters` fields

| Field | Type | Description |
|---|---|---|
| `adapterSize` | string enum | Optional. The adapter size for LoRA tuning. Values: `ADAPTER_SIZE_UNSPECIFIED`, `ADAPTER_SIZE_EIGHT`, `ADAPTER_SIZE_SIXTEEN`, `ADAPTER_SIZE_THIRTY_TWO`. |
| `epochCount` | string (int64) | Optional. Number of complete passes the model makes over the entire training dataset during training. |
| `learningRateMultiplier` | number (double) | Optional. Multiplier for adjusting the default learning rate. |
| `tuningSpeed` | string enum | The speed of the tuning job. Only supported for Veo 3.0 models. Values: `TUNING_SPEED_UNSPECIFIED`, `REGULAR`, `FAST`. `TUNING_SPEED_UNSPECIFIED` defaults to `FAST`. |
| `tuningTask` | string enum | The tuning task for Veo. Values: `TUNING_TASK_UNSPECIFIED`, `TUNING_TASK_I2V`, `TUNING_TASK_T2V`, `TUNING_TASK_R2V`. |
| `veoDataMixtureRatio` | number (double) | Optional. The ratio of Google internal dataset to use in the training mixture, in range of `[0, 1)`. If `0.2`, it means 20% of Google internal dataset and 80% of user dataset will be used for training. If not set, the default value is 0.1. |

### `GoogleCloudAiplatformV1beta1VeoLoraTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `hyperParameters` | GoogleCloudAiplatformV1beta1VeoHyperParameters | Optional. Hyperparameters for Veo LoRA. |
| `trainingDatasetUri` | string | Required. Training dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |
| `validationDatasetUri` | string | Optional. Validation dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |
| `videoOrientation` | string enum | Optional. The orientation of the video. Defaults to LANDSCAPE. Values: `VIDEO_ORIENTATION_UNSPECIFIED`, `LANDSCAPE`, `PORTRAIT`. |

### `GoogleCloudAiplatformV1beta1VeoTuningSpec` fields

| Field | Type | Description |
|---|---|---|
| `hyperParameters` | GoogleCloudAiplatformV1beta1VeoHyperParameters | Optional. Hyperparameters for Veo. |
| `trainingDatasetUri` | string | Required. Training dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |
| `validationDatasetUri` | string | Optional. Validation dataset used for tuning. The dataset can be specified as either a Cloud Storage path to a JSONL file or as the resource name of a Vertex Multimodal Dataset. |

### `GoogleCloudAiplatformV1beta1Verifier` fields

| Field | Type | Description |
|---|---|---|
| `autoVerification` | GoogleCloudAiplatformV1beta1AutoVerification | Automated. Judged against the goal's own `spec`. |
| `name` | string | Optional. Optional label used for reporting (e.g. "tests-green"). |
| `nlCriteria` | GoogleCloudAiplatformV1beta1NlCriteria | Automated. A customizable natural-language rubric an autorater/agent evaluates. |
| `required` | boolean | Optional. If true, the goal cannot be marked COMPLETED unless this verifier passes. If false, the verifier is advisory (recorded, non-blocking). |
| `state` | string enum | Output only. The verifier's latest verdict. Values: `STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `PASSED`, `FAILED`, `REMOVED`. |

### `GoogleCloudAiplatformV1beta1VertexAISearch` fields

| Field | Type | Description |
|---|---|---|
| `dataStoreSpecs` | `array<GoogleCloudAiplatformV1beta1VertexAISearchDataStoreSpec>` | Specifications that define the specific DataStores to be searched, along with configurations for those data stores. This is only considered for Engines with multiple data stores. It should only be set if engine is used. |
| `datastore` | string | Optional. Fully-qualified Vertex AI Search data store resource ID. Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `engine` | string | Optional. Fully-qualified Vertex AI Search engine resource ID. Format: `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}` |
| `filter` | string | Optional. Filter strings to be passed to the search API. |
| `maxResults` | integer (int32) | Optional. Number of search results to return per query. The default value is 10. The maximumm allowed value is 10. |

### `GoogleCloudAiplatformV1beta1VertexAISearchDataStoreSpec` fields

| Field | Type | Description |
|---|---|---|
| `dataStore` | string | Full resource name of DataStore, such as Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{dataStore}` |
| `filter` | string | Optional. Filter specification to filter documents in the data store specified by data_store field. For more information on filtering, see Filtering (https://cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata) |

### `GoogleCloudAiplatformV1beta1VertexAiSearchConfig` fields

| Field | Type | Description |
|---|---|---|
| `servingConfig` | string | Vertex AI Search Serving Config resource full name. For example, `projects/{project}/locations/{location}/collections/{collection}/engines/{engine}/servingConfigs/{serving_config}` or `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/servingConfigs/{serving_config}`. |

### `GoogleCloudAiplatformV1beta1VertexMultimodalDatasetDestination` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryDestination` | GoogleCloudAiplatformV1beta1BigQueryDestination | Optional. The destination of the underlying BigQuery table that will be created for the output Multimodal Dataset. If not specified, the BigQuery table will be created in a default BigQuery dataset. |
| `displayName` | string | Optional. Display name of the output dataset. |

### `GoogleCloudAiplatformV1beta1VertexMultimodalDatasetSource` fields

| Field | Type | Description |
|---|---|---|
| `datasetName` | string | Required. The resource name of the Vertex Dataset. Format: `projects/{project}/locations/{location}/datasets/{dataset}` |

### `GoogleCloudAiplatformV1beta1VertexRagStore` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpora` | `array<string>` | Optional. Deprecated. Please use rag_resources instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `ragResources` (`rag_resources` in the description). |
| `ragResources` | `array<GoogleCloudAiplatformV1beta1VertexRagStoreRagResource>` | Optional. The representation of the rag source. It can be used to specify corpus only or ragfiles. Currently only support one corpus or multiple files from one corpus. In the future we may open up multiple corpora support. |
| `ragRetrievalConfig` | GoogleCloudAiplatformV1beta1RagRetrievalConfig | Optional. The retrieval config for the Rag query. |
| `similarityTopK` | integer (int32) | Optional. Number of top k results to return from the selected corpora. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `storeContext` | boolean | Optional. Currently only supported for Gemini Multimodal Live API. In Gemini Multimodal Live API, if `store_context` bool is specified, Gemini will leverage it to automatically memorize the interactions between the client and Gemini, and retrieve context when needed to augment the response generation for users' ongoing and future interactions. |
| `vectorDistanceThreshold` | number (double) | Optional. Only return results with vector distance smaller than the threshold. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GoogleCloudAiplatformV1beta1VertexRagStoreRagResource` fields

| Field | Type | Description |
|---|---|---|
| `ragCorpus` | string | Optional. RagCorpora resource name. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}` |
| `ragFileIds` | `array<string>` | Optional. rag_file_id. The files should be in the same rag_corpus set in rag_corpus field. |

### `GoogleCloudAiplatformV1beta1VideoMetadata` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to return. If empty, defaults to \[FRAMES, AUDIO\]. Values: `CONTENT_LAYER_UNSPECIFIED`, `FRAMES`, `AUDIO`, `TRANSCRIPT`. |
| `endOffset` | string (google-duration) | Optional. The end offset of the video. |
| `fps` | number (double) | Optional. The frame rate of the video sent to the model. If not specified, the default value is 1.0. The valid range is (0.0, 24.0\]. |
| `startOffset` | string (google-duration) | Optional. The start offset of the video. |

### `GoogleCloudAiplatformV1beta1VideoResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string enum | The aspect ratio for the video output. Values: `ASPECT_RATIO_UNSPECIFIED`, `ASPECT_RATIO_SIXTEEN_BY_NINE`, `ASPECT_RATIO_NINE_BY_SIXTEEN`. |
| `delivery` | string enum | Optional. Delivery mode for the generated content. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `duration` | string (google-duration) | Optional. The duration for the video output. |
| `gcsUri` | string | Optional. The Google Cloud Storage URI to store the video output. Required for Vertex if delivery is URI. |
| `resolution` | string | Optional. The video output resolution. Supported values: "360p", "720p", "1080p", "4k". |

### `GoogleCloudAiplatformV1beta1VoiceConfig` fields

| Field | Type | Description |
|---|---|---|
| `prebuiltVoiceConfig` | GoogleCloudAiplatformV1beta1PrebuiltVoiceConfig | The configuration for a prebuilt voice. |
| `replicatedVoiceConfig` | GoogleCloudAiplatformV1beta1ReplicatedVoiceConfig | Optional. The configuration for a replicated voice. This enables users to replicate a voice from an audio sample. |
| `voice` | string | Optional. The speaker identifier for synthesis. Supported formats: \* Speaker name for prebuilt voices (for example, `Orus` or `Kore`). \* Voice ID for stored voices (for example, `voice_xxx`). \* Voice replication key (for example, `voicekey_xxx`). |

### `GoogleCloudAiplatformV1beta1WorkerPoolSpec` fields

| Field | Type | Description |
|---|---|---|
| `containerSpec` | GoogleCloudAiplatformV1beta1ContainerSpec | The custom container task. |
| `diskSpec` | GoogleCloudAiplatformV1beta1DiskSpec | Disk spec. |
| `lustreMounts` | `array<GoogleCloudAiplatformV1beta1LustreMount>` | Optional. List of Lustre mounts. |
| `machineSpec` | GoogleCloudAiplatformV1beta1MachineSpec | Optional. Immutable. The specification of a single machine. |
| `nfsMounts` | `array<GoogleCloudAiplatformV1beta1NfsMount>` | Optional. List of NFS mount spec. |
| `pythonPackageSpec` | GoogleCloudAiplatformV1beta1PythonPackageSpec | The Python packaged task. |
| `replicaCount` | string (int64) | Optional. The number of worker replicas to use for this worker pool. |

### `GoogleCloudAiplatformV1beta1WorkspaceArtifact` fields

| Field | Type | Description |
|---|---|---|
| `linkJsonMetadata` | GoogleCloudAiplatformV1beta1LinkJsonMetadata | A link to a file, folder or site in a first-party or third-party store, such as Google Drive or OneDrive, as passed to ArtifactService.AddArtifact. |
| `taskArtifactFile` | GoogleCloudAiplatformV1beta1TaskArtifactFile | A file or directory in the workspace. |

### `GoogleCloudAiplatformV1beta1WriteFeatureValuesPayload` fields

| Field | Type | Description |
|---|---|---|
| `entityId` | string | Required. The ID of the entity. |
| `featureValues` | `map<string, GoogleCloudAiplatformV1beta1FeatureValue>` | Required. Feature values to be written, mapping from Feature ID to value. Up to 100,000 `feature_values` entries may be written across all payloads. The feature generation time, aligned by days, must be no older than five years (1825 days) and no later than one year (366 days) in the future. |

### `GoogleCloudAiplatformV1beta1WriteFeatureValuesRequest` fields

| Field | Type | Description |
|---|---|---|
| `payloads` | `array<GoogleCloudAiplatformV1beta1WriteFeatureValuesPayload>` | Required. The entities to be written. Up to 100,000 feature values can be written across all `payloads`. |

### `GoogleCloudAiplatformV1beta1WriteTensorboardExperimentDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `writeRunDataRequests` | `array<GoogleCloudAiplatformV1beta1WriteTensorboardRunDataRequest>` | Required. Requests containing per-run TensorboardTimeSeries data to write. |

### `GoogleCloudAiplatformV1beta1WriteTensorboardRunDataRequest` fields

| Field | Type | Description |
|---|---|---|
| `tensorboardRun` | string | Required. The resource name of the TensorboardRun to write data to. Format: `projects/{project}/locations/{location}/tensorboards/{tensorboard}/experiments/{experiment}/runs/{run}` |
| `timeSeriesData` | `array<GoogleCloudAiplatformV1beta1TimeSeriesData>` | Required. The TensorboardTimeSeries data to write. Values with in a time series are indexed by their step value. Repeated writes to the same step will overwrite the existing value for that step. The upper limit of data points per write request is 5000. |

### `GoogleCloudAiplatformV1beta1XmanagerAuthConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedDomains` | `array<string>` | Optional. Email domains whose verified accounts may use the instance, for example "example.com". At least one of `allowed_domains` or `allowed_emails` must be specified. A maximum of 100 domains can be specified. |
| `allowedEmails` | `array<string>` | Optional. Individual verified emails that may use the instance. A maximum of 1000 emails can be specified. |
| `oauthClient` | GoogleCloudAiplatformV1beta1XmanagerAuthConfigOAuthClient | Required. The OAuth client that users sign in with. |

### `GoogleCloudAiplatformV1beta1XmanagerAuthConfigOAuthClient` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. The OAuth client ID, ending in ".apps.googleusercontent.com". |
| `secretVersion` | string | Required. The Secret Manager secret version that holds the OAuth client secret. Format: projects/{project}/secrets/{secret}/versions/{secret_version} The secret must be in the project of the ModelDevelopmentCluster. |

### `GoogleCloudAiplatformV1beta1XmanagerInstance` fields

| Field | Type | Description |
|---|---|---|
| `apiEndpoint` | string | Output only. gRPC API endpoint for Experiment State Server (ESS). |
| `authConfig` | GoogleCloudAiplatformV1beta1XmanagerAuthConfig | Optional. Controls authentication for the instance. If set, every caller must sign in as an individual user, and only the principals allowed here may use the instance. If unset, the instance runs without authentication. |
| `createTime` | string (google-datetime) | Output only. Creation timestamp. |
| `name` | string | Output only. Identifier. The resource name of the XmanagerInstance. Format: projects/{project}/locations/{location}/xmanagerInstances/{xmanager_instance} |
| `network` | string | Required. Immutable. The VPC network in the consumer project. Format: projects/{project}/global/networks/{network} |
| `pscEndpointSubnetwork` | string | Optional. Immutable. An existing subnetwork in `network` and in the cluster's region where the Private Service Connect (PSC) endpoints for this instance will be created. Must be a regular subnet (purpose `PRIVATE`, `PRIVATE_RFC_1918`, or unset). If omitted, a dedicated subnet is created in `network`. Format: projects/{project}/regions/{region}/subnetworks/{subnetwork} |
| `registeredClusters` | `array<string>` | Output only. The resource names of the ModelDevelopmentClusters registered with this instance. A maximum of 100 clusters can be registered. |
| `state` | string enum | Output only. The current state of the XmanagerInstance. Values: `STATE_UNSPECIFIED`, `STATE_PROVISIONING`, `STATE_RUNNING`, `STATE_DELETING`, `STATE_ERROR`. |
| `subnetwork` | string | Required. Immutable. A subnet in `network`. Format: projects/{project}/regions/{region}/subnetworks/{subnetwork} |
| `uiEndpoint` | string | Output only. UI endpoint for Xmanager. |
| `updateTime` | string (google-datetime) | Output only. Last update timestamp. |
| `xprofConfig` | GoogleCloudAiplatformV1beta1XprofConfig | Optional. If set, the XmanagerInstance will be set up for managed XProf. |

### `GoogleCloudAiplatformV1beta1XprofConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsBucketUri` | string | Required. User-owned Cloud Storage bucket (gs://) in the user project. |

### `GoogleCloudAiplatformV1beta1XraiAttribution` fields

| Field | Type | Description |
|---|---|---|
| `blurBaselineConfig` | GoogleCloudAiplatformV1beta1BlurBaselineConfig | Config for XRAI with blur baseline. When enabled, a linear path from the maximally blurred image to the input image is created. Using a blurred baseline instead of zero (black image) is motivated by the BlurIG approach explained here: https://arxiv.org/abs/2004.03383 |
| `smoothGradConfig` | GoogleCloudAiplatformV1beta1SmoothGradConfig | Config for SmoothGrad approximation of gradients. When enabled, the gradients are approximated by averaging the gradients from noisy samples in the vicinity of the inputs. Adding noise can help improve the computed gradients. Refer to this paper for more details: https://arxiv.org/pdf/1706.03825.pdf |
| `stepCount` | integer (int32) | Required. The number of steps for approximating the path integral. A good value to start is 50 and gradually increase until the sum to diff property is met within the desired error range. Valid range of its value is \[1, 100\], inclusively. |

### `GoogleCloudLocationListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<GoogleCloudLocationLocation>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `GoogleCloudLocationLocation` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `GoogleIamV1Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GoogleTypeExpr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `GoogleIamV1GetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `options` | GoogleIamV1GetPolicyOptions | OPTIONAL: A `GetPolicyOptions` object for specifying options to `GetIamPolicy`. |

### `GoogleIamV1GetPolicyOptions` fields

| Field | Type | Description |
|---|---|---|
| `requestedPolicyVersion` | integer (int32) | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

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

### `GoogleIamV1TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `GoogleIamV1TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `GoogleLearningVertexApiInteractionsV1CreateVoiceHttpTranscoderRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApiHttpBody | Required. The request body containing the `CreateVoiceRequest` payload. |

### `GoogleLearningVertexApiInteractionsV1CreateVoiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `store` | boolean | Optional. Whether the created voice is persisted and managed by Google. \* When `true`, Google stores the voice and returns `Voice.id` (for example, `voice_abc123def456`), which you can get, list, and delete, and reference by ID in synthesis requests. Stored voices expire after 1 year of inactivity; using a stored voice in speech synthesis or as a `base_voice` when creating another voice extends its `expire_time`. Projects are subject to a maximum active stored voice quota; exceeding the quota returns `RESOURCE_EXHAUSTED`. \* When `false` (default), the voice is not stored by Google and `Voice.key` (for example, `voicekey_...`) is returned for client-side storage and synthesis. Optional discovery metadata fields on `voice` are not persisted or returned when `store` is `false`. \* Required to be `true` when `voice.type` is `"prompted"` (otherwise fails with `INVALID_ARGUMENT`). |
| `voice` | GenaiVertexV1Voice | Required. The voice to create. `voice.model` is optional; if omitted, the service selects the default voice creation model. Output-only fields on `Voice` (`id`, `key`, `expire_time`, `usage`) are ignored if set. |

### `GoogleLearningVertexApiInteractionsV1ListVoicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `voices` | `array<GenaiVertexV1Voice>` | The voices from the specified collection. |

### `GoogleLearningVertexApiInteractionsV1beta1CreateVoiceHttpTranscoderRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApiHttpBody | Required. The request body containing the `CreateVoiceRequest` payload. |

### `GoogleLearningVertexApiInteractionsV1beta1CreateVoiceRequest` fields

| Field | Type | Description |
|---|---|---|
| `store` | boolean | Optional. Whether the created voice is persisted and managed by Google. \* When `true`, Google stores the voice and returns `Voice.id` (for example, `voice_abc123def456`), which you can get, list, and delete, and reference by ID in synthesis requests. Stored voices expire after 1 year of inactivity; using a stored voice in speech synthesis or as a `base_voice` when creating another voice extends its `expire_time`. Projects are subject to a maximum active stored voice quota; exceeding the quota returns `RESOURCE_EXHAUSTED`. \* When `false` (default), the voice is not stored by Google and `Voice.key` (for example, `voicekey_...`) is returned for client-side storage and synthesis. Optional discovery metadata fields on `voice` are not persisted or returned when `store` is `false`. \* Required to be `true` when `voice.type` is `"prompted"` (otherwise fails with `INVALID_ARGUMENT`). |
| `voice` | GenaiVertexV1beta1Voice | Required. The voice to create. `voice.model` is optional; if omitted, the service selects the default voice creation model. Output-only fields on `Voice` (`id`, `key`, `expire_time`, `usage`) are ignored if set. |

### `GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token that can be sent as `page_token` to retrieve the next page. If empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `voices` | `array<GenaiVertexV1beta1Voice>` | The voices from the specified collection. |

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

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleTypeColor` fields

| Field | Type | Description |
|---|---|---|
| `alpha` | number (float) | The fraction of this color that should be applied to the pixel. That is, the final pixel color is defined by the equation: `pixel color = alpha * (this color) + (1.0 - alpha) * (background color)` This means that a value of 1.0 corresponds to a solid color, whereas a value of 0.0 corresponds to a completely transparent color. This uses a wrapper message rather than a simple float scalar so that it is possible to distinguish between a default value and the value being unset. If omitted, this color object is rendered as a solid color (as if the alpha value had been explicitly given a value of 1.0). |
| `blue` | number (float) | The amount of blue in the color as a value in the interval \[0, 1\]. |
| `green` | number (float) | The amount of green in the color as a value in the interval \[0, 1\]. |
| `red` | number (float) | The amount of red in the color as a value in the interval \[0, 1\]. |

### `GoogleTypeDate` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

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

### `GoogleTypeLatLng` fields

| Field | Type | Description |
|---|---|---|
| `latitude` | number (double) | The latitude in degrees. It must be in the range \[-90.0, +90.0\]. |
| `longitude` | number (double) | The longitude in degrees. It must be in the range \[-180.0, +180.0\]. |

### `GoogleTypeMoney` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `GoogleLearningVertexApiInteractionsV1ListVoicesResponse` and `GoogleLearningVertexApiInteractionsV1beta1ListVoicesResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse.error`, `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse.rewardDetails` and `GoogleCloudAiplatformV1beta1VertexRagStore.ragCorpora` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudAiplatformV1beta1TuningJob.pipelineJob` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1UploadRagFileConfig.ragFileChunkingConfig` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1UploadRagFileConfig.ragFileMetadataConfig` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Not in use."
- Deprecated: `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse.error` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use error_status instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `errorStatus` (`error_status` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1ValidateReinforcementTuningRewardResponse.rewardDetails` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use reward_info_details instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `rewardInfoDetails` (`reward_info_details` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1VertexRagStore.ragCorpora` (v1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Please use rag_resources instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `ragResources` (`rag_resources` in the description).
- Deprecated: `GoogleCloudAiplatformV1beta1VertexRagStore.similarityTopK` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GoogleCloudAiplatformV1beta1VertexRagStore.vectorDistanceThreshold` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
