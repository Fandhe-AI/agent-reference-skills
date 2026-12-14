---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json
---

# Amazon DevOps Guru data types (devops-guru) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `devops-guru`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json#L8071-L8096 (shape `ValidationException`, lines 8071-8096 of the model file, verbatim):

```json
    "com.amazonaws.devopsguru#ValidationException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.devopsguru#ErrorMessageString",
          "traits": {
            "smithy.api#documentation": "<p> A message that describes the validation exception. </p>",
            "smithy.api#required": {}
          }
        },
        "Reason": {
          "target": "com.amazonaws.devopsguru#ValidationExceptionReason",
          "traits": {
            "smithy.api#documentation": "<p> The reason the validation exception was thrown. </p>"
          }
        },
        "Fields": {
          "target": "com.amazonaws.devopsguru#ValidationExceptionFields"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p> Contains information about data passed in to a field during a request that is not\n\t\t\tvalid. </p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Contains information about data passed in to a field during a request that is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  | A message that describes the validation exception. |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason the validation exception was thrown. |
| `Fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/devops-guru/service/2020-12-01/devops-guru-2020-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
