---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json
---

# Account Access Runtime data types (account-access-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `account-access-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json#L433-L443 (shape `AccessType`, lines 433-443 of the model file, verbatim):

```json
    "com.amazonaws.accountaccessruntime#AccessType": {
      "type": "enum",
      "members": {
        "PROGRAMMATIC_ACCESS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PROGRAMMATIC_ACCESS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You are authenticated but not authorized to perform the requested action, such as assuming a role that you aren't entitled to. This error returns an HTTP 403 status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccessDetails

- Kind: structure
- Describes a role that you can access, including the Amazon Web Services account that contains the role and the role's ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The 12-digit identifier of the Amazon Web Services account that contains the role. |
| `accountName` | string | no |  | The display name of the Amazon Web Services account, if available. This value can be absent when the account name can't be resolved. |
| `roleArn` | string | yes |  | The Amazon Resource Name (ARN) of the role that you can access. |

### AccessType

- Kind: enum

| Value | Description |
|---|---|
| `PROGRAMMATIC_ACCESS` |  |

### CredentialsDetails

- Kind: union
- The temporary credentials returned for a role. Only one member is set, depending on the type of access that you requested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `programmaticAccess` | [ProgrammaticAccessDetails](shapes-1.md#programmaticaccessdetails) | no | sensitive | The access key credentials returned for programmatic access with the CLI or an Amazon Web Services SDK. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal server error occurred. Retry the request. If the problem persists, contact Amazon Web Services Support. This error returns an HTTP 500 status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ProgrammaticAccessDetails

- Kind: structure
- A set of temporary Amazon Web Services credentials for programmatic access. Treat these values as sensitive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | yes |  | The access key ID for the temporary credentials. |
| `secretAccessKey` | string | yes |  | The secret access key for the temporary credentials. Treat this value as a secret. |
| `sessionToken` | string | yes |  | The session token that you must include along with the access key ID and secret access key when you make requests with the temporary credentials. |
| `expiresAt` | timestamp | yes |  | The date and time when the temporary credentials expire, after which they can no longer be used. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request rate exceeded the allowed limit. Reduce your request rate, and then retry the request. This error returns an HTTP 429 status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- The bearer token is missing, invalid, or expired. Obtain a new token, and then retry the request. This error returns an HTTP 401 status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request is missing a required parameter, or a parameter value doesn't satisfy its constraints, such as its length or pattern. Correct the input, and then retry the request. This error returns an HTTP 400 status code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
