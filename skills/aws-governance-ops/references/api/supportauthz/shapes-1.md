---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/supportauthz/service/2026-06-30/supportauthz-2026-06-30.json
---

# SupportAuthZ data types (supportauthz)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `supportauthz`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/supportauthz/service/2026-06-30/supportauthz-2026-06-30.json#L1369-L1382 (shape `SigningKeyInfo`, lines 1369-1382 of the model file, verbatim):

```json
    "com.amazonaws.supportauthz#SigningKeyInfo": {
      "type": "union",
      "members": {
        "kmsKey": {
          "target": "com.amazonaws.supportauthz#KmsKeyArn",
          "traits": {
            "smithy.api#documentation": "<p>The ARN of the AWS KMS key used to sign the permit. The key must have key spec ECC_NIST_P384 and key usage SIGN_VERIFY.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The signing key used to cryptographically sign a support permit.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permissions to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ActionSet

- Kind: union
- The set of actions authorized by a permit. Specify either all actions or a list of specific actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allActions` | unit | no |  | Authorizes all available support actions. |
| `actions` | list<string> | no | length 1..10 | A list of specific support actions to authorize. Maximum of 10 actions. |

### ActionSummary

- Kind: structure
- A summary of a support action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | yes | length 3..255; pattern `^[a-z][a-z0-9-]*:[A-Za-z0-9_.-]+$` | The name of the support action. |
| `service` | string | yes | length 1..256; pattern `^[a-zA-Z0-9-]+$` | The AWS service associated with the support action. |
| `description` | string | yes | length 1..10240 | A description of what the support action does. |

### Condition

- Kind: union
- A time-window condition that constrains when a support permit is valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowAfter` | timestamp | no |  | The earliest time at which the permit becomes valid. |
| `allowBefore` | timestamp | no |  | The latest time at which the permit remains valid. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that caused the conflict. |
| `resourceType` | string | yes |  | The type of the resource that caused the conflict. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### Permit

- Kind: structure
- The permit definition specifying the authorized actions, resources, and time-window conditions for a support operator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actions` | [ActionSet](shapes-1.md#actionset) | yes |  | The set of actions that the support operator is authorized to perform. |
| `resources` | [ResourceSet](shapes-1.md#resourceset) | yes |  | The set of resources that the support operator is authorized to act upon. |
| `conditions` | list<[Condition](shapes-1.md#condition)> | no | length ..2 | The time-window conditions that constrain when the permit is valid. Maximum of 2 conditions. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that was not found. |
| `resourceType` | string | yes |  | The type of the resource that was not found. |

### ResourceSet

- Kind: union
- The set of resources authorized by a permit. Specify either all resources in the Region or a list of specific resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allResourcesInRegion` | unit | no |  | Authorizes the support operator to act on all resources in the Region. |
| `resources` | list<string> | no | length 1..5 | A list of specific resource identifiers that the support operator is authorized to act upon. Maximum of 5 resources. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeds a service quota for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that exceeded the quota. |
| `resourceType` | string | yes |  | The type of the resource that exceeded the quota. |
| `serviceCode` | string | yes |  | The service code of the originating service. |
| `quotaCode` | string | yes |  | The quota code of the exceeded quota. |

### SigningKeyInfo

- Kind: union
- The signing key used to cryptographically sign a support permit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKey` | string | no | length 1..512; pattern `^[a-zA-Z0-9/:_-]{1,512}$` | The ARN of the AWS KMS key used to sign the permit. The key must have key spec ECC_NIST_P384 and key usage SIGN_VERIFY. |

### SupportPermitRequest

- Kind: structure
- A permit request from an AWS support operator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestArn` | string | yes | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The ARN of the permit request. |
| `permit` | [Permit](shapes-1.md#permit) | yes |  | The permit definition requested by the operator. |
| `supportCaseDisplayId` | string | yes | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The display identifier of the support case associated with the request. |
| `status` | [SupportPermitRequestStatus](shapes-1.md#supportpermitrequeststatus) | yes |  | The current status of the permit request. |
| `createdAt` | timestamp | yes |  | The timestamp when the request was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the request was last updated. |

### SupportPermitRequestStatus

- Kind: enum
- The status of a support permit request.

| Value | Description |
|---|---|
| `PENDING` | The request is pending customer review. |
| `ACCEPTED` | The request has been accepted. |
| `REJECTED` | The request has been rejected. |
| `CANCELLED` | The request has been cancelled. |

### SupportPermitStatus

- Kind: enum
- The status of a support permit.

| Value | Description |
|---|---|
| `ACTIVE` | The permit is active and can be used by the support operator. |
| `INACTIVE` | The permit is inactive and cannot be used. |
| `DELETING` | The permit is being deleted. |

### SupportPermitSummary

- Kind: structure
- A summary of a support permit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | The name of the support permit. |
| `arn` | string | yes | length 1..512; pattern `^arn:[a-z0-9-]+:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The ARN of the support permit. |
| `permit` | [Permit](shapes-1.md#permit) | yes |  | The permit definition. |
| `status` | [SupportPermitStatus](shapes-1.md#supportpermitstatus) | yes |  | The current status of the support permit. |
| `signingKeyInfo` | [SigningKeyInfo](shapes-1.md#signingkeyinfo) | yes |  | The signing key information for the permit. |
| `createdAt` | timestamp | yes |  | The timestamp when the permit was created. |
| `supportCaseDisplayId` | string | no | length 1..512; pattern `^[a-zA-Z0-9:/-]{1,512}$` | The display identifier of the support case associated with the permit. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request rate exceeded the allowed limit. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### ValidationException

- Kind: structure (error, client)
- The input fails to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of fields that fail validation. Each entry identifies the field and the reason for the constraint violation. |

### ValidationExceptionField

- Kind: structure
- Describes one specific validation failure for an input member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | A JSONPointer expression to the structure member whose value failed to satisfy the modeled constraints. |
| `message` | string | yes |  | A detailed description of the validation failure. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/supportauthz/service/2026-06-30/supportauthz-2026-06-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
