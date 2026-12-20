---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-inference-router-runtime/service/2026-01-01/sagemaker-inference-router-runtime-2026-01-01.json
---

# Amazon SageMaker Inference Router Runtime data types (sagemaker-inference-router-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker-inference-router-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-inference-router-runtime/service/2026-01-01/sagemaker-inference-router-runtime-2026-01-01.json#L4-L22 (shape `AccessDeniedException`, lines 4-22 of the model file, verbatim):

```json
    "com.amazonaws.sagemakerinferencerouterruntime#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String",
          "traits": {
            "smithy.api#documentation": "<p>A message that describes the error.</p>",
            "smithy.api#length": {
              "max": 2048
            }
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don't have permission to perform this action. Check that the caller is allowed to invoke the inference router and every destination of the routing target.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform this action. Check that the caller is allowed to invoke the inference router and every destination of the routing target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

### InternalDependencyException

- Kind: structure (error, server, HTTP 530)
- The request failed because of an error in an internal dependency. Retry the request with exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

### InternalFailure

- Kind: structure (error, server, HTTP 500)
- An internal error occurred. Retry the request with exponential backoff. The Amazon Web Services SDKs and the Amazon Web Services CLI do this by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

### ModelError

- Kind: structure (error, client, HTTP 424)
- The model in the destination that served the request returned an error. Check `OriginalStatusCode`, `OriginalMessage`, and the destination's logs in Amazon CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |
| `OriginalStatusCode` | integer | no |  | The HTTP status code that the model container returned. |
| `OriginalMessage` | string | no |  | The error message that the model container returned. |
| `LogStreamArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon CloudWatch log stream for the destination that served the request. |

### ModelNotReadyException

- Kind: structure (error, client, HTTP 429)
- The destination isn't ready to serve the model, for example because an inference component has no copies. Retry the request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

### RequestTimeoutException

- Kind: structure (error, client, HTTP 408)
- The inference router didn't receive the complete request within 300 seconds of accepting it, for example because of a very slow upload. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is temporarily unavailable. For example, no destination of the routing target could serve the request, or a destination didn't respond. Retry the request with exponential backoff. The Amazon Web Services SDKs and the Amazon Web Services CLI do this by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because you exceeded the request rate for the inference router, or because a destination throttled the request. Retry the request with exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request isn't valid. Check the inference router name, the routing target name, and the request parameters, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length ..2048 | A message that describes the error. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-inference-router-runtime/service/2026-01-01/sagemaker-inference-router-runtime-2026-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
