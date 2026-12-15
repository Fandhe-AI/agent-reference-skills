---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer-data/service/2017-08-25/signer-data-2017-08-25.json
---

# AWS Signer Data Plane data types (signer-data)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `signer-data`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer-data/service/2017-08-25/signer-data-2017-08-25.json#L4-L19 (shape `AccessDeniedException`, lines 4-19 of the model file, verbatim):

```json
    "com.amazonaws.signerdata#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        },
        "code": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient permissions to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### InternalServiceErrorException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request contains invalid parameters or is malformed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `code` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer-data/service/2017-08-25/signer-data-2017-08-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
