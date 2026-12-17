---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notificationscontacts/service/2018-05-10/notificationscontacts-2018-05-10.json
---

# AWS User Notifications Contacts data types (notificationscontacts)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `notificationscontacts`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notificationscontacts/service/2018-05-10/notificationscontacts-2018-05-10.json#L4-L19 (shape `AccessDeniedException`, lines 4-19 of the model file, verbatim):

```json
    "com.amazonaws.notificationscontacts#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.notificationscontacts#ErrorMessage",
          "traits": {
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient access to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting a resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The resource ID that prompted the conflict error. |
| `resourceType` | string | yes |  | The resource type that prompted the conflict error. |

### EmailContact

- Kind: structure
- An email contact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws:notifications-contacts::[0-9]{12}:emailcontact/[a-z0-9]{27}$` | The Amazon Resource Name (ARN) of the email contact. |
| `name` | string | yes | length 1..64; pattern `[\w-.~]+`; sensitive | The name of the email contact. |
| `address` | string | yes | length 6..254; pattern `^(.+)@(.+)$`; sensitive | The email address this email contact points to. The activation email and any subscribed emails are sent here. |
| `status` | string | yes |  | The status of the email contact. Only activated email contacts receive emails. |
| `creationTime` | timestamp | yes |  | The creation time of the resource. |
| `updateTime` | timestamp | yes |  | The time the resource was last updated. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Unexpected error during processing of request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Your request references a resource which does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource that wasn't found. |
| `resourceType` | string | yes |  | The type of resource that wasn't found. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- Request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource that exceeds the service quota. |
| `resourceType` | string | yes |  | The type of the resource that exceeds the service quota. |
| `serviceCode` | string | yes |  | The code for the service quota exceeded in [Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html). |
| `quotaCode` | string | yes |  | The code for the service quota in [Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/intro.html). |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | Identifies the service being throttled. |
| `quotaCode` | string | no |  | Identifies the quota that is being throttled. |
| `retryAfterSeconds` | integer | no |  | The number of seconds a client should wait before retrying the request. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason why your input is considered invalid. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of input fields that are invalid. |

### ValidationExceptionField

- Kind: structure
- Stores information about a field passed inside a request that resulted in an exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The field name where the invalid entry was detected. |
| `message` | string | yes |  | A message with the reason for the validation exception error. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `fieldValidationFailed` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/notificationscontacts/service/2018-05-10/notificationscontacts-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
