---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json
---

# Amazon EventBridge operations (eventbridge) (part 2/2)

## Signature / Usage

Operations of `eventbridge` (sdkId `EventBridge`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateEventBus`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSEvents.UpdateEventBus
```

## Options / Props

### `UpdateEventBus`

- Updates the specified event bus.
- HTTP: `POST /` with `X-Amz-Target: AWSEvents.UpdateEventBus`
- CLI: `aws events update-event-bus`
- boto3: `update_event_bus` (client `events`)
- IAM actions: `events:UpdateEventBus`

Request (`UpdateEventBusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | The name of the event bus. |
| `KmsKeyIdentifier` | string | no | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed key to encrypt events on this event bus. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias ARN.<br>If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to encrypt events on the event bus.<br>For more information, see [Identify and view keys](https://docs.aws.amazon.com/kms/latest/developerguide/viewing-keys.html) in the Key Management Service Developer Guide.<br>Note:<br>Schema discovery is not supported for event buses encrypted using a customer managed key. EventBridge returns an error if:<br>- You call `[CreateDiscoverer](https://docs.aws.amazon.com/eventbridge/latest/schema-reference/v1-discoverers.html#CreateDiscoverer)` on an event bus set to use a customer managed key for encryption.<br>- You call `[UpdatedEventBus](https://docs.aws.amazon.com/eventbridge/latest/APIReference/API_UpdatedEventBus.html)` to set a customer managed key on an event bus with schema discovery enabled.<br>To enable schema discovery on an event bus, choose to use an Amazon Web Services owned key. For more information, see [Encrypting events](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption-event-bus-cmkey.html) in the Amazon EventBridge User Guide.<br>Important:<br>If you have specified that EventBridge use a customer managed key for encrypting the source event bus, we strongly recommend you also specify a customer managed key for any archives for the event bus as well.<br>For more information, see [Encrypting archives](https://docs.aws.amazon.com/eventbridge/latest/userguide/encryption-archives.html) in the Amazon EventBridge User Guide. |
| `Description` | string | no | length 0..512 | The event bus description. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) | no |  |  |
| `LogConfig` | [LogConfig](shapes-1.md#logconfig) | no |  | The logging configuration settings for the event bus.<br>For more information, see [Configuring logs for event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html) in the EventBridge User Guide. |

Response (`UpdateEventBusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string |  | The event bus Amazon Resource Name (ARN). |
| `Name` | string | length 1..256; pattern `^[/\.\-_A-Za-z0-9]+$` | The event bus name. |
| `KmsKeyIdentifier` | string | length 0..2048; pattern `^[a-zA-Z0-9_\-/:]*$` | The identifier of the KMS customer managed key for EventBridge to use to encrypt events on this event bus, if one has been specified.<br>For more information, see [Data encryption in EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-encryption.html) in the Amazon EventBridge User Guide. |
| `Description` | string | length 0..512 | The event bus description. |
| `DeadLetterConfig` | [DeadLetterConfig](shapes-1.md#deadletterconfig) |  |  |
| `LogConfig` | [LogConfig](shapes-1.md#logconfig) |  | The logging configuration settings for the event bus.<br>For more information, see [Configuring logs for event buses](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-event-bus-logs.html) in the EventBridge User Guide. |

Errors: [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalException`](shapes-1.md#internalexception), [`OperationDisabledException`](shapes-1.md#operationdisabledexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/eventbridge/service/2015-10-07/eventbridge-2015-10-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/events/2015-10-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/events/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
