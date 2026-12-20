---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakerjobruntime/service/2026-02-01/sagemakerjobruntime-2026-02-01.json
---

# Sagemaker Job Runtime Service data types (sagemakerjobruntime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemakerjobruntime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakerjobruntime/service/2026-02-01/sagemakerjobruntime-2026-02-01.json#L4-L19 (shape `AccessDeniedException`, lines 4-19 of the model file, verbatim):

```json
    "com.amazonaws.sagemakerjobruntime#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.sagemakerjobruntime#FailureReason",
          "traits": {
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "You do not have permission to perform this operation.",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have permission to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024 |  |

### CompletionStatus

- Kind: enum
- Allowed target statuses for the CompleteTrajectory operation.

| Value | Description |
|---|---|
| `ready` | Trajectory completed successfully; sealed and eligible for reward submission. |
| `failed` | Trajectory failed; terminal state, no further processing. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024 |  |

### InternalServiceError

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024 |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024 |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024 |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled. Retry the request after a brief wait.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024 |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request is not valid. Check the request syntax and parameters

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes | length 0..1024 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakerjobruntime/service/2026-02-01/sagemakerjobruntime-2026-02-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
