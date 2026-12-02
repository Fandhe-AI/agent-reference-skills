---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access/service/2018-05-10/account-access-2018-05-10.json
---

# Account Access data types (account-access)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `account-access`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access/service/2018-05-10/account-access-2018-05-10.json#L421-L432 (shape `AlreadyCreatedException`, lines 421-432 of the model file, verbatim):

```json
    "com.amazonaws.accountaccess#AlreadyCreatedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The resource you are trying to create already exists. To retrieve the existing resource, use the corresponding Get operation.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AlreadyCreatedException

- Kind: structure (error, client, HTTP )
- The resource you are trying to create already exists. To retrieve the existing resource, use the corresponding Get operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ApplicationSummary

- Kind: structure
- Contains summary information about an account access manager application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationArn` | string | yes | length 49..2048; pattern `^arn:[a-z0-9-]+:account-access:[a-z0-9]+(-[a-z0-9]+)*:[0-9]{12}:application/[a-zA-Z0-9-]+$` | The ARN of the application. |
| `tenantId` | string | no |  | The tenant identifier associated with the application. |
| `createdAt` | timestamp | yes |  | The date and time when the application was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the application was last updated. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Entitlement

- Kind: union
- Specifies the entitlement configuration for an account access manager application, defining which principal can assume which IAM role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalRole` | [PrincipalRoleEntitlement](shapes-1.md#principalroleentitlement) | no |  | The principal-to-role mapping for the entitlement. |

### EntitlementDetails

- Kind: union
- Contains detailed information about an entitlement, including the principal, IAM role, and target account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalRole` | [PrincipalRoleEntitlementDetails](shapes-1.md#principalroleentitlementdetails) | no |  | The principal-to-role mapping details for the entitlement, including the target account. |

### EntitlementFilter

- Kind: structure
- Specifies filter criteria for listing entitlements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalRole` | [PrincipalRoleEntitlementFilter](shapes-1.md#principalroleentitlementfilter) | no |  | The principal-to-role filter criteria for narrowing entitlement results. |

### EntitlementSummary

- Kind: union
- Contains summary information about an entitlement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principalRole` | [PrincipalRoleEntitlementSummary](shapes-1.md#principalroleentitlementsummary) | no |  | The principal-to-role mapping summary for the entitlement. |

### EntitlementsListMember

- Kind: structure
- Contains information about an entitlement in a list result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entitlementId` | string | yes |  | The unique identifier of the entitlement. |
| `entitlement` | [EntitlementSummary](shapes-1.md#entitlementsummary) | yes |  | The summary information for the entitlement. |
| `createdAt` | timestamp | yes |  | The date and time when the entitlement was created. |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `AUTHORIZATION_ERROR` |  |
| `RESOURCE_NOT_FOUND_ERROR` |  |
| `SERVICE_QUOTA_EXCEEDED_ERROR` |  |
| `INTERNAL_SERVICE_ERROR` |  |

### ErrorDetails

- Kind: structure
- Contains information about an error that occurred during application processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ErrorCode](shapes-1.md#errorcode) | yes |  | The error code that identifies the type of error. |
| `message` | string | yes |  | A human-readable message that describes the error. |

### IdentityCenter

- Kind: structure
- Specifies the IAM Identity Center instance to use as the identity source for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceArn` | string | yes | length 10..1224; pattern `^arn:[a-z0-9-]+:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance. |

### IdentityCenterDetails

- Kind: structure
- Contains detailed information about the IAM Identity Center configuration for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceArn` | string | yes | length 10..1224; pattern `^arn:[a-z0-9-]+:sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance. |
| `applicationArn` | string | no | length 10..1224; pattern `^arn:[a-z0-9-]+:sso::[0-9]{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the IAM Identity Center application created for this account access manager application. |

### IdentityCenterPrincipal

- Kind: union
- Identifies a user or group from IAM Identity Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The unique identifier of a user in IAM Identity Center. |
| `groupId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The unique identifier of a group in IAM Identity Center. |

### IdentityCenterPrincipalFilter

- Kind: union
- Specifies filter criteria for an IAM Identity Center principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The unique identifier of a user in IAM Identity Center to filter by. |
| `groupId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The unique identifier of a group in IAM Identity Center to filter by. |

### IdentitySource

- Kind: union
- Specifies the identity source for an account access manager application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenter` | [IdentityCenter](shapes-1.md#identitycenter) | no |  | The IAM Identity Center instance to use as the identity source. |

### IdentitySourceDetails

- Kind: union
- Contains detailed information about the identity source for an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenter` | [IdentityCenterDetails](shapes-1.md#identitycenterdetails) | no |  | The IAM Identity Center configuration details for the identity source. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred. Try your request again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Principal

- Kind: union
- Identifies a principal (user or group) that can be granted entitlements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenter` | [IdentityCenterPrincipal](shapes-1.md#identitycenterprincipal) | no |  | The IAM Identity Center principal (user or group). |

### PrincipalFilter

- Kind: union
- Specifies filter criteria for a principal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenter` | [IdentityCenterPrincipalFilter](shapes-1.md#identitycenterprincipalfilter) | no |  | The IAM Identity Center principal filter criteria. |

### PrincipalRoleEntitlement

- Kind: structure
- Specifies a principal-to-role entitlement that grants an IAM Identity Center principal permission to assume an IAM role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | [Principal](shapes-1.md#principal) | yes |  | The principal (user or group) that is granted access to assume the IAM role. |
| `roleArn` | string | yes | pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/([a-zA-Z0-9+=,.@_-]+/)*[a-zA-Z0-9+=,.@_-]+$` | The ARN of the IAM role that the principal can assume. |

### PrincipalRoleEntitlementDetails

- Kind: structure
- Contains detailed information about a principal-to-role entitlement, including the target account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | [Principal](shapes-1.md#principal) | yes |  | The principal (user or group) that is granted access to assume the IAM role. |
| `roleArn` | string | yes | pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/([a-zA-Z0-9+=,.@_-]+/)*[a-zA-Z0-9+=,.@_-]+$` | The ARN of the IAM role that the principal can assume. |
| `account` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The 12-digit Amazon Web Services account ID where the IAM role resides. |
| `accountName` | string | no |  | The friendly name of the Amazon Web Services account where the IAM role resides. |

### PrincipalRoleEntitlementFilter

- Kind: structure
- Specifies filter criteria for principal-to-role entitlements. All specified criteria must match for an entitlement to be returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | [PrincipalFilter](shapes-1.md#principalfilter) | no |  | The principal to filter entitlements by. |
| `roleArn` | string | no | pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/([a-zA-Z0-9+=,.@_-]+/)*[a-zA-Z0-9+=,.@_-]+$` | The IAM role ARN to filter entitlements by. |
| `account` | string | no | length 12..12; pattern `^[0-9]{12}$` | The 12-digit Amazon Web Services account ID to filter entitlements by. |

### PrincipalRoleEntitlementSummary

- Kind: structure
- Contains summary information about a principal-to-role entitlement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `principal` | [Principal](shapes-1.md#principal) | yes |  | The principal (user or group) that is granted access to assume the IAM role. |
| `roleArn` | string | yes | pattern `^arn:[a-z0-9-]+:iam::[0-9]{12}:role/([a-zA-Z0-9+=,.@_-]+/)*[a-zA-Z0-9+=,.@_-]+$` | The ARN of the IAM role that the principal can assume. |
| `account` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The 12-digit Amazon Web Services account ID where the IAM role resides. |
| `accountName` | string | no |  | The friendly name of the Amazon Web Services account where the IAM role resides. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist. Verify that the resource identifier is correct and that the resource exists in the current Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeds a service quota for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `ACTIVE` |  |
| `DELETE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Try your request again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input does not satisfy the constraints specified by the service. Check your request parameters and retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access/service/2018-05-10/account-access-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
