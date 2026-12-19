---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/uxc/service/2024-07-01/uxc-2024-07-01.json
---

# AWS User Experience Customization data types (uxc)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `uxc`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/uxc/service/2024-07-01/uxc-2024-07-01.json#L395-L410 (shape `AccessDeniedException`, lines 395-410 of the model file, verbatim):

```json
    "com.amazonaws.uxc#AccessDeniedException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String",
          "traits": {
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You don't have sufficient access to perform this operation. Verify that your IAM policy includes the required <code>uxc:</code> permissions for the operation that you are calling. For more information on IAM permissions, see <a href=\"https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/security-iam-awsmanpol.html\">Amazon Web Services managed policies for Amazon Web Services Management Console</a>.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this operation. Verify that your IAM policy includes the required `uxc:` permissions for the operation that you are calling. For more information on IAM permissions, see [Amazon Web Services managed policies for Amazon Web Services Management Console](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/security-iam-awsmanpol.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountColor

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `pink` |  |
| `purple` |  |
| `darkBlue` |  |
| `lightBlue` |  |
| `teal` |  |
| `green` |  |
| `yellow` |  |
| `orange` |  |
| `red` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service encountered an internal error. Try your request again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because of request throttling. Reduce the frequency of your requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ValidationException

- Kind: structure (error, client)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The list of fields that are invalid. |

### ValidationExceptionField

- Kind: structure
- Describes a validation exception for a specific field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | The field name with the validation exception. |
| `message` | string | yes |  | A message describing the validation exception. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/uxc/service/2024-07-01/uxc-2024-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
