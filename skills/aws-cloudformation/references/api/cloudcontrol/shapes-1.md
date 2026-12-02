---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json
---

# AWS Cloud Control API data types (cloudcontrol)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudcontrol`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json#L4-L20 (shape `AlreadyExistsException`, lines 4-20 of the model file, verbatim):

```json
    "com.amazonaws.cloudcontrol#AlreadyExistsException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.cloudcontrol#ErrorMessage"
        }
      },
      "traits": {
        "aws.protocols#awsQueryError": {
          "code": "AlreadyExistsException",
          "httpResponseCode": 400
        },
        "smithy.api#documentation": "<p>The resource with the name requested already exists.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### AlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- The resource with the name requested already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ClientTokenConflictException

- Kind: structure (error, client, HTTP 409)
- The specified client token has already been used in another resource request.<br>It's best practice for client tokens to be unique for each resource operation request. However, client token expire after 36 hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ConcurrentModificationException

- Kind: structure (error, server, HTTP 500)
- The resource is currently being modified by another operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ConcurrentOperationException

- Kind: structure (error, client, HTTP 409)
- Another resource operation is currently being performed on this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### GeneralServiceException

- Kind: structure (error, client, HTTP 400)
- The resource handler has returned that the downstream service generated an error that doesn't map to any other handler error code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### HandlerFailureException

- Kind: structure (error, server, HTTP 502)
- The resource handler has failed without a returning a more specific error code. This can include timeouts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### HandlerInternalFailureException

- Kind: structure (error, server, HTTP 502)
- The resource handler has returned that an unexpected error occurred within the resource handler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### HookProgressEvent

- Kind: structure
- Represents the current status of applicable Hooks for a resource operation request. It contains list of Hook invocation information for the resource specified in the request since the same target can invoke multiple Hooks. For more information, see [Managing resource operation requests with Amazon Web Services Cloud Control API](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-manage-requests.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HookTypeName` | string | no | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The type name of the Hook being invoked. |
| `HookTypeVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The type version of the Hook being invoked. |
| `HookTypeArn` | string | no | length 1..2048; pattern `^arn:aws.*:.+:.*:.*:.+$` | The ARN of the Hook being invoked. |
| `InvocationPoint` | string | no | length 1..128; pattern `^[-A-Za-z_]+$` | States whether the Hook is invoked before or after resource provisioning. |
| `HookStatus` | string | no | length 1..128; pattern `^[-A-Za-z_]+$` | The status of the Hook invocation. The following are potential statuses:<br>- `HOOK_PENDING`: The Hook was added to the invocation plan, but not yet invoked.<br>- `HOOK_IN_PROGRESS`: The Hook was invoked, but hasn't completed.<br>- `HOOK_COMPLETE_SUCCEEDED`: The Hook invocation is complete with a successful result.<br>- `HOOK_COMPLETE_FAILED`: The Hook invocation is complete with a failed result.<br>- `HOOK_FAILED`: The Hook invocation didn't complete successfully. |
| `HookEventTime` | timestamp | no |  | The time that the Hook invocation request initiated. |
| `HookStatusMessage` | string | no | length 0..2048; pattern `^[\s\S]*$` | The message explaining the current Hook status. |
| `FailureMode` | string | no | length 1..128; pattern `^[-A-Za-z_]+$` | The failure mode of the invocation. The following are the potential statuses:<br>- `FAIL`: This will fail the Hook invocation and the request associated with it.<br>- `WARN`: This will fail the Hook invocation, but not the request associated with it. |

### InvalidCredentialsException

- Kind: structure (error, client, HTTP 401)
- The resource handler has returned that the credentials provided by the user are invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- The resource handler has returned that invalid input from the user has generated a generic exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### NetworkFailureException

- Kind: structure (error, server, HTTP 502)
- The resource handler has returned that the request couldn't be completed due to networking issues, such as a failure to receive a response from the server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### NotStabilizedException

- Kind: structure (error, client, HTTP 400)
- The resource handler has returned that the downstream resource failed to complete all of its ready-state checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### NotUpdatableException

- Kind: structure (error, client, HTTP 400)
- One or more properties included in this resource operation are defined as create-only, and therefore can't be updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### PrivateTypeException

- Kind: structure (error, client, HTTP 400)
- Cloud Control API hasn't received a valid response from the resource handler, due to a configuration error. This includes issues such as the resource handler returning an invalid response, or timing out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ProgressEvent

- Kind: structure
- Represents the current status of a resource operation request. For more information, see [Managing resource operation requests](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-manage-requests.html) in the Amazon Web Services Cloud Control API User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | no | length 10..196; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}$` | The name of the resource type used in the operation. |
| `Identifier` | string | no | length 1..1024; pattern `^.+$` | The primary identifier for the resource.<br>Note:<br>In some cases, the resource identifier may be available before the resource operation has reached a status of `SUCCESS`. |
| `RequestToken` | string | no | length 1..128; pattern `^[-A-Za-z0-9+/=]+$` | The unique token representing this resource operation request.<br>Use the `RequestToken` with [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) to return the current status of a resource operation request. |
| `HooksRequestToken` | string | no | length 1..128; pattern `^[-A-Za-z0-9+/=]+$` | The unique token representing the Hooks operation for the request. |
| `Operation` | string | no |  | The resource operation type. |
| `OperationStatus` | string | no |  | The current status of the resource operation request.<br>- `PENDING`: The resource operation hasn't yet started.<br>- `IN_PROGRESS`: The resource operation is currently in progress.<br>- `SUCCESS`: The resource operation has successfully completed.<br>- `FAILED`: The resource operation has failed. Refer to the error code and status message for more information.<br>- `CANCEL_IN_PROGRESS`: The resource operation is in the process of being canceled.<br>- `CANCEL_COMPLETE`: The resource operation has been canceled. |
| `EventTime` | timestamp | no |  | When the resource operation request was initiated. |
| `ResourceModel` | string | no | length 1..262144; pattern `^[\s\S]*$`; sensitive | A JSON string containing the resource model, consisting of each resource property and its current value. |
| `StatusMessage` | string | no | length 0..2048; pattern `^[\s\S]*$` | Any message explaining the current status. |
| `ErrorCode` | string | no |  | For requests with a status of `FAILED`, the associated error code.<br>For error code definitions, see [Handler error codes](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test-contract-errors.html) in the CloudFormation Command Line Interface User Guide for Extension Development. |
| `RetryAfter` | timestamp | no |  | When to next request the status of this resource operation request. |

### RequestTokenNotFoundException

- Kind: structure (error, client, HTTP 404)
- A resource operation with the specified request token can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- The resource is temporarily unavailable to be acted upon. For example, if the resource is currently undergoing an operation and can't be acted upon until that operation is finished.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ResourceDescription

- Kind: structure
- Represents information about a provisioned resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no | length 1..1024; pattern `^.+$` | The primary identifier for the resource.<br>For more information, see [Identifying resources](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-identifier.html) in the Amazon Web Services Cloud Control API User Guide. |
| `Properties` | string | no | length 1..262144; pattern `^[\s\S]*$`; sensitive | A list of the resource properties and their current values. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A resource with the specified identifier can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ResourceRequestStatusFilter

- Kind: structure
- The filter criteria to use in determining the requests returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operations` | list<string> | no |  | The operation types to include in the filter. |
| `OperationStatuses` | list<string> | no |  | The operation statuses to include in the filter.<br>- `PENDING`: The operation has been requested, but not yet initiated.<br>- `IN_PROGRESS`: The operation is in progress.<br>- `SUCCESS`: The operation completed.<br>- `FAILED`: The operation failed.<br>- `CANCEL_IN_PROGRESS`: The operation is in the process of being canceled.<br>- `CANCEL_COMPLETE`: The operation has been canceled. |

### ServiceInternalErrorException

- Kind: structure (error, server, HTTP 502)
- The resource handler has returned that the downstream service returned an internal error, typically with a `5XX HTTP` status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ServiceLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The resource handler has returned that a non-transient resource limit was reached on the service side.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### TypeNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified extension doesn't exist in the CloudFormation registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

### UnsupportedActionException

- Kind: structure (error, client, HTTP 405)
- The specified resource doesn't support this resource operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^.+$` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudcontrol/service/2021-09-30/cloudcontrol-2021-09-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
