---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime-http2/service/2025-10-01/sagemaker-runtime-http2-2025-10-01.json
---

# Amazon SageMaker Runtime HTTP2 data types (sagemaker-runtime-http2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-runtime-http2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime-http2/service/2025-10-01/sagemaker-runtime-http2-2025-10-01.json#L2443-L2457 (shape `InternalStreamFailure`, lines 2443-2457 of the model file, verbatim):

```json
    "com.amazonaws.sagemakerruntimehttp2#InternalStreamFailure": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String",
          "traits": {
            "smithy.api#documentation": "<p>Error message.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Internal stream failure that occurs during streaming.</p>",
        "smithy.api#error": "server"
      }
    },
```

## Options / Props

### InputValidationError

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Error message. |
| `ErrorCode` | string | no |  | Error code. |

### InternalServerError

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Error message. |
| `ErrorCode` | string | no |  | Error code. |

### InternalStreamFailure

- Kind: structure (error, server)
- Internal stream failure that occurs during streaming.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Error message. |

### ModelError

- Kind: structure (error, client, HTTP 424)
- An error occurred while processing the model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Error message. |
| `OriginalStatusCode` | integer | no |  | HTTP status code returned by model. |
| `OriginalMessage` | string | no |  | Original error message from the model. |
| `LogStreamArn` | string | no |  | CloudWatch log stream ARN. |
| `ErrorCode` | string | no |  | Error code. |

### ModelStreamError

- Kind: structure (error, client)
- Model stream error that occurs during streaming.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Error message. |
| `ErrorCode` | string | no |  | Error code. |

### RequestPayloadPart

- Kind: structure
- Request payload part structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bytes` | blob | no | sensitive | The payload bytes. |
| `DataType` | string | no | pattern `^(UTF8)$\|^(BINARY)$` | Data type header. Can be one of these possible values: "UTF8", "BINARY". |
| `CompletionState` | string | no | pattern `^(PARTIAL)$\|^(COMPLETE)$` | Completion state header. Can be one of these possible values: "PARTIAL", "COMPLETE". |
| `P` | string | no |  | Padding string for alignment. |

### RequestStreamEvent

- Kind: union
- Request stream event union.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PayloadPart` | [RequestPayloadPart](shapes-1.md#requestpayloadpart) | no |  | Payload part event. |

### ResponsePayloadPart

- Kind: structure
- Response payload part structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bytes` | blob | no | sensitive | The payload bytes. |
| `DataType` | string | no | pattern `^(UTF8)$\|^(BINARY)$` | Data type header. Can be one of these possible values: "UTF8", "BINARY". |
| `CompletionState` | string | no | pattern `^(PARTIAL)$\|^(COMPLETE)$` | Completion state header. Can be one of these possible values: "PARTIAL", "COMPLETE". |
| `P` | string | no |  | Padding string for alignment. |

### ResponseStreamEvent

- Kind: union
- Response stream event union.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PayloadPart` | [ResponsePayloadPart](shapes-1.md#responsepayloadpart) | no |  | Payload part event. |
| `ModelStreamError` | [ModelStreamError](shapes-1.md#modelstreamerror) | no |  | Model stream error event. |
| `InternalStreamFailure` | [InternalStreamFailure](shapes-1.md#internalstreamfailure) | no |  | Internal stream failure event. |

### ServiceUnavailableError

- Kind: structure (error, server, HTTP 503)
- The request has failed due to a temporary failure of the server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | Error message. |
| `ErrorCode` | string | no |  | Error code. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime-http2/service/2025-10-01/sagemaker-runtime-http2-2025-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
