---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/aiops/service/2018-05-10/aiops-2018-05-10.json
---

# AWS AI Ops data types (aiops)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `aiops`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/aiops/service/2018-05-10/aiops-2018-05-10.json#L873-L885 (shape `AccessDeniedException`, lines 873-885 of the model file, verbatim):

```json
    "com.amazonaws.aiops#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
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
| `message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This operation couldn't be completed because of a conflict in resource states.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CrossAccountConfiguration

- Kind: structure
- This structure contains information about the cross-account configuration in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceRoleArn` | string | no | length 20..2048; pattern `^arn:.*$` | The ARN of an existing role which will be used to do investigations on your behalf. |

### EncryptionConfiguration

- Kind: structure
- Use this structure to specify a customer managed KMS key to use to encrypt investigation data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [EncryptionConfigurationType](shapes-1.md#encryptionconfigurationtype) | no |  | Displays whether investigation data is encrypted by a customer managed key or an Amazon Web Services owned key. |
| `kmsKeyId` | string | no | length 1..256; pattern `^arn:.*$` | If the investigation group uses a customer managed key for encryption, this field displays the ID of that key. |

### EncryptionConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_KEY` |  |
| `CUSTOMER_MANAGED_KMS_KEY` |  |

### ForbiddenException

- Kind: structure (error, client, HTTP 403)
- Access id denied for this operation, or this operation is not valid for the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. You can try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ListInvestigationGroupsModel

- Kind: structure
- This structure contains information about one investigation group in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:(aws\|aws-us-gov\|aws-cn\|aws-iso\|aws-iso-b):aiops:[a-zA-Z0-9-]*:[0-9]{12}:investigation-group\/[A-Za-z0-9]{16}$` | The Amazon Resource Name (ARN) of the investigation group. |
| `name` | string | no | length 1..512; pattern `^[\-_A-Za-z0-9\[\]\(\)\{\}\.: ]+$` | The name of the investigation group. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This request exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `resourceId` | string | no |  | The resource that caused the quota exception. |
| `resourceType` | string | no |  | The type of resource that caused the quota exception. |
| `serviceCode` | string | no |  | This name of the service associated with the error. |
| `quotaCode` | string | no |  | This quota that was exceeded. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled because of quota limits. You can try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- This operation or its parameters aren't formatted correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/aiops/service/2018-05-10/aiops-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
