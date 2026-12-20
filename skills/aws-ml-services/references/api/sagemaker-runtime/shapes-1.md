---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime/service/2017-05-13/sagemaker-runtime-2017-05-13.json
---

# Amazon SageMaker Runtime data types (sagemaker-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime/service/2017-05-13/sagemaker-runtime-2017-05-13.json#L1401-L1412 (shape `InternalStreamFailure`, lines 1401-1412 of the model file, verbatim):

```json
    "com.amazonaws.sagemakerruntime#InternalStreamFailure": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.sagemakerruntime#Message"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The stream processing failed because of an unknown error, exception or failure. Try your request again.</p>",
        "smithy.api#error": "server"
      }
    },
```

## Options / Props

### InternalDependencyException

- Kind: structure (error, server, HTTP 530)
- Your request caused an exception with an internal dependency. Contact customer support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### InternalFailure

- Kind: structure (error, server, HTTP 500)
- An internal failure occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### InternalStreamFailure

- Kind: structure (error, server)
- The stream processing failed because of an unknown error, exception or failure. Try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### ModelError

- Kind: structure (error, client, HTTP 424)
- Model (owned by the customer in the container) returned 4xx or 5xx error code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |
| `OriginalStatusCode` | integer | no |  | Original status code. |
| `OriginalMessage` | string | no | length 0..2048 | Original message. |
| `LogStreamArn` | string | no |  | The Amazon Resource Name (ARN) of the log stream. |

### ModelNotReadyException

- Kind: structure (error, client, HTTP 429)
- Either a serverless endpoint variant's resources are still being provisioned, or a multi-model endpoint is still downloading or loading the target model. Wait and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### ModelStreamError

- Kind: structure (error, client)
- An error occurred while streaming the response body. This error can have the following error codes:<br>ModelInvocationTimeExceeded<br>The model failed to finish sending the response within the timeout period allowed by Amazon SageMaker AI.<br>StreamBroken<br>The Transmission Control Protocol (TCP) connection between the client and the model was reset or closed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |
| `ErrorCode` | string | no |  | This error can have the following error codes:<br>ModelInvocationTimeExceeded<br>The model failed to finish sending the response within the timeout period allowed by Amazon SageMaker AI.<br>StreamBroken<br>The Transmission Control Protocol (TCP) connection between the client and the model was reset or closed. |

### PayloadPart

- Kind: structure
- A wrapper for pieces of the payload that's returned in response to a streaming inference request. A streaming inference response consists of one or more payload parts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bytes` | blob | no | sensitive | A blob that contains part of the response for your streaming inference request. |

### ResponseStream

- Kind: union
- A stream of payload parts. Each part contains a portion of the response for a streaming inference request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PayloadPart` | [PayloadPart](shapes-1.md#payloadpart) | no |  | A wrapper for pieces of the payload that's returned in response to a streaming inference request. A streaming inference response consists of one or more payload parts. |
| `ModelStreamError` | [ModelStreamError](shapes-1.md#modelstreamerror) | no |  | An error occurred while streaming the response body. This error can have the following error codes:<br>ModelInvocationTimeExceeded<br>The model failed to finish sending the response within the timeout period allowed by Amazon SageMaker AI.<br>StreamBroken<br>The Transmission Control Protocol (TCP) connection between the client and the model was reset or closed. |
| `InternalStreamFailure` | [InternalStreamFailure](shapes-1.md#internalstreamfailure) | no |  | The stream processing failed because of an unknown error, exception or failure. Try your request again. |

### ServiceUnavailable

- Kind: structure (error, server, HTTP 503)
- The service is unavailable. Try your call again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

### ValidationError

- Kind: structure (error, client, HTTP 400)
- Inspect your request and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..2048 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-runtime/service/2017-05-13/sagemaker-runtime-2017-05-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
