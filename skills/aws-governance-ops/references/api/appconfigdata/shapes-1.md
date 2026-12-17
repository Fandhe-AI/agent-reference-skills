---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigdata/service/2021-11-11/appconfigdata-2021-11-11.json
---

# AWS AppConfig Data data types (appconfigdata)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `appconfigdata`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigdata/service/2021-11-11/appconfigdata-2021-11-11.json#L1323-L1335 (shape `InternalServerException`, lines 1323-1335 of the model file, verbatim):

```json
    "com.amazonaws.appconfigdata#InternalServerException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.appconfigdata#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>There was an internal failure in the service.</p>",
        "smithy.api#error": "server",
        "smithy.api#httpError": 500
      }
    },
```

## Options / Props

### BadRequestDetails

- Kind: union
- Detailed information about the input that failed to satisfy the constraints specified by a call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvalidParameters` | map<string, [InvalidParameterDetail](shapes-1.md#invalidparameterdetail)> | no |  | One or more specified parameters are not valid for the call. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | string | no |  | Code indicating the reason the request was invalid. |
| `Details` | [BadRequestDetails](shapes-1.md#badrequestdetails) | no |  | Details describing why the request was invalid. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- There was an internal failure in the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidParameterDetail

- Kind: structure
- Information about an invalid parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Problem` | string | no |  | The reason the parameter is invalid. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `ResourceType` | string | no |  | The type of resource that was not found. |
| `ReferencedBy` | map<string, string> | no |  | A map indicating which parameters in the request reference the resource that was not found. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigdata/service/2021-11-11/appconfigdata-2021-11-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
