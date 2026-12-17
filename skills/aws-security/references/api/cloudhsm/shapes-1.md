---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json
---

# Amazon CloudHSM data types (cloudhsm)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudhsm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json#L2704-L2717 (shape `SubscriptionType`, lines 2704-2717 of the model file, verbatim):

```json
    "com.amazonaws.cloudhsm#SubscriptionType": {
      "type": "enum",
      "members": {
        "PRODUCTION": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PRODUCTION"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Specifies the type of subscription for the HSM.</p>\n         <ul>\n            <li>\n               <p>\n                  <b>PRODUCTION</b> - The HSM is being used in a production\n          environment.</p>\n            </li>\n            <li>\n               <p>\n                  <b>TRIAL</b> - The HSM is being used in a product\n          trial.</p>\n            </li>\n         </ul>"
      }
    },
```

## Options / Props

### ClientVersion

- Kind: enum

| Value | Description |
|---|---|
| `5.1` |  |
| `5.3` |  |

### CloudHsmInternalException

- Kind: structure (error, server)
- Indicates that an internal error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\w :+=./\\-]*$` | Additional information about the error. |
| `retryable` | boolean | no | model default `false` | Indicates if the action can be retried. |

### CloudHsmObjectState

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `UPDATING` |  |
| `DEGRADED` |  |

### CloudHsmServiceException

- Kind: structure (error, client)
- Indicates that an exception occurred in the AWS CloudHSM service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\w :+=./\\-]*$` | Additional information about the error. |
| `retryable` | boolean | no | model default `false` | Indicates if the action can be retried. |

### HsmStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `UPDATING` |  |
| `SUSPENDED` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `DEGRADED` |  |

### InvalidRequestException

- Kind: structure (error, client)
- Indicates that one or more of the request parameters are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\w :+=./\\-]*$` | Additional information about the error. |
| `retryable` | boolean | no | model default `false` | Indicates if the action can be retried. |

### SubscriptionType

- Kind: enum
- Specifies the type of subscription for the HSM.<br>- PRODUCTION - The HSM is being used in a production environment.<br>- TRIAL - The HSM is being used in a product trial.

| Value | Description |
|---|---|
| `PRODUCTION` |  |

### Tag

- Kind: structure
- A key-value pair that identifies or specifies metadata about an AWS CloudHSM resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the tag. |
| `Value` | string | yes | length 0..256 | The value of the tag. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
