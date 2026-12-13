---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewaymanagementapi/service/2018-11-29/apigatewaymanagementapi-2018-11-29.json
---

# AmazonApiGatewayManagementApi data types (apigatewaymanagementapi)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `apigatewaymanagementapi`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewaymanagementapi/service/2018-11-29/apigatewaymanagementapi-2018-11-29.json#L890-L898 (shape `ForbiddenException`, lines 890-898 of the model file, verbatim):

```json
    "com.amazonaws.apigatewaymanagementapi#ForbiddenException": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>The caller is not authorized to invoke this operation.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- The caller is not authorized to invoke this operation.

(no members)

### GoneException

- Kind: structure (error, client, HTTP 410)
- The connection with the provided id no longer exists.

(no members)

### Identity

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceIp` | string | yes |  | The source IP address of the TCP connection making the request to API Gateway. |
| `UserAgent` | string | yes |  | The User Agent of the API caller. |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- The client is sending more than the allowed number of requests per unit of time or the WebSocket client side buffer is full.

(no members)

### PayloadTooLargeException

- Kind: structure (error, client, HTTP 413)
- The data has exceeded the maximum size allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/apigatewaymanagementapi/service/2018-11-29/apigatewaymanagementapi-2018-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
