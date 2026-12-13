---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail-data/service/2021-08-11/cloudtrail-data-2021-08-11.json
---

# AWS CloudTrail Data Service data types (cloudtrail-data)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudtrail-data`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail-data/service/2021-08-11/cloudtrail-data-2021-08-11.json#L85-L96 (shape `ChannelInsufficientPermission`, lines 85-96 of the model file, verbatim):

```json
    "com.amazonaws.cloudtraildata#ChannelInsufficientPermission": {
      "type": "structure",
      "members": {
        "message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The caller's account ID must be the same as the channel owner's account ID.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### AuditEvent

- Kind: structure
- An event from a source outside of Amazon Web Services that you want CloudTrail to log.

Adapted (not in the official docs): the checksum command in the `eventDataChecksum` row quotes the variable as `"${eventdata}"` to prevent word splitting and pathname expansion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..128; pattern `^[-_A-Za-z0-9]+$` | The original event ID from the source event. |
| `eventData` | string | yes |  | The content of an audit event that comes from the event, such as `userIdentity`, `userAgent`, and `eventSource`. |
| `eventDataChecksum` | string | no |  | A checksum is a base64-SHA256 algorithm that helps you verify that CloudTrail receives the event that matches with the checksum. Calculate the checksum by running a command like the following:<br>`printf %s "${eventdata}" \| openssl dgst -binary -sha256 \| base64` |

### AuditEventResultEntry

- Kind: structure
- A response that includes successful and failed event results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..128; pattern `^[-_A-Za-z0-9]+$` | The original event ID from the source event. |
| `eventID` | string | yes | length 1..128; pattern `^[-_A-Za-z0-9]+$` | The event ID assigned by CloudTrail. |

### ChannelInsufficientPermission

- Kind: structure (error, client)
- The caller's account ID must be the same as the channel owner's account ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ChannelNotFound

- Kind: structure (error, client)
- The channel could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ChannelUnsupportedSchema

- Kind: structure (error, client)
- The schema type of the event is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DuplicatedAuditEventId

- Kind: structure (error, client)
- Two or more entries in the request have the same event ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidChannelARN

- Kind: structure (error, client)
- The specified channel ARN is not a valid channel ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResultErrorEntry

- Kind: structure
- Includes the error code and error message for events that could not be ingested by CloudTrail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..128; pattern `^[-_A-Za-z0-9]+$` | The original event ID from the source event that could not be ingested by CloudTrail. |
| `errorCode` | string | yes | length 1..128 | The error code for events that could not be ingested by CloudTrail. Possible error codes include: `FieldTooLong`, `FieldNotFound`, `InvalidChecksum`, `InvalidData`, `InvalidRecipient`, `InvalidEventSource`, `AccountNotSubscribed`, `Throttling`, and `InternalFailure`. |
| `errorMessage` | string | yes | length 1..1024 | The message that describes the error for events that could not be ingested by CloudTrail. |

### UnsupportedOperationException

- Kind: structure (error, client)
- The operation requested is not supported in this region or account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail-data/service/2021-08-11/cloudtrail-data-2021-08-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Adapted from the official docs: the `eventDataChecksum` example `printf %s $eventdata` is changed to `printf %s "${eventdata}"` so the variable is quoted (no word splitting or globbing).

## Related

- [README](README.md)
