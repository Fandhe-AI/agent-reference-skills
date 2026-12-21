---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json
---

# Amazon Bedrock Runtime operations (bedrock-runtime)

## Signature / Usage

Operations of `bedrock-runtime` (sdkId `Bedrock Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ApplyGuardrail`, built from the `smithy.api#http` trait; no values or body.

```http
POST /guardrail/{guardrailIdentifier}/version/{guardrailVersion}/apply HTTP/1.1
```

## Options / Props

### `ApplyGuardrail`

- The action to apply a guardrail.<br>For troubleshooting some of the common errors you might encounter when using the `ApplyGuardrail` API, see [Troubleshooting Amazon Bedrock API Error Codes](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html) in the Amazon Bedrock User Guide
- HTTP: `POST /guardrail/{guardrailIdentifier}/version/{guardrailVersion}/apply` (success 200)
- CLI: `aws bedrock-runtime apply-guardrail`
- boto3: `apply_guardrail` (client `bedrock-runtime`)
- IAM actions: `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeAutomatedReasoningPolicy`

Request (`ApplyGuardrailRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `guardrailIdentifier` | string | uri | yes | length ..2048; pattern `^(\|([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The guardrail identifier used in the request to apply the guardrail. |
| `guardrailVersion` | string | uri | yes | pattern `^(\|([1-9][0-9]{0,7})\|(DRAFT))$` | The guardrail version used in the request to apply the guardrail. |
| `source` | [GuardrailContentSource](shapes-1.md#guardrailcontentsource) | body | yes |  | The source of data used in the request to apply the guardrail. |
| `content` | list<[GuardrailContentBlock](shapes-1.md#guardrailcontentblock)> | body | yes |  | The content details used in the request to apply the guardrail. |
| `outputScope` | [GuardrailOutputScope](shapes-1.md#guardrailoutputscope) | body | no |  | Specifies the scope of the output that you get in the response. Set to `FULL` to return the entire output, including any detected and non-detected entries in the response for enhanced debugging.<br>Note that the full output scope doesn't apply to word filters or regex in sensitive information filters. It does apply to all other filtering policies, including sensitive information with filters that can detect personally identifiable information (PII). |

Response (`ApplyGuardrailResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `usage` | [GuardrailUsage](shapes-1.md#guardrailusage) | body |  | The usage details in the response from the guardrail. |
| `action` | [GuardrailAction](shapes-1.md#guardrailaction) | body |  | The action taken in the response from the guardrail. |
| `actionReason` | string | body |  | The reason for the action taken when harmful content is detected. |
| `outputs` | list<[GuardrailOutputContent](shapes-1.md#guardrailoutputcontent)> | body |  | The output details in the response from the guardrail. |
| `assessments` | list<[GuardrailAssessment](shapes-1.md#guardrailassessment)> | body |  | The assessment details in the response from the guardrail. |
| `guardrailCoverage` | [GuardrailCoverage](shapes-1.md#guardrailcoverage) | body |  | The guardrail coverage details in the apply guardrail response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `Converse`

- Sends messages to the specified Amazon Bedrock model. `Converse` provides a consistent interface that works with all models that support messages. This allows you to write code once and use it with different models. If a model has unique inference parameters, you can also pass those unique parameters to the model.<br>Data retention for this request depends on the applicable account or project configuration and the model's data retention policy.<br>You can submit a prompt by including it in the `messages` field, specifying the `modelId` of a foundation model or inference profile to run inference on it, and including any other fields that are relevant to your use case.<br>You can also submit a prompt from Prompt management by specifying the ARN of the prompt version and including a map of variables to values in the `promptVariables` field. You can append more messages to the prompt by using the `messages` field. If you use a prompt from Prompt management, you can't include the following fields in the request: `additionalModelRequestFields`, `inferenceConfig`, `system`, or `toolConfig`. Instead, these fields must be defined through Prompt management. For more information, see [Use a prompt from Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-use.html).<br>For information about the Converse API, see Use the Converse API in the Amazon Bedrock User Guide. To use a guardrail, see Use a guardrail with the Converse API in the Amazon Bedrock User Guide. To use a tool with a model, see Tool use (Function calling) in the Amazon Bedrock User Guide<br>For example code, see Converse API examples in the Amazon Bedrock User Guide.<br>This operation requires permission for the `bedrock:InvokeModel` action on both the inference target and the project. If you omit `projectIdentifier` or specify `default`, this includes permission on the default project for your account.<br>Important:<br>To deny all inference access to resources that you specify in the modelId field, you need to deny access to the `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` actions. Doing this also denies access to the resource through the base inference actions ([InvokeModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InvokeModel.html) and [InvokeModelWithResponseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InvokeModelWithResponseStream.html)). For more information see [Deny access for inference on specific models](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html#security_iam_id-based-policy-examples-deny-inference).<br>For troubleshooting some of the common errors you might encounter when using the `Converse` API, see [Troubleshooting Amazon Bedrock API Error Codes](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html) in the Amazon Bedrock User Guide
- HTTP: `POST /model/{modelId}/converse` (success 200)
- CLI: `aws bedrock-runtime converse`
- boto3: `converse` (client `bedrock-runtime`)
- IAM actions: `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:InvokeTool`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `bedrock:InvokeModelWithResponseStream`

Request (`ConverseRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:imported-model/[a-z0-9]{12})\|([0-9]{12}:provisioned-model/[a-z0-9]{12})\|([0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|(([0-9a-zA-Z][_-]?)+)\|([a-zA-Z0-9-:.]+)\|(^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?))$\|(^arn:aws:sagemaker:[a-z0-9-]+:[0-9]{12}:endpoint/[a-zA-Z0-9-]+$)\|(^arn:aws(-[^:]+)?:bedrock:([0-9a-z-]{1,20}):([0-9]{12}):(default-)?prompt-router/[a-zA-Z0-9-:.]+$)$` | Specifies the model or throughput with which to run inference, or the prompt resource to use in inference. The value depends on the resource that you use:<br>- If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see [Amazon Bedrock base model IDs (on-demand throughput)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns) in the Amazon Bedrock User Guide.<br>- If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see [Supported Regions and models for cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html) in the Amazon Bedrock User Guide.<br>- If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see [Run inference using a Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html) in the Amazon Bedrock User Guide.<br>- If you use a custom model, first purchase Provisioned Throughput for it. Then specify the ARN of the resulting provisioned model. For more information, see [Use a custom model in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html) in the Amazon Bedrock User Guide.<br>- To include a prompt that was defined in [Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html), specify the ARN of the prompt version to use.<br>The Converse API doesn't support [imported models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html). |
| `messages` | list<[Message](shapes-2.md#message)> | body | no |  | The messages that you want to send to the model. |
| `system` | list<[SystemContentBlock](shapes-2.md#systemcontentblock)> | body | no |  | A prompt that provides instructions or context to the model about the task it should perform, or the persona it should adopt during the conversation. |
| `inferenceConfig` | [InferenceConfiguration](shapes-1.md#inferenceconfiguration) | body | no |  | Inference parameters to pass to the model. `Converse` and `ConverseStream` support a base set of inference parameters. If you need to pass additional parameters that the model supports, use the `additionalModelRequestFields` request field. |
| `toolConfig` | [ToolConfiguration](shapes-2.md#toolconfiguration) | body | no |  | Configuration information for the tools that the model can use when generating a response.<br>For information about models that support tool use, see [Supported models and model features](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html#conversation-inference-supported-models-features). |
| `guardrailConfig` | [GuardrailConfiguration](shapes-1.md#guardrailconfiguration) | body | no |  | Configuration information for a guardrail that you want to use in the request. If you include `guardContent` blocks in the `content` field in the `messages` field, the guardrail operates only on those messages. If you include no `guardContent` blocks, the guardrail operates on all messages in the request body and in any included prompt resource. |
| `projectIdentifier` | string | body | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b\|-iso-f\|-eusc):bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of the project to use for this invocation. The project must be active and belong to your AWS account and the AWS Region to which you send the request. Specify `default` or omit this field to use the default project for your account.<br>For a non-default project, the inference target must resolve to a foundation model or system-defined inference profile. Application inference profiles don't support non-default projects. |
| `additionalModelRequestFields` | document | body | no |  | Additional inference parameters that the model supports, beyond the base set of inference parameters that `Converse` and `ConverseStream` support in the `inferenceConfig` field. For more information, see [Model parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `promptVariables` | map<string, [PromptVariableValues](shapes-2.md#promptvariablevalues)> | body | no | sensitive | Contains a map of variables in a prompt from Prompt management to objects containing the values to fill in for them when running model invocation. This field is ignored if you don't specify a prompt resource in the `modelId` field. |
| `additionalModelResponseFieldPaths` | list<string> | body | no | length ..10 | Additional model parameters field paths to return in the response. `Converse` and `ConverseStream` return the requested fields as a JSON Pointer object in the `additionalModelResponseFields` field. The following is example JSON for `additionalModelResponseFieldPaths`.<br>`[ "/stop_sequence" ]`<br>For information about the JSON Pointer syntax, see the [Internet Engineering Task Force (IETF)](https://datatracker.ietf.org/doc/html/rfc6901) documentation.<br>`Converse` and `ConverseStream` reject an empty JSON Pointer or incorrectly structured JSON Pointer with a `400` error code. if the JSON Pointer is valid, but the requested field is not in the model response, it is ignored by `Converse`. |
| `requestMetadata` | map<string, string> | body | no | length 1..16; sensitive | Key-value pairs that you can use to filter invocation logs. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | body | no |  | Model performance settings for the request. |
| `serviceTier` | [ServiceTier](shapes-2.md#servicetier) | body | no |  | Specifies the processing tier configuration used for serving the request. |
| `outputConfig` | [OutputConfig](shapes-2.md#outputconfig) | body | no |  | Output configuration for a model response. |

Response (`ConverseResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `output` | [ConverseOutput](shapes-2.md#converseoutput) | body |  | The result from the call to `Converse`. |
| `stopReason` | [StopReason](shapes-2.md#stopreason) | body |  | The reason why the model stopped generating output. |
| `usage` | [TokenUsage](shapes-2.md#tokenusage) | body |  | The total number of tokens used in the call to `Converse`. The total includes the tokens input to the model and the tokens generated by the model. |
| `metrics` | [ConverseMetrics](shapes-1.md#conversemetrics) | body |  | Metrics for the call to `Converse`. |
| `additionalModelResponseFields` | document | body |  | Additional fields in the response that are unique to the model. |
| `trace` | [ConverseTrace](shapes-2.md#conversetrace) | body |  | A trace object that contains information about the Guardrail behavior. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | body |  | Model performance settings for the request. |
| `serviceTier` | [ServiceTier](shapes-2.md#servicetier) | body |  | Specifies the processing tier configuration used for serving the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ModelErrorException`](shapes-1.md#modelerrorexception), [`ModelNotReadyException`](shapes-1.md#modelnotreadyexception), [`ModelTimeoutException`](shapes-2.md#modeltimeoutexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ConverseStream`

- Sends messages to the specified Amazon Bedrock model and returns the response in a stream. `ConverseStream` provides a consistent API that works with all Amazon Bedrock models that support messages. This allows you to write code once and use it with different models. Should a model have unique inference parameters, you can also pass those unique parameters to the model.<br>To find out if a model supports streaming, call [GetFoundationModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetFoundationModel.html) and check the `responseStreamingSupported` field in the response.<br>Note:<br>The CLI doesn't support streaming operations in Amazon Bedrock, including `ConverseStream`.<br>Data retention for this request depends on the applicable account or project configuration and the model's data retention policy.<br>You can submit a prompt by including it in the `messages` field, specifying the `modelId` of a foundation model or inference profile to run inference on it, and including any other fields that are relevant to your use case.<br>You can also submit a prompt from Prompt management by specifying the ARN of the prompt version and including a map of variables to values in the `promptVariables` field. You can append more messages to the prompt by using the `messages` field. If you use a prompt from Prompt management, you can't include the following fields in the request: `additionalModelRequestFields`, `inferenceConfig`, `system`, or `toolConfig`. Instead, these fields must be defined through Prompt management. For more information, see [Use a prompt from Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management-use.html).<br>For information about the Converse API, see Use the Converse API in the Amazon Bedrock User Guide. To use a guardrail, see Use a guardrail with the Converse API in the Amazon Bedrock User Guide. To use a tool with a model, see Tool use (Function calling) in the Amazon Bedrock User Guide<br>For example code, see Conversation streaming example in the Amazon Bedrock User Guide.<br>This operation requires permission for the `bedrock:InvokeModelWithResponseStream` action on both the inference target and the project. If you omit `projectIdentifier` or specify `default`, this includes permission on the default project for your account.<br>Important:<br>To deny all inference access to resources that you specify in the modelId field, you need to deny access to the `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` actions. Doing this also denies access to the resource through the base inference actions ([InvokeModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InvokeModel.html) and [InvokeModelWithResponseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_InvokeModelWithResponseStream.html)). For more information see [Deny access for inference on specific models](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html#security_iam_id-based-policy-examples-deny-inference).<br>For troubleshooting some of the common errors you might encounter when using the `ConverseStream` API, see [Troubleshooting Amazon Bedrock API Error Codes](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html) in the Amazon Bedrock User Guide
- HTTP: `POST /model/{modelId}/converse-stream` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `converse_stream` (client `bedrock-runtime`)
- IAM actions: `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModelWithResponseStream`, `bedrock:InvokeTool`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `bedrock:InvokeModel`

Request (`ConverseStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:imported-model/[a-z0-9]{12})\|([0-9]{12}:provisioned-model/[a-z0-9]{12})\|([0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|(([0-9a-zA-Z][_-]?)+)\|([a-zA-Z0-9-:.]+)\|(^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?))$\|(^arn:aws:sagemaker:[a-z0-9-]+:[0-9]{12}:endpoint/[a-zA-Z0-9-]+$)\|(^arn:aws(-[^:]+)?:bedrock:([0-9a-z-]{1,20}):([0-9]{12}):(default-)?prompt-router/[a-zA-Z0-9-:.]+$)$` | Specifies the model or throughput with which to run inference, or the prompt resource to use in inference. The value depends on the resource that you use:<br>- If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see [Amazon Bedrock base model IDs (on-demand throughput)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns) in the Amazon Bedrock User Guide.<br>- If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see [Supported Regions and models for cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html) in the Amazon Bedrock User Guide.<br>- If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see [Run inference using a Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html) in the Amazon Bedrock User Guide.<br>- If you use a custom model, first purchase Provisioned Throughput for it. Then specify the ARN of the resulting provisioned model. For more information, see [Use a custom model in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html) in the Amazon Bedrock User Guide.<br>- To include a prompt that was defined in [Prompt management](https://docs.aws.amazon.com/bedrock/latest/userguide/prompt-management.html), specify the ARN of the prompt version to use.<br>The Converse API doesn't support [imported models](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html). |
| `messages` | list<[Message](shapes-2.md#message)> | body | no |  | The messages that you want to send to the model. |
| `system` | list<[SystemContentBlock](shapes-2.md#systemcontentblock)> | body | no |  | A prompt that provides instructions or context to the model about the task it should perform, or the persona it should adopt during the conversation. |
| `inferenceConfig` | [InferenceConfiguration](shapes-1.md#inferenceconfiguration) | body | no |  | Inference parameters to pass to the model. `Converse` and `ConverseStream` support a base set of inference parameters. If you need to pass additional parameters that the model supports, use the `additionalModelRequestFields` request field. |
| `toolConfig` | [ToolConfiguration](shapes-2.md#toolconfiguration) | body | no |  | Configuration information for the tools that the model can use when generating a response.<br>For information about models that support streaming tool use, see [Supported models and model features](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference.html#conversation-inference-supported-models-features). |
| `guardrailConfig` | [GuardrailStreamConfiguration](shapes-1.md#guardrailstreamconfiguration) | body | no |  | Configuration information for a guardrail that you want to use in the request. If you include `guardContent` blocks in the `content` field in the `messages` field, the guardrail operates only on those messages. If you include no `guardContent` blocks, the guardrail operates on all messages in the request body and in any included prompt resource. |
| `projectIdentifier` | string | body | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b\|-iso-f\|-eusc):bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of the project to use for this invocation. The project must be active and belong to your AWS account and the AWS Region to which you send the request. Specify `default` or omit this field to use the default project for your account.<br>For a non-default project, the inference target must resolve to a foundation model or system-defined inference profile. Application inference profiles don't support non-default projects. |
| `additionalModelRequestFields` | document | body | no |  | Additional inference parameters that the model supports, beyond the base set of inference parameters that `Converse` and `ConverseStream` support in the `inferenceConfig` field. For more information, see [Model parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `promptVariables` | map<string, [PromptVariableValues](shapes-2.md#promptvariablevalues)> | body | no | sensitive | Contains a map of variables in a prompt from Prompt management to objects containing the values to fill in for them when running model invocation. This field is ignored if you don't specify a prompt resource in the `modelId` field. |
| `additionalModelResponseFieldPaths` | list<string> | body | no | length ..10 | Additional model parameters field paths to return in the response. `Converse` and `ConverseStream` return the requested fields as a JSON Pointer object in the `additionalModelResponseFields` field. The following is example JSON for `additionalModelResponseFieldPaths`.<br>`[ "/stop_sequence" ]`<br>For information about the JSON Pointer syntax, see the [Internet Engineering Task Force (IETF)](https://datatracker.ietf.org/doc/html/rfc6901) documentation.<br>`Converse` and `ConverseStream` reject an empty JSON Pointer or incorrectly structured JSON Pointer with a `400` error code. if the JSON Pointer is valid, but the requested field is not in the model response, it is ignored by `Converse`. |
| `requestMetadata` | map<string, string> | body | no | length 1..16; sensitive | Key-value pairs that you can use to filter invocation logs. |
| `performanceConfig` | [PerformanceConfiguration](shapes-2.md#performanceconfiguration) | body | no |  | Model performance settings for the request. |
| `serviceTier` | [ServiceTier](shapes-2.md#servicetier) | body | no |  | Specifies the processing tier configuration used for serving the request. |
| `outputConfig` | [OutputConfig](shapes-2.md#outputconfig) | body | no |  | Output configuration for a model response. |

Response (`ConverseStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `stream` | [ConverseStreamOutput](shapes-2.md#conversestreamoutput) | payload |  | The output stream that the model generated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ModelErrorException`](shapes-1.md#modelerrorexception), [`ModelNotReadyException`](shapes-1.md#modelnotreadyexception), [`ModelTimeoutException`](shapes-2.md#modeltimeoutexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `CountTokens`

- Returns the token count for a given inference request. This operation helps you estimate token usage before sending requests to foundation models by returning the token count that would be used if the same input were sent to the model in an inference request.<br>Token counting is model-specific because different models use different tokenization strategies. The token count returned by this operation will match the token count that would be charged if the same input were sent to the model in an `InvokeModel` or `Converse` request.<br>You can use this operation to:<br>- Estimate costs before sending inference requests.<br>- Optimize prompts to fit within token limits.<br>- Plan for token usage in your applications.<br>This operation accepts the same input formats as `InvokeModel` and `Converse`, allowing you to count tokens for both raw text inputs and structured conversation formats.<br>The following operations are related to `CountTokens`:<br>- [InvokeModel](https://docs.aws.amazon.com/bedrock/latest/API/API_runtime_InvokeModel.html) - Sends inference requests to foundation models<br>- [Converse](https://docs.aws.amazon.com/bedrock/latest/API/API_runtime_Converse.html) - Sends conversation-based inference requests to foundation models
- HTTP: `POST /model/{modelId}/count-tokens` (success 200)
- CLI: `aws bedrock-runtime count-tokens`
- boto3: `count_tokens` (client `bedrock-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:CountTokens`
- Read-only

Request (`CountTokensRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelId` | string | uri | yes | length 1..256; pattern `^[a-zA-Z_\.\-/0-9:]+$` | The unique identifier or ARN of the foundation model to use for token counting. Each model processes tokens differently, so the token count is specific to the model you specify. |
| `input` | [CountTokensInput](shapes-2.md#counttokensinput) | body | yes |  | The input for which to count tokens. The structure of this parameter depends on whether you're counting tokens for an `InvokeModel` or `Converse` request:<br>- For `InvokeModel` requests, provide the request body in the `invokeModel` field<br>- For `Converse` requests, provide the messages and system content in the `converse` field<br>The input format must be compatible with the model specified in the `modelId` parameter. |

Response (`CountTokensResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `inputTokens` | integer | body |  | The number of tokens in the provided input according to the specified model's tokenization rules. This count represents the number of input tokens that would be processed if the same input were sent to the model in an inference request. Use this value to estimate costs and ensure your inputs stay within model token limits. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetAsyncInvoke`

- Retrieve information about an asynchronous invocation.
- HTTP: `GET /async-invoke/{invocationArn}` (success 200)
- CLI: `aws bedrock-runtime get-async-invoke`
- boto3: `get_async_invoke` (client `bedrock-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:GetAsyncInvoke`
- Read-only

Request (`GetAsyncInvokeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `invocationArn` | string | uri | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:async-invoke/[a-z0-9]{12}$` | The invocation's ARN. |

Response (`GetAsyncInvokeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invocationArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:async-invoke/[a-z0-9]{12}$` | The invocation's ARN. |
| `modelArn` | string | body | length 1..2048; pattern `^arn:[a-z0-9\-]+:bedrock:[a-z0-9\-]*:[0-9]*:(provisioned-model\|foundation-model)/.+$` | The invocation's model ARN. |
| `clientRequestToken` | string | body | length 1..256; pattern `^[!-~]*$` | The invocation's idempotency token. |
| `status` | [AsyncInvokeStatus](shapes-1.md#asyncinvokestatus) | body |  | The invocation's status. |
| `failureMessage` | string | body | length ..2048; sensitive | An error message. |
| `submitTime` | timestamp | body |  | When the invocation request was submitted. |
| `lastModifiedTime` | timestamp | body |  | The invocation's last modified time. |
| `endTime` | timestamp | body |  | When the invocation ended. |
| `outputDataConfig` | [AsyncInvokeOutputDataConfig](shapes-1.md#asyncinvokeoutputdataconfig) | body |  | Output data settings. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `InvokeGuardrailChecks`

- Evaluates messages against inline guardrail checks. You specify the check configurations directly in the request, and Amazon Bedrock returns per-check results with severity or confidence scores.
- HTTP: `POST /guardrail-checks/invoke` (success 200)
- CLI: `aws bedrock-runtime invoke-guardrail-checks`
- boto3: `invoke_guardrail_checks` (client `bedrock-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:InvokeGuardrailChecks`

Request (`InvokeGuardrailChecksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `messages` | list<[GuardrailChecksMessage](shapes-1.md#guardrailchecksmessage)> | body | yes | length 1.. | The messages to evaluate against the specified guardrail checks. Each message includes a role and one or more content blocks. |
| `checks` | [GuardrailChecksConfig](shapes-1.md#guardrailchecksconfig) | body | yes |  | The inline check configurations that specify which guardrail checks to run against the messages. |

Response (`InvokeGuardrailChecksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `results` | [GuardrailChecksResults](shapes-1.md#guardrailchecksresults) | body |  | The per-check results containing findings from the guardrail evaluation. |
| `usage` | [GuardrailChecksUsageResults](shapes-1.md#guardrailchecksusageresults) | body |  | The per-check text unit consumption for the guardrail evaluation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `InvokeModel`

- Invokes the specified Amazon Bedrock model to run inference using the prompt and inference parameters provided in the request body. You use model inference to generate text, images, and embeddings.<br>For example code, see Invoke model code examples in the Amazon Bedrock User Guide.<br>This operation requires permission for the `bedrock:InvokeModel` action on both the inference target and the project. If you omit `projectIdentifier` or specify `default`, this includes permission on the default project for your account.<br>Important:<br>To deny all inference access to resources that you specify in the modelId field, you need to deny access to the `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` actions. Doing this also denies access to the resource through the Converse API actions ([Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) and [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html)). For more information see [Deny access for inference on specific models](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html#security_iam_id-based-policy-examples-deny-inference).<br>For troubleshooting some of the common errors you might encounter when using the `InvokeModel` API, see [Troubleshooting Amazon Bedrock API Error Codes](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html) in the Amazon Bedrock User Guide
- HTTP: `POST /model/{modelId}/invoke` (success 200)
- CLI: `aws bedrock-runtime invoke-model`
- boto3: `invoke_model` (client `bedrock-runtime`)
- IAM actions: `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:InvokeTool`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `bedrock:InvokeModelWithResponseStream`

Request (`InvokeModelRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `body` | blob | payload | no | length ..25000000; sensitive | The prompt and inference parameters in the format specified in the `contentType` in the header. You must provide the body in JSON format. To see the format and content of the request and response bodies for different models, refer to [Inference parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). For more information, see [Run inference](https://docs.aws.amazon.com/bedrock/latest/userguide/api-methods-run.html) in the Bedrock User Guide. |
| `contentType` | string | header `Content-Type` | no |  | The MIME type of the input data in the request. You must specify `application/json`. |
| `accept` | string | header `Accept` | no |  | The desired MIME type of the inference body in the response. The default value is `application/json`. |
| `modelId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:imported-model/[a-z0-9]{12})\|([0-9]{12}:provisioned-model/[a-z0-9]{12})\|([0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|(([0-9a-zA-Z][_-]?)+)\|([a-zA-Z0-9-:.]+)$\|(^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?))$\|(^arn:aws:sagemaker:[a-z0-9-]+:[0-9]{12}:endpoint/[a-zA-Z0-9-]+$)\|(^arn:aws(-[^:]+)?:bedrock:([0-9a-z-]{1,20}):([0-9]{12}):(default-)?prompt-router/[a-zA-Z0-9-:.]+$)$` | The unique identifier of the model to invoke to run inference.<br>The `modelId` to provide depends on the type of model or throughput that you use:<br>- If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see [Amazon Bedrock base model IDs (on-demand throughput)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns) in the Amazon Bedrock User Guide.<br>- If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see [Supported Regions and models for cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html) in the Amazon Bedrock User Guide.<br>- If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see [Run inference using a Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html) in the Amazon Bedrock User Guide.<br>- If you use a custom model, specify the ARN of the custom model deployment (for on-demand inference) or the ARN of your provisioned model (for Provisioned Throughput). For more information, see [Use a custom model in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html) in the Amazon Bedrock User Guide.<br>- If you use an [imported model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html), specify the ARN of the imported model. You can get the model ARN from a successful call to [CreateModelImportJob](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateModelImportJob.html) or from the Imported models page in the Amazon Bedrock console. |
| `trace` | [Trace](shapes-2.md#trace) | header `X-Amzn-Bedrock-Trace` | no |  | Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the full Bedrock trace. |
| `guardrailIdentifier` | string | header `X-Amzn-Bedrock-GuardrailIdentifier` | no | length ..2048; pattern `^(\|([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail that you want to use. If you don't provide a value, no guardrail is applied to the invocation.<br>An error will be thrown in the following situations.<br>- You don't provide a guardrail identifier but you specify the `amazon-bedrock-guardrailConfig` field in the request body.<br>- You enable the guardrail but the `contentType` isn't `application/json`.<br>- You provide a guardrail identifier, but `guardrailVersion` isn't specified. |
| `guardrailVersion` | string | header `X-Amzn-Bedrock-GuardrailVersion` | no | pattern `^(\|([1-9][0-9]{0,7})\|(DRAFT))$` | The version number for the guardrail. The value can also be `DRAFT`. |
| `performanceConfigLatency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | header `X-Amzn-Bedrock-PerformanceConfig-Latency` | no | model default `"standard"` | Model performance settings for the request. |
| `serviceTier` | [ServiceTierType](shapes-2.md#servicetiertype) | header `X-Amzn-Bedrock-Service-Tier` | no |  | Specifies the processing tier type used for serving the request. |
| `requestMetadata` | string | header `X-Amzn-Bedrock-Request-Metadata` | no | length ..8500; sensitive | Key-value pairs that you can use to filter invocation logs. |
| `projectIdentifier` | string | header `X-Amzn-Bedrock-ProjectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b\|-iso-f\|-eusc):bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of the project to use for this invocation. The project must be active and belong to your AWS account and the AWS Region to which you send the request. Specify `default` or omit this field to use the default project for your account.<br>For a non-default project, the inference target must resolve to a foundation model or system-defined inference profile. Application inference profiles don't support non-default projects. |

Response (`InvokeModelResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `body` | blob | payload | length ..25000000; sensitive | Inference response from the model in the format specified in the `contentType` header. To see the format and content of the request and response bodies for different models, refer to [Inference parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `contentType` | string | header `Content-Type` |  | The MIME type of the inference result. |
| `performanceConfigLatency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | header `X-Amzn-Bedrock-PerformanceConfig-Latency` |  | Model performance settings for the request. |
| `serviceTier` | [ServiceTierType](shapes-2.md#servicetiertype) | header `X-Amzn-Bedrock-Service-Tier` |  | Specifies the processing tier type used for serving the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ModelErrorException`](shapes-1.md#modelerrorexception), [`ModelNotReadyException`](shapes-1.md#modelnotreadyexception), [`ModelTimeoutException`](shapes-2.md#modeltimeoutexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `InvokeModelWithBidirectionalStream`

- Invoke the specified Amazon Bedrock model to run inference using the bidirectional stream. The response is returned in a stream that remains open for 8 minutes. A single session can contain multiple prompts and responses from the model. The prompts to the model are provided as audio files and the model's responses are spoken back to the user and transcribed.<br>It is possible for users to interrupt the model's response with a new prompt, which will halt the response speech. The model will retain contextual awareness of the conversation while pivoting to respond to the new prompt.
- HTTP: `POST /model/{modelId}/invoke-with-bidirectional-stream` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: not listed (botocore 1.44.15 removes the client method `invoke_model_with_bidirectional_stream` (client `bedrock-runtime`); see Notes)
- IAM actions: `bedrock:InvokeModel`

Request (`InvokeModelWithBidirectionalStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `modelId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:imported-model/[a-z0-9]{12})\|([0-9]{12}:provisioned-model/[a-z0-9]{12})\|([0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|(([0-9a-zA-Z][_-]?)+)\|([a-zA-Z0-9-:.]+)$\|(^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?))$\|(^arn:aws:sagemaker:[a-z0-9-]+:[0-9]{12}:endpoint/[a-zA-Z0-9-]+$)\|(^arn:aws(-[^:]+)?:bedrock:([0-9a-z-]{1,20}):([0-9]{12}):(default-)?prompt-router/[a-zA-Z0-9-:.]+$)$` | The model ID or ARN of the model ID to use. Currently, only `amazon.nova-sonic-v1:0` is supported. |
| `body` | [InvokeModelWithBidirectionalStreamInput](shapes-1.md#invokemodelwithbidirectionalstreaminput) | payload | yes |  | The prompt and inference parameters in the format specified in the `BidirectionalInputPayloadPart` in the header. You must provide the body in JSON format. To see the format and content of the request and response bodies for different models, refer to [Inference parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). For more information, see [Run inference](https://docs.aws.amazon.com/bedrock/latest/userguide/api-methods-run.html) in the Bedrock User Guide. |

Response (`InvokeModelWithBidirectionalStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `body` | [InvokeModelWithBidirectionalStreamOutput](shapes-2.md#invokemodelwithbidirectionalstreamoutput) | payload |  | Streaming response from the model in the format specified by the `BidirectionalOutputPayloadPart` header. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ModelErrorException`](shapes-1.md#modelerrorexception), [`ModelNotReadyException`](shapes-1.md#modelnotreadyexception), [`ModelStreamErrorException`](shapes-1.md#modelstreamerrorexception), [`ModelTimeoutException`](shapes-2.md#modeltimeoutexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `InvokeModelWithResponseStream`

- Invoke the specified Amazon Bedrock model to run inference using the prompt and inference parameters provided in the request body. The response is returned in a stream.<br>To see if a model supports streaming, call [GetFoundationModel](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_GetFoundationModel.html) and check the `responseStreamingSupported` field in the response.<br>Note:<br>The CLI doesn't support streaming operations in Amazon Bedrock, including `InvokeModelWithResponseStream`.<br>For example code, see Invoke model with streaming code example in the Amazon Bedrock User Guide.<br>This operation requires permission for the `bedrock:InvokeModelWithResponseStream` action on both the inference target and the project. If you omit `projectIdentifier` or specify `default`, this includes permission on the default project for your account.<br>Important:<br>To deny all inference access to resources that you specify in the modelId field, you need to deny access to the `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` actions. Doing this also denies access to the resource through the Converse API actions ([Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) and [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html)). For more information see [Deny access for inference on specific models](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html#security_iam_id-based-policy-examples-deny-inference).<br>For troubleshooting some of the common errors you might encounter when using the `InvokeModelWithResponseStream` API, see [Troubleshooting Amazon Bedrock API Error Codes](https://docs.aws.amazon.com/bedrock/latest/userguide/troubleshooting-api-error-codes.html) in the Amazon Bedrock User Guide
- HTTP: `POST /model/{modelId}/invoke-with-response-stream` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `invoke_model_with_response_stream` (client `bedrock-runtime`)
- IAM actions: `bedrock:ApplyGuardrail`, `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:InvokeModelWithResponseStream`

Request (`InvokeModelWithResponseStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `body` | blob | payload | no | length ..25000000; sensitive | The prompt and inference parameters in the format specified in the `contentType` in the header. You must provide the body in JSON format. To see the format and content of the request and response bodies for different models, refer to [Inference parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). For more information, see [Run inference](https://docs.aws.amazon.com/bedrock/latest/userguide/api-methods-run.html) in the Bedrock User Guide. |
| `contentType` | string | header `Content-Type` | no |  | The MIME type of the input data in the request. You must specify `application/json`. |
| `accept` | string | header `X-Amzn-Bedrock-Accept` | no |  | The desired MIME type of the inference body in the response. The default value is `application/json`. |
| `modelId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:imported-model/[a-z0-9]{12})\|([0-9]{12}:provisioned-model/[a-z0-9]{12})\|([0-9]{12}:custom-model-deployment/[a-z0-9]{12})\|([0-9]{12}:(inference-profile\|application-inference-profile)/[a-zA-Z0-9-:.]+)))\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|(([0-9a-zA-Z][_-]?)+)\|([a-zA-Z0-9-:.]+)$\|(^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:prompt/[0-9a-zA-Z]{10}(?::[0-9]{1,5})?))$\|(^arn:aws:sagemaker:[a-z0-9-]+:[0-9]{12}:endpoint/[a-zA-Z0-9-]+$)\|(^arn:aws(-[^:]+)?:bedrock:([0-9a-z-]{1,20}):([0-9]{12}):(default-)?prompt-router/[a-zA-Z0-9-:.]+$)$` | The unique identifier of the model to invoke to run inference.<br>The `modelId` to provide depends on the type of model or throughput that you use:<br>- If you use a base model, specify the model ID or its ARN. For a list of model IDs for base models, see [Amazon Bedrock base model IDs (on-demand throughput)](https://docs.aws.amazon.com/bedrock/latest/userguide/model-ids.html#model-ids-arns) in the Amazon Bedrock User Guide.<br>- If you use an inference profile, specify the inference profile ID or its ARN. For a list of inference profile IDs, see [Supported Regions and models for cross-region inference](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference-support.html) in the Amazon Bedrock User Guide.<br>- If you use a provisioned model, specify the ARN of the Provisioned Throughput. For more information, see [Run inference using a Provisioned Throughput](https://docs.aws.amazon.com/bedrock/latest/userguide/prov-thru-use.html) in the Amazon Bedrock User Guide.<br>- If you use a custom model, specify the ARN of the custom model deployment (for on-demand inference) or the ARN of your provisioned model (for Provisioned Throughput). For more information, see [Use a custom model in Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-use.html) in the Amazon Bedrock User Guide.<br>- If you use an [imported model](https://docs.aws.amazon.com/bedrock/latest/userguide/model-customization-import-model.html), specify the ARN of the imported model. You can get the model ARN from a successful call to [CreateModelImportJob](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_CreateModelImportJob.html) or from the Imported models page in the Amazon Bedrock console. |
| `trace` | [Trace](shapes-2.md#trace) | header `X-Amzn-Bedrock-Trace` | no |  | Specifies whether to enable or disable the Bedrock trace. If enabled, you can see the full Bedrock trace. |
| `guardrailIdentifier` | string | header `X-Amzn-Bedrock-GuardrailIdentifier` | no | length ..2048; pattern `^(\|([a-z0-9]+)\|(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+))$` | The unique identifier of the guardrail that you want to use. If you don't provide a value, no guardrail is applied to the invocation.<br>An error is thrown in the following situations.<br>- You don't provide a guardrail identifier but you specify the `amazon-bedrock-guardrailConfig` field in the request body.<br>- You enable the guardrail but the `contentType` isn't `application/json`.<br>- You provide a guardrail identifier, but `guardrailVersion` isn't specified. |
| `guardrailVersion` | string | header `X-Amzn-Bedrock-GuardrailVersion` | no | pattern `^(\|([1-9][0-9]{0,7})\|(DRAFT))$` | The version number for the guardrail. The value can also be `DRAFT`. |
| `performanceConfigLatency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | header `X-Amzn-Bedrock-PerformanceConfig-Latency` | no | model default `"standard"` | Model performance settings for the request. |
| `serviceTier` | [ServiceTierType](shapes-2.md#servicetiertype) | header `X-Amzn-Bedrock-Service-Tier` | no |  | Specifies the processing tier type used for serving the request. |
| `requestMetadata` | string | header `X-Amzn-Bedrock-Request-Metadata` | no | length ..8500; sensitive | Key-value pairs that you can use to filter invocation logs. |
| `projectIdentifier` | string | header `X-Amzn-Bedrock-ProjectIdentifier` | no | length 1..2048; pattern `^([a-zA-Z0-9_-]+\|arn:aws(\|-us-gov\|-cn\|-iso\|-iso-b\|-iso-f\|-eusc):bedrock:[0-9a-z-]{1,20}:[0-9]{12}:project/[a-zA-Z0-9_-]+)$` | The ID or Amazon Resource Name (ARN) of the project to use for this invocation. The project must be active and belong to your AWS account and the AWS Region to which you send the request. Specify `default` or omit this field to use the default project for your account.<br>For a non-default project, the inference target must resolve to a foundation model or system-defined inference profile. Application inference profiles don't support non-default projects. |

Response (`InvokeModelWithResponseStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `body` | [ResponseStream](shapes-2.md#responsestream) | payload |  | Inference response from the model in the format specified by the `contentType` header. To see the format and content of this field for different models, refer to [Inference parameters](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters.html). |
| `contentType` | string | header `X-Amzn-Bedrock-Content-Type` |  | The MIME type of the inference result. |
| `performanceConfigLatency` | [PerformanceConfigLatency](shapes-2.md#performanceconfiglatency) | header `X-Amzn-Bedrock-PerformanceConfig-Latency` |  | Model performance settings for the request. |
| `serviceTier` | [ServiceTierType](shapes-2.md#servicetiertype) | header `X-Amzn-Bedrock-Service-Tier` |  | Specifies the processing tier type used for serving the request. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ModelErrorException`](shapes-1.md#modelerrorexception), [`ModelNotReadyException`](shapes-1.md#modelnotreadyexception), [`ModelStreamErrorException`](shapes-1.md#modelstreamerrorexception), [`ModelTimeoutException`](shapes-2.md#modeltimeoutexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `ListAsyncInvokes`

- Lists asynchronous invocations.
- HTTP: `GET /async-invoke` (success 200)
- CLI: `aws bedrock-runtime list-async-invokes`
- boto3: `list_async_invokes` (client `bedrock-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:ListAsyncInvokes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `asyncInvokeSummaries`
- Read-only

Request (`ListAsyncInvokesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `submitTimeAfter` | timestamp | query `submitTimeAfter` | no |  | Include invocations submitted after this time. |
| `submitTimeBefore` | timestamp | query `submitTimeBefore` | no |  | Include invocations submitted before this time. |
| `statusEquals` | [AsyncInvokeStatus](shapes-1.md#asyncinvokestatus) | query `statusEquals` | no |  | Filter invocations by status. |
| `maxResults` | integer | query `maxResults` | no | range 1..1000 | The maximum number of invocations to return in one page of results. |
| `nextToken` | string | query `nextToken` | no | length 1..2048; pattern `^\S*$` | Specify the pagination token from a previous request to retrieve the next page of results. |
| `sortBy` | [SortAsyncInvocationBy](shapes-2.md#sortasyncinvocationby) | query `sortBy` | no | model default `"SubmissionTime"` | How to sort the response. |
| `sortOrder` | [SortOrder](shapes-2.md#sortorder) | query `sortOrder` | no | model default `"Descending"` | The sorting order for the response. |

Response (`ListAsyncInvokesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2048; pattern `^\S*$` | Specify the pagination token from a previous request to retrieve the next page of results. |
| `asyncInvokeSummaries` | list<[AsyncInvokeSummary](shapes-1.md#asyncinvokesummary)> | body |  | A list of invocation summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `StartAsyncInvoke`

- Starts an asynchronous invocation.<br>This operation requires permission for the `bedrock:InvokeModel` action.<br>Important:<br>To deny all inference access to resources that you specify in the modelId field, you need to deny access to the `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream` actions. Doing this also denies access to the resource through the Converse API actions ([Converse](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html) and [ConverseStream](https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_ConverseStream.html)). For more information see [Deny access for inference on specific models](https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html#security_iam_id-based-policy-examples-deny-inference).
- HTTP: `POST /async-invoke` (success 200)
- CLI: `aws bedrock-runtime start-async-invoke`
- boto3: `start_async_invoke` (client `bedrock-runtime`)
- IAM actions: `bedrock:CallWithBearerToken`, `bedrock:InvokeModel`, `bedrock:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `bedrock:InvokeModelWithResponseStream`
- Idempotent

Request (`StartAsyncInvokeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientRequestToken` | string | body | no | length 1..256; pattern `^[!-~]*$` | Specify idempotency token to ensure that requests are not duplicated. |
| `modelId` | string | body | yes | length 1..256; pattern `^[a-zA-Z_\.\-/0-9:]+$` | The model to invoke. |
| `modelInput` | document | body | yes | sensitive | Input to send to the model. |
| `outputDataConfig` | [AsyncInvokeOutputDataConfig](shapes-1.md#asyncinvokeoutputdataconfig) | body | yes |  | Where to store the output. |
| `tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..200 | Tags to apply to the invocation. |

Response (`StartAsyncInvokeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `invocationArn` | string | body | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:async-invoke/[a-z0-9]{12}$` | The ARN of the invocation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-2.md#serviceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-runtime/service/2023-09-30/bedrock-runtime-2023-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bedrock-runtime/2023-09-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- boto3: `InvokeModelWithBidirectionalStream`: botocore 1.44.15 `botocore/handlers.py` (https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/handlers.py) deletes the client method `invoke_model_with_bidirectional_stream` when the client class is created (`remove_bedrock_runtime_invoke_model_with_bidirectional_stream`, registered for `creating-client-class.bedrock-runtime`; docstring "Operation requires h2 which is currently unsupported in Python"), so the operation is in `service-2.json` but the boto3 client has no such method.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
