---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-gateway-runtime/service/2026-10-01/sagemaker-gateway-runtime-2026-10-01.json
---

# Amazon SageMaker Gateway Runtime data types (sagemaker-gateway-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-gateway-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-gateway-runtime/service/2026-10-01/sagemaker-gateway-runtime-2026-10-01.json#L1206-L1220 (shape `PayloadPart`, lines 1206-1220 of the model file, verbatim):

```json
    "com.amazonaws.sagemakergatewayruntime#PayloadPart": {
      "type": "structure",
      "members": {
        "Bytes": {
          "target": "com.amazonaws.sagemakergatewayruntime#StreamChunkBlob",
          "traits": {
            "smithy.api#documentation": "The bytes of this part: a chunk of the model server's server-sent event\n(SSE) stream.",
            "smithy.api#eventPayload": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "A part of the streamed response."
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller is not authorized to invoke this gateway. Invoking requires the `sagemaker:InvokeGlobalInferenceGateway` permission, or `sagemaker:InvokeGlobalInferenceGatewayWithResponseStream` for the streaming operation, on the gateway ARN. A message starting `inference gateway` means the inference gateway serving the model refused the request with a 401 or 403, for example for its customer identity token. Its status code is in the message (the response status is 403), and up to 256 bytes of its error message are quoted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with a prefix such as `Global Inference Gateway:` or `inference gateway:` that says where the error came from. |

### BadGatewayException

- Kind: structure (error, server, HTTP 502)
- 502 -- The gateway could not get a usable response from the inference gateway. The `Message` prefix says why: \* `Global Inference Gateway: could not reach the inference gateway: <reason>` -- the request could not be sent, or the connection closed before a response arrived (for example, the connection failed, or the inference gateway closed it after reading the request). \* `Global Inference Gateway: timed out waiting for the inference gateway` -- on the buffered operation, the inference gateway stopped sending partway through the response body and the gateway's read timeout expired. (The same text on a GatewayTimeoutException means no response arrived.) \* Any other `Global Inference Gateway:` message -- the gateway ended a response before it was complete, for example because it exceeded the 10 MiB limit of the buffered operation, the request exceeded its maximum duration, or the inference gateway was taken out of service. \* `inference gateway: <status> <message>` -- the inference gateway serving the model returned a 502, 500, 503 or another 5xx error. Its status code is in the message (the response status is 502), and up to 256 bytes of its error message are quoted. \* `inference gateway: response ended unexpectedly` -- the inference gateway's connection failed while it was sending the response. The inference gateway names a component in the prefix when it reports one: `inference gateway (<component>):`, where the component is `config` (the inference gateway's configuration and proxy layer), `scheduler` (its request scheduler), `model selector` (its model selector) or `model server` (the model server). Not modeled as retryable: a 502 can mean the inference already ran, and the gateway may already have tried another inference gateway. Standard SDK retry modes may still retry a 5xx status, which would run (and bill) the inference again; set max attempts to 1 if a repeated inference is unacceptable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with a prefix such as `Global Inference Gateway:` or `inference gateway:` that says where the error came from. |

### GatewayTimeoutException

- Kind: structure (error, server, HTTP 504)
- 504 -- The inference gateway did not respond in time. The `Message` prefix says whose time limit expired: \* `Global Inference Gateway: timed out waiting for the inference gateway` -- the gateway's limit on the wait for the first part of the response. \* `inference gateway: <status> <message>` -- the inference gateway serving the model returned a 504, or a 408 because it timed out waiting for the request to arrive. Its status code is in the message (the response status is 504), and up to 256 bytes of its error message are quoted. The inference gateway names a component in the prefix when it reports one: `inference gateway (<component>):`, where the component is `config` (the inference gateway's configuration and proxy layer), `scheduler` (its request scheduler), `model selector` (its model selector) or `model server` (the model server). Not modeled as retryable: a timeout does not prove the inference did not run, and the gateway may already have tried another inference gateway. Standard SDK retry modes may still retry a 5xx status, which could run (and bill) the inference again; set max attempts to 1 if a repeated inference is unacceptable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with a prefix such as `Global Inference Gateway:` or `inference gateway:` that says where the error came from. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected internal failure occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with `Global Inference Gateway:`, because the Global Inference Gateway returns this error itself. |

### InternalStreamFailure

- Kind: structure (error, server)
- A failure after the stream started. The `Message` says where it came from: `Global Inference Gateway:` when a gateway time limit expired or the inference gateway was taken out of service, or `inference gateway: response ended unexpectedly` when the inference gateway's connection failed while it was sending the response. The stream ends after this event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the failure. It starts with `Global Inference Gateway:` or `inference gateway:`, which says where the failure came from. |

### ModelStreamError

- Kind: structure (error, client)
- Reserved for a model error during the stream. Not currently sent; a failure after the stream starts is reported as InternalStreamFailure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. |
| `ErrorCode` | [StreamErrorCode](shapes-1.md#streamerrorcode) | no |  | The error code: `StreamBroken` if the model server's stream broke before it completed, or `ModelInvocationTimeExceeded` if the model exceeded its allowed invocation time. |

### PayloadPart

- Kind: structure
- A part of the streamed response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bytes` | blob | no | sensitive | The bytes of this part: a chunk of the model server's server-sent event (SSE) stream. |

### PayloadTooLargeException

- Kind: structure (error, client, HTTP 413)
- The request body exceeds the 10 MiB limit. Reduce the size of the payload and send the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with `Global Inference Gateway:`, because the Global Inference Gateway returns this error itself. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- No gateway with this ID exists in this account and Region, or no target of the gateway serves the model named in the request body. A model that is served but has no available target right now returns ServiceUnavailableException instead. A message starting `inference gateway` means the inference gateway serving the model returned a 404; up to 256 bytes of its error message are quoted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with a prefix such as `Global Inference Gateway:` or `inference gateway:` that says where the error came from. |
| `ResourceId` | string | no |  | The ID of the resource that was not found: the gateway ID, or the model name. |
| `ResourceType` | string | no |  | The kind of resource that was not found: the gateway, or the model. |

### ResponseStream

- Kind: union
- The events in the response stream. The response arrives as PayloadPart events. A failure after the stream starts arrives as one InternalStreamFailure event, and then the stream ends.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PayloadPart` | [PayloadPart](shapes-1.md#payloadpart) | no |  | A part of the model server's response. |
| `ModelStreamError` | [ModelStreamError](shapes-1.md#modelstreamerror) | no |  | Reserved for a model error during the stream. Not currently sent. |
| `InternalStreamFailure` | [InternalStreamFailure](shapes-1.md#internalstreamfailure) | no |  | A failure after the stream started. The stream ends after this event. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is temporarily unable to serve the request, for example because no capacity is available for the requested model. The request was not dispatched for inference. A 503 returned by the inference gateway serving the model after dispatch is reported as BadGatewayException, with the 503 in its `Message`, not as this error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with `Global Inference Gateway:`, because the Global Inference Gateway returns this error itself. |

### StreamErrorCode

- Kind: enum
- The error codes a ModelStreamError can carry.

| Value | Description |
|---|---|
| `StreamBroken` | The model server's stream broke before it completed. |
| `ModelInvocationTimeExceeded` | The model exceeded its allowed invocation time mid-stream. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled before it was dispatched for inference. Retry the request with backoff, after the `Retry-After` seconds when the response carries one. A message starting `inference gateway` means the last inference gateway tried for the model returned a 429. The gateway may have tried others first, and they may have failed for other reasons. Up to 256 bytes of its error message are quoted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A description of the error. It starts with a prefix such as `Global Inference Gateway:` or `inference gateway:` that says where the error came from. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-gateway-runtime/service/2026-10-01/sagemaker-gateway-runtime-2026-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
