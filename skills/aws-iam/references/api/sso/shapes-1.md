---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json
---

# AWS Single Sign-On data types (sso)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sso`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json#L176-L188 (shape `InvalidRequestException`, lines 176-188 of the model file, verbatim):

```json
    "com.amazonaws.sso#InvalidRequestException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.sso#ErrorDescription"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Indicates that a problem occurred with the input to the request. For example, a required\n      parameter might be missing or out of range.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### AccountInfo

- Kind: structure
- Provides information about your AWS account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The identifier of the AWS account that is assigned to the user. |
| `accountName` | string | no |  | The display name of the AWS account that is assigned to the user. |
| `emailAddress` | string | no | length 1..254 | The email address of the AWS account that is assigned to the user. |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- Indicates that a problem occurred with the input to the request. For example, a required parameter might be missing or out of range.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RoleCredentials

- Kind: structure
- Provides information about the role credentials that are assigned to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessKeyId` | string | no |  | The identifier used for the temporary security credentials. For more information, see [Using Temporary Security Credentials to Request Access to AWS Resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_use-resources.html) in the AWS IAM User Guide. |
| `secretAccessKey` | string | no | sensitive | The key that is used to sign the request. For more information, see [Using Temporary Security Credentials to Request Access to AWS Resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_use-resources.html) in the AWS IAM User Guide. |
| `sessionToken` | string | no | sensitive | The token used for temporary credentials. For more information, see [Using Temporary Security Credentials to Request Access to AWS Resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_use-resources.html) in the AWS IAM User Guide. |
| `expiration` | long | no | model default `0` | The date on which temporary security credentials expire. |

### RoleInfo

- Kind: structure
- Provides information about the role that is assigned to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `roleName` | string | no |  | The friendly name of the role that is assigned to the user. |
| `accountId` | string | no |  | The identifier of the AWS account assigned to the user. |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- Indicates that the request is being made too frequently and is more than what the server can handle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- Indicates that the request is not authorized. This can happen due to an invalid access token in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
