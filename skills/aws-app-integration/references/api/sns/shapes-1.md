---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sns/service/2010-03-31/sns-2010-03-31.json
---

# Amazon Simple Notification Service data types (sns)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sns`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sns/service/2010-03-31/sns-2010-03-31.json#L5135-L5148 (shape `Topic`, lines 5135-5148 of the model file, verbatim):

```json
    "com.amazonaws.sns#Topic": {
      "type": "structure",
      "members": {
        "TopicArn": {
          "target": "com.amazonaws.sns#topicARN",
          "traits": {
            "smithy.api#documentation": "<p>The topic's ARN.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A wrapper type for the topic's Amazon Resource Name (ARN). To retrieve a topic's\n            attributes, use <code>GetTopicAttributes</code>.</p>"
      }
    },
```

## Options / Props

### AuthorizationErrorException

- Kind: structure (error, client, HTTP 403)
- Indicates that the user has been denied access to the requested resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BatchEntryIdsNotDistinctException

- Kind: structure (error, client, HTTP 400)
- Two or more batch entries in the request have the same `Id`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BatchRequestTooLongException

- Kind: structure (error, client, HTTP 400)
- The length of all the batch messages put together is more than the limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### BatchResultErrorEntry

- Kind: structure
- Gives a detailed description of failed messages in the batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The `Id` of an entry in a batch request |
| `Code` | string | yes |  | An error code representing why the action failed on this entry. |
| `Message` | string | no |  | A message explaining why the action failed on this entry. |
| `SenderFault` | boolean | yes | model default `false` | Specifies whether the error happened due to the caller of the batch API action. |

### ConcurrentAccessException

- Kind: structure (error, client, HTTP 400)
- Can't perform multiple operations on a tag simultaneously. Perform the operations sequentially.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EmptyBatchRequestException

- Kind: structure (error, client, HTTP 400)
- The batch request doesn't contain any entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Endpoint

- Kind: structure
- The endpoint for mobile app and device.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointArn` | string | no |  | The `EndpointArn` for mobile app and device. |
| `Attributes` | map<string, string> | no |  | Attributes for endpoint. |

### EndpointDisabledException

- Kind: structure (error, client, HTTP 400)
- Exception error indicating endpoint disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message for endpoint disabled. |

### FilterPolicyLimitExceededException

- Kind: structure (error, client, HTTP 403)
- Indicates that the number of filter polices in your Amazon Web Services account exceeds the limit. To add more filter polices, submit an Amazon SNS Limit Increase case in the Amazon Web Services Support Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InternalErrorException

- Kind: structure (error, server, HTTP 500)
- Indicates an internal service error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidBatchEntryIdException

- Kind: structure (error, client, HTTP 400)
- The `Id` of a batch entry in a batch request doesn't abide by the specification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- Indicates that a request parameter does not comply with the associated constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- Indicates that a request parameter does not comply with the associated constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The parameter of an entry in a request doesn't abide by the specification. |

### InvalidSecurityException

- Kind: structure (error, client, HTTP 403)
- The credential signature isn't valid. You must use an HTTPS endpoint and sign your request using Signature Version 4.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidStateException

- Kind: structure (error, client, HTTP 400)
- Indicates that the specified state is not a valid state for an event source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSAccessDeniedException

- Kind: structure (error, client, HTTP 400)
- The ciphertext references a key that doesn't exist or that you don't have access to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSDisabledException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified Amazon Web Services KMS key isn't enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSInvalidStateException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the state of the specified resource isn't valid for this request. For more information, see [Key states of Amazon Web Services KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified entity or resource can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSOptInRequired

- Kind: structure (error, client, HTTP 403)
- The Amazon Web Services access key ID needs a subscription for the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSThrottlingException

- Kind: structure (error, client, HTTP 400)
- The request was denied due to request throttling. For more information about throttling, see [Limits](https://docs.aws.amazon.com/kms/latest/developerguide/limits.html#requests-per-second) in the Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LanguageCodeString

- Kind: enum
- Supported language code for sending OTP message

| Value | Description |
|---|---|
| `en-US` |  |
| `en-GB` |  |
| `es-419` |  |
| `es-ES` |  |
| `de-DE` |  |
| `fr-CA` |  |
| `fr-FR` |  |
| `it-IT` |  |
| `ja-JP` |  |
| `pt-BR` |  |
| `kr-KR` |  |
| `zh-CN` |  |
| `zh-TW` |  |

### MessageAttributeValue

- Kind: structure
- The user-specified message attribute value. For string data types, the value attribute has the same restrictions on the content as the message body. For more information, see [Publish](https://docs.aws.amazon.com/sns/latest/api/API_Publish.html).<br>Name, type, and value must not be empty or null. In addition, the message body should not be empty or null. All parts of the message attribute, including name, type, and value, are included in the message size restriction, which is 256 KiB (262,144 bytes) by default and is determined by the topic's `MaximumMessageSize` attribute. For more information, see [Large message payloads](https://docs.aws.amazon.com/sns/latest/dg/large-message-payloads.html), [Amazon SNS message attributes](https://docs.aws.amazon.com/sns/latest/dg/SNSMessageAttributes.html) and [Publishing to a mobile phone](https://docs.aws.amazon.com/sns/latest/dg/sms_publish-to-phone.html) in the Amazon SNS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataType` | string | yes |  | Amazon SNS supports the following logical data types: String, String.Array, Number, and Binary. For more information, see [Message Attribute Data Types](https://docs.aws.amazon.com/sns/latest/dg/SNSMessageAttributes.html#SNSMessageAttributes.DataTypes). |
| `StringValue` | string | no |  | Strings are Unicode with UTF8 binary encoding. For a list of code values, see [ASCII Printable Characters](https://en.wikipedia.org/wiki/ASCII#ASCII_printable_characters). |
| `BinaryValue` | blob | no |  | Binary type attributes can store any binary data, for example, compressed data, encrypted data, or images. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- Indicates that the requested resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NumberCapability

- Kind: enum
- Enum listing out all supported number capabilities.

| Value | Description |
|---|---|
| `SMS` |  |
| `MMS` |  |
| `VOICE` |  |

### OptedOutException

- Kind: structure (error, client, HTTP 400)
- Indicates that the specified phone number opted out of receiving SMS messages from your Amazon Web Services account. You can't send SMS messages to phone numbers that opt out.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PhoneNumberInformation

- Kind: structure
- A list of phone numbers and their metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | no |  | The date and time when the phone number was created. |
| `PhoneNumber` | string | no | sensitive | The phone number. |
| `Status` | string | no |  | The status of the phone number. |
| `Iso2CountryCode` | string | no | length 0..2; pattern `^[A-Za-z]{2}$` | The two-character code for the country or region, in ISO 3166-1 alpha-2 format. |
| `RouteType` | [RouteType](shapes-1.md#routetype) | no |  | The list of supported routes. |
| `NumberCapabilities` | list<[NumberCapability](shapes-1.md#numbercapability)> | no |  | The capabilities of each phone number. |

### PlatformApplication

- Kind: structure
- Platform application object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlatformApplicationArn` | string | no |  | PlatformApplicationArn for platform application object. |
| `Attributes` | map<string, string> | no |  | Attributes for platform application object. |

### PlatformApplicationDisabledException

- Kind: structure (error, client, HTTP 400)
- Exception error indicating platform application disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Message for platform application disabled. |

### PublishBatchRequestEntry

- Kind: structure
- Contains the details of a single Amazon SNS message along with an `Id` that identifies a message within the batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | An identifier for the message in this batch.<br>Note:<br>The `Ids` of a batch request must be unique within a request.<br>This identifier can have up to 80 characters. The following characters are accepted: alphanumeric characters, hyphens(-), and underscores (\_). |
| `Message` | string | yes |  | The body of the message. |
| `Subject` | string | no |  | The subject of the batch message. |
| `MessageStructure` | string | no |  | Set `MessageStructure` to `json` if you want to send a different message for each protocol. For example, using one publish action, you can send a short message to your SMS subscribers and a longer message to your email subscribers. If you set `MessageStructure` to `json`, the value of the `Message` parameter must:<br>- be a syntactically valid JSON object; and<br>- contain at least a top-level JSON key of "default" with a value that is a string.<br>You can define other top-level keys that define the message you want to send to a specific transport protocol (for example, http). |
| `MessageAttributes` | map<string, [MessageAttributeValue](shapes-1.md#messageattributevalue)> | no |  | Each message attribute consists of a `Name`, `Type`, and `Value`. For more information, see [Amazon SNS message attributes](https://docs.aws.amazon.com/sns/latest/dg/sns-message-attributes.html) in the Amazon SNS Developer Guide. |
| `MessageDeduplicationId` | string | no |  | This parameter applies only to FIFO (first-in-first-out) topics.<br>- This parameter applies only to FIFO (first-in-first-out) topics. The `MessageDeduplicationId` can contain up to 128 alphanumeric characters `(a-z, A-Z, 0-9)` and punctuation `` (!"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~) ``.<br>- Every message must have a unique `MessageDeduplicationId`, which is a token used for deduplication of sent messages within the 5 minute minimum deduplication interval.<br>- The scope of deduplication depends on the `FifoThroughputScope` attribute, when set to `Topic` the message deduplication scope is across the entire topic, when set to `MessageGroup` the message deduplication scope is within each individual message group.<br>- If a message with a particular `MessageDeduplicationId` is sent successfully, subsequent messages within the deduplication scope and interval, with the same `MessageDeduplicationId`, are accepted successfully but aren't delivered.<br>- Every message must have a unique `MessageDeduplicationId`.<br>- You may provide a `MessageDeduplicationId` explicitly.<br>- If you aren't able to provide a `MessageDeduplicationId` and you enable `ContentBasedDeduplication` for your topic, Amazon SNS uses a SHA-256 hash to generate the `MessageDeduplicationId` using the body of the message (but not the attributes of the message).<br>- If you don't provide a `MessageDeduplicationId` and the topic doesn't have `ContentBasedDeduplication` set, the action fails with an error.<br>- If the topic has a `ContentBasedDeduplication` set, your `MessageDeduplicationId` overrides the generated one.<br>- When `ContentBasedDeduplication` is in effect, messages with identical content sent within the deduplication scope and interval are treated as duplicates and only one copy of the message is delivered.<br>- If you send one message with `ContentBasedDeduplication` enabled, and then another message with a `MessageDeduplicationId` that is the same as the one generated for the first `MessageDeduplicationId`, the two messages are treated as duplicates, within the deduplication scope and interval, and only one copy of the message is delivered.<br>Note:<br>The `MessageDeduplicationId` is available to the consumer of the message (this can be useful for troubleshooting delivery issues).<br>If a message is sent successfully but the acknowledgement is lost and the message is resent with the same `MessageDeduplicationId` after the deduplication interval, Amazon SNS can't detect duplicate messages.<br>Amazon SNS continues to keep track of the message deduplication ID even after the message is received and deleted. |
| `MessageGroupId` | string | no |  | FIFO topics: The tag that specifies that a message belongs to a specific message group. Messages that belong to the same message group are processed in a FIFO manner (however, messages in different message groups might be processed out of order). To interleave multiple ordered streams within a single topic, use `MessageGroupId` values (for example, session data for multiple users). In this scenario, multiple consumers can process the topic, but the session data of each user is processed in a FIFO fashion. You must associate a non-empty `MessageGroupId` with a message. If you do not provide a `MessageGroupId`, the action fails.<br>Standard topics: The `MessageGroupId` is optional and is forwarded only to Amazon SQS standard subscriptions to activate [fair queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-fair-queues.html). The `MessageGroupId` is not used for, or sent to, any other endpoint types.<br>The length of `MessageGroupId` is 128 characters.<br>`MessageGroupId` can contain alphanumeric characters `(a-z, A-Z, 0-9)` and punctuation `` (!"#$%&'()*+,-./:;<=>?@[\]^_`{\|}~) ``. |

### PublishBatchResultEntry

- Kind: structure
- Encloses data related to a successful message in a batch request for topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The `Id` of an entry in a batch request. |
| `MessageId` | string | no |  | An identifier for the message. |
| `SequenceNumber` | string | no |  | This parameter applies only to FIFO (first-in-first-out) topics.<br>The large, non-consecutive number that Amazon SNS assigns to each message.<br>The length of `SequenceNumber` is 128 bits. `SequenceNumber` continues to increase for a particular `MessageGroupId`. |

### ReplayLimitExceededException

- Kind: structure (error, client, HTTP 403)
- Indicates that the request parameter has exceeded the maximum number of concurrent message replays.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Can’t perform the action on the specified resource. Make sure that the resource exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RouteType

- Kind: enum
- Enum listing out all supported route types. The following enum values are supported. 1. Transactional : Non-marketing traffic 2. Promotional : Marketing 3. Premium : Premium routes for OTP delivery to the carriers

| Value | Description |
|---|---|
| `Transactional` |  |
| `Promotional` |  |
| `Premium` |  |

### SMSSandboxPhoneNumber

- Kind: structure
- A verified or pending destination phone number in the SMS sandbox.<br>When you start using Amazon SNS to send SMS messages, your Amazon Web Services account is in the SMS sandbox. The SMS sandbox provides a safe environment for you to try Amazon SNS features without risking your reputation as an SMS sender. While your Amazon Web Services account is in the SMS sandbox, you can use all of the features of Amazon SNS. However, you can send SMS messages only to verified destination phone numbers. For more information, including how to move out of the sandbox to send messages without restrictions, see [SMS sandbox](https://docs.aws.amazon.com/sns/latest/dg/sns-sms-sandbox.html) in the Amazon SNS Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PhoneNumber` | string | no | length 0..20; pattern `^(\+[0-9]{8,}\|[0-9]{0,9})$`; sensitive | The destination phone number. |
| `Status` | [SMSSandboxPhoneNumberVerificationStatus](shapes-1.md#smssandboxphonenumberverificationstatus) | no |  | The destination phone number's verification status. |

### SMSSandboxPhoneNumberVerificationStatus

- Kind: enum
- Enum listing out all supported destination phone number verification statuses. The following enum values are supported. 1. PENDING : The destination phone number is pending verification. 2. VERIFIED : The destination phone number is verified.

| Value | Description |
|---|---|
| `Pending` |  |
| `Verified` |  |

### StaleTagException

- Kind: structure (error, client, HTTP 400)
- A tag has been added to a resource with the same ARN as a deleted resource. Wait a short while and then retry the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Subscription

- Kind: structure
- A wrapper type for the attributes of an Amazon SNS subscription.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubscriptionArn` | string | no |  | The subscription's ARN. |
| `Owner` | string | no |  | The subscription's owner. |
| `Protocol` | string | no |  | The subscription's protocol. |
| `Endpoint` | string | no |  | The subscription's endpoint (format depends on the protocol). |
| `TopicArn` | string | no |  | The ARN of the subscription's topic. |

### SubscriptionLimitExceededException

- Kind: structure (error, client, HTTP 403)
- Indicates that the customer already owns the maximum allowed number of subscriptions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Tag

- Kind: structure
- The list of tags to be added to the specified topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The required key portion of the tag. |
| `Value` | string | yes | length 0..256 | The optional value portion of the tag. |

### TagLimitExceededException

- Kind: structure (error, client, HTTP 400)
- Can't add more than 50 tags to a topic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TagPolicyException

- Kind: structure (error, client, HTTP 400)
- The request doesn't comply with the IAM tag policy. Correct your request and then retry it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ThrottledException

- Kind: structure (error, client, HTTP 429)
- Indicates that the rate at which requests have been submitted for this action exceeds the limit for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Throttled request. |

### TooManyEntriesInBatchRequestException

- Kind: structure (error, client, HTTP 400)
- The batch request contains more entries than permissible (more than 10).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Topic

- Kind: structure
- A wrapper type for the topic's Amazon Resource Name (ARN). To retrieve a topic's attributes, use `GetTopicAttributes`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TopicArn` | string | no |  | The topic's ARN. |

### TopicLimitExceededException

- Kind: structure (error, client, HTTP 403)
- Indicates that the customer already owns the maximum allowed number of topics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UserErrorException

- Kind: structure (error, client, HTTP 400)
- Indicates that a request parameter does not comply with the associated constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Indicates that a parameter in the request is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### VerificationException

- Kind: structure (error, client)
- Indicates that the one-time password (OTP) used for verification is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `Status` | string | yes |  | The status of the verification error. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sns/service/2010-03-31/sns-2010-03-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
