---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakertrainingsessionruntime/service/2025-02-10/sagemakertrainingsessionruntime-2025-02-10.json
---

# SageMaker Training Session Runtime operations (sagemakertrainingsessionruntime)

## Signature / Usage

Operations of `sagemakertrainingsessionruntime` (sdkId `SageMakerTrainingSessionRuntime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ExecuteSamplingOperation`

- Submits an asynchronous sampling operation to generate text or compute log-probabilities from the model associated with the specified training session. The session must be in `Running` or `Blocked` state. Use `GetSamplingOperationResult` to poll for the result.
- HTTP: `POST /v1/training-sessions/{trainingSessionName}/sampling-operations`
- CLI: `aws sagemakertrainingsessionruntime execute-sampling-operation`
- boto3: `execute_sampling_operation` (client `sagemakertrainingsessionruntime`)
- IAM actions: `sagemaker:ExecuteSamplingOperation`

Request (`ExecuteSamplingOperationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingSessionName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The name of the training session to sample from. |
| `operationConfig` | [SampleOperationConfig](shapes-1.md#sampleoperationconfig) | body | yes |  | The configuration for the sample operation. Specify either a sample configuration to generate text or a computeLogprobs configuration to compute token log-probabilities. |

Response (`ExecuteSamplingOperationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationId` | string | body | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The unique identifier for the submitted sample operation. Use this identifier with `GetSamplingOperationResult` to retrieve the operation status and result. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ExecuteSamplingOperation`, lines 251-284 of the model file, verbatim): Generate samples from a prompt

```json
          {
            "title": "Generate samples from a prompt",
            "documentation": "Generates completions for a tokenized prompt using the session's current weights. Generation behavior is controlled by `samplingParams`, and the operation is dispatched asynchronously.",
            "input": {
              "trainingSessionName": "my-training-session",
              "operationConfig": {
                "sample": {
                  "prompt": {
                    "chunks": [
                      {
                        "tokens": [
                          791,
                          6864,
                          315,
                          9822,
                          374
                        ],
                        "type": "encoded_text"
                      }
                    ]
                  },
                  "numSamples": 4,
                  "samplingParams": {
                    "maxTokens": 1024,
                    "temperature": 0.7,
                    "topP": 0.9
                  }
                }
              }
            },
            "output": {
              "operationId": "b2c3d4e5-6789-01bc-def0-234567890abc"
            }
          }
```

### `ExecuteTrainingOperation`

- Submits an asynchronous training operation to the specified training session. The service executes operations in sequence number order. The session must be in `Running` or `Blocked` state. Use `GetTrainingOperationResult` to poll for the result. Supported operation types: `forward`, `forwardBackward`, `optimizerStep`, `saveWeights`, `saveState`, and `loadState`.
- HTTP: `POST /v1/training-sessions/{trainingSessionName}/operations`
- CLI: `aws sagemakertrainingsessionruntime execute-training-operation`
- boto3: `execute_training_operation` (client `sagemakertrainingsessionruntime`)
- IAM actions: `sagemaker:ExecuteTrainingOperation`

Request (`ExecuteTrainingOperationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingSessionName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The name of the training session to submit the operation to. |
| `sequenceNumber` | integer | body | yes | range 1.. | The monotonically increasing sequence number that determines execution order. The training session processes operations strictly in sequence number order. If a gap exists, the session blocks until the missing operation arrives or times out. Must be at least 1. |
| `clientToken` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token and the same parameters, the service ignores the request but does not return an error. |
| `operationConfig` | [OperationConfig](shapes-1.md#operationconfig) | body | yes |  | The configuration that specifies the type and parameters of the training operation. Exactly one member of the union must be set. |

Response (`ExecuteTrainingOperationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationId` | string | body | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The unique identifier for the submitted operation. Use this identifier with `GetTrainingOperationResult` to retrieve the operation status and result. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ExecuteTrainingOperation`, lines 440-474 of the model file, verbatim): Run a forward and backward pass

```json
          {
            "title": "Run a forward and backward pass",
            "documentation": "Computes gradients for a batch of tokenized prompts and accumulates them into the session. Operations are applied in `sequenceNumber` order, so each call must supply the next number in the sequence.",
            "input": {
              "trainingSessionName": "my-training-session",
              "sequenceNumber": 1,
              "operationConfig": {
                "forwardBackward": {
                  "lossFnName": "cross_entropy",
                  "datumList": [
                    {
                      "modelInput": {
                        "chunks": [
                          {
                            "tokens": [
                              791,
                              6864,
                              315,
                              9822,
                              374,
                              12366
                            ],
                            "type": "encoded_text"
                          }
                        ]
                      }
                    }
                  ]
                }
              }
            },
            "output": {
              "operationId": "a1b2c3d4-5678-90ab-cdef-1234567890ab"
            }
          }
```

### `GetSamplingOperationResult`

- Retrieves the current status and result of a previously submitted sampling operation. Poll this operation until the status reaches a terminal state (Completed or Failed).
- HTTP: `GET /v1/training-sessions/{trainingSessionName}/sampling-operations/{operationId}`
- CLI: `aws sagemakertrainingsessionruntime get-sampling-operation-result`
- boto3: `get_sampling_operation_result` (client `sagemakertrainingsessionruntime`)
- IAM actions: `sagemaker:GetSamplingOperationResult`
- Read-only

Request (`GetSamplingOperationResultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingSessionName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The name of the training session that owns the sample operation. |
| `operationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the sample operation to retrieve, returned by `ExecuteSamplingOperation`. |

Response (`GetSamplingOperationResultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [RequestStatus](shapes-1.md#requeststatus) | body |  | The current status of the sample operation. Possible values are `Pending`, `InProgress`, `Completed`, or `Failed`. |
| `operationResult` | [SampleOperationResult](shapes-1.md#sampleoperationresult) | body |  | The result payload of the sample operation. The service populates this field only when the status is `Completed`. |
| `errorDetails` | string | body |  | A message describing why the sample operation failed. The service populates this field only when the status is `Failed`. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetSamplingOperationResult`, lines 825-857 of the model file, verbatim): Get the result of a sampling operation

```json
          {
            "title": "Get the result of a sampling operation",
            "documentation": "Retrieves the status and generated sequences for a sampling operation submitted with ExecuteSamplingOperation.",
            "input": {
              "trainingSessionName": "my-training-session",
              "operationId": "a1b2c3d4-5678-90ab-cdef-1234567890ab"
            },
            "output": {
              "status": "Completed",
              "operationResult": {
                "sample": {
                  "sequences": [
                    {
                      "stopReason": "stop",
                      "tokens": [
                        791,
                        6864,
                        315,
                        9822,
                        374,
                        12366,
                        13
                      ],
                      "tokenUsage": {
                        "prefill": 5,
                        "decode": 7
                      }
                    }
                  ]
                }
              }
            }
          }
```

### `GetTrainingOperationResult`

- Retrieves the current status and result of a previously submitted training operation. Poll this operation until the status reaches a terminal state (Completed, Failed, or Skipped).
- HTTP: `GET /v1/training-sessions/{trainingSessionName}/operations/{operationId}`
- CLI: `aws sagemakertrainingsessionruntime get-training-operation-result`
- boto3: `get_training_operation_result` (client `sagemakertrainingsessionruntime`)
- IAM actions: `sagemaker:GetTrainingOperationResult`
- Read-only

Request (`GetTrainingOperationResultInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingSessionName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The name of the training session that owns the operation. |
| `operationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The unique identifier of the operation to retrieve, returned by `ExecuteTrainingOperation`. |

Response (`GetTrainingOperationResultOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [RequestStatus](shapes-1.md#requeststatus) | body |  | The current status of the operation. Possible values are `Pending`, `InProgress`, `Completed`, `Failed`, or `Skipped`. |
| `operationResult` | [OperationResult](shapes-1.md#operationresult) | body |  | The result payload of the operation. The service populates this field only when the status is `Completed`. The populated member of the union corresponds to the operation type that was submitted. |
| `errorDetails` | string | body |  | A message describing why the operation failed. The service populates this field only when the status is `Failed`. |
| `tokenUsage` | [TrainingTokenUsage](shapes-1.md#trainingtokenusage) | body |  | The token usage statistics for metering purposes. The service populates this field for forward and forwardBackward operations upon completion. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetTrainingOperationResult`, lines 958-979 of the model file, verbatim): Get the result of a training operation

```json
          {
            "title": "Get the result of a training operation",
            "documentation": "Retrieves the status and result of a training operation submitted with ExecuteTrainingOperation.",
            "input": {
              "trainingSessionName": "my-training-session",
              "operationId": "a1b2c3d4-5678-90ab-cdef-1234567890ab"
            },
            "output": {
              "status": "Completed",
              "operationResult": {
                "forwardBackward": {
                  "lossFnOutputType": "logprobs",
                  "metrics": {
                    "loss": 1.8342
                  }
                }
              },
              "tokenUsage": {
                "trainingTokens": 4096
              }
            }
          }
```

### `SampleTrainingSession`

- Sends an inference request to the model associated with the specified training session and returns the response synchronously. The service passes the request and response bodies to and from the model without modification.
- HTTP: `POST /training-sessions/{trainingSessionName}/sample`
- CLI: `aws sagemakertrainingsessionruntime sample-training-session`
- boto3: `sample_training_session` (client `sagemakertrainingsessionruntime`)
- IAM actions: `sagemaker:CallWithBearerToken`, `sagemaker:SampleTrainingSession`

Request (`SampleTrainingSessionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingSessionName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The name of the training session whose model to invoke. |
| `contentType` | string | header `Content-Type` | no |  | The MIME type of the input data in the request body. |
| `accept` | string | header `Accept` | no |  | The desired MIME type of the inference body in the response. |
| `modelPackageArn` | string | header `X-Amzn-SageMaker-Model-Package` | no |  | The ARN of the model package whose checkpoint to invoke. |
| `body` | blob | payload | no | sensitive | The raw inference request body. |

Response (`SampleTrainingSessionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `contentType` | string | header `Content-Type` |  | The MIME type of the inference result in the response body. |
| `body` | blob | payload | sensitive | The raw inference response body from the model. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SampleTrainingSession`, lines 2078-2091 of the model file, verbatim): Sample from a training session

```json
          {
            "title": "Sample from a training session",
            "documentation": "Sends a chat completion request to the session's current weights and receives the complete response in a single payload.",
            "input": {
              "trainingSessionName": "my-training-session",
              "contentType": "application/json",
              "accept": "application/json",
              "body": "eyJtZXNzYWdlcyI6W3sicm9sZSI6InVzZXIiLCJjb250ZW50IjoiV2hhdCBpcyB0aGUgY2FwaXRhbCBvZiBGcmFuY2U/In1dLCJtYXhfdG9rZW5zIjoxMjh9"
            },
            "output": {
              "contentType": "application/json",
              "body": "eyJjaG9pY2VzIjpbeyJtZXNzYWdlIjp7InJvbGUiOiJhc3Npc3RhbnQiLCJjb250ZW50IjoiUGFyaXMifSwiZmluaXNoX3JlYXNvbiI6InN0b3AifV19"
            }
          }
```

### `SampleTrainingSessionWithResponseStream`

- Streams inference responses from the model associated with the specified training session. Use this operation for real-time token-by-token generation. The service passes the request body to the model without modification.
- HTTP: `POST /training-sessions/{trainingSessionName}/sample-with-response-stream`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `sample_training_session_with_response_stream` (client `sagemakertrainingsessionruntime`)
- IAM actions: `sagemaker:CallWithBearerToken`, `sagemaker:SampleTrainingSessionWithResponseStream`

Request (`SampleTrainingSessionWithResponseStreamInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `trainingSessionName` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9-]+$` | The name of the training session whose model to invoke. |
| `contentType` | string | header `Content-Type` | no |  | The MIME type of the input data in the request body. |
| `accept` | string | header `Accept` | no |  | The desired MIME type of the inference body in the response. |
| `modelPackageArn` | string | header `X-Amzn-SageMaker-Model-Package` | no |  | The ARN of the model package whose checkpoint to invoke. |
| `body` | blob | payload | no | sensitive | The raw inference request body. |

Response (`SampleTrainingSessionWithResponseStreamOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `contentType` | string | header `Content-Type` |  | The MIME type of the streaming inference result. |
| `body` | blob | payload | sensitive | The streaming inference response from the model, delivered as a series of chunks. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SampleTrainingSessionWithResponseStream`, lines 2194-2203 of the model file, verbatim): Stream samples from a training session

```json
          {
            "title": "Stream samples from a training session",
            "documentation": "Sends a chat completion request to the session's current weights and receives the response as a stream of payload chunks.",
            "input": {
              "trainingSessionName": "my-training-session",
              "contentType": "application/json",
              "accept": "application/json",
              "body": "eyJtZXNzYWdlcyI6W3sicm9sZSI6InVzZXIiLCJjb250ZW50IjoiV2hhdCBpcyB0aGUgY2FwaXRhbCBvZiBGcmFuY2U/In1dLCJtYXhfdG9rZW5zIjoxMjgsInN0cmVhbSI6dHJ1ZX0="
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakertrainingsessionruntime/service/2025-02-10/sagemakertrainingsessionruntime-2025-02-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemakertrainingsessionruntime/2025-02-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemakertrainingsessionruntime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
