---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json
---

# Amazon Bedrock Runtime data types (bedrock-runtime) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json#L893-L899 (shape `AnyToolChoice`, lines 893-899 of the model file, verbatim):

```json
    "com.amazonaws.bedrockruntime#AnyToolChoice": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The model must request at least one tool (no text is generated). For example, <code>{\"any\" : {}}</code>. For more information, see <a href=\"https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html\">Call a tool with the Converse API</a> in the Amazon Bedrock User Guide.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request is denied because you do not have sufficient permissions to perform the requested action. For troubleshooting this error, see [AccessDeniedException](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-access-denied) in the Amazon Bedrock User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### AnyToolChoice

- Kind: structure
- The model must request at least one tool (no text is generated). For example, `{"any" : {}}`. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide.

(no members)

### AppliedGuardrailDetails

- Kind: structure
- Details about the specific guardrail that was applied during this assessment, including its identifier, version, ARN, origin, and ownership information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailId` | string | no | length ..2048; pattern `^([a-z0-9]+)$` | The unique ID of the guardrail that was applied. |
| `guardrailVersion` | string | no | pattern `^(\|([1-9][0-9]{0,7})\|(DRAFT))$` | The version of the guardrail that was applied. |
| `guardrailArn` | string | no | length ..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+)$` | The ARN of the guardrail that was applied. |
| `guardrailOrigin` | list<[GuardrailOrigin](shapes-1.md#guardrailorigin)> | no |  | The origin of how the guardrail was applied. This can be either requested at the API level or enforced at the account or organization level as a default guardrail. |
| `guardrailOwnership` | [GuardrailOwnership](shapes-1.md#guardrailownership) | no |  | The ownership type of the guardrail, indicating whether it is owned by the requesting account or is a cross-account guardrail shared from another AWS account. |

### AsyncInvokeOutputDataConfig

- Kind: union
- Asynchronous invocation output data settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3OutputDataConfig` | [AsyncInvokeS3OutputDataConfig](shapes-1.md#asyncinvokes3outputdataconfig) | no |  | A storage location for the output data in an S3 bucket |

### AsyncInvokeS3OutputDataConfig

- Kind: structure
- Asynchronous invocation output data settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9](/.*)?$` | An object URI starting with `s3://`. |
| `kmsKeyId` | string | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:((key/[a-zA-Z0-9-]{36})\|(alias/[a-zA-Z0-9-_/]+))$` | A KMS encryption key ID. |
| `bucketOwner` | string | no | pattern `^[0-9]{12}$` | If the bucket belongs to another AWS account, specify that account's ID. |

### AsyncInvokeStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### AsyncInvokeSummary

- Kind: structure
- A summary of an asynchronous invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invocationArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:async-invoke/[a-z0-9]{12}$` | The invocation's ARN. |
| `modelArn` | string | yes | length 1..2048; pattern `^arn:[a-z0-9\-]+:bedrock:[a-z0-9\-]*:[0-9]*:(provisioned-model\|foundation-model)/.+$` | The invoked model's ARN. |
| `clientRequestToken` | string | no | length 1..256; pattern `^[!-~]*$` | The invocation's idempotency token. |
| `status` | [AsyncInvokeStatus](shapes-1.md#asyncinvokestatus) | no |  | The invocation's status. |
| `failureMessage` | string | no | length ..2048; sensitive | An error message. |
| `submitTime` | timestamp | yes |  | When the invocation was submitted. |
| `lastModifiedTime` | timestamp | no |  | When the invocation was last modified. |
| `endTime` | timestamp | no |  | When the invocation ended. |
| `outputDataConfig` | [AsyncInvokeOutputDataConfig](shapes-1.md#asyncinvokeoutputdataconfig) | yes |  | The invocation's output data settings. |

### AudioFormat

- Kind: enum

| Value | Description |
|---|---|
| `mp3` |  |
| `opus` |  |
| `wav` |  |
| `aac` |  |
| `flac` |  |
| `mp4` |  |
| `ogg` |  |
| `mkv` |  |
| `mka` |  |
| `x-aac` |  |
| `m4a` |  |
| `mpeg` |  |
| `mpga` |  |
| `pcm` |  |
| `webm` |  |

### AutoToolChoice

- Kind: structure
- The Model automatically decides if a tool should be called or whether to generate text instead. For example, `{"auto" : {}}`. For more information, see [Call a tool with the Converse API](https://docs.aws.amazon.com/bedrock/latest/userguide/tool-use.html) in the Amazon Bedrock User Guide

(no members)

### BidirectionalInputPayloadPart

- Kind: structure
- Payload content for the bidirectional input. The input is an audio stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length ..1000000; sensitive | The audio content for the bidirectional input. |

### BidirectionalOutputPayloadPart

- Kind: structure
- Output from the bidirectional stream. The output is speech and a text transcription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length ..1000000; sensitive | The speech output of the bidirectional stream. |

### CacheDetail

- Kind: structure
- Cache creation metrics for a specific TTL duration

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ttl` | [CacheTTL](shapes-1.md#cachettl) | yes |  | TTL duration for these cached tokens |
| `inputTokens` | integer | yes | range 0.. | Number of tokens written to cache with this TTL (cache creation tokens) |

### CachePointBlock

- Kind: structure
- Defines a section of content to be cached for reuse in subsequent API calls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CachePointType](shapes-1.md#cachepointtype) | yes |  | Specifies the type of cache point within the CachePointBlock. |
| `ttl` | [CacheTTL](shapes-1.md#cachettl) | no |  | Optional TTL duration for cache entries. When specified, enables extended TTL caching with the specified duration. When omitted, uses `type` value for caching behavior. |

### CachePointType

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |

### CacheTTL

- Kind: enum
- Time-to-live duration for ephemeral cache entries

| Value | Description |
|---|---|
| `5m` |  |
| `1h` |  |

### CitationGeneratedContent

- Kind: union
- Contains the generated text content that corresponds to or is supported by a citation from a source document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text content that was generated by the model and is supported by the associated citation. |

### CitationSourceContent

- Kind: union
- Contains the actual text content from a source document that is being cited or referenced in the model's response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text content from the source document that is being cited. |

### CitationSourceContentDelta

- Kind: structure
- Contains incremental updates to the source content text during streaming responses, allowing clients to build up the cited content progressively.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | An incremental update to the text content from the source document that is being cited. |

### CitationsConfig

- Kind: structure
- Configuration settings for enabling and controlling document citations in Converse API responses. When enabled, the model can include citation information that links generated content back to specific source documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Specifies whether citations from the selected document should be used in the model's response. When set to true, the model can generate citations that reference the source documents used to inform the response. |

### ConflictException

- Kind: structure (error, client, HTTP 400)
- Error occurred because of a conflict while performing an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ContentBlockStopEvent

- Kind: structure
- A content block stop event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentBlockIndex` | integer | yes | range 0.. | The index for a content block. |

### ConversationRole

- Kind: enum

| Value | Description |
|---|---|
| `user` |  |
| `assistant` |  |
| `system` |  |

### ConverseMetrics

- Kind: structure
- Metrics for a call to [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latencyMs` | long | yes |  | The latency of the call to `Converse`, in milliseconds. |

### ConverseStreamMetrics

- Kind: structure
- Metrics for the stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latencyMs` | long | yes |  | The latency for the streaming request, in milliseconds. |

### DocumentCharLocation

- Kind: structure
- Specifies a character-level location within a document, providing precise positioning information for cited content using start and end character indices.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentIndex` | integer | no | range 0.. | The index of the document within the array of documents provided in the request. |
| `start` | integer | no | range 0.. | The starting character position of the cited content within the document. |
| `end` | integer | no | range 0.. | The ending character position of the cited content within the document. |

### DocumentChunkLocation

- Kind: structure
- Specifies a chunk-level location within a document, providing positioning information for cited content using logical document segments or chunks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentIndex` | integer | no | range 0.. | The index of the document within the array of documents provided in the request. |
| `start` | integer | no | range 0.. | The starting chunk identifier or index of the cited content within the document. |
| `end` | integer | no | range 0.. | The ending chunk identifier or index of the cited content within the document. |

### DocumentContentBlock

- Kind: union
- Contains the actual content of a document that can be processed by the model and potentially cited in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The text content of the document. |

### DocumentFormat

- Kind: enum

| Value | Description |
|---|---|
| `pdf` |  |
| `csv` |  |
| `doc` |  |
| `docx` |  |
| `xls` |  |
| `xlsx` |  |
| `html` |  |
| `txt` |  |
| `md` |  |

### DocumentPageLocation

- Kind: structure
- Specifies a page-level location within a document, providing positioning information for cited content using page numbers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentIndex` | integer | no | range 0.. | The index of the document within the array of documents provided in the request. |
| `start` | integer | no | range 0.. | The starting page number of the cited content within the document. |
| `end` | integer | no | range 0.. | The ending page number of the cited content within the document. |

### ErrorBlock

- Kind: structure
- A block containing error information when content processing fails.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A human-readable error message describing what went wrong during content processing. |

### GuardrailAction

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `GUARDRAIL_INTERVENED` |  |

### GuardrailAssessment

- Kind: structure
- A behavior assessment of the guardrail policies used in a call to the Converse API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topicPolicy` | [GuardrailTopicPolicyAssessment](shapes-1.md#guardrailtopicpolicyassessment) | no |  | The topic policy. |
| `contentPolicy` | [GuardrailContentPolicyAssessment](shapes-1.md#guardrailcontentpolicyassessment) | no |  | The content policy. |
| `wordPolicy` | [GuardrailWordPolicyAssessment](shapes-1.md#guardrailwordpolicyassessment) | no |  | The word policy. |
| `sensitiveInformationPolicy` | [GuardrailSensitiveInformationPolicyAssessment](shapes-1.md#guardrailsensitiveinformationpolicyassessment) | no |  | The sensitive information policy. |
| `contextualGroundingPolicy` | [GuardrailContextualGroundingPolicyAssessment](shapes-1.md#guardrailcontextualgroundingpolicyassessment) | no |  | The contextual grounding policy used for the guardrail assessment. |
| `automatedReasoningPolicy` | [GuardrailAutomatedReasoningPolicyAssessment](shapes-1.md#guardrailautomatedreasoningpolicyassessment) | no |  | The automated reasoning policy assessment results, including logical validation findings for the input content. |
| `invocationMetrics` | [GuardrailInvocationMetrics](shapes-1.md#guardrailinvocationmetrics) | no |  | The invocation metrics for the guardrail assessment. |
| `appliedGuardrailDetails` | [AppliedGuardrailDetails](shapes-1.md#appliedguardraildetails) | no |  |  |

### GuardrailAutomatedReasoningFinding

- Kind: union
- Represents a logical validation result from automated reasoning policy evaluation. The finding indicates whether claims in the input are logically valid, invalid, satisfiable, impossible, or have other logical issues.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `valid` | [GuardrailAutomatedReasoningValidFinding](shapes-1.md#guardrailautomatedreasoningvalidfinding) | no |  | Contains the result when the automated reasoning evaluation determines that the claims in the input are logically valid and definitively true based on the provided premises and policy rules. |
| `invalid` | [GuardrailAutomatedReasoningInvalidFinding](shapes-1.md#guardrailautomatedreasoninginvalidfinding) | no |  | Contains the result when the automated reasoning evaluation determines that the claims in the input are logically invalid and contradict the established premises or policy rules. |
| `satisfiable` | [GuardrailAutomatedReasoningSatisfiableFinding](shapes-1.md#guardrailautomatedreasoningsatisfiablefinding) | no |  | Contains the result when the automated reasoning evaluation determines that the claims in the input could be either true or false depending on additional assumptions not provided in the input context. |
| `impossible` | [GuardrailAutomatedReasoningImpossibleFinding](shapes-1.md#guardrailautomatedreasoningimpossiblefinding) | no |  | Contains the result when the automated reasoning evaluation determines that no valid logical conclusions can be drawn due to contradictions in the premises or policy rules themselves. |
| `translationAmbiguous` | [GuardrailAutomatedReasoningTranslationAmbiguousFinding](shapes-1.md#guardrailautomatedreasoningtranslationambiguousfinding) | no |  | Contains the result when the automated reasoning evaluation detects that the input has multiple valid logical interpretations, requiring additional context or clarification to proceed with validation. |
| `tooComplex` | [GuardrailAutomatedReasoningTooComplexFinding](shapes-1.md#guardrailautomatedreasoningtoocomplexfinding) | no |  | Contains the result when the automated reasoning evaluation cannot process the input due to its complexity or volume exceeding the system's processing capacity for logical analysis. |
| `noTranslations` | [GuardrailAutomatedReasoningNoTranslationsFinding](shapes-1.md#guardrailautomatedreasoningnotranslationsfinding) | no |  | Contains the result when the automated reasoning evaluation cannot extract any relevant logical information from the input that can be validated against the policy rules. |

### GuardrailAutomatedReasoningImpossibleFinding

- Kind: structure
- Indicates that no valid claims can be made due to logical contradictions in the premises or rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [GuardrailAutomatedReasoningTranslation](shapes-1.md#guardrailautomatedreasoningtranslation) | no |  | The logical translation of the input that this finding evaluates. |
| `contradictingRules` | list<[GuardrailAutomatedReasoningRule](shapes-1.md#guardrailautomatedreasoningrule)> | no |  | The automated reasoning policy rules that contradict the claims and/or premises in the input. |
| `logicWarning` | [GuardrailAutomatedReasoningLogicWarning](shapes-1.md#guardrailautomatedreasoninglogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### GuardrailAutomatedReasoningInputTextReference

- Kind: structure
- References a portion of the original input text that corresponds to logical elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length ..1000; sensitive | The specific text from the original input that this reference points to. |

### GuardrailAutomatedReasoningInvalidFinding

- Kind: structure
- Indicates that the claims are logically false and contradictory to the established rules or premises.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [GuardrailAutomatedReasoningTranslation](shapes-1.md#guardrailautomatedreasoningtranslation) | no |  | The logical translation of the input that this finding invalidates. |
| `contradictingRules` | list<[GuardrailAutomatedReasoningRule](shapes-1.md#guardrailautomatedreasoningrule)> | no |  | The automated reasoning policy rules that contradict the claims in the input. |
| `logicWarning` | [GuardrailAutomatedReasoningLogicWarning](shapes-1.md#guardrailautomatedreasoninglogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### GuardrailAutomatedReasoningLogicWarning

- Kind: structure
- Identifies logical issues in the translated statements that exist independent of any policy rules, such as statements that are always true or always false.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailAutomatedReasoningLogicWarningType](shapes-1.md#guardrailautomatedreasoninglogicwarningtype) | no |  | The category of the detected logical issue, such as statements that are always true or always false. |
| `premises` | list<[GuardrailAutomatedReasoningStatement](shapes-1.md#guardrailautomatedreasoningstatement)> | no |  | The logical statements that serve as premises under which the claims are validated. |
| `claims` | list<[GuardrailAutomatedReasoningStatement](shapes-1.md#guardrailautomatedreasoningstatement)> | no |  | The logical statements that are validated while assuming the policy and premises. |

### GuardrailAutomatedReasoningLogicWarningType

- Kind: enum

| Value | Description |
|---|---|
| `ALWAYS_FALSE` |  |
| `ALWAYS_TRUE` |  |

### GuardrailAutomatedReasoningNoTranslationsFinding

- Kind: structure
- Indicates that no relevant logical information could be extracted from the input for validation.

(no members)

### GuardrailAutomatedReasoningPolicyAssessment

- Kind: structure
- Contains the results of automated reasoning policy evaluation, including logical findings about the validity of claims made in the input content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findings` | list<[GuardrailAutomatedReasoningFinding](shapes-1.md#guardrailautomatedreasoningfinding)> | no |  | List of logical validation results produced by evaluating the input content against automated reasoning policies. |

### GuardrailAutomatedReasoningRule

- Kind: structure
- References a specific automated reasoning policy rule that was applied during evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | length ..12; pattern `^[a-z0-9]{12}$` | The unique identifier of the automated reasoning rule. |
| `policyVersionArn` | string | no | length ..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The ARN of the automated reasoning policy version that contains this rule. |

### GuardrailAutomatedReasoningSatisfiableFinding

- Kind: structure
- Indicates that the claims could be either true or false depending on additional assumptions not provided in the input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [GuardrailAutomatedReasoningTranslation](shapes-1.md#guardrailautomatedreasoningtranslation) | no |  | The logical translation of the input that this finding evaluates. |
| `claimsTrueScenario` | [GuardrailAutomatedReasoningScenario](shapes-1.md#guardrailautomatedreasoningscenario) | no |  | An example scenario demonstrating how the claims could be logically true. |
| `claimsFalseScenario` | [GuardrailAutomatedReasoningScenario](shapes-1.md#guardrailautomatedreasoningscenario) | no |  | An example scenario demonstrating how the claims could be logically false. |
| `logicWarning` | [GuardrailAutomatedReasoningLogicWarning](shapes-1.md#guardrailautomatedreasoninglogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### GuardrailAutomatedReasoningScenario

- Kind: structure
- Represents a logical scenario where claims can be evaluated as true or false, containing specific logical assignments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statements` | list<[GuardrailAutomatedReasoningStatement](shapes-1.md#guardrailautomatedreasoningstatement)> | no |  | List of logical assignments and statements that define this scenario. |

### GuardrailAutomatedReasoningStatement

- Kind: structure
- A logical statement that includes both formal logic representation and natural language explanation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logic` | string | no | length ..1000; sensitive | The formal logical representation of the statement. |
| `naturalLanguage` | string | no | length ..1000; sensitive | The natural language explanation of the logical statement. |

### GuardrailAutomatedReasoningTooComplexFinding

- Kind: structure
- Indicates that the input exceeds the processing capacity due to the volume or complexity of the logical information.

(no members)

### GuardrailAutomatedReasoningTranslation

- Kind: structure
- Contains the logical translation of natural language input into formal logical statements, including premises, claims, and confidence scores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `premises` | list<[GuardrailAutomatedReasoningStatement](shapes-1.md#guardrailautomatedreasoningstatement)> | no |  | The logical statements that serve as the foundation or assumptions for the claims. |
| `claims` | list<[GuardrailAutomatedReasoningStatement](shapes-1.md#guardrailautomatedreasoningstatement)> | no |  | The logical statements that are being validated against the premises and policy rules. |
| `untranslatedPremises` | list<[GuardrailAutomatedReasoningInputTextReference](shapes-1.md#guardrailautomatedreasoninginputtextreference)> | no |  | References to portions of the original input text that correspond to the premises but could not be fully translated. |
| `untranslatedClaims` | list<[GuardrailAutomatedReasoningInputTextReference](shapes-1.md#guardrailautomatedreasoninginputtextreference)> | no |  | References to portions of the original input text that correspond to the claims but could not be fully translated. |
| `confidence` | double | no | range 0..1 | A confidence score between 0 and 1 indicating how certain the system is about the logical translation. |

### GuardrailAutomatedReasoningTranslationAmbiguousFinding

- Kind: structure
- Indicates that the input has multiple valid logical interpretations, requiring additional context or clarification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `options` | list<[GuardrailAutomatedReasoningTranslationOption](shapes-1.md#guardrailautomatedreasoningtranslationoption)> | no | length ..2 | Different logical interpretations that were detected during translation of the input. |
| `differenceScenarios` | list<[GuardrailAutomatedReasoningScenario](shapes-1.md#guardrailautomatedreasoningscenario)> | no | length ..2 | Scenarios showing how the different translation options differ in meaning. |

### GuardrailAutomatedReasoningTranslationOption

- Kind: structure
- Represents one possible logical interpretation of ambiguous input content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translations` | list<[GuardrailAutomatedReasoningTranslation](shapes-1.md#guardrailautomatedreasoningtranslation)> | no |  | Example translations that provide this possible interpretation of the input. |

### GuardrailAutomatedReasoningValidFinding

- Kind: structure
- Indicates that the claims are definitively true and logically implied by the premises, with no possible alternative interpretations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [GuardrailAutomatedReasoningTranslation](shapes-1.md#guardrailautomatedreasoningtranslation) | no |  | The logical translation of the input that this finding validates. |
| `claimsTrueScenario` | [GuardrailAutomatedReasoningScenario](shapes-1.md#guardrailautomatedreasoningscenario) | no |  | An example scenario demonstrating how the claims are logically true. |
| `supportingRules` | list<[GuardrailAutomatedReasoningRule](shapes-1.md#guardrailautomatedreasoningrule)> | no |  | The automated reasoning policy rules that support why this result is considered valid. |
| `logicWarning` | [GuardrailAutomatedReasoningLogicWarning](shapes-1.md#guardrailautomatedreasoninglogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### GuardrailChecksConfig

- Kind: structure
- The configuration for inline guardrail checks. Specify one or more check types to run against the messages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentFilter` | [GuardrailChecksContentFilterConfig](shapes-1.md#guardrailcheckscontentfilterconfig) | no |  | The content filter check configuration. |
| `promptAttack` | [GuardrailChecksPromptAttackConfig](shapes-1.md#guardrailcheckspromptattackconfig) | no |  | The prompt attack check configuration. |
| `sensitiveInformation` | [GuardrailChecksSensitiveInformationConfig](shapes-1.md#guardrailcheckssensitiveinformationconfig) | no |  | The sensitive information check configuration. |

### GuardrailChecksContentBlock

- Kind: union
- A content block within a message to evaluate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1..; sensitive | The text content to evaluate. |

### GuardrailChecksContentFilterCategory

- Kind: enum
- The category for content filter evaluation.

| Value | Description |
|---|---|
| `VIOLENCE` |  |
| `HATE` |  |
| `SEXUAL` |  |
| `MISCONDUCT` |  |
| `INSULTS` |  |

### GuardrailChecksContentFilterCategoryConfig

- Kind: structure
- The configuration for a single content filter category to evaluate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [GuardrailChecksContentFilterCategory](shapes-1.md#guardrailcheckscontentfiltercategory) | yes |  | The content filter category to evaluate. |

### GuardrailChecksContentFilterConfig

- Kind: structure
- The configuration for the content filter check, specifying which categories to evaluate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `categories` | list<[GuardrailChecksContentFilterCategoryConfig](shapes-1.md#guardrailcheckscontentfiltercategoryconfig)> | yes | length 1..5 | The content filter categories to evaluate. |

### GuardrailChecksContentFilterResult

- Kind: structure
- The content filter check results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `results` | list<[GuardrailChecksContentFilterResultEntry](shapes-1.md#guardrailcheckscontentfilterresultentry)> | yes |  | The per-category content filter results. |

### GuardrailChecksContentFilterResultEntry

- Kind: structure
- The evaluation result for a single content filter category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [GuardrailChecksContentFilterCategory](shapes-1.md#guardrailcheckscontentfiltercategory) | yes |  | The content filter category that was evaluated. |
| `severityScore` | double | yes | range 0.0..1.0 | The severity score for the category, ranging from 0.0 to 1.0. Higher values indicate greater severity. |

### GuardrailChecksContentFilterUsage

- Kind: structure
- The text unit usage for the content filter check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textUnits` | integer | yes |  | The number of text units consumed by the content filter check. |

### GuardrailChecksMessage

- Kind: structure
- A message to evaluate against guardrail checks, containing a role and content blocks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [GuardrailChecksRole](shapes-1.md#guardrailchecksrole) | yes |  | The role of the message sender. |
| `content` | list<[GuardrailChecksContentBlock](shapes-1.md#guardrailcheckscontentblock)> | yes | length 1.. | The content blocks for the message. |

### GuardrailChecksPromptAttackCategory

- Kind: enum
- The category for prompt attack evaluation.

| Value | Description |
|---|---|
| `JAILBREAK` |  |
| `PROMPT_INJECTION` |  |
| `PROMPT_LEAKAGE` |  |

### GuardrailChecksPromptAttackCategoryConfig

- Kind: structure
- The configuration for a single prompt attack category to evaluate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [GuardrailChecksPromptAttackCategory](shapes-1.md#guardrailcheckspromptattackcategory) | yes |  | The prompt attack category to evaluate. |

### GuardrailChecksPromptAttackConfig

- Kind: structure
- The configuration for the prompt attack check, specifying which categories to evaluate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `categories` | list<[GuardrailChecksPromptAttackCategoryConfig](shapes-1.md#guardrailcheckspromptattackcategoryconfig)> | yes | length 1..3 | The prompt attack categories to evaluate. |

### GuardrailChecksPromptAttackResult

- Kind: structure
- The prompt attack check results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `results` | list<[GuardrailChecksPromptAttackResultEntry](shapes-1.md#guardrailcheckspromptattackresultentry)> | yes |  | The per-category prompt attack results. |

### GuardrailChecksPromptAttackResultEntry

- Kind: structure
- The evaluation result for a single prompt attack category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `category` | [GuardrailChecksPromptAttackCategory](shapes-1.md#guardrailcheckspromptattackcategory) | yes |  | The prompt attack category that was evaluated. |
| `severityScore` | double | yes | range 0.0..1.0 | The severity score for the category, ranging from 0.0 to 1.0. Higher values indicate greater severity. |

### GuardrailChecksPromptAttackUsage

- Kind: structure
- The text unit usage for the prompt attack check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textUnits` | integer | yes |  | The number of text units consumed by the prompt attack check. |

### GuardrailChecksResults

- Kind: structure
- The results from the guardrail checks evaluation, organized by check type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentFilter` | [GuardrailChecksContentFilterResult](shapes-1.md#guardrailcheckscontentfilterresult) | no |  | The content filter check results. |
| `promptAttack` | [GuardrailChecksPromptAttackResult](shapes-1.md#guardrailcheckspromptattackresult) | no |  | The prompt attack check results. |
| `sensitiveInformation` | [GuardrailChecksSensitiveInformationResult](shapes-1.md#guardrailcheckssensitiveinformationresult) | no |  | The sensitive information check results. |

### GuardrailChecksRole

- Kind: enum
- The role of the message sender in the conversation.

| Value | Description |
|---|---|
| `user` |  |
| `assistant` |  |
| `system` |  |

### GuardrailChecksSensitiveInformationConfig

- Kind: structure
- The configuration for the sensitive information check, specifying which entity types to detect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entities` | list<[GuardrailChecksSensitiveInformationEntityConfig](shapes-1.md#guardrailcheckssensitiveinformationentityconfig)> | yes | length 1..31 | The sensitive information entity types to detect. |

### GuardrailChecksSensitiveInformationEntityConfig

- Kind: structure
- The configuration for a single sensitive information entity type to detect.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailChecksSensitiveInformationEntityType](shapes-1.md#guardrailcheckssensitiveinformationentitytype) | yes |  | The PII entity type to detect. |

### GuardrailChecksSensitiveInformationEntityType

- Kind: enum
- The type of personally identifiable information (PII) entity to detect.

| Value | Description |
|---|---|
| `ADDRESS` |  |
| `AGE` |  |
| `AWS_ACCESS_KEY` |  |
| `AWS_SECRET_KEY` |  |
| `CA_HEALTH_NUMBER` |  |
| `CA_SOCIAL_INSURANCE_NUMBER` |  |
| `CREDIT_DEBIT_CARD_CVV` |  |
| `CREDIT_DEBIT_CARD_EXPIRY` |  |
| `CREDIT_DEBIT_CARD_NUMBER` |  |
| `DRIVER_ID` |  |
| `EMAIL` |  |
| `INTERNATIONAL_BANK_ACCOUNT_NUMBER` |  |
| `IP_ADDRESS` |  |
| `LICENSE_PLATE` |  |
| `MAC_ADDRESS` |  |
| `NAME` |  |
| `PASSWORD` |  |
| `PHONE` |  |
| `PIN` |  |
| `SWIFT_CODE` |  |
| `UK_NATIONAL_HEALTH_SERVICE_NUMBER` |  |
| `UK_NATIONAL_INSURANCE_NUMBER` |  |
| `UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER` |  |
| `URL` |  |
| `USERNAME` |  |
| `US_BANK_ACCOUNT_NUMBER` |  |
| `US_BANK_ROUTING_NUMBER` |  |
| `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` |  |
| `US_PASSPORT_NUMBER` |  |
| `US_SOCIAL_SECURITY_NUMBER` |  |
| `VEHICLE_IDENTIFICATION_NUMBER` |  |

### GuardrailChecksSensitiveInformationResult

- Kind: structure
- The sensitive information check results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `results` | list<[GuardrailChecksSensitiveInformationResultEntry](shapes-1.md#guardrailcheckssensitiveinformationresultentry)> | yes |  | The detected sensitive information entities. |
| `truncated` | boolean | no |  | Specifies whether the results were truncated because the number of detected entities exceeded the maximum limit. |

### GuardrailChecksSensitiveInformationResultEntry

- Kind: structure
- The detection result for a single sensitive information entity found in the evaluated messages.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailChecksSensitiveInformationEntityType](shapes-1.md#guardrailcheckssensitiveinformationentitytype) | yes |  | The PII entity type that was detected. |
| `confidenceScore` | double | yes | range 0.0..1.0 | The confidence score for the detection, ranging from 0.0 to 1.0. Higher values indicate greater confidence. |
| `beginOffset` | integer | yes | range 0.. | The start character offset of the detected entity within the content block. |
| `endOffset` | integer | yes | range 0.. | The end character offset of the detected entity within the content block. |
| `messageIndex` | integer | yes | range 0.. | The zero-based index of the message in the input messages array where the entity was detected. |
| `contentIndex` | integer | yes | range 0.. | The zero-based index of the content block within the message where the entity was detected. |

### GuardrailChecksSensitiveInformationUsage

- Kind: structure
- The text unit usage for the sensitive information check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textUnits` | integer | yes |  | The number of text units consumed by the sensitive information check. |

### GuardrailChecksUsageResults

- Kind: structure
- The text unit usage for the guardrail checks evaluation, organized by check type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentFilter` | [GuardrailChecksContentFilterUsage](shapes-1.md#guardrailcheckscontentfilterusage) | no |  | The text unit usage for the content filter check. |
| `promptAttack` | [GuardrailChecksPromptAttackUsage](shapes-1.md#guardrailcheckspromptattackusage) | no |  | The text unit usage for the prompt attack check. |
| `sensitiveInformation` | [GuardrailChecksSensitiveInformationUsage](shapes-1.md#guardrailcheckssensitiveinformationusage) | no |  | The text unit usage for the sensitive information check. |

### GuardrailConfiguration

- Kind: structure
- Configuration information for a guardrail that you use with the [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailIdentifier` | string | no | length ..2048; pattern `^(\|([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$`; model default `""` | The identifier for the guardrail. |
| `guardrailVersion` | string | no | pattern `^(\|([1-9][0-9]{0,7})\|(DRAFT))$`; model default `""` | The version of the guardrail. |
| `trace` | [GuardrailTrace](shapes-1.md#guardrailtrace) | no | model default `"disabled"` | The trace behavior for the guardrail. |

### GuardrailContentBlock

- Kind: union
- The content block to be evaluated by the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | [GuardrailTextBlock](shapes-1.md#guardrailtextblock) | no |  | Text within content block to be evaluated by the guardrail. |
| `image` | [GuardrailImageBlock](shapes-1.md#guardrailimageblock) | no | sensitive | Image within guardrail content block to be evaluated by the guardrail. |

### GuardrailContentFilter

- Kind: structure
- The content filter for a guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailContentFilterType](shapes-1.md#guardrailcontentfiltertype) | yes |  | The guardrail type. |
| `confidence` | [GuardrailContentFilterConfidence](shapes-1.md#guardrailcontentfilterconfidence) | yes |  | The guardrail confidence. |
| `filterStrength` | [GuardrailContentFilterStrength](shapes-1.md#guardrailcontentfilterstrength) | no |  | The filter strength setting for the guardrail content filter. |
| `action` | [GuardrailContentPolicyAction](shapes-1.md#guardrailcontentpolicyaction) | yes |  | The guardrail action. |
| `detected` | boolean | no |  | Indicates whether content that breaches the guardrail configuration is detected. |

### GuardrailContentFilterConfidence

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### GuardrailContentFilterStrength

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |

### GuardrailContentFilterType

- Kind: enum

| Value | Description |
|---|---|
| `INSULTS` |  |
| `HATE` |  |
| `SEXUAL` |  |
| `VIOLENCE` |  |
| `MISCONDUCT` |  |
| `PROMPT_ATTACK` |  |

### GuardrailContentPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |
| `NONE` |  |

### GuardrailContentPolicyAssessment

- Kind: structure
- An assessment of a content policy for a guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[GuardrailContentFilter](shapes-1.md#guardrailcontentfilter)> | yes |  | The content policy filters. |

### GuardrailContentQualifier

- Kind: enum

| Value | Description |
|---|---|
| `grounding_source` |  |
| `query` |  |
| `guard_content` |  |

### GuardrailContentSource

- Kind: enum

| Value | Description |
|---|---|
| `INPUT` |  |
| `OUTPUT` |  |

### GuardrailContextualGroundingFilter

- Kind: structure
- The details for the guardrails contextual grounding filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GuardrailContextualGroundingFilterType](shapes-1.md#guardrailcontextualgroundingfiltertype) | yes |  | The contextual grounding filter type. |
| `threshold` | double | yes | range 0..1 | The threshold used by contextual grounding filter to determine whether the content is grounded or not. |
| `score` | double | yes | range 0..1 | The score generated by contextual grounding filter. |
| `action` | [GuardrailContextualGroundingPolicyAction](shapes-1.md#guardrailcontextualgroundingpolicyaction) | yes |  | The action performed by the guardrails contextual grounding filter. |
| `detected` | boolean | no |  | Indicates whether content that fails the contextual grounding evaluation (grounding or relevance score less than the corresponding threshold) was detected. |

### GuardrailContextualGroundingFilterType

- Kind: enum

| Value | Description |
|---|---|
| `GROUNDING` |  |
| `RELEVANCE` |  |

### GuardrailContextualGroundingPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |
| `NONE` |  |

### GuardrailContextualGroundingPolicyAssessment

- Kind: structure
- The policy assessment details for the guardrails contextual grounding filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[GuardrailContextualGroundingFilter](shapes-1.md#guardrailcontextualgroundingfilter)> | no |  | The filter details for the guardrails contextual grounding filter. |

### GuardrailConverseContentBlock

- Kind: union
- A content block for selective guarding with the [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) or [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html) API operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | [GuardrailConverseTextBlock](shapes-1.md#guardrailconversetextblock) | no |  | The text to guard. |
| `image` | [GuardrailConverseImageBlock](shapes-1.md#guardrailconverseimageblock) | no | sensitive | Image within converse content block to be evaluated by the guardrail. |

### GuardrailConverseContentQualifier

- Kind: enum

| Value | Description |
|---|---|
| `grounding_source` |  |
| `query` |  |
| `guard_content` |  |

### GuardrailConverseImageBlock

- Kind: structure
- An image block that contains images that you want to assess with a guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [GuardrailConverseImageFormat](shapes-1.md#guardrailconverseimageformat) | yes |  | The format details for the image type of the guardrail converse image block. |
| `source` | [GuardrailConverseImageSource](shapes-1.md#guardrailconverseimagesource) | yes | sensitive | The image source (image bytes) of the guardrail converse image block. |

### GuardrailConverseImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `png` |  |
| `jpeg` |  |

### GuardrailConverseImageSource

- Kind: union
- The image source (image bytes) of the guardrail converse image source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | The raw image bytes for the image. |

### GuardrailConverseTextBlock

- Kind: structure
- A text block that contains text that you want to assess with a guardrail. For more information, see [GuardrailConverseContentBlock](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_GuardrailConverseContentBlock.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The text that you want to guard. |
| `qualifiers` | list<[GuardrailConverseContentQualifier](shapes-1.md#guardrailconversecontentqualifier)> | no |  | The qualifier details for the guardrails contextual grounding filter. |

### GuardrailCoverage

- Kind: structure
- The action of the guardrail coverage details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `textCharacters` | [GuardrailTextCharactersCoverage](shapes-1.md#guardrailtextcharacterscoverage) | no |  | The text characters of the guardrail coverage details. |
| `images` | [GuardrailImageCoverage](shapes-1.md#guardrailimagecoverage) | no |  | The guardrail coverage for images (the number of images that guardrails guarded). |

### GuardrailCustomWord

- Kind: structure
- A custom word configured in a guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | string | yes |  | The match for the custom word. |
| `action` | [GuardrailWordPolicyAction](shapes-1.md#guardrailwordpolicyaction) | yes |  | The action for the custom word. |
| `detected` | boolean | no |  | Indicates whether custom word content that breaches the guardrail configuration is detected. |

### GuardrailImageBlock

- Kind: structure
- Contain an image which user wants guarded. This block is accepted by the guardrails independent API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [GuardrailImageFormat](shapes-1.md#guardrailimageformat) | yes |  | The format details for the file type of the image blocked by the guardrail. |
| `source` | [GuardrailImageSource](shapes-1.md#guardrailimagesource) | yes | sensitive | The image source (image bytes) details of the image blocked by the guardrail. |

### GuardrailImageCoverage

- Kind: structure
- The details of the guardrail image coverage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guarded` | integer | no |  | The count (integer) of images guardrails guarded. |
| `total` | integer | no |  | Represents the total number of images (integer) that were in the request (guarded and unguarded). |

### GuardrailImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `png` |  |
| `jpeg` |  |

### GuardrailImageSource

- Kind: union
- The image source (image bytes) of the guardrail image source. Object used in independent api.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytes` | blob | no | length 1.. | The bytes details of the guardrail image source. Object used in independent api. |

### GuardrailInvocationMetrics

- Kind: structure
- The invocation metrics for the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailProcessingLatency` | long | no |  | The processing latency details for the guardrail invocation metrics. |
| `usage` | [GuardrailUsage](shapes-1.md#guardrailusage) | no |  | The usage details for the guardrail invocation metrics. |
| `guardrailCoverage` | [GuardrailCoverage](shapes-1.md#guardrailcoverage) | no |  | The coverage details for the guardrail invocation metrics. |

### GuardrailManagedWord

- Kind: structure
- A managed word configured in a guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | string | yes |  | The match for the managed word. |
| `type` | [GuardrailManagedWordType](shapes-1.md#guardrailmanagedwordtype) | yes |  | The type for the managed word. |
| `action` | [GuardrailWordPolicyAction](shapes-1.md#guardrailwordpolicyaction) | yes |  | The action for the managed word. |
| `detected` | boolean | no |  | Indicates whether managed word content that breaches the guardrail configuration is detected. |

### GuardrailManagedWordType

- Kind: enum

| Value | Description |
|---|---|
| `PROFANITY` |  |

### GuardrailOrigin

- Kind: enum

| Value | Description |
|---|---|
| `REQUEST` |  |
| `ACCOUNT_ENFORCED` |  |
| `ORGANIZATION_ENFORCED` |  |

### GuardrailOutputContent

- Kind: structure
- The output content produced by the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no |  | The specific text for the output content produced by the guardrail. |

### GuardrailOutputScope

- Kind: enum

| Value | Description |
|---|---|
| `INTERVENTIONS` |  |
| `FULL` |  |

### GuardrailOwnership

- Kind: enum

| Value | Description |
|---|---|
| `SELF` |  |
| `CROSS_ACCOUNT` |  |

### GuardrailPiiEntityFilter

- Kind: structure
- A Personally Identifiable Information (PII) entity configured in a guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `match` | string | yes |  | The PII entity filter match. |
| `type` | [GuardrailPiiEntityType](shapes-1.md#guardrailpiientitytype) | yes |  | The PII entity filter type. |
| `action` | [GuardrailSensitiveInformationPolicyAction](shapes-1.md#guardrailsensitiveinformationpolicyaction) | yes |  | The PII entity filter action. |
| `detected` | boolean | no |  | Indicates whether personally identifiable information (PII) that breaches the guardrail configuration is detected. |

### GuardrailPiiEntityType

- Kind: enum

| Value | Description |
|---|---|
| `ADDRESS` |  |
| `AGE` |  |
| `AWS_ACCESS_KEY` |  |
| `AWS_SECRET_KEY` |  |
| `CA_HEALTH_NUMBER` |  |
| `CA_SOCIAL_INSURANCE_NUMBER` |  |
| `CREDIT_DEBIT_CARD_CVV` |  |
| `CREDIT_DEBIT_CARD_EXPIRY` |  |
| `CREDIT_DEBIT_CARD_NUMBER` |  |
| `DRIVER_ID` |  |
| `EMAIL` |  |
| `INTERNATIONAL_BANK_ACCOUNT_NUMBER` |  |
| `IP_ADDRESS` |  |
| `LICENSE_PLATE` |  |
| `MAC_ADDRESS` |  |
| `NAME` |  |
| `PASSWORD` |  |
| `PHONE` |  |
| `PIN` |  |
| `SWIFT_CODE` |  |
| `UK_NATIONAL_HEALTH_SERVICE_NUMBER` |  |
| `UK_NATIONAL_INSURANCE_NUMBER` |  |
| `UK_UNIQUE_TAXPAYER_REFERENCE_NUMBER` |  |
| `URL` |  |
| `USERNAME` |  |
| `US_BANK_ACCOUNT_NUMBER` |  |
| `US_BANK_ROUTING_NUMBER` |  |
| `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` |  |
| `US_PASSPORT_NUMBER` |  |
| `US_SOCIAL_SECURITY_NUMBER` |  |
| `VEHICLE_IDENTIFICATION_NUMBER` |  |

### GuardrailRegexFilter

- Kind: structure
- A Regex filter configured in a guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The regex filter name. |
| `match` | string | no |  | The regesx filter match. |
| `regex` | string | no |  | The regex query. |
| `action` | [GuardrailSensitiveInformationPolicyAction](shapes-1.md#guardrailsensitiveinformationpolicyaction) | yes |  | The region filter action. |
| `detected` | boolean | no |  | Indicates whether custom regex entities that breach the guardrail configuration are detected. |

### GuardrailSensitiveInformationPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `ANONYMIZED` |  |
| `BLOCKED` |  |
| `NONE` |  |

### GuardrailSensitiveInformationPolicyAssessment

- Kind: structure
- The assessment for a Personally Identifiable Information (PII) policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `piiEntities` | list<[GuardrailPiiEntityFilter](shapes-1.md#guardrailpiientityfilter)> | yes |  | The PII entities in the assessment. |
| `regexes` | list<[GuardrailRegexFilter](shapes-1.md#guardrailregexfilter)> | yes |  | The regex queries in the assessment. |

### GuardrailStreamConfiguration

- Kind: structure
- Configuration information for a guardrail that you use with the [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html) action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guardrailIdentifier` | string | no | length ..2048; pattern `^(\|([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$`; model default `""` | The identifier for the guardrail. |
| `guardrailVersion` | string | no | pattern `^(\|([1-9][0-9]{0,7})\|(DRAFT))$`; model default `""` | The version of the guardrail. |
| `trace` | [GuardrailTrace](shapes-1.md#guardrailtrace) | no | model default `"disabled"` | The trace behavior for the guardrail. |
| `streamProcessingMode` | [GuardrailStreamProcessingMode](shapes-1.md#guardrailstreamprocessingmode) | no | model default `"sync"` | The processing mode.<br>The processing mode. For more information, see Configure streaming response behavior in the Amazon Bedrock User Guide. |

### GuardrailStreamProcessingMode

- Kind: enum

| Value | Description |
|---|---|
| `sync` |  |
| `async` |  |

### GuardrailTextBlock

- Kind: structure
- The text block to be evaluated by the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes |  | The input text details to be evaluated by the guardrail. |
| `qualifiers` | list<[GuardrailContentQualifier](shapes-1.md#guardrailcontentqualifier)> | no |  | The qualifiers describing the text block. |

### GuardrailTextCharactersCoverage

- Kind: structure
- The guardrail coverage for the text characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `guarded` | integer | no |  | The text characters that were guarded by the guardrail coverage. |
| `total` | integer | no |  | The total text characters by the guardrail coverage. |

### GuardrailTopic

- Kind: structure
- Information about a topic guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name for the guardrail. |
| `type` | [GuardrailTopicType](shapes-1.md#guardrailtopictype) | yes |  | The type behavior that the guardrail should perform when the model detects the topic. |
| `action` | [GuardrailTopicPolicyAction](shapes-1.md#guardrailtopicpolicyaction) | yes |  | The action the guardrail should take when it intervenes on a topic. |
| `detected` | boolean | no |  | Indicates whether topic content that breaches the guardrail configuration is detected. |

### GuardrailTopicPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |
| `NONE` |  |

### GuardrailTopicPolicyAssessment

- Kind: structure
- A behavior assessment of a topic policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topics` | list<[GuardrailTopic](shapes-1.md#guardrailtopic)> | yes |  | The topics in the assessment. |

### GuardrailTopicType

- Kind: enum

| Value | Description |
|---|---|
| `DENY` |  |

### GuardrailTrace

- Kind: enum

| Value | Description |
|---|---|
| `enabled` |  |
| `disabled` |  |
| `enabled_full` |  |

### GuardrailTraceAssessment

- Kind: structure
- A Top level guardrail trace object. For more information, see [ConverseTrace](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseTrace.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelOutput` | list<string> | no |  | The output from the model. |
| `inputAssessment` | map<string, [GuardrailAssessment](shapes-1.md#guardrailassessment)> | no |  | The input assessment. |
| `outputAssessments` | map<string, list<[GuardrailAssessment](shapes-1.md#guardrailassessment)>> | no |  | the output assessments. |
| `actionReason` | string | no |  | Provides the reason for the action taken when harmful content is detected. |

### GuardrailUsage

- Kind: structure
- The details on the use of the guardrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `topicPolicyUnits` | integer | yes |  | The topic policy units processed by the guardrail. |
| `contentPolicyUnits` | integer | yes |  | The content policy units processed by the guardrail. |
| `wordPolicyUnits` | integer | yes |  | The word policy units processed by the guardrail. |
| `sensitiveInformationPolicyUnits` | integer | yes |  | The sensitive information policy units processed by the guardrail. |
| `sensitiveInformationPolicyFreeUnits` | integer | yes |  | The sensitive information policy free units processed by the guardrail. |
| `contextualGroundingPolicyUnits` | integer | yes |  | The contextual grounding policy units processed by the guardrail. |
| `contentPolicyImageUnits` | integer | no |  | The content policy image units processed by the guardrail. |
| `automatedReasoningPolicyUnits` | integer | no |  | The number of text units processed by the automated reasoning policy. |
| `automatedReasoningPolicies` | integer | no |  | The number of automated reasoning policies that were processed during the guardrail evaluation. |

### GuardrailWordPolicyAction

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |
| `NONE` |  |

### GuardrailWordPolicyAssessment

- Kind: structure
- The word policy assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customWords` | list<[GuardrailCustomWord](shapes-1.md#guardrailcustomword)> | yes |  | Custom words in the assessment. |
| `managedWordLists` | list<[GuardrailManagedWord](shapes-1.md#guardrailmanagedword)> | yes |  | Managed word lists in the assessment. |

### ImageBlockStart

- Kind: structure
- The initial event in a streaming image block that indicates the start of image content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `format` | [ImageFormat](shapes-1.md#imageformat) | yes |  | The format of the image data that will be streamed in subsequent delta events. |

### ImageFormat

- Kind: enum

| Value | Description |
|---|---|
| `png` |  |
| `jpeg` |  |
| `gif` |  |
| `webp` |  |

### InferenceConfiguration

- Kind: structure
- Base inference parameters to pass to a model in a call to [Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) or [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html). For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html).<br>If you need to pass additional parameters that the model supports, use the `additionalModelRequestFields` request field in the call to `Converse` or `ConverseStream`. For more information, see [Model parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTokens` | integer | no | range 1.. | The maximum number of tokens to allow in the generated response. The default value is the maximum allowed value for the model that you are using. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `temperature` | float | no | range 0..1 | The likelihood of the model selecting higher-probability options while generating a response. A lower value makes the model more likely to choose higher-probability options, while a higher value makes the model more likely to choose lower-probability options.<br>The default value is the default value for the model that you are using. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `topP` | float | no | range 0..1 | The percentage of most-likely candidates that the model considers for the next token. For example, if you choose a value of 0.8 for `topP`, the model selects from the top 80% of the probability distribution of tokens that could be next in the sequence.<br>The default value is the default value for the model that you are using. For more information, see [Inference parameters for foundation models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `stopSequences` | list<string> | no | length ..2500 | A list of stop sequences. A stop sequence is a sequence of characters that causes the model to stop generating the response. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. For troubleshooting this error, see [InternalFailure](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html#ts-internal-failure) in the Amazon Bedrock User Guide

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### InvokeModelTokensRequest

- Kind: structure
- The body of an `InvokeModel` API request for token counting. This structure mirrors the input format for the `InvokeModel` operation, allowing you to count tokens for raw text inference requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `body` | blob | yes | length ..25000000; sensitive | The request body to count tokens for, formatted according to the model's expected input format. To learn about the input format for different models, see [Model inference parameters and responses](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |

### InvokeModelWithBidirectionalStreamInput

- Kind: union
- Payload content, the speech chunk, for the bidirectional input of the invocation step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunk` | [BidirectionalInputPayloadPart](shapes-1.md#bidirectionalinputpayloadpart) | no | sensitive | The audio chunk that is used as input for the invocation step. |

### JsonSchemaDefinition

- Kind: structure
- JSON schema structured output format options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schema` | string | yes |  | The JSON schema to constrain the model's output. For more information, see [JSON Schema Reference](https://json-schema.org/understanding-json-schema/reference). |
| `name` | string | no |  | The name of the JSON schema. |
| `description` | string | no |  | A description of the JSON schema. |

### MessageStartEvent

- Kind: structure
- The start of a message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `role` | [ConversationRole](shapes-1.md#conversationrole) | yes |  | The role for the message. |

### ModelErrorException

- Kind: structure (error, client, HTTP 424)
- The request failed due to an error while processing the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |
| `originalStatusCode` | integer | no | range 100..599 | The original status code. |
| `resourceName` | string | no | pattern `^[\s\S]*$` | The resource name. |

### ModelNotReadyException

- Kind: structure (error, client, HTTP 429)
- The model specified in the request is not ready to serve inference requests. The AWS SDK will automatically retry the operation up to 5 times. For information about configuring automatic retries, see [Retry behavior](https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html) in the AWS SDKs and Tools reference guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### ModelStreamErrorException

- Kind: structure (error, client, HTTP 424)
- An error occurred while streaming the response. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |
| `originalStatusCode` | integer | no | range 100..599 | The original status code. |
| `originalMessage` | string | no | pattern `^[\s\S]*$` | The original message. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
