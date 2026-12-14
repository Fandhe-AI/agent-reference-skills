---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json
---

# Route53 Recovery Cluster data types (route53-recovery-cluster)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route53-recovery-cluster`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json#L32-L47 (shape `AccessDeniedException`, lines 32-47 of the model file, verbatim):

```json
    "com.amazonaws.route53recoverycluster#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.route53recoverycluster#String",
          "traits": {
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don't have sufficient permissions to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- There was a conflict with this request. Try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | Description of the ConflictException error |
| `resourceId` | string | yes |  | Identifier of the resource in use |
| `resourceType` | string | yes |  | Type of the resource in use |

### EndpointTemporarilyUnavailableException

- Kind: structure (error, server, HTTP 503)
- The cluster endpoint isn't available. Try another cluster endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- There was an unexpected error during processing of the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no | model default `0` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a routing control or control panel that was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | Hypothetical resource identifier that was not found |
| `resourceType` | string | yes |  | Hypothetical resource type that was not found |

### RoutingControl

- Kind: structure
- A routing control, which is a simple on/off switch that you can use to route traffic to cells. When a routing control state is set to ON, traffic flows to a cell. When the state is set to OFF, traffic does not flow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlPanelArn` | string | no | length 1..255; pattern `^[A-Za-z0-9:.\/_-]*$` | The Amazon Resource Name (ARN) of the control panel where the routing control is located. |
| `ControlPanelName` | string | no | length 1..64; pattern `^\S+$` | The name of the control panel where the routing control is located. Only ASCII characters are supported for control panel names. |
| `RoutingControlArn` | string | no | length 1..255; pattern `^[A-Za-z0-9:.\/_-]*$` | The Amazon Resource Name (ARN) of the routing control. |
| `RoutingControlName` | string | no | length 1..64; pattern `^\S+$` | The name of the routing control. |
| `RoutingControlState` | [RoutingControlState](shapes-1.md#routingcontrolstate) | no |  | The current state of the routing control. When a routing control state is set to ON, traffic flows to a cell. When the state is set to OFF, traffic does not flow. |
| `Owner` | string | no | length 12..1024; pattern `^\S+$` | The Amazon Web Services account ID of the routing control owner. |

### RoutingControlState

- Kind: enum

| Value | Description |
|---|---|
| `On` |  |
| `Off` |  |

### ServiceLimitExceededException

- Kind: structure (error, client, HTTP 402)
- The request can't update that many routing control states at the same time. Try again with fewer routing control states.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The resource identifier of the limit that was exceeded. |
| `resourceType` | string | no |  | The resource type of the limit that was exceeded. |
| `limitCode` | string | yes |  | The code of the limit that was exceeded. |
| `serviceCode` | string | yes |  | The service code of the limit that was exceeded. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because of request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no | model default `0` |  |

### UpdateRoutingControlStateEntry

- Kind: structure
- A routing control state entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutingControlArn` | string | yes | length 1..255; pattern `^[A-Za-z0-9:.\/_-]*$` | The Amazon Resource Name (ARN) for a routing control state entry. |
| `RoutingControlState` | [RoutingControlState](shapes-1.md#routingcontrolstate) | yes |  | The routing control state in a set of routing control state entries. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- There was a validation error on the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  |  |
| `fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  |  |

### ValidationExceptionField

- Kind: structure
- There was a validation error on the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The field that had the validation exception. |
| `message` | string | yes |  | Information about the validation exception. |

### ValidationExceptionReason

- Kind: enum
- Reason the request failed validation

| Value | Description |
|---|---|
| `unknownOperation` |  |
| `cannotParse` |  |
| `fieldValidationFailed` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
