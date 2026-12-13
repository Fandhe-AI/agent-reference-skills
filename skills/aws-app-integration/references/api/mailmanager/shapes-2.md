---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json
---

# MailManager data types (mailmanager) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `mailmanager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json#L10387-L10399 (shape `ValidationException`, lines 10387-10399 of the model file, verbatim):

```json
    "com.amazonaws.mailmanager#ValidationException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.mailmanager#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The request validation has failed. For details, see the accompanying error message.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request validation has failed. For details, see the accompanying error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
