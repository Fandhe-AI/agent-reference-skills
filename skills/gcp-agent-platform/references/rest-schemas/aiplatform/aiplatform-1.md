---
source:
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1
  - https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1
---

# Agent Platform API message schemas (aiplatform) (part 1/26)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/aiplatform/`.

### `CloudAiLargeModelsVisionExperimentsResponse`

- Experimental response metadata for video generation.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionExperimentsResponseProEditResult`

- Result metadata from a Pro Edit operation.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperiments`

- Experimental parameters for video generation.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsAudioControlConfig`

- Configuration for audio control.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsBoundingBox`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsColorAlignmentConfig`

- Configuration for color alignment.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsConditioningFrame`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsLoraConfig`

- Configuration for Multi-LoRA adaptation.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsLoraConfigAdapter`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsOmniRewriterConfig`

- Configuration for Omni Rewriter.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsOutpaintConfig`

- Config for Outpainting task.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsOutpaintConfigFrameSource`

- The input frame(s). It can be a full path or a glob pattern to images. The proto can be extended in the future for alternative ways to specify source of frames.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsPerfEstimationConfig`

- Configuration for Omni Perf 3D estimation.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsPerfEstimationConfigCharacterReference`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsProEditConfig`

- Configuration for Pro Edit.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsSpatialAlignmentConfig`

- Configuration for spatial alignment.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsSuperResConfig`

- Config for the Pro Super Res upsampling task.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsVESchedulingConfig`

- Scheduling configuration for Veo Experimental.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoExperimentsVideoTransform`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoRequestAudio`

- The raw bytes or Cloud Storage URI for an audio input.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoRequestImage`

- The image bytes or Cloud Storage URI to make the prediction on.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoRequestVideo`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoResponse`

- Generate video response.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionGenerateVideoResponseVideo`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionHumanPose`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionImage`

- Image.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionImageImageSize`

- Image size.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionImageRAIScores`

- RAI scores for generated image returned.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionMedia`

- Media.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionNamedBoundingBox`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionPromptInputs`

- "Direct" prompting for Experimental Video Generation. These will be sent directly to the LDM without being rewritten.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionRaiInfo`

- Next ID: 6
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionRaiInfoDetectedLabels`

- Filters returning list of deteceted labels, scores, and bounding boxes.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionRaiInfoDetectedLabelsBoundingBox`

- An integer bounding box of original pixels of the image for the detected labels.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionRaiInfoDetectedLabelsEntity`

- The properties for a detected entity from the rai signal.
- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionSeamless`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionSemanticFilterResponse`

- Version: v1 (same fields in v1beta1)

### `CloudAiLargeModelsVisionVideo`

- Video
- Version: v1 (same fields in v1beta1)

### `CloudAiPlatformCommonCreatePipelineJobApiErrorDetail`

- Create API error message for Vertex Pipeline.
- Version: v1 (same fields in v1beta1)

### `GdataBlobstore2Info`

- Information to read/write to blobstore2.
- Version: v1beta1

### `GdataCompositeMedia`

- A sequence of media data references representing composite data. Introduced to support Bigstore composite objects. For details, visit (internal link).
- Version: v1beta1

### `GdataContentTypeInfo`

- Detailed Content-Type information from Scotty. The Content-Type of the media will typically be filled in by the header or Scotty's best_guess, but this extended information provides the backend with more information so that it can make a better decision if needed. This is only used on media upload requests from Scotty.
- Version: v1beta1

### `GdataDiffChecksumsResponse`

- Backend response for a Diff get checksums response. For details on the Scotty Diff protocol, visit (internal link).
- Version: v1beta1

### `GdataDiffDownloadResponse`

- Backend response for a Diff download response. For details on the Scotty Diff protocol, visit (internal link).
- Version: v1beta1

### `GdataDiffUploadRequest`

- A Diff upload request. For details on the Scotty Diff protocol, visit (internal link).
- Version: v1beta1

### `GdataDiffUploadResponse`

- Backend response for a Diff upload request. For details on the Scotty Diff protocol, visit (internal link).
- Version: v1beta1

### `GdataDiffVersionResponse`

- Backend response for a Diff get version response. For details on the Scotty Diff protocol, visit (internal link).
- Version: v1beta1

### `GdataDownloadParameters`

- Parameters specific to media downloads.
- Version: v1beta1

### `GdataMedia`

- A reference to data stored on the filesystem, on GFS or in blobstore.
- Version: v1beta1

### `GdataObjectId`

- This is a copy of the tech.blob.ObjectId proto, which could not be used directly here due to transitive closure issues with JavaScript support; see (internal link).
- Version: v1beta1

### `GenaiArgumentsDelta`

- Version: v1beta1

### `GenaiAudioContent`

- An audio content block.
- Version: v1beta1

### `GenaiAudioContentAudioMediaProcessing`

- Version: v1beta1

### `GenaiAudioContentAudioStaticMediaProcessing`

- Version: v1beta1

### `GenaiAudioDelta`

- Version: v1beta1

### `GenaiAudioResponseFormat`

- Configuration for audio output format.
- Version: v1beta1

### `GenaiAudioTiming`

- Compact utterance-level timing pointer linking a finalized speech transcript inside a `TextContent` block back to its archived audio step.
- Version: v1beta1

### `GenaiCodeExecutionCallContentCodeExecutionCallArguments`

- The arguments to pass to the code execution.
- Version: v1beta1

### `GenaiCodeExecutionCallDelta`

- Version: v1beta1

### `GenaiCodeExecutionCallStep`

- Code execution call step.
- Version: v1beta1

### `GenaiCodeExecutionCallStepCodeExecutionCallStepArguments`

- The arguments to pass to the code execution.
- Version: v1beta1

### `GenaiCodeExecutionResultDelta`

- Version: v1beta1

### `GenaiCodeExecutionResultStep`

- Code execution result step.
- Version: v1beta1

### `GenaiContent`

- The content of the response.
- Version: v1beta1

### `GenaiContentList`

- A list of Content.
- Version: v1beta1

### `GenaiDocumentContent`

- A document content block.
- Version: v1beta1

### `GenaiDocumentContentDocumentMediaProcessing`

- Version: v1beta1

### `GenaiDocumentContentDocumentStaticMediaProcessing`

- Version: v1beta1

### `GenaiDocumentContentPageProcessingOptions`

- Processing options for paginated documents, such as PDFs, Office documents, and presentations.
- Version: v1beta1

### `GenaiDocumentContentSpreadsheetProcessingOptions`

- Processing options for spreadsheets.
- Version: v1beta1

### `GenaiDocumentDelta`

- Version: v1beta1

### `GenaiEnvironmentConfig`

- Configuration for a custom environment.
- Version: v1beta1

### `GenaiEnvironmentConfigEgressRule`

- A single domain allowlist rule with optional header injection.
- Version: v1beta1

### `GenaiEnvironmentConfigEnvVar`

- An environment variable to set in the execution environment.
- Version: v1beta1

### `GenaiEnvironmentConfigEnvironmentNetworkEgressAllowlist`

- Network egress configuration for the environment.
- Version: v1beta1

### `GenaiEnvironmentConfigMemoryMount`

- A memory store mounted into the environment under `/memory/`.
- Version: v1beta1

### `GenaiEnvironmentConfigSource`

- A source to be mounted into the environment.
- Version: v1beta1

### `GenaiField`

- Represents a single field in a struct.
- Version: v1beta1

### `GenaiFileCitation`

- A file citation annotation.
- Version: v1beta1

### `GenaiFileSearchCallDelta`

- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiFileSearchCallStep`

- File Search call step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiFileSearchResultContentFileSearchResult`

- The result of the File Search.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiFileSearchResultDelta`

- Version: v1beta1

### `GenaiFileSearchResultStep`

- File Search result step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiFunction`

- A tool that can be used by the model.
- Version: v1beta1

### `GenaiFunctionCallStep`

- A function tool call step.
- Version: v1beta1

### `GenaiFunctionResultDelta`

- Version: v1beta1

### `GenaiFunctionResultStep`

- Result of a function tool call.
- Version: v1beta1

### `GenaiGoogleMapsCallContentGoogleMapsCallArguments`

- The arguments to pass to the Google Maps tool.
- Version: v1beta1

### `GenaiGoogleMapsCallDelta`

- Version: v1beta1

### `GenaiGoogleMapsCallStep`

- Google Maps call step.
- Version: v1beta1

### `GenaiGoogleMapsCallStepGoogleMapsCallStepArguments`

- The arguments to pass to the Google Maps tool.
- Version: v1beta1

### `GenaiGoogleMapsResultContentGoogleMapsResult`

- The result of the Google Maps.
- Version: v1beta1

### `GenaiGoogleMapsResultContentGoogleMapsResultPlaces`

- Version: v1beta1

### `GenaiGoogleMapsResultDelta`

- Version: v1beta1

### `GenaiGoogleMapsResultStep`

- Google Maps result step.
- Version: v1beta1

### `GenaiGoogleMapsResultStepGoogleMapsResultItem`

- The result of the Google Maps.
- Version: v1beta1

### `GenaiGoogleMapsResultStepGoogleMapsResultItemGoogleMapsResultPlaces`

- Version: v1beta1

### `GenaiGoogleSearchCallContentGoogleSearchCallArguments`

- The arguments to pass to Google Search.
- Version: v1beta1

### `GenaiGoogleSearchCallDelta`

- Version: v1beta1

### `GenaiGoogleSearchCallStep`

- Google Search call step.
- Version: v1beta1

### `GenaiGoogleSearchCallStepGoogleSearchCallStepArguments`

- The arguments to pass to Google Search.
- Version: v1beta1

### `GenaiGoogleSearchResultContentGoogleSearchResult`

- The result of the Google Search.
- Version: v1beta1

### `GenaiGoogleSearchResultDelta`

- Version: v1beta1

### `GenaiGoogleSearchResultStep`

- Google Search result step.
- Version: v1beta1

### `GenaiGoogleSearchResultStepGoogleSearchResultItem`

- The result of the Google Search.
- Version: v1beta1

### `GenaiImageContent`

- An image content block.
- Version: v1beta1

### `GenaiImageDelta`

- Version: v1beta1

### `GenaiImageResponseFormat`

- Configuration for image output format.
- Version: v1beta1

### `GenaiInteractionUsage`

- Statistics on the interaction request's token usage.
- Version: v1beta1

### `GenaiInteractionUsageBillableUsage`

- Accumulated billable token usage across all continuation calls.
- Version: v1beta1

### `GenaiInteractionUsageCompactionUsageMetadata`

- Token usage metadata for context compaction.
- Version: v1beta1

### `GenaiInteractionUsageGroundingToolCount`

- The number of grounding tool counts.
- Version: v1beta1

### `GenaiInteractionUsageModalityTokens`

- The token count for a single response modality.
- Version: v1beta1

### `GenaiInteractionUsageModelInvocationTokenCounts`

- Token count breakdown for a single model invocation (main model only) within a request. For simple requests without tool use, there is a single invocation. For requests with server-side tool use, there is one invocation per tool-use iteration.
- Version: v1beta1

### `GenaiInteractionUsageToolCallUsage`

- Usage statistics for one tool, aggregated over the interaction.
- Version: v1beta1

### `GenaiListValue`

- `ListValue` is a wrapper around a repeated field of values.
- Version: v1beta1

### `GenaiLocalEnvironmentConfig`

- Configuration for an environment that lives on the client connection rather than in a server-managed sandbox. When set (via Interaction.local_environment), the agent's filesystem and shell are treated as living on the client: the agent's built-in environment operations (e.g. reading/listing/editing files and running commands) are suspended on the server and yielded back to the client to execute, with their results returned on a subsequent turn. This is mutually exclusive with a server-managed `EnvironmentConfig` (remote_environment), since the environment is either on the client or in a server sandbox, never both. This governs only the agent's built-in environment. Client-declared function tools are always executed on the client regardless of this field.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiMcpServerToolCallDelta`

- Version: v1beta1

### `GenaiMcpServerToolCallStep`

- MCPServer tool call step.
- Version: v1beta1

### `GenaiMcpServerToolResultDelta`

- Version: v1beta1

### `GenaiMcpServerToolResultStep`

- MCPServer tool result step.
- Version: v1beta1

### `GenaiModelOutputStep`

- Output generated by the model.
- Version: v1beta1

### `GenaiPlaceCitation`

- A place citation annotation.
- Version: v1beta1

### `GenaiProcessingCallDelta`

- Streaming delta for a server-initiated media processing step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiProcessingCallStep`

- A server-initiated processing step for media analysis (e.g. video understanding).
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiProcessingResultDelta`

- Streaming delta for the result of a server-initiated media processing step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiProcessingResultStep`

- The result of a server-initiated media processing step.
- Version: v1beta1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GenaiResponseFormat`

- Version: v1beta1

### `GenaiRetrievalCallDelta`

- Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc. RetrievalType decides which tool is used.
- Version: v1beta1

### `GenaiRetrievalCallStep`

- Retrieval call step. Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc. RetrievalType decides which tool is used.
- Version: v1beta1

### `GenaiRetrievalCallStepRetrievalStepArguments`

- The arguments to pass to Retrieval tools.
- Version: v1beta1

### `GenaiRetrievalResultDelta`

- Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc.
- Version: v1beta1

### `GenaiRetrievalResultStep`

- Vertex Retrieval result step. Used by Vertex Retrieval tools such as Parallel AI, Exa AI, Vertex AI Search, etc.
- Version: v1beta1

### `GenaiReviewSnippet`

- Encapsulates a snippet of a user review that answers a question about the features of a specific place in Google Maps.
- Version: v1beta1

### `GenaiServerToolCallDelta`

- Version: v1beta1

### `GenaiServerToolResultDelta`

- Version: v1beta1

### `GenaiSpeechAnnotation`

- Speech annotation for text content.
- Version: v1beta1

### `GenaiStep`

- A step in the interaction.
- Version: v1beta1

### `GenaiStepDelta`

- Version: v1beta1

### `GenaiStepDeltaData`

- Version: v1beta1

### `GenaiStepStart`

- Version: v1beta1

### `GenaiStepStop`

- Version: v1beta1

### `GenaiStruct`

- `Struct` represents a structured data value, consisting of fields which map to dynamically typed values.
- Version: v1beta1

### `GenaiTextAnnotationDelta`

- Version: v1beta1

### `GenaiTextContent`

- A text content block.
- Version: v1beta1

### `GenaiTextContentAnnotation`

- Citation information for model-generated content.
- Version: v1beta1

### `GenaiTextDelta`

- Version: v1beta1

### `GenaiTextResponseFormat`

- Configuration for text output format.
- Version: v1beta1

### `GenaiThoughtSignatureDelta`

- Version: v1beta1

### `GenaiThoughtStep`

- A thought step.
- Version: v1beta1

### `GenaiThoughtSummaryDelta`

- Version: v1beta1

### `GenaiToolCallStep`

- Tool call step.
- Version: v1beta1

### `GenaiToolResultStep`

- Tool result step.
- Version: v1beta1

### `GenaiToolSearchCallDelta`

- Version: v1beta1

### `GenaiToolSearchCallStep`

- Tool search call step.
- Version: v1beta1

### `GenaiToolSearchCallStepToolSearchCallStepArguments`

- Version: v1beta1

### `GenaiToolSearchResultDelta`

- Version: v1beta1

### `GenaiToolSearchResultStep`

- Tool search result step.
- Version: v1beta1

### `GenaiUrlCitation`

- A URL citation annotation.
- Version: v1beta1

### `GenaiUrlContextCallContentUrlContextCallArguments`

- The arguments to pass to the URL context.
- Version: v1beta1

### `GenaiUrlContextCallDelta`

- Version: v1beta1

### `GenaiUrlContextCallStep`

- URL context call step.
- Version: v1beta1

### Shape of `CloudAiLargeModelsVisionExperimentsResponse`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "proEditResult": "CloudAiLargeModelsVisionExperimentsResponseProEditResult"
}
```

### Example `CloudAiLargeModelsVisionExperimentsResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "proEditResult": {}
}
```

## Options / Props

### `CloudAiLargeModelsVisionExperimentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `proEditResult` | CloudAiLargeModelsVisionExperimentsResponseProEditResult | Result metadata from a Pro Edit operation, populated for edit requests. |

### `CloudAiLargeModelsVisionExperimentsResponseProEditResult` fields

| Field | Type | Description |
|---|---|---|
| `structuredPrompt` | string | The output structured prompt (JSON string) produced by this edit. |

### `CloudAiLargeModelsVisionGenerateVideoExperiments` fields

| Field | Type | Description |
|---|---|---|
| `allowMeteredBilling` | boolean | If false, when a non-subscription customer tries to call an experimental feature, the request will be rejected. This field has no effect for subscription customers. |
| `anchorLastFrame` | boolean | Optional. If true, anchors the last frame in video generation by generating a custom border mask. |
| `audioControl` | CloudAiLargeModelsVisionGenerateVideoExperimentsAudioControlConfig | Optional. Audio control configuration. |
| `cfgScale` | number (float) | CFG scale for video-transform, perf-generation, a2v, video-textures models. |
| `codec` | string enum | Optional. Video codec to use for output. Values: `VIDEO_CODEC_UNSPECIFIED`, `VIDEO_CODEC_H264`, `VIDEO_CODEC_PRORES`, `VIDEO_CODEC_DNXHR`. |
| `colorAlignment` | CloudAiLargeModelsVisionGenerateVideoExperimentsColorAlignmentConfig | Optional. Color alignment configuration. |
| `conditioningFrames` | `array<CloudAiLargeModelsVisionGenerateVideoExperimentsConditioningFrame>` | Conditioning frames for veo experimental models ONLY, not to be confused with keyframes (ID:31) in GenerateVideoRequest. |
| `customParameters` | `map<string, any>` | Generic key-value pairs for experimental parameters. This allows adding new parameters without changing the dataplane binary. |
| `exrColorSpaceOverride` | string | Optional. Colorspace to be used for all EXR inputs. |
| `humanPose` | CloudAiLargeModelsVisionHumanPose | Human pose parameters for Pose Control |
| `loraConfig` | CloudAiLargeModelsVisionGenerateVideoExperimentsLoraConfig | Optional. LoRA configuration for Omni editing/stylization models. |
| `modelEndpointOverride` | string | Optional. BNS override for model backend. Enabled only for local and autopush environments by the flag `lvm_allow_model_zoo_bns_override`. |
| `modelName` | string | Model names, as defined in: xyz |
| `numDiffusionSteps` | integer (int32) | Number of diffusion steps |
| `omniRewriter` | CloudAiLargeModelsVisionGenerateVideoExperimentsOmniRewriterConfig | Optional. Omni Rewriter configuration. |
| `originalRequestJson` | string | The original REST API request JSON sent by the user, in the instances/parameters format. Preserved for saving alongside output artifacts so users can reproduce their requests. This field is populated by the API handler and is not user-settable. |
| `outpaintConfig` | CloudAiLargeModelsVisionGenerateVideoExperimentsOutpaintConfig | Config for Outpainting task. |
| `perfEstimationConfig` | CloudAiLargeModelsVisionGenerateVideoExperimentsPerfEstimationConfig | Optional. Omni Perf 3D estimation configuration. |
| `proEdit` | CloudAiLargeModelsVisionGenerateVideoExperimentsProEditConfig | Configuration for Pro Edit. |
| `promptInputs` | CloudAiLargeModelsVisionPromptInputs | Prompt chunks for "ProModel" prompting. If set, the prompt will not be rewritten, and top-level prompt ignored. |
| `requestOriginTag` | string | Optional tag for tracking the source of this request. Allowed values: "colab", "comfyui", "curl", "flowresearch", "vertexstudio". Unrecognized tags are recorded as "unknown" in metrics. Tags do not affect video generation behavior. Up to 16 characters, ASCII alphanumeric, hyphens, and underscores only. |
| `schedulingConfig` | CloudAiLargeModelsVisionGenerateVideoExperimentsVESchedulingConfig | Optional. Scheduling configuration. |
| `seamless` | CloudAiLargeModelsVisionSeamless | Parameters for seamless (edge-continuous) video generation, enabling temporal looping and/or spatial tessellation. |
| `spatialAlignment` | CloudAiLargeModelsVisionGenerateVideoExperimentsSpatialAlignmentConfig | Optional. Spatial alignment configuration. |
| `superResConfig` | CloudAiLargeModelsVisionGenerateVideoExperimentsSuperResConfig | Config for the Pro Super Res upsampling task. |
| `truncateInputVideo` | boolean | If true (default), truncate input videos that exceed the model's maximum frame count by applying a frame_selection_config to \__video_file_\_ inputs. Set to false to preserve the existing fail-fast behavior. |
| `videoTransform` | CloudAiLargeModelsVisionGenerateVideoExperimentsVideoTransform | Video transform configuration for omni editing models. |
| `videoTransformMaskGcsUri` | string | GCS URI of the grayscale video mask for Differential Diffusion. Maps to sdedit_video_tmax_scale_map Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `videoTransformStrength` | number (float) | SDEdit: Scalar noise level (0.0 to 1.0) Maps to sdedit_tmax Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsAudioControlConfig` fields

| Field | Type | Description |
|---|---|---|
| `targetAudio` | CloudAiLargeModelsVisionGenerateVideoRequestAudio | Optional. Audio file to use as the target audio input to Omni. Only used when `use_target_audio_from_video` is false. Cannot be set simultaneously with `use_target_audio_from_video = true`. |
| `useTargetAudioFromVideo` | boolean | Optional. When true, uses the audio track from the input video as the target audio instead of regenerating it. Mutually exclusive with `target_audio` below. Requires the input to be a video file, not an image sequence. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsBoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `bottom` | integer (int32) | The bottom coordinate (exclusive) of the bounding box. |
| `frameIndex` | integer (int32) | The frame index of the bounding box. |
| `left` | integer (int32) | The left coordinate of the bounding box. |
| `right` | integer (int32) | The right coordinate (exclusive) of the bounding box. |
| `top` | integer (int32) | The top coordinate of the bounding box. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsColorAlignmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Optional. If true, enable alignment. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsConditioningFrame` fields

| Field | Type | Description |
|---|---|---|
| `frameNum` | integer (int32) | The index of the frame, starts with zero and must be a multiple of 8. |
| `image` | CloudAiLargeModelsVisionGenerateVideoRequestImage | The image data for this conditioning frame. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsLoraConfig` fields

| Field | Type | Description |
|---|---|---|
| `adapters` | `array<CloudAiLargeModelsVisionGenerateVideoExperimentsLoraConfigAdapter>` | List of LoRA adapters to apply. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsLoraConfigAdapter` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The registered ID of the LoRA adapter (e.g. "lora_xxx"). |
| `resolvedPath` | string | Internal field populated after validation: resolved TFHub path. |
| `weight` | number (float) | The blending scale/weight of the LoRA adapter. Must be in the range (0.0, 2.0\]. Default is 1.0. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsOmniRewriterConfig` fields

| Field | Type | Description |
|---|---|---|
| `maxChunkDuration` | number (float) | Optional. Maximum duration of a chunk in seconds. |
| `rewriterInputFps` | integer (int32) | Optional. FPS used to generate gemini chunks for video inputs. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsOutpaintConfig` fields

| Field | Type | Description |
|---|---|---|
| `inputFrames` | `array<CloudAiLargeModelsVisionGenerateVideoExperimentsOutpaintConfigFrameSource>` | The input frames for outpainting. Required. |
| `outputSpec` | string enum | The output specification (defines target resolution and frame count). Required. Values: `OUTPUT_SPEC_UNSPECIFIED`, `OUTPUT_SPEC_1920X1072x72`, `OUTPUT_SPEC_1280X720x192`, `OUTPUT_SPEC_960X544x432`, `OUTPUT_SPEC_1280X720x144`. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsOutpaintConfigFrameSource` fields

| Field | Type | Description |
|---|---|---|
| `globPattern` | string | — |
| `horizontalOffset` | integer (int32) | Horizontal offset in pixels of the frame's left edge from the canvas's left edge. Values outside the canvas crop the frame. Optional. Default is 0 (frame flush with the canvas's left edge). |
| `verticalOffset` | integer (int32) | Vertical offset in pixels of the frame's top edge from the canvas's top edge. Values outside the canvas crop the frame. Optional. Default is 0 (frame flush with the canvas's top edge). |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsPerfEstimationConfig` fields

| Field | Type | Description |
|---|---|---|
| `exportUsd` | boolean | Optional. Whether to export the USD file. |
| `sourceBoundingBox` | CloudAiLargeModelsVisionGenerateVideoExperimentsBoundingBox | Required. The bounding box of the object in the source video. |
| `sourceVideo` | CloudAiLargeModelsVisionGenerateVideoRequestVideo | Required. The source video for the 3D estimation. |
| `targetCharacterReferences` | `array<CloudAiLargeModelsVisionGenerateVideoExperimentsPerfEstimationConfigCharacterReference>` | Optional. The character reference images/videos. |
| `temporalSmoothness` | number (float) | Optional. How much to temporally smooth the 3D fitting optimization (the fitting server's `temporal_weight`). Must be finite and >= 0. Defaults to the fitting server's default (10) if unset. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsPerfEstimationConfigCharacterReference` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | CloudAiLargeModelsVisionGenerateVideoExperimentsBoundingBox | Required. The bounding box of the character in the reference image/video. |
| `referenceImage` | CloudAiLargeModelsVisionGenerateVideoRequestImage | — |
| `referenceVideo` | CloudAiLargeModelsVisionGenerateVideoRequestVideo | — |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsProEditConfig` fields

| Field | Type | Description |
|---|---|---|
| `editInstructionPrompt` | string | A text string containing the user's edit instruction. Will be applied to the original URF. |
| `fromOperationId` | string | Required. The operation_id from a previous omni-cine generation whose OF and URF should be retrieved for editing. |
| `structuredPrompt` | string | A JSON string containing the user's modified URF. The URF Editing Preamble will diff this against the original URF to determine what changed. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsSpatialAlignmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `enable` | boolean | Optional. If true, enable alignment. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsSuperResConfig` fields

| Field | Type | Description |
|---|---|---|
| `mode` | string enum | Super Res mode. Required. Values: `MODE_UNSPECIFIED`, `MODE_4K`, `MODE_8K`, `MODE_4K_PRO`. |
| `steps` | integer (int32) | Number of diffusion denoising steps (1 or 2). |
| `tileSmoothing` | boolean | Smooths the seams between the tiles the model upscales separately. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsVESchedulingConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableRetry` | boolean | Optional. If true, enable retries on transient errors with default backoff. |

### `CloudAiLargeModelsVisionGenerateVideoExperimentsVideoTransform` fields

| Field | Type | Description |
|---|---|---|
| `initializationVideo` | CloudAiLargeModelsVisionGenerateVideoRequestVideo | Optional. Input for video transform (sdedit, diffdiff). Note the input video from the main GenerateVideoRequest will be used as the conditioning. |
| `mask` | CloudAiLargeModelsVisionGenerateVideoRequestVideo | Optional. Mask for video transform (diffdiff). |
| `noiseStrength` | number (float) | Optional. Noise strength for video transform. |

### `CloudAiLargeModelsVisionGenerateVideoRequestAudio` fields

| Field | Type | Description |
|---|---|---|
| `blobId` | string | Blob ID of the audio. This is used for storing the large audio in the request. |
| `bytesBase64Encoded` | string | Base64 encoded bytes string representing the audio. |
| `gcsUri` | string | — |
| `mimeType` | string | The MIME type of the content of the audio. Only audio in below listed MIME types are supported. - audio/wav - audio/mp3 - audio/mpeg |

### `CloudAiLargeModelsVisionGenerateVideoRequestImage` fields

| Field | Type | Description |
|---|---|---|
| `blobId` | string | Blob ID of the image. This is used for storing the large images in the request. |
| `bytesBase64Encoded` | string | Base64 encoded bytes string representing the image. |
| `gcsUri` | string | — |
| `mimeType` | string | The MIME type of the content of the image. Only the images in below listed MIME types are supported. - image/jpeg - image/png |

### `CloudAiLargeModelsVisionGenerateVideoRequestVideo` fields

| Field | Type | Description |
|---|---|---|
| `blobId` | string | Blob ID of the video. This is used for storing large videos in the request. |
| `bytesBase64Encoded` | string | Base64 encoded bytes string representing the video. |
| `gcsUri` | string | — |
| `mimeType` | string | The MIME type of the content of the video. Only the video in the below listed MIME types are supported. - video/mp4 |

### `CloudAiLargeModelsVisionGenerateVideoResponse` fields

| Field | Type | Description |
|---|---|---|
| `generatedSamples` | `array<CloudAiLargeModelsVisionMedia>` | The generates samples. |
| `raiMediaFilteredCount` | integer (int32) | Returns if any videos were filtered due to RAI policies. |
| `raiMediaFilteredReasons` | `array<string>` | Returns rai failure reasons if any. |
| `videos` | `array<CloudAiLargeModelsVisionGenerateVideoResponseVideo>` | List of videos, used to align naming with the external response. |

### `CloudAiLargeModelsVisionGenerateVideoResponseVideo` fields

| Field | Type | Description |
|---|---|---|
| `bytesBase64Encoded` | string | Base64 encoded bytes string representing the video. |
| `experimentsMetadata` | CloudAiLargeModelsVisionGenerateVideoExperiments | Optional metadata returned from experimental requests. Likely only includes the rewritten prompt chunks. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `experimentsResponse` | CloudAiLargeModelsVisionExperimentsResponse | Optional response returned from experimental requests. |
| `gcsUri` | string | Cloud Storage URI where the generated video is written. |
| `mimeType` | string | The MIME type of the content of the video. - video/mp4 |

### `CloudAiLargeModelsVisionHumanPose` fields

| Field | Type | Description |
|---|---|---|
| `bodyLandmarksGcsUri` | string | GCS URI of the human pose video to condition video generation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `faceLandmarksGcsUri` | string | GCS URI of the face landmarks video to condition video generation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `perfMeshGcsUri` | string | GCS URI of the performance mesh to condition video generation. |

### `CloudAiLargeModelsVisionImage` fields

| Field | Type | Description |
|---|---|---|
| `encoding` | string | Image encoding, encoded as "image/png" or "image/jpg". |
| `generationSeed` | integer (int32) | Generation seed for the sampled image. This parameter is exposed to the user only if one of the following is true: 1. The user specified per-example seeds in the request. 2. The user doesn't specify the generation seed in the request. |
| `image` | string (byte) | Raw bytes. |
| `imageRaiScores` | CloudAiLargeModelsVisionImageRAIScores | RAI scores for generated image. |
| `imageSize` | CloudAiLargeModelsVisionImageImageSize | Image size. The size of the image. Can be self reported, or computed from the image bytes. |
| `raiInfo` | CloudAiLargeModelsVisionRaiInfo | RAI info for image. |
| `semanticFilterResponse` | CloudAiLargeModelsVisionSemanticFilterResponse | Semantic filter info for image. |
| `text` | string | Text/Expanded text input for imagen. |
| `uri` | string | Path to another storage (typically Google Cloud Storage). |

### `CloudAiLargeModelsVisionImageImageSize` fields

| Field | Type | Description |
|---|---|---|
| `channels` | integer (int32) | — |
| `height` | integer (int32) | — |
| `width` | integer (int32) | — |

### `CloudAiLargeModelsVisionImageRAIScores` fields

| Field | Type | Description |
|---|---|---|
| `agileWatermarkDetectionScore` | number (double) | Agile watermark score for image. |

### `CloudAiLargeModelsVisionMedia` fields

| Field | Type | Description |
|---|---|---|
| `image` | CloudAiLargeModelsVisionImage | Image. |
| `video` | CloudAiLargeModelsVisionVideo | Video |

### `CloudAiLargeModelsVisionNamedBoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `classes` | `array<string>` | — |
| `entities` | `array<string>` | — |
| `scores` | `array<number (float)>` | — |
| `x1` | number (float) | — |
| `x2` | number (float) | — |
| `y1` | number (float) | — |
| `y2` | number (float) | — |

### `CloudAiLargeModelsVisionPromptInputs` fields

| Field | Type | Description |
|---|---|---|
| `audioPrompt` | string | Description of audio content in the video, without speech. |
| `negativeAudioPrompt` | string | Negative description of audio content in the video. |
| `negativePrompt` | string | Single negative prompt for what not to generate. |
| `promptChunks` | `array<string>` | 2s, 256 tokens per chunk, 4 total chunks. Required. |
| `transcript` | string | Spoken transcript of the video for characters. |

### `CloudAiLargeModelsVisionRaiInfo` fields

| Field | Type | Description |
|---|---|---|
| `blockedEntities` | `array<string>` | List of blocked entities from the blocklist if it is detected. |
| `detectedLabels` | `array<CloudAiLargeModelsVisionRaiInfoDetectedLabels>` | The list of detected labels for different rai categories. |
| `modelName` | string | The model name used to indexing into the RaiFilterConfig map. Would either be one of imagegeneration@002-006, imagen-3.0-... api endpoint names, or internal names used for mapping to different filter configs (genselfie, ai_watermark) than its api endpoint. |
| `raiCategories` | `array<string>` | List of rai categories' information to return |
| `scores` | `array<number (float)>` | List of rai scores mapping to the rai categories. Rounded to 1 decimal place. |

### `CloudAiLargeModelsVisionRaiInfoDetectedLabels` fields

| Field | Type | Description |
|---|---|---|
| `entities` | `array<CloudAiLargeModelsVisionRaiInfoDetectedLabelsEntity>` | The list of detected entities for the rai signal. |
| `raiCategory` | string | The RAI category for the deteceted labels. |

### `CloudAiLargeModelsVisionRaiInfoDetectedLabelsBoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `x1` | integer (int32) | The X coordinate of the top-left corner, in pixels. |
| `x2` | integer (int32) | The X coordinate of the bottom-right corner, in pixels. |
| `y1` | integer (int32) | The Y coordinate of the top-left corner, in pixels. |
| `y2` | integer (int32) | The Y coordinate of the bottom-right corner, in pixels. |

### `CloudAiLargeModelsVisionRaiInfoDetectedLabelsEntity` fields

| Field | Type | Description |
|---|---|---|
| `boundingBox` | CloudAiLargeModelsVisionRaiInfoDetectedLabelsBoundingBox | Bounding box of the label |
| `description` | string | Description of the label |
| `iouScore` | number (float) | The intersection ratio between the detection bounding box and the mask. |
| `mid` | string | MID of the label |
| `score` | number (float) | Confidence score of the label |

### `CloudAiLargeModelsVisionSeamless` fields

| Field | Type | Description |
|---|---|---|
| `loop` | boolean | If true, the generated video will be loopable (seamless time looping). |
| `tessellateHorizontal` | boolean | If true, the generated video will be tessellatable as a horizontal tessellation. |
| `tessellateVertical` | boolean | If true, the generated video will be tessellatable as a vertical tessellation. |

### `CloudAiLargeModelsVisionSemanticFilterResponse` fields

| Field | Type | Description |
|---|---|---|
| `namedBoundingBoxes` | `array<CloudAiLargeModelsVisionNamedBoundingBox>` | Class labels of the bounding boxes that failed the semantic filtering. Bounding box coordinates. |
| `passedSemanticFilter` | boolean | This response is added when semantic filter config is turned on in EditConfig. It reports if this image is passed semantic filter response. If passed_semantic_filter is false, the bounding box information will be populated for user to check what caused the semantic filter to fail. |

### `CloudAiLargeModelsVisionVideo` fields

| Field | Type | Description |
|---|---|---|
| `encodedVideo` | string | Base 64 encoded video bytes. |
| `encoding` | string | Video encoding, for example "video/mp4". |
| `text` | string | Text/Expanded text input for Help Me Write. |
| `uri` | string | Path to another storage (typically Google Cloud Storage). |
| `video` | string (byte) | Raw bytes. |

### `CloudAiPlatformCommonCreatePipelineJobApiErrorDetail` fields

| Field | Type | Description |
|---|---|---|
| `errorCause` | string enum | The error root cause returned by CreatePipelineJob API. Values: `ERROR_CAUSE_UNSPECIFIED`, `INVALID_PIPELINE_SPEC_FORMAT`, `INVALID_PIPELINE_SPEC`, `INVALID_DEPLOYMENT_CONFIG`, `INVALID_DEPLOYMENT_SPEC`, `INVALID_INSTANCE_SCHEMA`, `INVALID_CUSTOM_JOB`, `INVALID_CONTAINER_SPEC`, `INVALID_NOTIFICATION_EMAIL_SETUP`, `INVALID_SERVICE_ACCOUNT_SETUP`, `INVALID_KMS_SETUP`, `INVALID_NETWORK_SETUP`, `INVALID_PIPELINE_TASK_SPEC`, `INVALID_PIPELINE_TASK_ARTIFACT`, `INVALID_IMPORTER_SPEC`, `INVALID_RESOLVER_SPEC`, `INVALID_RUNTIME_PARAMETERS`, `CLOUD_API_NOT_ENABLED`, `INVALID_GCS_INPUT_URI`, `INVALID_GCS_OUTPUT_URI`, `INVALID_COMPONENT_SPEC`, `INVALID_DAG_OUTPUTS_SPEC`, `INVALID_DAG_SPEC`, `INSUFFICIENT_QUOTA`, `INTERNAL`. |
| `publicMessage` | string | Public messages contains actionable items for the error cause. |

### `GdataBlobstore2Info` fields

| Field | Type | Description |
|---|---|---|
| `blobGeneration` | string (int64) | The blob generation id. |
| `blobId` | string | The blob id, e.g., /blobstore/prod/playground/scotty |
| `downloadExternalReadToken` | string (byte) | A serialized External Read Token passed from Bigstore -> Scotty for a GCS download. This field must never be consumed outside of Bigstore, and is not applicable to non-GCS media uploads. |
| `downloadReadHandle` | string (byte) | Read handle passed from Bigstore -> Scotty for a GCS download. This is a signed, serialized blobstore2.ReadHandle proto which must never be set outside of Bigstore, and is not applicable to non-GCS media downloads. |
| `readToken` | string | The blob read token. Needed to read blobs that have not been replicated. Might not be available until the final call. |
| `uploadFragmentListCreationInfo` | string (byte) | A serialized Object Fragment List Creation Info passed from Bigstore -> Scotty for a GCS upload. This field must never be consumed outside of Bigstore, and is not applicable to non-GCS media uploads. |
| `uploadMetadataContainer` | string (byte) | Metadata passed from Blobstore -> Scotty for a new GCS upload. This is a signed, serialized blobstore2.BlobMetadataContainer proto which must never be consumed outside of Bigstore, and is not applicable to non-GCS media uploads. |

### `GdataCompositeMedia` fields

| Field | Type | Description |
|---|---|---|
| `blobRef` | string (byte) | Blobstore v1 reference, set if reference_type is BLOBSTORE_REF This should be the byte representation of a blobstore.BlobRef. Since Blobstore is deprecating v1, use blobstore2_info instead. For now, any v2 blob will also be represented in this field as v1 BlobRef. REST JSON field name of the replacement (a separate field with its own type; see its row): `blobstore2Info` (`blobstore2_info` in the description). |
| `blobstore2Info` | GdataBlobstore2Info | Blobstore v2 info, set if reference_type is BLOBSTORE_REF and it refers to a v2 blob. |
| `cosmoBinaryReference` | string (byte) | A binary data reference for a media download. Serves as a technology-agnostic binary reference in some Google infrastructure. This value is a serialized storage_cosmo.BinaryReference proto. Storing it as bytes is a hack to get around the fact that the cosmo proto (as well as others it includes) doesn't support JavaScript. This prevents us from including the actual type of this field. |
| `crc32cHash` | integer (uint32) | crc32.c hash for the payload. |
| `inline` | string (byte) | Media data, set if reference_type is INLINE |
| `length` | string (int64) | Size of the data, in bytes |
| `md5Hash` | string (byte) | MD5 hash for the payload. |
| `objectId` | GdataObjectId | Reference to a TI Blob, set if reference_type is BIGSTORE_REF. |
| `path` | string | Path to the data, set if reference_type is PATH |
| `referenceType` | string enum | Describes what the field reference contains. Values: `PATH`, `BLOB_REF`, `INLINE`, `BIGSTORE_REF`, `COSMO_BINARY_REFERENCE`. |
| `sha1Hash` | string (byte) | SHA-1 hash for the payload. |

### `GdataContentTypeInfo` fields

| Field | Type | Description |
|---|---|---|
| `bestGuess` | string | Scotty's best guess of what the content type of the file is. |
| `fromBytes` | string | The content type of the file derived by looking at specific bytes (i.e. "magic bytes") of the actual file. |
| `fromFileName` | string | The content type of the file derived from the file extension of the original file name used by the client. |
| `fromFusionId` | string | The content type of the file detected by Fusion ID. (internal link) |
| `fromHeader` | string | The content type of the file as specified in the request headers, multipart headers, or RUPIO start request. |
| `fromUrlPath` | string | The content type of the file derived from the file extension of the URL path. The URL path is assumed to represent a file name (which is typically only true for agents that are providing a REST API). |
| `fusionIdDetectionMetadata` | string (byte) | Metadata information from Fusion ID detection. Serialized FusionIdDetectionMetadata proto. Only set if from_fusion_id is set. |

### `GdataDiffChecksumsResponse` fields

| Field | Type | Description |
|---|---|---|
| `checksumsLocation` | GdataCompositeMedia | Exactly one of these fields must be populated. If checksums_location is filled, the server will return the corresponding contents to the user. If object_location is filled, the server will calculate the checksums based on the content there and return that to the user. For details on the format of the checksums, see (internal link). |
| `chunkSizeBytes` | string (int64) | The chunk size of checksums. Must be a multiple of 256KB. |
| `objectLocation` | GdataCompositeMedia | If set, calculate the checksums based on the contents and return them to the caller. |
| `objectSizeBytes` | string (int64) | The total size of the server object. |
| `objectVersion` | string | The object version of the object the checksums are being returned for. |

### `GdataDiffDownloadResponse` fields

| Field | Type | Description |
|---|---|---|
| `objectLocation` | GdataCompositeMedia | The original object location. |

### `GdataDiffUploadRequest` fields

| Field | Type | Description |
|---|---|---|
| `checksumsInfo` | GdataCompositeMedia | The location of the checksums for the new object. Agents must clone the object located here, as the upload server will delete the contents once a response is received. For details on the format of the checksums, see (internal link). |
| `objectInfo` | GdataCompositeMedia | The location of the new object. Agents must clone the object located here, as the upload server will delete the contents once a response is received. |
| `objectVersion` | string | The object version of the object that is the base version the incoming diff script will be applied to. This field will always be filled in. |

### `GdataDiffUploadResponse` fields

| Field | Type | Description |
|---|---|---|
| `objectVersion` | string | The object version of the object at the server. Must be included in the end notification response. The version in the end notification response must correspond to the new version of the object that is now stored at the server, after the upload. |
| `originalObject` | GdataCompositeMedia | The location of the original file for a diff upload request. Must be filled in if responding to an upload start notification. |

### `GdataDiffVersionResponse` fields

| Field | Type | Description |
|---|---|---|
| `objectSizeBytes` | string (int64) | The total size of the server object. |
| `objectVersion` | string | The version of the object stored at the server. |

### `GdataDownloadParameters` fields

| Field | Type | Description |
|---|---|---|
| `allowGzipCompression` | boolean | A boolean to be returned in the response to Scotty. Allows/disallows gzip encoding of the payload content when the server thinks it's advantageous (hence, does not guarantee compression) which allows Scotty to GZip the response to the client. |
| `ignoreRange` | boolean | Determining whether or not Apiary should skip the inclusion of any Content-Range header on its response to Scotty. |

### `GdataMedia` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string | Deprecated, use one of explicit hash type fields instead. Algorithm used for calculating the hash. As of 2011/01/21, "MD5" is the only possible value for this field. New values may be added at any time. |
| `bigstoreObjectRef` | string (byte) | Use object_id instead. Deprecated (`deprecated: true` in the Discovery document; see Notes). REST JSON field name of the replacement (a separate field with its own type; see its row): `objectId` (`object_id` in the description). |
| `blobRef` | string (byte) | Blobstore v1 reference, set if reference_type is BLOBSTORE_REF This should be the byte representation of a blobstore.BlobRef. Since Blobstore is deprecating v1, use blobstore2_info instead. For now, any v2 blob will also be represented in this field as v1 BlobRef. REST JSON field name of the replacement (a separate field with its own type; see its row): `blobstore2Info` (`blobstore2_info` in the description). |
| `blobstore2Info` | GdataBlobstore2Info | Blobstore v2 info, set if reference_type is BLOBSTORE_REF and it refers to a v2 blob. |
| `compositeMedia` | `array<GdataCompositeMedia>` | A composite media composed of one or more media objects, set if reference_type is COMPOSITE_MEDIA. The media length field must be set to the sum of the lengths of all composite media objects. Note: All composite media must have length specified. |
| `contentType` | string | MIME type of the data |
| `contentTypeInfo` | GdataContentTypeInfo | Extended content type information provided for Scotty uploads. |
| `cosmoBinaryReference` | string (byte) | A binary data reference for a media download. Serves as a technology-agnostic binary reference in some Google infrastructure. This value is a serialized storage_cosmo.BinaryReference proto. Storing it as bytes is a hack to get around the fact that the cosmo proto (as well as others it includes) doesn't support JavaScript. This prevents us from including the actual type of this field. |
| `crc32cHash` | integer (uint32) | For Scotty Uploads: Scotty-provided hashes for uploads For Scotty Downloads: (WARNING: DO NOT USE WITHOUT PERMISSION FROM THE SCOTTY TEAM.) A Hash provided by the agent to be used to verify the data being downloaded. Currently only supported for inline payloads. Further, only crc32c_hash is currently supported. |
| `diffChecksumsResponse` | GdataDiffChecksumsResponse | Set if reference_type is DIFF_CHECKSUMS_RESPONSE. |
| `diffDownloadResponse` | GdataDiffDownloadResponse | Set if reference_type is DIFF_DOWNLOAD_RESPONSE. |
| `diffUploadRequest` | GdataDiffUploadRequest | Set if reference_type is DIFF_UPLOAD_REQUEST. |
| `diffUploadResponse` | GdataDiffUploadResponse | Set if reference_type is DIFF_UPLOAD_RESPONSE. |
| `diffVersionResponse` | GdataDiffVersionResponse | Set if reference_type is DIFF_VERSION_RESPONSE. |
| `downloadParameters` | GdataDownloadParameters | Parameters for a media download. |
| `filename` | string | Original file name |
| `hash` | string | Deprecated, use one of explicit hash type fields instead. These two hash related fields will only be populated on Scotty based media uploads and will contain the content of the hash group in the NotificationRequest: (internal link) Hex encoded hash value of the uploaded media. |
| `hashVerified` | boolean | For Scotty uploads only. If a user sends a hash code and the backend has requested that Scotty verify the upload against the client hash, Scotty will perform the check on behalf of the backend and will reject it if the hashes don't match. This is set to true if Scotty performed this verification. |
| `inline` | string (byte) | Media data, set if reference_type is INLINE |
| `isPotentialRetry` | boolean | \|is_potential_retry\| is set false only when Scotty is certain that it has not sent the request before. When a client resumes an upload, this field must be set true in agent calls, because Scotty cannot be certain that it has never sent the request before due to potential failure in the session state persistence. |
| `length` | string (int64) | Size of the data, in bytes |
| `md5Hash` | string (byte) | Scotty-provided MD5 hash for an upload. |
| `mediaId` | string (byte) | Media id to forward to the operation GetMedia. Can be set if reference_type is GET_MEDIA. |
| `objectId` | GdataObjectId | Reference to a TI Blob, set if reference_type is BIGSTORE_REF. |
| `path` | string | Path to the data, set if reference_type is PATH |
| `referenceType` | string enum | Describes what the field reference contains. Values: `PATH`, `BLOB_REF`, `INLINE`, `GET_MEDIA`, `COMPOSITE_MEDIA`, `BIGSTORE_REF`, `DIFF_VERSION_RESPONSE`, `DIFF_CHECKSUMS_RESPONSE`, `DIFF_DOWNLOAD_RESPONSE`, `DIFF_UPLOAD_REQUEST`, `DIFF_UPLOAD_RESPONSE`, `COSMO_BINARY_REFERENCE`, `ARBITRARY_BYTES`. |
| `sha1Hash` | string (byte) | Scotty-provided SHA1 hash for an upload. |
| `sha256Hash` | string (byte) | Scotty-provided SHA256 hash for an upload. |
| `sha512Hash` | string (byte) | Scotty-provided SHA512 hash for an upload. |
| `timestamp` | string (uint64) | Time at which the media data was last updated, in milliseconds since UNIX epoch |
| `token` | string | A unique fingerprint/version id for the media data |

### `GdataObjectId` fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | The name of the bucket to which this object belongs. |
| `generation` | string (int64) | Generation of the object. Generations are monotonically increasing across writes, allowing them to be be compared to determine which generation is newer. If this is omitted in a request, then you are requesting the live object. See (internal link) |
| `objectName` | string | The name of the object. |

### `GenaiArgumentsDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | string | — |

### `GenaiAudioContent` fields

| Field | Type | Description |
|---|---|---|
| `channels` | integer (int32) | The number of audio channels. |
| `data` | string (byte) | The audio content. |
| `mimeTypeString` | string | Flexible MIME type string of the audio, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `processingConfig` | GenaiAudioContentAudioMediaProcessing | — |
| `processingType` | string enum | — Values: `PROCESSING_UNSPECIFIED`, `STATIC`. |
| `sampleRate` | integer (int32) | The sample rate of the audio. |
| `uri` | string | The URI of the audio. |

### `GenaiAudioContentAudioMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `static` | GenaiAudioContentAudioStaticMediaProcessing | — |

### `GenaiAudioContentAudioStaticMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | Optional. Segment end time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "30s". Must be positive and greater than `start_offset` if `start_offset` is set. |
| `startOffset` | string (google-duration) | Optional. Segment start time, relative to the start of the audio stream. Specified as a decimal number of seconds followed by an 's' suffix, e.g., "10.5s". Must be non-negative. |

### `GenaiAudioDelta` fields

| Field | Type | Description |
|---|---|---|
| `channels` | integer (int32) | The number of audio channels. |
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_WAV`, `TYPE_MP3`, `TYPE_AIFF`, `TYPE_AAC`, `TYPE_OGG`, `TYPE_FLAC`, `TYPE_MPEG`, `TYPE_M4A`, `TYPE_L16`, `TYPE_OPUS`, `TYPE_ALAW`, `TYPE_MULAW`, `TYPE_WEBM`. |
| `rate` | integer (int32) | Deprecated. Use sample_rate instead. The value is ignored. REST JSON field name of the replacement (a separate field with its own type; see its row): `sampleRate` (`sample_rate` in the description). |
| `sampleRate` | integer (int32) | The sample rate of the audio. |
| `uri` | string | — |

### `GenaiAudioResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `bitRate` | integer (int32) | Bit rate in bits per second (bps). Only applicable for compressed formats (MP3, Opus). |
| `delivery` | string enum | The delivery mode for the audio output. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `mimeType` | string enum | The MIME type of the audio output. Values: `TYPE_UNSPECIFIED`, `TYPE_MP3`, `TYPE_OGG_OPUS`, `TYPE_L16`, `TYPE_WAV`, `TYPE_ALAW`, `TYPE_MULAW`. |
| `sampleRate` | integer (int32) | Sample rate in Hz. |

### `GenaiAudioTiming` fields

| Field | Type | Description |
|---|---|---|
| `endOffset` | string (google-duration) | End offset in time of the utterance relative to the start of the audio. |
| `startOffset` | string (google-duration) | Start offset in time of the utterance relative to the start of the audio. |
| `stepIndex` | integer (int32) | 0-based index into `Interaction.steps[]` for the archived audio step (`user_input` or `model_output`). `stream_id` is used only on live wire events. |

### `GenaiCodeExecutionCallContentCodeExecutionCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | The code to be executed. |
| `language` | string enum | Programming language of the `code`. Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`, `BASH`. |

### `GenaiCodeExecutionCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiCodeExecutionCallContentCodeExecutionCallArguments | — |

### `GenaiCodeExecutionCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiCodeExecutionCallStepCodeExecutionCallStepArguments | Required. The arguments to pass to the code execution. |

### `GenaiCodeExecutionCallStepCodeExecutionCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `code` | string | The code to be executed. |
| `language` | string enum | Programming language of the `code`. Values: `LANGUAGE_UNSPECIFIED`, `PYTHON`, `BASH`. |

### `GenaiCodeExecutionResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | — |
| `result` | string | — |

### `GenaiCodeExecutionResultStep` fields

| Field | Type | Description |
|---|---|---|
| `content` | GenaiContentList | Multimodal output of the code execution. |
| `isError` | boolean | Whether the code execution resulted in an error. |
| `result` | string | Required. The output of the code execution. |

### `GenaiContent` fields

| Field | Type | Description |
|---|---|---|
| `audio` | GenaiAudioContent | — |
| `document` | GenaiDocumentContent | — |
| `image` | GenaiImageContent | — |
| `text` | GenaiTextContent | — |
| `video` | GenaiVideoContent | — |

### `GenaiContentList` fields

| Field | Type | Description |
|---|---|---|
| `contents` | `array<GenaiContent>` | The contents of the list. |

### `GenaiDocumentContent` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The document content. |
| `mimeTypeString` | string | Flexible MIME type string of the document, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `processingConfig` | GenaiDocumentContentDocumentMediaProcessing | — |
| `processingType` | string enum | — Values: `PROCESSING_UNSPECIFIED`, `STATIC`. |
| `resolution` | string enum | The resolution of the media. Applicable when PAGE_IMAGE is selected in content_layers. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | The URI of the document. |

### `GenaiDocumentContentDocumentMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `static` | GenaiDocumentContentDocumentStaticMediaProcessing | — |

### `GenaiDocumentContentDocumentStaticMediaProcessing` fields

| Field | Type | Description |
|---|---|---|
| `pageOptions` | GenaiDocumentContentPageProcessingOptions | Options for paginated documents. Only valid for paginated document MIME types (e.g. PDF, Office documents, and presentations). |
| `spreadsheetOptions` | GenaiDocumentContentSpreadsheetProcessingOptions | Options for spreadsheets. Only valid for spreadsheet MIME types (.xlsx, .xls, .ods). |

### `GenaiDocumentContentPageProcessingOptions` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to extract from a paginated document. Values: `CONTENT_LAYER_UNSPECIFIED`, `PAGE_IMAGE`, `PAGE_TEXT`. `CONTENT_LAYER_UNSPECIFIED` defaults to `PAGE_IMAGE` when page options are configured. |
| `endPage` | integer (int32) | Optional. 1-indexed end page, inclusive. Must be >= `start_page` if `start_page` is set. |
| `startPage` | integer (int32) | Optional. 1-indexed start page, inclusive. |

### `GenaiDocumentContentSpreadsheetProcessingOptions` fields

| Field | Type | Description |
|---|---|---|
| `contentLayers` | `array<string enum>` | Optional. Content layers to extract from a spreadsheet. Values: `CONTENT_LAYER_UNSPECIFIED`, `VISUAL`, `DATA`, `FORMULAS`. |
| `sheetIndex` | integer (int32) | Optional. The 1-indexed index of the sheet to extract, in workbook order. If not set, all sheets are extracted. |
| `visibleCells` | string | Optional. The range of cells to extract, in A1 notation (e.g. "A1:D10"). If not set, the full occupied area of the sheet is used. |

### `GenaiDocumentDelta` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_PDF`, `TYPE_CSV`, `TYPE_PPTX`, `TYPE_PPT`, `TYPE_ODP`, `TYPE_DOCX`, `TYPE_DOC`, `TYPE_DOTX`, `TYPE_ODT`, `TYPE_XLSX`, `TYPE_XLS`, `TYPE_ODS`. |
| `uri` | string | — |

### `GenaiEnvironmentConfig` fields

| Field | Type | Description |
|---|---|---|
| `customConfig` | `map<string, any>` | Optional. Arbitrary customer-defined JSON configuration passed through to the self-hosted environment poller. Only supported when `mode` is `SELF_HOSTED`. |
| `env` | `map<string, GenaiEnvironmentConfigEnvVar>` | Environment variables to set in the sandbox environment. |
| `environmentId` | string | Optional. The environment ID for the interaction. If specified, the request will update the existing environment instead of creating a new one; creation-only fields (`env` and `sources`) cannot be updated when resuming an existing environment. |
| `memoryMounts` | `array<GenaiEnvironmentConfigMemoryMount>` | Optional. Memory stores mounted into the environment under `/memory/`. When merged with an agent or base environment configuration, non-conflicting mounts are preserved and request mounts take precedence on store ID or dir_name collisions. |
| `mode` | string enum | The compute lifecycle mode for this environment. Values: `ENVIRONMENT_MODE_UNSPECIFIED`, `ON_DEMAND`, `SELF_HOSTED`. |
| `networkAllowlist` | GenaiEnvironmentConfigEnvironmentNetworkEgressAllowlist | Allow only specific domains. |
| `networkMode` | string enum | Network egress mode. Values: `NETWORK_MODE_UNSPECIFIED`, `DISABLED`. |
| `sources` | `array<GenaiEnvironmentConfigSource>` | — |

### `GenaiEnvironmentConfigEgressRule` fields

| Field | Type | Description |
|---|---|---|
| `credential` | string | Optional. Reference to a server-managed Credential resource by ID. |
| `domain` | string | Domain to allow outbound requests to. Supports wildcards (e.g. '\*.googleapis.com'). Use '\*' to allow all domains. |
| `mode` | string enum | Network egress mode. Set via the `"allowlist": "disabled"` short form; must be the only rule in the allowlist and cannot be combined with `domain`, `transform` or `credential`. Values: `NETWORK_MODE_UNSPECIFIED`, `DISABLED`. |
| `transform` | `map<string, string>` | Headers to inject into requests matching this rule. Key: header name (e.g., "Authorization"). Value: header value (e.g., "Bearer your-token"). |

### `GenaiEnvironmentConfigEnvVar` fields

| Field | Type | Description |
|---|---|---|
| `credential` | string | Optional reference to a server-managed Credential resource by ID. |
| `value` | string | Direct string value for plain environment variables. |

### `GenaiEnvironmentConfigEnvironmentNetworkEgressAllowlist` fields

| Field | Type | Description |
|---|---|---|
| `allowlist` | `array<GenaiEnvironmentConfigEgressRule>` | List of allowed domains and their configurations. Set to `"disabled"` to block all network egress. |

### `GenaiEnvironmentConfigMemoryMount` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Per-mount guidance describing when the agent should read or write this memory store. |
| `dirName` | string | Optional. Directory name under `/memory//`. When omitted, defaults to the store's `memory_store_id`. |
| `memoryStore` | string | Required. Resource name or ID of the MemoryStore (e.g. `memoryStores/my-store` or `my-store`). |
| `mode` | string enum | Optional. Access mode granted to the environment for this store. Defaults to `READ_ONLY` when unspecified. Values: `MODE_UNSPECIFIED`, `READ_ONLY`, `READ_WRITE`. |

### `GenaiEnvironmentConfigSource` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | The inline content if `type` is `INLINE`. |
| `encoding` | string | Optional encoding for inline content (e.g. `base64`). |
| `source` | string | The source of the environment. For Cloud Storage, this is the Cloud Storage path. For GitHub, this is the GitHub path. |
| `target` | string | Where the source should appear in the environment. |
| `type` | string enum | — Values: `TYPE_UNSPECIFIED`, `GCS`, `INLINE`, `REPOSITORY`, `SKILL_REGISTRY`. |

### `GenaiField` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `value` | GenaiValue | — |

### `GenaiFileCitation` fields

| Field | Type | Description |
|---|---|---|
| `customMetadata` | `map<string, any>` | User provided metadata about the retrieved context. |
| `documentUri` | string | The URI of the file. |
| `fileName` | string | The name of the file. |
| `mediaId` | string | Media ID in-case of image citations, if applicable. |
| `pageNumber` | integer (int32) | Page number of the cited document, if applicable. |
| `source` | string | Source attributed for a portion of the text. |

### `GenaiFileSearchResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiFileSearchResultContentFileSearchResult>` | — |

### `GenaiFunction` fields

| Field | Type | Description |
|---|---|---|
| `behavior` | string enum | Specifies the function Behavior. Values: `UNSPECIFIED`, `BLOCKING`, `NON_BLOCKING`. |
| `deferLoading` | boolean | If true, the function's loading is deferred. |
| `description` | string | A description of the function. |
| `name` | string | The name of the function. |
| `parameters` | GenaiValue | The JSON Schema for the function's parameters. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced. |
| `shortDescription` | string | A brief description of the function, shown to the model as a short summary of functions with `defer_loading` set to true. |

### `GenaiFunctionCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiStruct | Required. The arguments to pass to the function. |
| `name` | string | Required. The name of the tool to call. |

### `GenaiFunctionResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | — |
| `name` | string | — |
| `result` | GenaiValue | — |

### `GenaiFunctionResultStep` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the tool call resulted in an error. |
| `name` | string | The name of the tool that was called. |
| `result` | GenaiValue | Required. The result of the tool call. |

### `GenaiGoogleMapsCallContentGoogleMapsCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | The queries to be executed. |

### `GenaiGoogleMapsCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiGoogleMapsCallContentGoogleMapsCallArguments | The arguments to pass to the Google Maps tool. |

### `GenaiGoogleMapsCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiGoogleMapsCallStepGoogleMapsCallStepArguments | The arguments to pass to the Google Maps tool. |

### `GenaiGoogleMapsCallStepGoogleMapsCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | The queries to be executed. |

### `GenaiGoogleMapsResultContentGoogleMapsResult` fields

| Field | Type | Description |
|---|---|---|
| `places` | `array<GenaiGoogleMapsResultContentGoogleMapsResultPlaces>` | The places that were found. |
| `widgetContextToken` | string | Resource name of the Google Maps widget context token. |

### `GenaiGoogleMapsResultContentGoogleMapsResultPlaces` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Title of the place. |
| `placeId` | string | The ID of the place, in `places/{place_id}` format. |
| `reviewSnippets` | `array<GenaiReviewSnippet>` | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `url` | string | URI reference of the place. |

### `GenaiGoogleMapsResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiGoogleMapsResultContentGoogleMapsResult>` | The results of the Google Maps. |

### `GenaiGoogleMapsResultStep` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiGoogleMapsResultStepGoogleMapsResultItem>` | — |

### `GenaiGoogleMapsResultStepGoogleMapsResultItem` fields

| Field | Type | Description |
|---|---|---|
| `places` | `array<GenaiGoogleMapsResultStepGoogleMapsResultItemGoogleMapsResultPlaces>` | — |
| `widgetContextToken` | string | — |

### `GenaiGoogleMapsResultStepGoogleMapsResultItemGoogleMapsResultPlaces` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `placeId` | string | — |
| `reviewSnippets` | `array<GenaiReviewSnippet>` | — |
| `url` | string | — |

### `GenaiGoogleSearchCallContentGoogleSearchCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | Web search queries for the following-up web search. |

### `GenaiGoogleSearchCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiGoogleSearchCallContentGoogleSearchCallArguments | — |

### `GenaiGoogleSearchCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiGoogleSearchCallStepGoogleSearchCallStepArguments | Required. The arguments to pass to Google Search. |
| `searchType` | string enum | The type of search grounding enabled. Values: `SEARCH_TYPE_UNSPECIFIED`, `SEARCH_TYPE_WEB_SEARCH`, `SEARCH_TYPE_IMAGE_SEARCH`, `SEARCH_TYPE_ENTERPRISE_WEB_SEARCH`. |

### `GenaiGoogleSearchCallStepGoogleSearchCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | Web search queries for the following-up web search. |

### `GenaiGoogleSearchResultContentGoogleSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `searchSuggestions` | string | Web content snippet that can be embedded in a web page or an app webview. |

### `GenaiGoogleSearchResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | — |
| `result` | `array<GenaiGoogleSearchResultContentGoogleSearchResult>` | — |

### `GenaiGoogleSearchResultStep` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the Google Search resulted in an error. |
| `result` | `array<GenaiGoogleSearchResultStepGoogleSearchResultItem>` | Required. The results of the Google Search. |

### `GenaiGoogleSearchResultStepGoogleSearchResultItem` fields

| Field | Type | Description |
|---|---|---|
| `searchSuggestions` | string | Web content snippet that can be embedded in a web page or an app webview. |

### `GenaiImageContent` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | The image content. |
| `mimeTypeString` | string | Flexible MIME type string of the image, superseding mime_type = 1. Note: Bespoke logic in the GAOS parser/serializer maps this to the "mime_type" JSON key. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | The URI of the image. |

### `GenaiImageDelta` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | — |
| `mimeType` | string enum | — Values: `TYPE_UNSPECIFIED`, `TYPE_PNG`, `TYPE_JPEG`, `TYPE_WEBP`, `TYPE_HEIC`, `TYPE_HEIF`, `TYPE_GIF`, `TYPE_BMP`, `TYPE_TIFF`. |
| `resolution` | string enum | The resolution of the media. Values: `MEDIA_RESOLUTION_UNSPECIFIED`, `LOW`, `MEDIUM`, `HIGH`, `ULTRA_HIGH`. |
| `uri` | string | — |

### `GenaiImageResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `aspectRatio` | string enum | The aspect ratio for the image output. Values: `ASPECT_RATIO_UNSPECIFIED`, `ASPECT_RATIO_ONE_BY_ONE`, `ASPECT_RATIO_TWO_BY_THREE`, `ASPECT_RATIO_THREE_BY_TWO`, `ASPECT_RATIO_THREE_BY_FOUR`, `ASPECT_RATIO_FOUR_BY_THREE`, `ASPECT_RATIO_FOUR_BY_FIVE`, `ASPECT_RATIO_FIVE_BY_FOUR`, `ASPECT_RATIO_NINE_BY_SIXTEEN`, `ASPECT_RATIO_SIXTEEN_BY_NINE`, `ASPECT_RATIO_TWENTY_ONE_BY_NINE`, `ASPECT_RATIO_ONE_BY_EIGHT`, `ASPECT_RATIO_EIGHT_BY_ONE`, `ASPECT_RATIO_ONE_BY_FOUR`, `ASPECT_RATIO_FOUR_BY_ONE`. |
| `delivery` | string enum | The delivery mode for the image output. Values: `DELIVERY_UNSPECIFIED`, `INLINE`, `URI`. |
| `imageSize` | string enum | The size of the image output. Values: `IMAGE_SIZE_UNSPECIFIED`, `IMAGE_SIZE_FIVE_TWELVE`, `IMAGE_SIZE_ONE_K`, `IMAGE_SIZE_TWO_K`, `IMAGE_SIZE_FOUR_K`, `IMAGE_SIZE_EIGHT_K`. |
| `mimeType` | string enum | The MIME type of the image output. Values: `TYPE_UNSPECIFIED`, `TYPE_JPEG`. |

### `GenaiInteractionUsage` fields

| Field | Type | Description |
|---|---|---|
| `auxModelInvocationTokenCounts` | `array<GenaiInteractionUsageModelInvocationTokenCounts>` | Per-invocation token count breakdown for auxiliary model invocations (such as audio transcription calls). |
| `billableUsage` | GenaiInteractionUsageBillableUsage | Accumulated billable token usage across all continuation calls. |
| `cachedTokensByModality` | `array<GenaiInteractionUsageModalityTokens>` | A breakdown of cached token usage by modality. |
| `compactionUsageMetadata` | GenaiInteractionUsageCompactionUsageMetadata | Token usage metadata for context compaction. |
| `groundingToolCount` | `array<GenaiInteractionUsageGroundingToolCount>` | Grounding tool count. |
| `initialInputTokens` | integer (int32) | Number of input tokens used in the first turn of this interaction. |
| `inputTokensByModality` | `array<GenaiInteractionUsageModalityTokens>` | A breakdown of input token usage by modality. |
| `modelInvocationTokenCounts` | `array<GenaiInteractionUsageModelInvocationTokenCounts>` | Per-invocation token count breakdown. For simple requests, this contains a single entry. For requests with server-side tool use, this contains one entry per model invocation, ordered chronologically. This is the source of truth for billing. |
| `nonGroundingModelInvocationTokenCounts` | `array<GenaiInteractionUsageModelInvocationTokenCounts>` | Per-invocation token count breakdown for non-grounding invocations (grounding prompt/cache tokens excluded). |
| `outputTokensByModality` | `array<GenaiInteractionUsageModalityTokens>` | A breakdown of output token usage by modality. |
| `rawPromptToken` | integer (int32) | Output only. |
| `toolCallUsage` | `array<GenaiInteractionUsageToolCallUsage>` | Output only. Per-tool call statistics, sorted by (`tool_type`, `name`). |
| `toolUseTokensByModality` | `array<GenaiInteractionUsageModalityTokens>` | A breakdown of tool-use token usage by modality. |
| `totalCachedTokens` | integer (int32) | Number of tokens in the cached part of the prompt (the cached content). |
| `totalInputTokens` | integer (int32) | Number of tokens in the prompt (context). |
| `totalModelInvocations` | integer (int32) | Total number of LLM model invocations executed during the interaction turn (including retries and multi-step tool loop calls). |
| `totalOutputTokens` | integer (int32) | Total number of tokens across all the generated responses. |
| `totalThoughtTokens` | integer (int32) | Number of tokens of thoughts for thinking models. |
| `totalTokens` | integer (int32) | Total token count for the interaction request (prompt + responses + other internal tokens). |
| `totalToolUseTokens` | integer (int32) | Number of tokens present in tool-use prompt(s). |

### `GenaiInteractionUsageBillableUsage` fields

| Field | Type | Description |
|---|---|---|
| `totalCachedTokens` | integer (int32) | Total billable cached tokens across all continuation calls. |
| `totalInputTokens` | integer (int32) | Total billable input tokens across all continuation calls. |
| `totalOutputTokens` | integer (int32) | Total billable output tokens across all continuation calls. |
| `totalThoughtTokens` | integer (int32) | Total billable thought tokens across all continuation calls. |
| `totalTokens` | integer (int32) | Total billable token count across all continuation calls. |

### `GenaiInteractionUsageCompactionUsageMetadata` fields

| Field | Type | Description |
|---|---|---|
| `inputTokenCount` | integer (int32) | Number of tokens processed in the compaction input. |
| `outputTokenCount` | integer (int32) | Number of tokens generated in the compaction output. |
| `postcompactionTokenCount` | string (int64) | Estimated total token count of the conversation context after compaction. |
| `precompactionStepCount` | integer (int32) | Number of conversation steps (user turns) before compaction. |
| `precompactionTokenCount` | string (int64) | Estimated total token count of the conversation context before compaction. |

### `GenaiInteractionUsageGroundingToolCount` fields

| Field | Type | Description |
|---|---|---|
| `count` | integer (int32) | The number of grounding tool counts. |
| `searchQueryCount` | integer (int32) | Number of unique search queries generated by the model for this tool. |
| `type` | string enum | The grounding tool type associated with the count. Values: `TYPE_UNSPECIFIED`, `GOOGLE_SEARCH`, `GOOGLE_MAPS`, `RETRIEVAL`, `GOOGLE_SEARCH_IMAGE`. |

### `GenaiInteractionUsageModalityTokens` fields

| Field | Type | Description |
|---|---|---|
| `modality` | string enum | The modality associated with the token count. Values: `RESPONSE_MODALITY_UNSPECIFIED`, `TEXT`, `IMAGE`, `AUDIO`, `VIDEO`, `DOCUMENT`. |
| `tokens` | integer (int32) | Number of tokens for the modality. |

### `GenaiInteractionUsageModelInvocationTokenCounts` fields

| Field | Type | Description |
|---|---|---|
| `cacheTokensDetails` | `array<GenaiInteractionUsageModalityTokens>` | Per-modality breakdown of cached tokens within this invocation's prompt. Cached tokens are discounted for billing (priced at the cache rate, not the full input rate). This is a subset of prompt_tokens_details. |
| `candidatesTokensDetails` | `array<GenaiInteractionUsageModalityTokens>` | Per-modality breakdown of response tokens for this invocation. Includes the model's text output, function calls, or final answer. Does not include thought tokens. |
| `promptTokensDetails` | `array<GenaiInteractionUsageModalityTokens>` | Per-modality breakdown of prompt tokens for this invocation. Includes all tokens sent to the model: user content, system instructions, formatting/control tokens, tool declarations, and any previous-turn context accumulated during tool use. |
| `thoughtsTokensDetails` | `array<GenaiInteractionUsageModalityTokens>` | Per-modality breakdown of thought tokens for this invocation (for thinking models). Includes auxiliary control tokens produced by the model that delimit thought blocks. |

### `GenaiInteractionUsageToolCallUsage` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The function name as declared in the request. Set only when `tool_type` is TOOL_TYPE_FUNCTION; empty for all other tool types. |
| `serverExecutedCount` | integer (int32) | Of `tool_call_count`, calls dispatched to and run by the server, whether or not they succeeded. |
| `toolCallCount` | integer (int32) | Number of calls to this tool that the model generated. |
| `toolType` | string enum | — Values: `TOOL_TYPE_UNSPECIFIED`, `TOOL_TYPE_FUNCTION`, `TOOL_TYPE_CODE_EXECUTION_PYTHON`, `TOOL_TYPE_CODE_EXECUTION_BASH`, `TOOL_TYPE_GOOGLE_SEARCH_WEB`, `TOOL_TYPE_GOOGLE_SEARCH_IMAGE`, `TOOL_TYPE_GOOGLE_SEARCH_VISUAL`, `TOOL_TYPE_URL_CONTEXT`, `TOOL_TYPE_GOOGLE_MAPS`, `TOOL_TYPE_FILE_SEARCH`, `TOOL_TYPE_TOOL_SEARCH`, `TOOL_TYPE_VIDEO_UNDERSTANDING`. |

### `GenaiListValue` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<GenaiValue>` | Repeated field of dynamically typed values. |

### `GenaiMcpServerToolCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiStruct | — |
| `name` | string | — |
| `serverName` | string | — |

### `GenaiMcpServerToolCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiStruct | Required. The JSON object of arguments for the function. |
| `name` | string | Required. The name of the tool which was called. |
| `serverName` | string | Required. The name of the used MCP server. |

### `GenaiMcpServerToolResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | — |
| `result` | GenaiValue | — |
| `serverName` | string | — |

### `GenaiMcpServerToolResultStep` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the tool which is called for this specific tool call. |
| `result` | GenaiValue | Required. The output from the MCP server call. Can be simple text or rich content. |
| `serverName` | string | The name of the used MCP server. |

### `GenaiModelOutputStep` fields

| Field | Type | Description |
|---|---|---|
| `content` | `array<GenaiContent>` | — |
| `error` | GoogleRpcStatus | The error result of the operation in case of failure or cancellation. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `GenaiPlaceCitation` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Title of the place. |
| `placeId` | string | The ID of the place, in `places/{place_id}` format. |
| `reviewSnippets` | `array<GenaiReviewSnippet>` | Snippets of reviews that are used to generate answers about the features of a given place in Google Maps. |
| `url` | string | URI reference of the place. |

### `GenaiResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `audio` | GenaiAudioResponseFormat | — |
| `image` | GenaiImageResponseFormat | — |
| `structValue` | GenaiStruct | Multi-discriminator values is already enabled in GAOS |
| `text` | GenaiTextResponseFormat | — |
| `video` | GenaiVideoResponseFormat | — |

### `GenaiRetrievalCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiRetrievalCallStepRetrievalStepArguments | Required. The arguments to pass to the Retrieval tool. |
| `retrievalType` | string enum | The type of retrieval tools. Values: `RETRIEVAL_TYPE_UNSPECIFIED`, `RETRIEVAL_TYPE_VERTEX_AI_SEARCH`, `RETRIEVAL_TYPE_RAG_STORE`, `RETRIEVAL_TYPE_EXA_AI_SEARCH`, `RETRIEVAL_TYPE_PARALLEL_AI_SEARCH`. |

### `GenaiRetrievalCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiRetrievalCallStepRetrievalStepArguments | Required. The arguments to pass to the retrieval tool. |
| `retrievalType` | string enum | The type of retrieval tools. Values: `RETRIEVAL_TYPE_UNSPECIFIED`, `RETRIEVAL_TYPE_VERTEX_AI_SEARCH`, `RETRIEVAL_TYPE_RAG_STORE`, `RETRIEVAL_TYPE_EXA_AI_SEARCH`, `RETRIEVAL_TYPE_PARALLEL_AI_SEARCH`. |

### `GenaiRetrievalCallStepRetrievalStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<string>` | Queries for Retrieval information. |

### `GenaiRetrievalResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the retrieval resulted in an error. |

### `GenaiRetrievalResultStep` fields

| Field | Type | Description |
|---|---|---|
| `isError` | boolean | Whether the retrieval resulted in an error. |

### `GenaiReviewSnippet` fields

| Field | Type | Description |
|---|---|---|
| `reviewId` | string | The ID of the review snippet. |
| `title` | string | Title of the review. |
| `url` | string | A link that corresponds to the user review on Google Maps. |

### `GenaiServerToolCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionCall` | GenaiCodeExecutionCallDelta | — |
| `fileSearchCall` | GenaiFileSearchCallDelta | — |
| `googleMapsCall` | GenaiGoogleMapsCallDelta | — |
| `googleSearchCall` | GenaiGoogleSearchCallDelta | — |
| `mcpServerToolCall` | GenaiMcpServerToolCallDelta | — |
| `processingCall` | GenaiProcessingCallDelta | — |
| `retrievalCall` | GenaiRetrievalCallDelta | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchCall` | GenaiToolSearchCallDelta | — |
| `urlContextCall` | GenaiUrlContextCallDelta | — |

### `GenaiServerToolResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionResult` | GenaiCodeExecutionResultDelta | — |
| `fileSearchResult` | GenaiFileSearchResultDelta | — |
| `googleMapsResult` | GenaiGoogleMapsResultDelta | — |
| `googleSearchResult` | GenaiGoogleSearchResultDelta | — |
| `mcpServerToolResult` | GenaiMcpServerToolResultDelta | — |
| `processingResult` | GenaiProcessingResultDelta | — |
| `retrievalResult` | GenaiRetrievalResultDelta | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchResult` | GenaiToolSearchResultDelta | — |
| `urlContextResult` | GenaiUrlContextResultDelta | — |

### `GenaiSpeechAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `speaker` | string | The speaker to associate with this turn. |
| `style` | string | Style instruction for the speech synthesis. |

### `GenaiStep` fields

| Field | Type | Description |
|---|---|---|
| `modelOutput` | GenaiModelOutputStep | — |
| `thought` | GenaiThoughtStep | — |
| `toolCall` | GenaiToolCallStep | — |
| `toolResult` | GenaiToolResultStep | — |
| `userInput` | GenaiUserInputStep | DO NOT USE -- These are for 3P JSON only |

### `GenaiStepDelta` fields

| Field | Type | Description |
|---|---|---|
| `delta` | GenaiStepDeltaData | — |
| `index` | integer (int32) | — |

### `GenaiStepDeltaData` fields

| Field | Type | Description |
|---|---|---|
| `argumentsDelta` | GenaiArgumentsDelta | — |
| `audio` | GenaiAudioDelta | — |
| `document` | GenaiDocumentDelta | — |
| `functionResult` | GenaiFunctionResultDelta | — |
| `image` | GenaiImageDelta | — |
| `serverToolCall` | GenaiServerToolCallDelta | — |
| `serverToolResult` | GenaiServerToolResultDelta | — |
| `text` | GenaiTextDelta | — |
| `textAnnotationDelta` | GenaiTextAnnotationDelta | — |
| `thoughtSignature` | GenaiThoughtSignatureDelta | — |
| `thoughtSummary` | GenaiThoughtSummaryDelta | — |
| `video` | GenaiVideoDelta | — |

### `GenaiStepStart` fields

| Field | Type | Description |
|---|---|---|
| `index` | integer (int32) | — |
| `step` | GenaiStep | — |

### `GenaiStepStop` fields

| Field | Type | Description |
|---|---|---|
| `index` | integer (int32) | — |
| `stepUsage` | GenaiInteractionUsage | Model usage stats for this specific step. |
| `usage` | GenaiInteractionUsage | Cumulative model usage stats from the start of the session. |

### `GenaiStruct` fields

| Field | Type | Description |
|---|---|---|
| `fields` | `array<GenaiField>` | Dynamically typed fields. List instead of map because LLMs are sensitive to ordering, and we want to give users full control. |

### `GenaiTextAnnotationDelta` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GenaiTextContentAnnotation>` | Citation information for model-generated content. |

### `GenaiTextContent` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `array<GenaiTextContentAnnotation>` | Citation information for model-generated content. |
| `text` | string | Required. The text content. |

### `GenaiTextContentAnnotation` fields

| Field | Type | Description |
|---|---|---|
| `audioTiming` | GenaiAudioTiming | Compact utterance-level timing pointer linking a finalized speech transcript back to its archived audio step. |
| `endIndex` | integer (int32) | End of the attributed segment, exclusive. |
| `fileCitation` | GenaiFileCitation | A file citation annotation. |
| `placeCitation` | GenaiPlaceCitation | A place citation annotation. |
| `speechMetadata` | GenaiSpeechAnnotation | Speech annotation for text content. |
| `startIndex` | integer (int32) | Start of segment of the response that is attributed to this source. Index indicates the start of the segment, measured in bytes. |
| `urlCitation` | GenaiUrlCitation | NOTE: We use these instead of the Citation message for historical reasons. A URL citation annotation. |
| `wordInfo` | GenaiWordInfo | Word-level ASR annotation with timing and speaker info. |

### `GenaiTextDelta` fields

| Field | Type | Description |
|---|---|---|
| `text` | string | — |

### `GenaiTextResponseFormat` fields

| Field | Type | Description |
|---|---|---|
| `mimeType` | string enum | The MIME type of the text output. Values: `TYPE_UNSPECIFIED`, `TYPE_APPLICATION_JSON`, `TYPE_TEXT_PLAIN`. |
| `schema` | GenaiStruct | The JSON schema that the output should conform to. Only applicable when mime_type is application/json. Supports a subset of JSON Schema. `minLength`, `maxLength`, `minProperties`, `maxProperties`, `uniqueItems`, `contains`, `minContains`, and `maxContains` are ignored and not enforced; validate these in your application. `minItems` and `maxItems` are enforced. Schemas that are too complex to enforce (for example, large `maxItems` on nested arrays) return a 400 INVALID_ARGUMENT error. |

### `GenaiThoughtSignatureDelta` fields

| Field | Type | Description |
|---|---|---|
| `signature` | string (byte) | Signature to match the backend source to be part of the generation. |

### `GenaiThoughtStep` fields

| Field | Type | Description |
|---|---|---|
| `signature` | string (byte) | A signature hash for backend validation. |
| `summary` | `array<GenaiContent>` | A summary of the thought. |

### `GenaiThoughtSummaryDelta` fields

| Field | Type | Description |
|---|---|---|
| `content` | GenaiContent | A new summary item to be added to the thought. |

### `GenaiToolCallStep` fields

| Field | Type | Description |
|---|---|---|
| `codeExecutionCall` | GenaiCodeExecutionCallStep | — |
| `fileSearchCall` | GenaiFileSearchCallStep | — |
| `functionCall` | GenaiFunctionCallStep | — |
| `googleMapsCall` | GenaiGoogleMapsCallStep | — |
| `googleSearchCall` | GenaiGoogleSearchCallStep | — |
| `id` | string | Required. A unique ID for this specific tool call. |
| `mcpServerToolCall` | GenaiMcpServerToolCallStep | — |
| `processingCall` | GenaiProcessingCallStep | — |
| `retrievalCall` | GenaiRetrievalCallStep | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchCall` | GenaiToolSearchCallStep | — |
| `urlContextCall` | GenaiUrlContextCallStep | — |

### `GenaiToolResultStep` fields

| Field | Type | Description |
|---|---|---|
| `callId` | string | Required. ID to match the ID from the function call block. |
| `codeExecutionResult` | GenaiCodeExecutionResultStep | — |
| `fileSearchResult` | GenaiFileSearchResultStep | — |
| `functionResult` | GenaiFunctionResultStep | — |
| `googleMapsResult` | GenaiGoogleMapsResultStep | — |
| `googleSearchResult` | GenaiGoogleSearchResultStep | — |
| `mcpServerToolResult` | GenaiMcpServerToolResultStep | — |
| `processingResult` | GenaiProcessingResultStep | — |
| `retrievalResult` | GenaiRetrievalResultStep | — |
| `signature` | string (byte) | A signature hash for backend validation. |
| `toolSearchResult` | GenaiToolSearchResultStep | — |
| `urlContextResult` | GenaiUrlContextResultStep | — |

### `GenaiToolSearchCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiToolSearchCallStepToolSearchCallStepArguments | — |

### `GenaiToolSearchCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiToolSearchCallStepToolSearchCallStepArguments | Required. The arguments for tool search. |

### `GenaiToolSearchCallStepToolSearchCallStepArguments` fields

| Field | Type | Description |
|---|---|---|
| `functionNames` | `array<string>` | List of function names to load explicitly. |

### `GenaiToolSearchResultDelta` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiFunction>` | — |

### `GenaiToolSearchResultStep` fields

| Field | Type | Description |
|---|---|---|
| `result` | `array<GenaiFunction>` | The retrieved function definitions. |

### `GenaiUrlCitation` fields

| Field | Type | Description |
|---|---|---|
| `title` | string | The title of the URL. |
| `url` | string | The URL. |

### `GenaiUrlContextCallContentUrlContextCallArguments` fields

| Field | Type | Description |
|---|---|---|
| `urls` | `array<string>` | The URLs to fetch. |

### `GenaiUrlContextCallDelta` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiUrlContextCallContentUrlContextCallArguments | — |

### `GenaiUrlContextCallStep` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | GenaiUrlContextCallStepUrlContextCallStepArguments | Required. The arguments to pass to the URL context. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `aiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/aiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1.json, v1beta1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/aiplatform.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `GdataCompositeMedia.blobRef`, `GdataMedia.bigstoreObjectRef`, `GdataMedia.blobRef` and `GenaiAudioDelta.rate` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `CloudAiLargeModelsVisionGenerateVideoExperiments.videoTransformMaskGcsUri` (v1, v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `CloudAiLargeModelsVisionGenerateVideoExperiments.videoTransformStrength` (v1, v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `CloudAiLargeModelsVisionGenerateVideoResponseVideo.experimentsMetadata` (v1, v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `CloudAiLargeModelsVisionHumanPose.bodyLandmarksGcsUri` (v1, v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `CloudAiLargeModelsVisionHumanPose.faceLandmarksGcsUri` (v1, v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GdataCompositeMedia.blobRef` (v1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Since Blobstore is deprecating v1, use blobstore2_info instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `blobstore2Info` (`blobstore2_info` in the description).
- Deprecated: `GdataMedia.algorithm` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated, use one of explicit hash type fields instead."
- Deprecated: `GdataMedia.bigstoreObjectRef` (v1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use object_id instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `objectId` (`object_id` in the description).
- Deprecated: `GdataMedia.blobRef` (v1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Since Blobstore is deprecating v1, use blobstore2_info instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `blobstore2Info` (`blobstore2_info` in the description).
- Deprecated: `GdataMedia.hash` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated, use one of explicit hash type fields instead."
- Deprecated: `GenaiAudioDelta.rate` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use sample_rate instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `sampleRate` (`sample_rate` in the description).
- Deprecated: `GenaiModelOutputStep.error` (v1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)
- Enum default in the table: the sentence about `CONTENT_LAYER_UNSPECIFIED` in the `GenaiDocumentContentPageProcessingOptions.contentLayers` row comes from the `enumDescriptions` entry of that value in the Discovery document ("Default to PAGE_IMAGE when page options are configured."), not from the field description.

## Related

- [README.md](./README.md)
