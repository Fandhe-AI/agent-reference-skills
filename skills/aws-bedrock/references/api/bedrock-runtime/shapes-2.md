---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json
---

# Amazon Bedrock Runtime data types (bedrock-runtime) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json#L7750-L7760 (shape `SortAsyncInvocationBy`, lines 7750-7760 of the model file, verbatim):

```json
    "com.amazonaws.bedrockruntime#SortAsyncInvocationBy": {
      "type": "enum",
      "members": {
        "SUBMISSION_TIME": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SubmissionTime"
          }
        }
      }
    },
```

## Options / Props

### AudioBlock

- Kind: structure
- An audio content block that contains audio data in various supported formats.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [AudioFormat](shapes-1.md#audioformat) | yes |  | The format of the audio data, such as MP3, WAV, FLAC, or other supported audio formats. |
| `source` | [AudioSource](shapes-2.md#audiosource) | yes | sensitive | The source of the audio data, which can be provided as raw bytes or an S3 location. |
| `error` | [ErrorBlock](shapes-1.md#errorblock) | no | sensitive | Error information if the audio block could not be processed or contains invalid data. |

### AudioSource

- Kind: union
- The source of audio data, which can be provided either as raw bytes or a reference to an S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | Audio data encoded in base64. |
| `s3Location` | [S3Location](shapes-2.md#s3location) | no |  | A reference to audio data stored in an Amazon S3 bucket. To see which models support S3 uploads, see [Supported models and features for Converse](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-supported-models-features.html). |

### Citation

- Kind: structure
- Contains information about a citation that references a specific source document. Citations provide traceability between the model's generated response and the source documents that informed that response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no |  | The title or identifier of the source document being cited. |
| `source` | string | no |  | The source from the original search result that provided the cited content. |
| `sourceContent` | list<[CitationSourceContent](shapes-1.md#citationsourcecontent)> | no |  | The specific content from the source document that was referenced or cited in the generated response. |
| `location` | [CitationLocation](shapes-2.md#citationlocation) | no |  | The precise location within the source document where the cited content can be found, including character positions, page numbers, or chunk identifiers. |

### CitationLocation

- Kind: union
- Specifies the precise location within a source document where cited content can be found. This can include character-level positions, page numbers, or document chunks depending on the document type and indexing method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `web` | [WebLocation](shapes-2.md#weblocation) | no |  | The web URL that was cited for this reference. |
| `documentChar` | [DocumentCharLocation](shapes-1.md#documentcharlocation) | no |  | The character-level location within the document where the cited content is found. |
| `documentPage` | [DocumentPageLocation](shapes-1.md#documentpagelocation) | no |  | The page-level location within the document where the cited content is found. |
| `documentChunk` | [DocumentChunkLocation](shapes-1.md#documentchunklocation) | no |  | The chunk-level location within the document where the cited content is found, typically used for documents that have been segmented into logical chunks. |
| `searchResultLocation` | [SearchResultLocation](shapes-2.md#searchresultlocation) | no |  | The search result location where the cited content is found, including the search result index and block positions within the content array. |

### CitationsContentBlock

- Kind: structure
- A content block that contains both generated text and associated citation information. This block type is returned when document citations are enabled, providing traceability between the generated content and the source documents that informed the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | list<[CitationGeneratedContent](shapes-1.md#citationgeneratedcontent)> | no |  | The generated content that is supported by the associated citations. |
| `citations` | list<[Citation](shapes-2.md#citation)> | no |  | An array of citations that reference the source documents used to generate the associated content. |

### CitationsDelta

- Kind: structure
- Contains incremental updates to citation information during streaming responses. This allows clients to build up citation data progressively as the response is generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no |  | The title or identifier of the source document being cited. |
| `source` | string | no |  | The source from the original search result that provided the cited content. |
| `sourceContent` | list<[CitationSourceContentDelta](shapes-1.md#citationsourcecontentdelta)> | no |  | The specific content from the source document that was referenced or cited in the generated response. |
| `location` | [CitationLocation](shapes-2.md#citationlocation) | no |  | Specifies the precise location within a source document where cited content can be found. This can include character-level positions, page numbers, or document chunks depending on the document type and indexing method. |

### ContentBlock

- Kind: union
- A block of content for a message that you pass to, or receive from, a model with the [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) or [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html) API operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | Text to include in the message. |
| `image` | [ImageBlock](shapes-2.md#imageblock) | no |  | Image to include in the message.<br>Note:<br>This field is only supported by Anthropic Claude 3 models. |
| `document` | [DocumentBlock](shapes-2.md#documentblock) | no |  | A document to include in the message. |
| `video` | [VideoBlock](shapes-2.md#videoblock) | no |  | Video to include in the message. |
| `audio` | [AudioBlock](shapes-2.md#audioblock) | no |  | An audio content block containing audio data in the conversation. |
| `toolUse` | [ToolUseBlock](shapes-2.md#tooluseblock) | no |  | Information about a tool use request from a model. |
| `toolResult` | [ToolResultBlock](shapes-2.md#toolresultblock) | no |  | The result for a tool request that a model makes. |
| `guardContent` | [GuardrailConverseContentBlock](shapes-1.md#guardrailconversecontentblock) | no |  | Contains the content to assess with the guardrail. If you don't specify `guardContent` in a call to the Converse API, the guardrail (if passed in the Converse API) assesses the entire message.<br>For more information, see Use a guardrail with the Converse API in the Amazon Bedrock User Guide. |
| `cachePoint` | [CachePointBlock](shapes-1.md#cachepointblock) | no |  | CachePoint to include in the message. |
| `reasoningContent` | [ReasoningContentBlock](shapes-2.md#reasoningcontentblock) | no | sensitive | Contains content regarding the reasoning that is carried out by the model. Reasoning refers to a Chain of Thought (CoT) that the model generates to enhance the accuracy of its final response. |
| `citationsContent` | [CitationsContentBlock](shapes-2.md#citationscontentblock) | no |  | A content block that contains both generated text and associated citation information, providing traceability between the response and source documents. |
| `searchResult` | [SearchResultBlock](shapes-2.md#searchresultblock) | no |  | Search result to include in the message. |
| `toolAddition` | [ToolAdditionBlock](shapes-2.md#tooladditionblock) | no |  |  |
| `toolRemoval` | [ToolRemovalBlock](shapes-2.md#toolremovalblock) | no |  |  |

### ContentBlockDelta

- Kind: union
- A block of content in a streaming response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The content text. |
| `toolUse` | [ToolUseBlockDelta](shapes-2.md#tooluseblockdelta) | no |  | Information about a tool that the model is requesting to use. |
| `toolResult` | list<[ToolResultBlockDelta](shapes-2.md#toolresultblockdelta)> | no |  | An incremental update that contains the results from a tool call. |
| `reasoningContent` | [ReasoningContentBlockDelta](shapes-2.md#reasoningcontentblockdelta) | no | sensitive | Contains content regarding the reasoning that is carried out by the model. Reasoning refers to a Chain of Thought (CoT) that the model generates to enhance the accuracy of its final response. |
| `citation` | [CitationsDelta](shapes-2.md#citationsdelta) | no |  | Incremental citation information that is streamed as part of the response generation process. |
| `image` | [ImageBlockDelta](shapes-2.md#imageblockdelta) | no |  | A streaming delta event containing incremental image data. |

### ContentBlockDeltaEvent

- Kind: structure
- The content block delta event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `delta` | [ContentBlockDelta](shapes-2.md#contentblockdelta) | yes |  | The delta for a content block delta event. |
| `contentBlockIndex` | integer | yes | range 0.. | The block index for a content block delta event. |

### ContentBlockStart

- Kind: union
- Content block start information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUse` | [ToolUseBlockStart](shapes-2.md#tooluseblockstart) | no |  | Information about a tool that the model is requesting to use. |
| `toolResult` | [ToolResultBlockStart](shapes-2.md#toolresultblockstart) | no |  | The |
| `image` | [ImageBlockStart](shapes-1.md#imageblockstart) | no |  | The initial event indicating the start of a streaming image block. |

### ContentBlockStartEvent

- Kind: structure
- Content block start event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | [ContentBlockStart](shapes-2.md#contentblockstart) | yes |  | Start information about a content block start event. |
| `contentBlockIndex` | integer | yes | range 0.. | The index for a content block start event. |

### ConverseOutput

- Kind: union
- The output from a call to [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | [Message](shapes-2.md#message) | no |  | The message that the model generates. |

### ConverseStreamMetadataEvent

- Kind: structure
- A conversation stream metadata event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usage` | [TokenUsage](shapes-2.md#tokenusage) | yes |  | Usage information for the conversation stream event. |
| `metrics` | [ConverseStreamMetrics](shapes-1.md#conversestreammetrics) | yes |  | The metrics for the conversation stream metadata event. |
| `trace` | [ConverseStreamTrace](shapes-2.md#conversestreamtrace) | no |  | The trace object in the response from [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html) that contains information about the guardrail behavior. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | no |  | Model performance configuration metadata for the conversation stream event. |
| `serviceTier` | [ServiceTier](shapes-2.md#servicetier) | no |  | Specifies the processing tier configuration used for serving the request. |

### ConverseStreamOutput

- Kind: union
- The messages output stream

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messageStart` | [MessageStartEvent](shapes-1.md#messagestartevent) | no |  | Message start information. |
| `contentBlockStart` | [ContentBlockStartEvent](shapes-2.md#contentblockstartevent) | no |  | Start information for a content block. |
| `contentBlockDelta` | [ContentBlockDeltaEvent](shapes-2.md#contentblockdeltaevent) | no |  | The messages output content block delta. |
| `contentBlockStop` | [ContentBlockStopEvent](shapes-1.md#contentblockstopevent) | no |  | Stop information for a content block. |
| `messageStop` | [MessageStopEvent](shapes-2.md#messagestopevent) | no |  | Message stop information. |
| `metadata` | [ConverseStreamMetadataEvent](shapes-2.md#conversestreammetadataevent) | no |  | Metadata for the converse output stream. |
| `internalServerException` | [InternalServerException](shapes-1.md#internalserverexception) | no |  | An internal server error occurred. Retry your request. |
| `modelStreamErrorException` | [ModelStreamErrorException](shapes-1.md#modelstreamerrorexception) | no |  | A streaming error occurred. Retry your request. |
| `validationException` | [ValidationException](shapes-2.md#validationexception) | no |  | The input fails to satisfy the constraints specified by Amazon Bedrock. For troubleshooting this error, see [ValidationError](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-validation-error) in the Amazon Bedrock User Guide. |
| `throttlingException` | [ThrottlingException](shapes-2.md#throttlingexception) | no |  | Your request was denied due to exceeding the account quotas for Amazon Bedrock. For troubleshooting this error, see [ThrottlingException](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-throttling-exception) in the Amazon Bedrock User Guide. |
| `serviceUnavailableException` | [ServiceUnavailableException](shapes-2.md#serviceunavailableexception) | no |  | The service isn't currently available. For troubleshooting this error, see [ServiceUnavailable](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-service-unavailable) in the Amazon Bedrock User Guide |

### ConverseStreamTrace

- Kind: structure
- The trace object in a response from [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrail` | [GuardrailTraceAssessment](shapes-1.md#guardrailtraceassessment) | no |  | The guardrail trace object. |
| `promptRouter` | [PromptRouterTrace](shapes-2.md#promptroutertrace) | no |  | The request's prompt router. |

### ConverseTokensRequest

- Kind: structure
- The inputs from a `Converse` API request for token counting.<br>This structure mirrors the input format for the `Converse` operation, allowing you to count tokens for conversation-based inference requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-2.md#message)> | no |  | An array of messages to count tokens for. |
| `system` | list<[SystemContentBlock](shapes-2.md#systemcontentblock)> | no |  | The system content blocks to count tokens for. System content provides instructions or context to the model about how it should behave or respond. The token count will include any system content provided. |
| `toolConfig` | [ToolConfiguration](shapes-2.md#toolconfiguration) | no |  | The toolConfig of Converse input request to count tokens for. Configuration information for the tools that the model can use when generating a response. |
| `additionalModelRequestFields` | document | no |  | The additionalModelRequestFields of Converse input request to count tokens for. Use this field when you want to pass additional parameters that the model supports. |

### ConverseTrace

- Kind: structure
- The trace object in a response from [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrail` | [GuardrailTraceAssessment](shapes-1.md#guardrailtraceassessment) | no |  | The guardrail trace object. |
| `promptRouter` | [PromptRouterTrace](shapes-2.md#promptroutertrace) | no |  | The request's prompt router. |

### CountTokensInput

- Kind: union
- The input value for token counting. The value should be either an `InvokeModel` or `Converse` request body.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invokeModel` | [InvokeModelTokensRequest](shapes-1.md#invokemodeltokensrequest) | no |  | An `InvokeModel` request for which to count tokens. Use this field when you want to count tokens for a raw text input that would be sent to the `InvokeModel` operation. |
| `converse` | [ConverseTokensRequest](shapes-2.md#conversetokensrequest) | no |  | A `Converse` request for which to count tokens. Use this field when you want to count tokens for a conversation-based input that would be sent to the `Converse` operation. |

### DocumentBlock

- Kind: structure
- A document to include in a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [DocumentFormat](shapes-1.md#documentformat) | no | model default `"txt"` | The format of a document, or its extension. |
| `name` | string | yes | length 1..200 | A name for the document. The name can only contain the following characters:<br>- Alphanumeric characters<br>- Whitespace characters (no more than one in a row)<br>- Hyphens<br>- Parentheses<br>- Square brackets<br>Note:<br>This field is vulnerable to prompt injections, because the model might inadvertently interpret it as instructions. Therefore, we recommend that you specify a neutral name. |
| `source` | [DocumentSource](shapes-2.md#documentsource) | yes |  | Contains the content of the document. |
| `context` | string | no |  | Contextual information about how the document should be processed or interpreted by the model when generating citations. |
| `citations` | [CitationsConfig](shapes-1.md#citationsconfig) | no |  | Configuration settings that control how citations should be generated for this specific document. |

### DocumentSource

- Kind: union
- Contains the content of a document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | The raw bytes for the document. If you use an Amazon Web Services SDK, you don't need to encode the bytes in base64. |
| `s3Location` | [S3Location](shapes-2.md#s3location) | no |  | The location of a document object in an Amazon S3 bucket. To see which models support S3 uploads, see [Supported models and features for Converse](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-supported-models-features.html). |
| `text` | string | no |  | The text content of the document source. |
| `content` | list<[DocumentContentBlock](shapes-1.md#documentcontentblock)> | no |  | The structured content of the document source, which may include various content blocks such as text, images, or other document elements. |

### ImageBlock

- Kind: structure
- Image content for a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [ImageFormat](shapes-1.md#imageformat) | yes |  | The format of the image. |
| `source` | [ImageSource](shapes-2.md#imagesource) | yes | sensitive | The source for the image. |
| `error` | [ErrorBlock](shapes-1.md#errorblock) | no | sensitive | Error information if the image block could not be processed or contains invalid data. |

### ImageBlockDelta

- Kind: structure
- A streaming delta event that contains incremental image data during streaming responses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ImageSource](shapes-2.md#imagesource) | no | sensitive | The incremental image source data for this delta event. |
| `error` | [ErrorBlock](shapes-1.md#errorblock) | no | sensitive | Error information if this image delta could not be processed. |

### ImageSource

- Kind: union
- The source for an image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | The raw image bytes for the image. If you use an AWS SDK, you don't need to encode the image bytes in base64. |
| `s3Location` | [S3Location](shapes-2.md#s3location) | no |  | The location of an image object in an Amazon S3 bucket. To see which models support S3 uploads, see [Supported models and features for Converse](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-supported-models-features.html). |

### InvokeModelWithBidirectionalStreamOutput

- Kind: union
- Output from the bidirectional stream that was used for model invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunk` | [BidirectionalOutputPayloadPart](shapes-1.md#bidirectionaloutputpayloadpart) | no | sensitive | The speech chunk that was provided as output from the invocation step. |
| `internalServerException` | [InternalServerException](shapes-1.md#internalserverexception) | no |  | The request encountered an unknown internal error. |
| `modelStreamErrorException` | [ModelStreamErrorException](shapes-1.md#modelstreamerrorexception) | no |  | The request encountered an error with the model stream. |
| `validationException` | [ValidationException](shapes-2.md#validationexception) | no |  | The input fails to satisfy the constraints specified by an Amazon Web Services service. |
| `throttlingException` | [ThrottlingException](shapes-2.md#throttlingexception) | no |  | The request was denied due to request throttling. |
| `modelTimeoutException` | [ModelTimeoutException](shapes-2.md#modeltimeoutexception) | no |  | The connection was closed because a request was not received within the timeout period. |
| `serviceUnavailableException` | [ServiceUnavailableException](shapes-2.md#serviceunavailableexception) | no |  | The request has failed due to a temporary failure of the server. |

### Message

- Kind: structure
- A message input, or returned from, a call to [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) or [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [ConversationRole](shapes-1.md#conversationrole) | yes |  | The role that the message plays in the message. |
| `content` | list<[ContentBlock](shapes-2.md#contentblock)> | yes |  | The message content. Note the following restrictions:<br>- You can include up to 20 images. Each image's size, height, and width must be no more than 3.75 MB, 8000 px, and 8000 px, respectively.<br>- You can include up to five documents. Each document's size must be no more than 4.5 MB.<br>- If you include a `ContentBlock` with a `document` field in the array, you must also include a `ContentBlock` with a `text` field.<br>- You can only include images and documents if the `role` is `user`. |

### MessageStopEvent

- Kind: structure
- The stop event for a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stopReason` | [StopReason](shapes-2.md#stopreason) | yes |  | The reason why the model stopped generating output. |
| `additionalModelResponseFields` | document | no |  | The additional model response fields. |

### ModelTimeoutException

- Kind: structure (error, client, HTTP 408)
- The request took too long to process. Processing time exceeded the model timeout length.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### OutputConfig

- Kind: structure
- Output configuration for a model response in a call to [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) or [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textFormat` | [OutputFormat](shapes-2.md#outputformat) | no |  | Structured output parameters to control the model's text response. |
| `effort` | string | no | length ..16 | The effort level for the model to use when generating a response. Higher effort levels allow the model to spend more time reasoning before responding. Supported values are `low`, `medium`, `high`, `xhigh`, and `max`.<br>Note:<br>When extended thinking is disabled, the effort level is capped at `high`. Use effort `high` or below, or enable thinking to use higher effort levels. |

### OutputFormat

- Kind: structure
- Structured output parameters to control the model's response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [OutputFormatType](shapes-2.md#outputformattype) | yes |  | The type of structured output format. |
| `structure` | [OutputFormatStructure](shapes-2.md#outputformatstructure) | yes | sensitive | The structure that the model's output must adhere to. |

### OutputFormatStructure

- Kind: union
- The structure that the model's output must adhere to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jsonSchema` | [JsonSchemaDefinition](shapes-1.md#jsonschemadefinition) | no |  | A JSON schema structure that the model's output must adhere to. |

### OutputFormatType

- Kind: enum
- The type of structured output format. Available options are: json_schema.

| Value | Description |
|---|---|
| `json_schema` |  |

### PayloadPart

- Kind: structure
- Payload content included in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length ..1000000; sensitive | Base64-encoded bytes of payload data. |

### PerformanceConfigLatency

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `optimized` |  |

### PerformanceConfiguration

- Kind: structure
- Performance settings for a model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | no | model default `"standard"` | To use a latency-optimized version of the model, set to `optimized`. |

### PromptRouterTrace

- Kind: structure
- A prompt router trace.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invokedModelId` | string | no | pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}::foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2})\|(arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b):bedrock:(\|[0-9a-z-]{1,20}):(\|[0-9]{12}):inference-profile/[a-zA-Z0-9-:.]+)$` | The ID of the invoked model. |

### PromptVariableValues

- Kind: union
- Contains a map of variables in a prompt from Prompt management to an object containing the values to fill in for them when running model invocation. For more information, see [How Prompt management works](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-how.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text value that the variable maps to. |

### ReasoningContentBlock

- Kind: union
- Contains content regarding the reasoning that is carried out by the model with respect to the content in the content block. Reasoning refers to a Chain of Thought (CoT) that the model generates to enhance the accuracy of its final response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reasoningText` | [ReasoningTextBlock](shapes-2.md#reasoningtextblock) | no | sensitive | The reasoning that the model used to return the output. |
| `redactedContent` | blob | no |  | The content in the reasoning that was encrypted by the model provider for safety reasons. The encryption doesn't affect the quality of responses. |

### ReasoningContentBlockDelta

- Kind: union
- Contains content regarding the reasoning that is carried out by the model with respect to the content in the content block. Reasoning refers to a Chain of Thought (CoT) that the model generates to enhance the accuracy of its final response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The reasoning that the model used to return the output. |
| `redactedContent` | blob | no |  | The content in the reasoning that was encrypted by the model provider for safety reasons. The encryption doesn't affect the quality of responses. |
| `signature` | string | no |  | A token that verifies that the reasoning text was generated by the model. If you pass a reasoning block back to the API in a multi-turn conversation, include the text and its signature unmodified. |

### ReasoningTextBlock

- Kind: structure
- Contains the reasoning that the model used to return the output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The reasoning that the model used to return the output. |
| `signature` | string | no |  | A token that verifies that the reasoning text was generated by the model. If you pass a reasoning block back to the API in a multi-turn conversation, include the text and its signature unmodified. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource ARN was not found. For troubleshooting this error, see [ResourceNotFound](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-resource-not-found) in the Amazon Bedrock User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ResponseStream

- Kind: union
- Definition of content in the response stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunk` | [PayloadPart](shapes-2.md#payloadpart) | no | sensitive | Content included in the response. |
| `internalServerException` | [InternalServerException](shapes-1.md#internalserverexception) | no |  | An internal server error occurred. Retry your request. |
| `modelStreamErrorException` | [ModelStreamErrorException](shapes-1.md#modelstreamerrorexception) | no |  | An error occurred while streaming the response. Retry your request. |
| `validationException` | [ValidationException](shapes-2.md#validationexception) | no |  | Input validation failed. Check your request parameters and retry the request. |
| `throttlingException` | [ThrottlingException](shapes-2.md#throttlingexception) | no |  | Your request was throttled because of service-wide limitations. Resubmit your request later or in a different region. You can also purchase [Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-throughput.html) to increase the rate or number of tokens you can process. |
| `modelTimeoutException` | [ModelTimeoutException](shapes-2.md#modeltimeoutexception) | no |  | The request took too long to process. Processing time exceeded the model timeout length. |
| `serviceUnavailableException` | [ServiceUnavailableException](shapes-2.md#serviceunavailableexception) | no |  | The service isn't available. Try again later. |

### S3Location

- Kind: structure
- A storage location in an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | An object URI starting with `s3://`. |
| `bucketOwner` | string | no | pattern `^[0-9]{12}$` | If the bucket belongs to another AWS account, specify that account's ID. |

### SearchResultBlock

- Kind: structure
- A search result block that enables natural citations with proper source attribution for retrieved content.<br>Note:<br>This field is only supported by Anthropic Claude Opus 4.1, Opus 4, Sonnet 4.5, Sonnet 4, Sonnet 3.7, and 3.5 Haiku models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | string | yes |  | The source URL or identifier for the content. |
| `title` | string | yes |  | A descriptive title for the search result. |
| `content` | list<[SearchResultContentBlock](shapes-2.md#searchresultcontentblock)> | yes |  | An array of search result content block. |
| `citations` | [CitationsConfig](shapes-1.md#citationsconfig) | no |  | Configuration setting for citations |

### SearchResultContentBlock

- Kind: structure
- A block within a search result that contains the content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The actual text content |

### SearchResultLocation

- Kind: structure
- Specifies a search result location within the content array, providing positioning information for cited content using search result index and block positions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `searchResultIndex` | integer | no | range 0.. | The index of the search result content block where the cited content is found. |
| `start` | integer | no | range 0.. | The starting position in the content array where the cited content begins. |
| `end` | integer | no | range 0.. | The ending position in the content array where the cited content ends. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 400)
- Your request exceeds the service quota for your account. You can view your quotas at [Viewing service quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/gs-request-quota.html). You can resubmit your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ServiceTier

- Kind: structure
- Specifies the processing tier configuration used for serving the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ServiceTierType](shapes-2.md#servicetiertype) | yes |  | Specifies the processing tier type used for serving the request. |

### ServiceTierType

- Kind: enum

| Value | Description |
|---|---|
| `priority` |  |
| `default` |  |
| `flex` |  |
| `reserved` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service isn't currently available. For troubleshooting this error, see [ServiceUnavailable](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-service-unavailable) in the Amazon Bedrock User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### SortAsyncInvocationBy

- Kind: enum

| Value | Description |
|---|---|
| `SubmissionTime` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `Ascending` |  |
| `Descending` |  |

### SpecificToolChoice

- Kind: structure
- The model must request a specific tool. For example, `{"tool" : {"name" : "Your tool name"}}`. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide<br>Note:<br>This field is only supported by Anthropic Claude 3 models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the tool that the model must request. |

### StopReason

- Kind: enum

| Value | Description |
|---|---|
| `end_turn` |  |
| `tool_use` |  |
| `max_tokens` |  |
| `stop_sequence` |  |
| `guardrail_intervened` |  |
| `content_filtered` |  |
| `malformed_model_output` |  |
| `malformed_tool_use` |  |
| `model_context_window_exceeded` |  |

### SystemContentBlock

- Kind: union
- Contains configurations for instructions to provide the model for how to handle input. To learn more, see [Using the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-call.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1.. | A system prompt for the model. |
| `guardContent` | [GuardrailConverseContentBlock](shapes-1.md#guardrailconversecontentblock) | no |  | A content block to assess with the guardrail. Use with the [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) or [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html) API operations.<br>For more information, see Use a guardrail with the Converse API in the Amazon Bedrock User Guide. |
| `cachePoint` | [CachePointBlock](shapes-1.md#cachepointblock) | no |  | CachePoint to include in the system prompt. |

### SystemTool

- Kind: structure
- Specifies a system-defined tool for the model to use. System-defined tools are tools that are created and provided by the model provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the system-defined tool that you want to call. |

### Tag

- Kind: structure
- A tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | The tag's key. |
| `value` | string | yes | length 0..256; pattern `^[a-zA-Z0-9\s._:/=+@-]*$` | The tag's value. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Your request was denied due to exceeding the account quotas for Amazon Bedrock. For troubleshooting this error, see [ThrottlingException](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-throttling-exception) in the Amazon Bedrock User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### TokenUsage

- Kind: structure
- The tokens used in a message API inference call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputTokens` | integer | yes | range 0.. | The number of tokens sent in the request to the model. |
| `outputTokens` | integer | yes | range 0.. | The number of tokens that the model generated for the request. |
| `totalTokens` | integer | yes | range 0.. | The total of input tokens and tokens generated by the model. |
| `cacheReadInputTokens` | integer | no | range 0.. | The number of input tokens read from the cache for the request. |
| `cacheWriteInputTokens` | integer | no | range 0.. | The number of input tokens written to the cache for the request. |
| `cacheDetails` | list<[CacheDetail](shapes-1.md#cachedetail)> | no |  | Detailed breakdown of cache writes by TTL. Empty if no cache creation occurred. Sorted by TTL duration (1h before 5m). |

### Tool

- Kind: union
- Information about a tool that you can use with the Converse API. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolSpec` | [ToolSpecification](shapes-2.md#toolspecification) | no |  | The specfication for the tool. |
| `systemTool` | [SystemTool](shapes-2.md#systemtool) | no |  | Specifies the system-defined tool that you want use. |
| `cachePoint` | [CachePointBlock](shapes-1.md#cachepointblock) | no |  | CachePoint to include in the tool configuration. |

### ToolAdditionBlock

- Kind: structure
- A content block for adding a tool to the available tool set mid-conversation. Each block references a single tool via its `tool` field. Use within a `system` role message to make a tool available without re-sending the full tool configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tool` | [ToolReference](shapes-2.md#toolreference) | yes |  | A reference to the tool to add to the available tool set. |

### ToolChoice

- Kind: union
- Determines which tools the model should request in a call to `Converse` or `ConverseStream`. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `auto` | [AutoToolChoice](shapes-1.md#autotoolchoice) | no |  | (Default). The Model automatically decides if a tool should be called or whether to generate text instead. |
| `any` | [AnyToolChoice](shapes-1.md#anytoolchoice) | no |  | The model must request at least one tool (no text is generated). |
| `tool` | [SpecificToolChoice](shapes-2.md#specifictoolchoice) | no |  | The Model must request the specified tool. Only supported by Anthropic Claude 3 and Amazon Nova models. |

### ToolConfiguration

- Kind: structure
- Configuration information for the tools that you pass to a model. For more information, see [Tool use (function calling)](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tools` | list<[Tool](shapes-2.md#tool)> | yes | length 1.. | An array of tools that you want to pass to a model. |
| `toolChoice` | [ToolChoice](shapes-2.md#toolchoice) | no |  | If supported by model, forces the model to request a tool. |

### ToolInputSchema

- Kind: union
- The schema for the tool. The top level schema type must be `object`. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `json` | document | no |  | The JSON schema for the tool. For more information, see [JSON Schema Reference](https://json-schema.org/understanding-json-schema/reference). |

### ToolReference

- Kind: structure
- A reference to a tool in the tool configuration. Used with `ToolAdditionBlock` and `ToolRemovalBlock` to identify which tool to add or remove mid-conversation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no | length 1..64 | The type of tool reference. |
| `name` | string | no | length 1..128 | The name of the tool. Must match the name of a tool declared in the top-level tool configuration. |
| `serverName` | string | no | length 1..128 | The name of the MCP server that provides the tool. Required when referencing an MCP tool. |

### ToolRemovalBlock

- Kind: structure
- A content block for removing a tool from the available tool set mid-conversation. Each block references a single tool via its `tool` field. Use within a `system` role message to remove a tool without re-sending the full tool configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tool` | [ToolReference](shapes-2.md#toolreference) | yes |  | A reference to the tool to remove from the available tool set. |

### ToolResultBlock

- Kind: structure
- A tool result block that contains the results for a tool request that the model previously made. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.:-]+$` | The ID of the tool request that this is the result for. |
| `content` | list<[ToolResultContentBlock](shapes-2.md#toolresultcontentblock)> | yes |  | The content for tool result content block. |
| `status` | [ToolResultStatus](shapes-2.md#toolresultstatus) | no |  | The status for the tool result content block.<br>Note:<br>This field is only supported by Amazon Nova and Anthropic Claude 3 and 4 models. |
| `type` | string | no |  | The type for the tool result content block. |

### ToolResultBlockDelta

- Kind: union
- Contains incremental updates to tool results information during streaming responses. This allows clients to build up tool results data progressively as the response is generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The reasoning the model used to return the output. |
| `json` | document | no |  | The JSON schema for the tool result content block. see [JSON Schema Reference](https://json-schema.org/understanding-json-schema/reference). |

### ToolResultBlockStart

- Kind: structure
- The start of a tool result block. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.:-]+$` | The ID of the tool that was used to generate this tool result block. |
| `type` | string | no |  | The type for the tool that was used to generate this tool result block. |
| `status` | [ToolResultStatus](shapes-2.md#toolresultstatus) | no |  | The status of the tool result block. |

### ToolResultContentBlock

- Kind: union
- The tool result content block. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `json` | document | no |  | A tool result that is JSON format data. |
| `text` | string | no |  | A tool result that is text. |
| `image` | [ImageBlock](shapes-2.md#imageblock) | no |  | A tool result that is an image.<br>Note:<br>This field is only supported by Amazon Nova and Anthropic Claude 3 and 4 models. |
| `document` | [DocumentBlock](shapes-2.md#documentblock) | no |  | A tool result that is a document. |
| `video` | [VideoBlock](shapes-2.md#videoblock) | no |  | A tool result that is video. |
| `searchResult` | [SearchResultBlock](shapes-2.md#searchresultblock) | no |  | A tool result that is a search result. |

### ToolResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `success` |  |
| `error` |  |

### ToolSpecification

- Kind: structure
- The specification for the tool. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name for the tool. |
| `description` | string | no | length 1.. | The description for the tool. |
| `inputSchema` | [ToolInputSchema](shapes-2.md#toolinputschema) | yes |  | The input schema for the tool in JSON format. |
| `strict` | boolean | no |  | Flag to enable structured output enforcement on a tool usage response. |

### ToolUseBlock

- Kind: structure
- A tool use content block. Contains information about a tool that the model is requesting be run., The model uses the result from the tool to generate a response. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.:-]+$` | The ID for the tool request. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the tool that the model wants to use. |
| `input` | document | yes |  | The input to pass to the tool. |
| `type` | [ToolUseType](shapes-2.md#toolusetype) | no |  | The type for the tool request. |

### ToolUseBlockDelta

- Kind: structure
- The delta for a tool use block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `input` | string | yes |  | The input for a requested tool. |

### ToolUseBlockStart

- Kind: structure
- The start of a tool use block. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `toolUseId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_.:-]+$` | The ID for the tool request. |
| `name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The name of the tool that the model is requesting to use. |
| `type` | [ToolUseType](shapes-2.md#toolusetype) | no |  | The type for the tool request. |

### ToolUseType

- Kind: enum

| Value | Description |
|---|---|
| `server_tool_use` |  |

### Trace

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ENABLED_FULL` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by Amazon Bedrock. For troubleshooting this error, see [ValidationError](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-validation-error) in the Amazon Bedrock User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### VideoBlock

- Kind: structure
- A video block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [VideoFormat](shapes-2.md#videoformat) | yes |  | The block's format. |
| `source` | [VideoSource](shapes-2.md#videosource) | yes |  | The block's source. |

### VideoFormat

- Kind: enum

| Value | Description |
|---|---|
| `mkv` |  |
| `mov` |  |
| `mp4` |  |
| `webm` |  |
| `flv` |  |
| `mpeg` |  |
| `mpg` |  |
| `wmv` |  |
| `three_gp` |  |

### VideoSource

- Kind: union
- A video source. You can upload a smaller video as a base64-encoded string as long as the encoded file is less than 25MB. You can also transfer videos up to 1GB in size from an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | Video content encoded in base64. |
| `s3Location` | [S3Location](shapes-2.md#s3location) | no |  | The location of a video object in an Amazon S3 bucket. To see which models support S3 uploads, see [Supported models and features for Converse](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-supported-models-features.html). |

### WebLocation

- Kind: structure
- Provides the URL and domain information for the website that was cited when performing a web search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `url` | string | no |  | The URL that was cited when performing a web search. |
| `domain` | string | no |  | The domain that was cited when performing a web search. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
