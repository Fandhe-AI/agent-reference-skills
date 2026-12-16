---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rbin/service/2021-06-15/rbin-2021-06-15.json
---

# Amazon Recycle Bin data types (rbin)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rbin`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rbin/service/2021-06-15/rbin-2021-06-15.json#L1134-L1144 (shape `ConflictExceptionReason`, lines 1134-1144 of the model file, verbatim):

```json
    "com.amazonaws.rbin#ConflictExceptionReason": {
      "type": "enum",
      "members": {
        "INVALID_RULE_STATE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INVALID_RULE_STATE"
          }
        }
      }
    },
```

## Options / Props

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The specified retention rule lock request can't be completed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ConflictExceptionReason](shapes-1.md#conflictexceptionreason) | no |  | The reason for the exception. |

### ConflictExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_RULE_STATE` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The service could not respond to the request due to an internal problem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LockConfiguration

- Kind: structure
- Information about a retention rule lock configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnlockDelay` | [UnlockDelay](shapes-1.md#unlockdelay) | yes |  | Information about the retention rule unlock delay. |

### LockState

- Kind: enum

| Value | Description |
|---|---|
| `locked` |  |
| `pending_unlock` |  |
| `unlocked` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ResourceNotFoundExceptionReason](shapes-1.md#resourcenotfoundexceptionreason) | no |  | The reason for the exception. |

### ResourceNotFoundExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `RULE_NOT_FOUND` |  |

### ResourceTag

- Kind: structure
- [Tag-level retention rules only] Information about the resource tags used to identify resources that are retained by the retention rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceTagKey` | string | yes | pattern `^[\S\s]{1,128}$` | The tag key. |
| `ResourceTagValue` | string | no | pattern `^[\S\s]{0,256}$` | The tag value. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EBS_SNAPSHOT` |  |
| `EC2_IMAGE` |  |
| `EBS_VOLUME` |  |

### RetentionPeriod

- Kind: structure
- Information about the retention period for which the retention rule is to retain resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RetentionPeriodValue` | integer | yes | range 1..3650 | The period value for which the retention rule is to retain resources, measured in days. The supported retention periods are:<br>- EBS volumes: 1 - 7 days<br>- EBS snapshots and EBS-backed AMIs: 1 - 365 days |
| `RetentionPeriodUnit` | [RetentionPeriodUnit](shapes-1.md#retentionperiodunit) | yes |  | The unit of time in which the retention period is measured. Currently, only `DAYS` is supported. |

### RetentionPeriodUnit

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |

### RuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `available` |  |

### RuleSummary

- Kind: structure
- Information about a Recycle Bin retention rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no | pattern `^[0-9a-zA-Z]{11}$` | The unique ID of the retention rule. |
| `Description` | string | no | pattern `^[\S ]{0,255}$` | The retention rule description. |
| `RetentionPeriod` | [RetentionPeriod](shapes-1.md#retentionperiod) | no |  | Information about the retention period for which the retention rule is to retain resources. |
| `LockState` | [LockState](shapes-1.md#lockstate) | no |  | [Region-level retention rules only] The lock state for the retention rule.<br>- `locked` - The retention rule is locked and can't be modified or deleted.<br>- `pending_unlock` - The retention rule has been unlocked but it is still within the unlock delay period. The retention rule can be modified or deleted only after the unlock delay period has expired.<br>- `unlocked` - The retention rule is unlocked and it can be modified or deleted by any user with the required permissions.<br>- `null` - The retention rule has never been locked. Once a retention rule has been locked, it can transition between the `locked` and `unlocked` states only; it can never transition back to `null`. |
| `RuleArn` | string | no | length 0..1011; pattern `^arn:\S+:rbin:[a-z\-0-9]{0,63}:[0-9]{12}:rule/[0-9a-zA-Z]{11}{0,1011}$` | The Amazon Resource Name (ARN) of the retention rule. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota for the number of tags per resource to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ServiceQuotaExceededExceptionReason](shapes-1.md#servicequotaexceededexceptionreason) | no |  | The reason for the exception. |

### ServiceQuotaExceededExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE_QUOTA_EXCEEDED` |  |

### Tag

- Kind: structure
- Information about the tags to assign to the retention rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag key. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The tag value. |

### UnlockDelay

- Kind: structure
- Information about the retention rule unlock delay. The unlock delay is the period after which a retention rule can be modified or edited after it has been unlocked by a user with the required permissions. The retention rule can't be modified or deleted during the unlock delay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnlockDelayValue` | integer | yes | range 7..30 | The unlock delay period, measured in the unit specified for UnlockDelayUnit. |
| `UnlockDelayUnit` | [UnlockDelayUnit](shapes-1.md#unlockdelayunit) | yes |  | The unit of time in which to measure the unlock delay. Currently, the unlock delay can be measured only in days. |

### UnlockDelayUnit

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- One or more of the parameters in the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason for the exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_PAGE_TOKEN` |  |
| `INVALID_PARAMETER_VALUE` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rbin/service/2021-06-15/rbin-2021-06-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
