---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakertrainingsessionruntime/service/2025-02-10/sagemakertrainingsessionruntime-2025-02-10.json
---

# SageMaker Training Session Runtime data types (sagemakertrainingsessionruntime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemakertrainingsessionruntime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakertrainingsessionruntime/service/2025-02-10/sagemakertrainingsessionruntime-2025-02-10.json#L1625-L1631 (shape `LoadStateResult`, lines 1625-1631 of the model file, verbatim):

```json
    "com.amazonaws.sagemakertrainingsessionruntime#LoadStateResult": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The result of loading training state. An empty response indicates success.</p>"
      }
    },
```

## Options / Props

### AdamParamsConfig

- Kind: structure
- The Adam optimizer hyperparameters used during an optimizer step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `learningRate` | double | yes | range 0..0.01 | The learning rate for the optimizer. Must be greater than 0. |
| `beta1` | double | no | range 0..0.999999; model default `0.9` | The exponential decay rate for the first moment estimates. |
| `beta2` | double | no | range 0..0.999999; model default `0.95` | The exponential decay rate for the second moment estimates. |
| `eps` | double | no | range 1e-16..0.01; model default `1e-08` | A small constant added to the denominator for numerical stability. |
| `weightDecay` | double | no | range 0..1; model default `0` | The weight decay (L2 regularization) coefficient. |
| `gradClipNorm` | double | no | range 0..100; model default `1` | The maximum gradient norm for gradient clipping. Gradients are scaled down if their norm exceeds this value. |
| `loraPlusLrRatio` | double | no | range 1.0..100.0 | The learning rate multiplier for LoRA+ B matrices relative to A matrices. When set, B matrices use `learningRate * loraPlusLrRatio` while A matrices use the base learning rate. |

### ComputeLogprobsConfig

- Kind: structure
- The configuration for computing log-probabilities of prompt tokens without generating new text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prompt` | [ModelInput](shapes-1.md#modelinput) | yes | sensitive | The input prompt whose token log-probabilities will be computed. |
| `modelPackageArn` | string | no |  | The ARN of the model package whose checkpoint this operation should run against. Must be a valid SageMaker model package ARN in the format `arn:aws:sagemaker:REGION:ACCOUNT:model-package/PACKAGE_NAME/VERSION`. When absent, the operation runs against the session's latest checkpoint. |

### ComputeLogprobsResult

- Kind: structure
- The result of a compute-logprobs operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logprobs` | list<double> | yes |  | The per-token log-probabilities for the input prompt. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The training session is in a state that cannot accept new operations. The session must be in `Running` or `Blocked` state to accept requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Datum

- Kind: structure
- A single training datum containing model input and optional loss function inputs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelInput` | [ModelInput](shapes-1.md#modelinput) | yes | sensitive | The tokenized input to feed to the model. |
| `lossFnInputs` | map<string, [TensorData](shapes-1.md#tensordata)> | no |  | The tensor inputs for the loss function, keyed by name. Unsupported keys are rejected. Supported keys: `target_tokens`, `weights`, `advantages`, `logprobs`, `ref_log_prob`, `temperature`. Required keys depend on the loss function type: SFT (`cross_entropy`) requires `target_tokens` and `weights`; RL (`ppo`, `cispo`, `importance_sampling`) requires `target_tokens`, `weights`, `advantages`, and `logprobs`. |

### EncodedTextChunk

- Kind: structure
- A chunk of pre-tokenized text represented as a list of token IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokens` | list<integer> | yes |  | The token IDs representing the encoded text. |
| `type` | [EncodedTextChunkType](shapes-1.md#encodedtextchunktype) | yes |  | The type of the chunk encoding. |

### EncodedTextChunkType

- Kind: enum

| Value | Description |
|---|---|
| `encoded_text` |  |

### ForwardBackwardConfig

- Kind: structure
- The configuration for a forward and backward pass through the model. This computes both loss values and gradients for use in subsequent optimizer steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lossFnName` | [LossFnName](shapes-1.md#lossfnname) | yes |  | The name of the loss function to evaluate during the forward-backward pass. |
| `datumList` | list<[Datum](shapes-1.md#datum)> | yes |  | The list of input data to feed through the model. Must contain at least one datum, and each datum must have a non-empty modelInput with at least one chunk. |
| `lossFnConfig` | document | no |  | Additional loss function configuration passed to the engine. Supported keys are `clip_low_threshold` (valid range: 0 to 1) and `clip_high_threshold` (valid range: 1 to 10). Unsupported keys are rejected. |

### ForwardBackwardResult

- Kind: structure
- The result of a forward and backward pass through the model, including computed gradients.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lossFnOutputType` | string | no |  | The data type of the loss function output tensors. |
| `lossFnOutputs` | list<map<string, [TensorData](shapes-1.md#tensordata)>> | no |  | The loss function output tensors, keyed by name. |
| `metrics` | map<string, double> | no |  | The training metrics emitted by the engine, such as loss values. |
| `tokenUsage` | [TrainingTokenUsage](shapes-1.md#trainingtokenusage) | no |  | The token usage statistics for metering. |

### ForwardConfig

- Kind: structure
- The configuration for a forward-only pass through the model. This computes loss values without computing gradients.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lossFnName` | [LossFnName](shapes-1.md#lossfnname) | yes |  | The name of the loss function to evaluate during the forward pass. |
| `datumList` | list<[Datum](shapes-1.md#datum)> | yes |  | The list of input data to feed through the model. Must contain at least one datum, and each datum must have a non-empty modelInput with at least one chunk. |
| `lossFnConfig` | document | no |  | Additional loss function configuration passed to the engine. Supported keys are `clip_low_threshold` (valid range: 0 to 1) and `clip_high_threshold` (valid range: 1 to 10). Unsupported keys are rejected. |

### ForwardResult

- Kind: structure
- The result of a forward-only pass through the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lossFnOutputType` | string | no |  | The data type of the loss function output tensors. |
| `lossFnOutputs` | list<map<string, [TensorData](shapes-1.md#tensordata)>> | no |  | The loss function output tensors, keyed by name. |
| `metrics` | map<string, double> | no |  | The training metrics emitted by the engine, such as loss values. |
| `tokenUsage` | [TrainingTokenUsage](shapes-1.md#trainingtokenusage) | no |  | The token usage statistics for metering. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred. Retry the request using exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LoadStateConfig

- Kind: structure
- The configuration for loading training state from a previously saved checkpoint. This restores model weights and optionally optimizer state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelPackageArn` | string | yes |  | The ARN of the model package containing the checkpoint to load. Must be a valid SageMaker model package ARN in the format `arn:aws:sagemaker:REGION:ACCOUNT:model-package/PACKAGE_NAME/VERSION`. Model package group ARNs are not accepted. |
| `loadOptimizer` | boolean | yes |  | Specifies whether to also restore the optimizer state alongside model weights. When true, optimizer state is restored to resume training from where it left off. |

### LoadStateResult

- Kind: structure
- The result of loading training state. An empty response indicates success.

(no members)

### LoadWeightsForSamplingConfig

- Kind: structure
- The configuration for loading model weights for inference and sampling without restoring optimizer state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelPackageArn` | string | yes |  | The ARN of the model package containing the weights to load for sampling. Must be a valid SageMaker model package ARN in the format `arn:aws:sagemaker:REGION:ACCOUNT:model-package/PACKAGE_NAME/VERSION`. The model package must belong to the same AWS account as the training session. |

### LoadWeightsForSamplingResult

- Kind: structure
- The result of loading weights for sampling. An empty response indicates success.

(no members)

### LossFnName

- Kind: enum

| Value | Description |
|---|---|
| `cross_entropy` |  |
| `importance_sampling` |  |
| `ppo` |  |
| `cispo` |  |

### ModelInput

- Kind: structure
- The tokenized model input composed of ordered encoded text chunks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `chunks` | list<[EncodedTextChunk](shapes-1.md#encodedtextchunk)> | yes |  | The ordered list of encoded text chunks forming the input sequence. |

### OperationConfig

- Kind: union
- The configuration for a training operation. Exactly one member must be set to specify the operation type and its parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `forward` | [ForwardConfig](shapes-1.md#forwardconfig) | no |  | The configuration for a forward-only pass through the model without gradient computation. |
| `forwardBackward` | [ForwardBackwardConfig](shapes-1.md#forwardbackwardconfig) | no |  | The configuration for a forward and backward pass that computes gradients. |
| `optimizerStep` | [OptimizerStepConfig](shapes-1.md#optimizerstepconfig) | no |  | The configuration for an optimizer step that updates model weights using accumulated gradients. |
| `saveWeights` | [SaveWeightsConfig](shapes-1.md#saveweightsconfig) | no |  | The configuration for saving model weights as a checkpoint. |
| `saveState` | [SaveStateConfig](shapes-1.md#savestateconfig) | no |  | The configuration for saving full training state, including model weights and optimizer state. |
| `loadState` | [LoadStateConfig](shapes-1.md#loadstateconfig) | no |  | The configuration for loading training state from a previously saved checkpoint. |

### OperationResult

- Kind: union
- The result of a completed training operation. Exactly one member is populated, corresponding to the operation type that was submitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `forward` | [ForwardResult](shapes-1.md#forwardresult) | no |  | The result from a forward-only pass. |
| `forwardBackward` | [ForwardBackwardResult](shapes-1.md#forwardbackwardresult) | no |  | The result from a forward and backward pass. |
| `optimizerStep` | [OptimizerStepResult](shapes-1.md#optimizerstepresult) | no |  | The result from an optimizer step. |
| `saveWeights` | [SaveWeightsResult](shapes-1.md#saveweightsresult) | no |  | The result from saving model weights. |
| `saveState` | [SaveStateResult](shapes-1.md#savestateresult) | no |  | The result from saving full training state. |
| `loadState` | [LoadStateResult](shapes-1.md#loadstateresult) | no |  | The result from loading training state. |

### OptimizerStepConfig

- Kind: structure
- The configuration for an optimizer step that updates model weights using gradients accumulated from previous forward-backward passes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `adamParamsConfig` | [AdamParamsConfig](shapes-1.md#adamparamsconfig) | yes |  | The Adam optimizer hyperparameters for this step. |

### OptimizerStepResult

- Kind: structure
- The result of an optimizer step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metrics` | map<string, double> | no |  | The training metrics emitted by the engine after the optimizer step. |

### RequestStatus

- Kind: enum

| Value | Description |
|---|---|
| `Pending` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Skipped` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified training session or operation does not exist, or the operation does not belong to the specified training session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SampleConfig

- Kind: structure
- The configuration for generating text samples from the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prompt` | [ModelInput](shapes-1.md#modelinput) | yes | sensitive | The input prompt to send to the model for text generation. |
| `numSamples` | integer | yes | range 1..1000 | The number of independent samples to generate for the prompt. |
| `samplingParams` | [SamplingParams](shapes-1.md#samplingparams) | yes |  | The parameters controlling the sampling strategy. |
| `includePromptLogprobs` | boolean | no | model default `false` | Specifies whether to include per-token log-probabilities for the input prompt in the response. |
| `topkPromptLogprobs` | integer | no | model default `0` | The number of top-k log-probabilities to return per prompt token. |
| `modelPackageArn` | string | no |  | The ARN of the model package whose checkpoint this sample should run against. Must be a valid SageMaker model package ARN in the format `arn:aws:sagemaker:REGION:ACCOUNT:model-package/PACKAGE_NAME/VERSION`. When absent, the sample runs against the session's latest checkpoint. |

### SampleOperationConfig

- Kind: union
- The configuration for a sampling operation. Exactly one member must be set to specify the operation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sample` | [SampleConfig](shapes-1.md#sampleconfig) | no |  | The configuration for generating text samples from the model. |
| `computeLogprobs` | [ComputeLogprobsConfig](shapes-1.md#computelogprobsconfig) | no |  | The configuration for computing log-probabilities of prompt tokens without generating new text. |
| `loadWeightsForSampling` | [LoadWeightsForSamplingConfig](shapes-1.md#loadweightsforsamplingconfig) | no |  | The configuration for loading model weights for inference and sampling without restoring optimizer state. |

### SampleOperationResult

- Kind: union
- The result of a completed sampling operation. Exactly one member is populated, corresponding to the operation type that was submitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sample` | [SampleResponse](shapes-1.md#sampleresponse) | no | sensitive | The generated text samples from the model. |
| `computeLogprobs` | [ComputeLogprobsResult](shapes-1.md#computelogprobsresult) | no |  | The computed log-probabilities for the prompt tokens. |
| `loadWeightsForSampling` | [LoadWeightsForSamplingResult](shapes-1.md#loadweightsforsamplingresult) | no |  | The result from loading weights for sampling. |

### SampleResponse

- Kind: structure
- The response containing generated samples and optional log-probabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sequences` | list<[SampledSequence](shapes-1.md#sampledsequence)> | yes |  | The list of generated sequences. |
| `promptLogprobs` | list<double> | no |  | The per-token log-probabilities for the input prompt. Populated only when `includePromptLogprobs` is true. |
| `topkPromptLogprobs` | list<list<[TokenLogprob](shapes-1.md#tokenlogprob)>> | no |  | The top-k log-probabilities per prompt token, as a list of lists. Populated only when `topkPromptLogprobs` is greater than 0. |

### SampleTokenUsage

- Kind: structure
- The token usage statistics for a sample generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `prefill` | integer | yes |  | The number of tokens in the input prompt (prefill phase). |
| `decode` | integer | yes |  | The number of tokens generated (decode phase). |

### SampledSequence

- Kind: structure
- A single generated sequence from the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stopReason` | [StopReason](shapes-1.md#stopreason) | yes |  | The reason why generation stopped. A value of `stop` indicates a stop sequence was encountered. A value of `length` indicates the maximum token limit was reached. |
| `tokens` | list<integer> | yes |  | The token IDs of the generated sequence. |
| `logprobs` | list<double> | no |  | The per-token log-probabilities for the generated tokens. |
| `tokenUsage` | [SampleTokenUsage](shapes-1.md#sampletokenusage) | no |  | The token usage statistics for this individual sample. |

### SamplingParams

- Kind: structure
- The parameters controlling the text generation sampling strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxTokens` | integer | yes | range 512..131072 | The maximum number of tokens to generate per sample. |
| `temperature` | double | no | range 0..2; model default `1` | The sampling temperature controlling randomness. Higher values produce more diverse outputs. |
| `topK` | integer | no | model default `-1` | The number of highest-probability vocabulary tokens to keep for top-k filtering. Set to -1 to disable. |
| `topP` | double | no | range 0..1; model default `1` | The cumulative probability threshold for nucleus (top-p) sampling. Only tokens with cumulative probability below this threshold are considered. |
| `seed` | integer | no |  | The random seed for reproducible sampling. When set, the same seed with the same input produces deterministic outputs. |
| `stop` | list<string> | no |  | The list of stop sequences that terminate generation when encountered in the output. |

### SaveStateConfig

- Kind: structure
- The configuration for saving full training state, including model weights and optimizer state. Use this to create resumable checkpoints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `description` | string | no | length ..1024 | A human-readable description for the saved state checkpoint. |

### SaveStateResult

- Kind: structure
- The result of saving full training state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelPackageArn` | string | yes |  | The ARN of the model package created for the saved state checkpoint. |

### SaveWeightsConfig

- Kind: structure
- The configuration for saving model weights as a checkpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mergeWeights` | boolean | no |  | Specifies whether to merge LoRA adapter weights into the base model before saving. When true, the saved checkpoint contains the full merged model weights. |
| `description` | string | no | length ..1024 | A human-readable description for the saved checkpoint. |

### SaveWeightsResult

- Kind: structure
- The result of saving model weights.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelPackageArn` | string | no |  | The ARN of the model package created for the saved weights. |

### StopReason

- Kind: enum

| Value | Description |
|---|---|
| `stop` |  |
| `length` |  |

### TensorData

- Kind: structure
- A tensor with data, data type, and shape metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `data` | document | yes |  | The raw tensor data as JSON. The format is determined by the `dtype` field: integer arrays for `int64`, floating-point arrays for `float32`. |
| `dtype` | string | yes |  | The data type of the tensor elements, such as `int64` or `float32`. |
| `shape` | list<integer> | no |  | The dimensions of the tensor, such as [batch_size, seq_length]. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled. Retry the request after a brief wait using exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TokenLogprob

- Kind: structure
- The log-probability for a single token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenId` | integer | yes |  | The vocabulary token ID. |
| `logprob` | double | yes |  | The log-probability of the token. |

### TrainingTokenUsage

- Kind: structure
- The token usage statistics for training operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trainingTokens` | integer | no |  | The number of training tokens consumed by the operation. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request is not valid. Check the request syntax and parameters. Examples include invalid sequence numbers, malformed client tokens, missing required fields, or invalid operation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakertrainingsessionruntime/service/2025-02-10/sagemakertrainingsessionruntime-2025-02-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
