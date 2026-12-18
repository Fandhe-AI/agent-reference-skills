---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-service/service/2016-11-28/lex-runtime-service-2016-11-28.json
---

# Amazon Lex Runtime Service data types (lex-runtime-service)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lex-runtime-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-service/service/2016-11-28/lex-runtime-service-2016-11-28.json#L1351-L1361 (shape `ContentType`, lines 1351-1361 of the model file, verbatim):

```json
    "com.amazonaws.lexruntimeservice#ContentType": {
      "type": "enum",
      "members": {
        "GENERIC": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "application/vnd.amazonaws.card.generic"
          }
        }
      }
    },
```

## Options / Props

### ActiveContext

- Kind: structure
- A context is a variable that contains information about the current state of the conversation between a user and Amazon Lex. Context can be set automatically by Amazon Lex when an intent is fulfilled, or it can be set at runtime using the `PutContent`, `PutText`, or `PutSession` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the context. |
| `timeToLive` | [ActiveContextTimeToLive](shapes-1.md#activecontexttimetolive) | yes |  | The length of time or number of turns that a context remains active. |
| `parameters` | map<string, string> | yes | length 0..10 | State variables for the current context. You can use these values as default values for slots in subsequent events. |

### ActiveContextTimeToLive

- Kind: structure
- The length of time or number of turns that a context remains active.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeToLiveInSeconds` | integer | no | range 5..86400 | The number of seconds that the context should be active after it is first sent in a `PostContent` or `PostText` response. You can set the value between 5 and 86,400 seconds (24 hours). |
| `turnsToLive` | integer | no | range 1..20 | The number of conversation turns that the context should be active. A conversation turn is one `PostContent` or `PostText` request and the corresponding response from Amazon Lex. |

### BadGatewayException

- Kind: structure (error, server, HTTP 502)
- Either the Amazon Lex bot is still building, or one of the dependent services (Amazon Polly, AWS Lambda) failed with an internal service error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- Request validation failed, there is no usable message in the context, or the bot build failed, is still in progress, or contains unbuilt changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Button

- Kind: structure
- Represents an option to be shown on the client platform (Facebook, Slack, etc.)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..15 | Text that is visible to the user on the button. |
| `value` | string | yes | length 1..1000 | The value sent to Amazon Lex when a user chooses the button. For example, consider button text "NYC." When the user chooses the button, the value sent can be "New York City." |

### ConfirmationStatus

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Confirmed` |  |
| `Denied` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Two clients are using the same AWS account, Amazon Lex bot, and user ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ContentType

- Kind: enum

| Value | Description |
|---|---|
| `application/vnd.amazonaws.card.generic` |  |

### DependencyFailedException

- Kind: structure (error, client, HTTP 424)
- One of the dependencies, such as AWS Lambda or Amazon Polly, threw an exception. For example,<br>- If Amazon Lex does not have sufficient permissions to call a Lambda function.<br>- If a Lambda function takes longer than 30 seconds to execute.<br>- If a fulfillment Lambda function returns a `Delegate` dialog action without removing any slot values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DialogAction

- Kind: structure
- Describes the next action that the bot should take in its interaction with the user and provides information about the context in which the action takes place. Use the `DialogAction` data type to set the interaction to a specific state, or to return the interaction to a previous state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DialogActionType](shapes-1.md#dialogactiontype) | yes |  | The next action that the bot should take in its interaction with the user. The possible values are:<br>- `ConfirmIntent` - The next action is asking the user if the intent is complete and ready to be fulfilled. This is a yes/no question such as "Place the order?"<br>- `Close` - Indicates that the there will not be a response from the user. For example, the statement "Your order has been placed" does not require a response.<br>- `Delegate` - The next action is determined by Amazon Lex.<br>- `ElicitIntent` - The next action is to determine the intent that the user wants to fulfill.<br>- `ElicitSlot` - The next action is to elicit a slot value from the user. |
| `intentName` | string | no |  | The name of the intent. |
| `slots` | map<string, string> | no | sensitive | Map of the slots that have been gathered and their values. |
| `slotToElicit` | string | no |  | The name of the slot that should be elicited from the user. |
| `fulfillmentState` | [FulfillmentState](shapes-1.md#fulfillmentstate) | no |  | The fulfillment state of the intent. The possible values are:<br>- `Failed` - The Lambda function associated with the intent failed to fulfill the intent.<br>- `Fulfilled` - The intent has fulfilled by the Lambda function associated with the intent.<br>- `ReadyForFulfillment` - All of the information necessary for the intent is present and the intent ready to be fulfilled by the client application. |
| `message` | string | no | length 1..1024; sensitive | The message that should be shown to the user. If you don't specify a message, Amazon Lex will use the message configured for the intent. |
| `messageFormat` | [MessageFormatType](shapes-1.md#messageformattype) | no |  | - `PlainText` - The message contains plain UTF-8 text.<br>- `CustomPayload` - The message is a custom format for the client.<br>- `SSML` - The message contains text formatted for voice output.<br>- `Composite` - The message contains an escaped JSON object containing one or more messages. For more information, see [Message Groups](https://docs.aws.amazon.com/lex/latest/dg/howitworks-manage-prompts.html). |

### DialogActionType

- Kind: enum

| Value | Description |
|---|---|
| `ElicitIntent` |  |
| `ConfirmIntent` |  |
| `ElicitSlot` |  |
| `Close` |  |
| `Delegate` |  |

### DialogState

- Kind: enum

| Value | Description |
|---|---|
| `ElicitIntent` |  |
| `ConfirmIntent` |  |
| `ElicitSlot` |  |
| `Fulfilled` |  |
| `ReadyForFulfillment` |  |
| `Failed` |  |

### FulfillmentState

- Kind: enum

| Value | Description |
|---|---|
| `Fulfilled` |  |
| `Failed` |  |
| `ReadyForFulfillment` |  |

### GenericAttachment

- Kind: structure
- Represents an option rendered to the user when a prompt is shown. It could be an image, a button, a link, or text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | no | length 1..80 | The title of the option. |
| `subTitle` | string | no | length 1..80 | The subtitle shown below the title. |
| `attachmentLinkUrl` | string | no | length 1..2048 | The URL of an attachment to the response card. |
| `imageUrl` | string | no | length 1..2048 | The URL of an image that is displayed to the user. |
| `buttons` | list<[Button](shapes-1.md#button)> | no | length 0..5 | The list of options to show to the user. |

### IntentConfidence

- Kind: structure
- Provides a score that indicates the confidence that Amazon Lex has that an intent is the one that satisfies the user's intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `score` | double | no | model default `0` | A score that indicates how confident Amazon Lex is that an intent satisfies the user's intent. Ranges between 0.00 and 1.00. Higher scores indicate higher confidence. |

### IntentSummary

- Kind: structure
- Provides information about the state of an intent. You can use this information to get the current state of an intent so that you can process the intent, or so that you can return the intent to its previous state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | no |  | The name of the intent. |
| `checkpointLabel` | string | no | length 1..255; pattern `^[a-zA-Z0-9-]+$` | A user-defined label that identifies a particular intent. You can use this label to return to a previous intent.<br>Use the `checkpointLabelFilter` parameter of the `GetSessionRequest` operation to filter the intents returned by the operation to those with only the specified label. |
| `slots` | map<string, string> | no | sensitive | Map of the slots that have been gathered and their values. |
| `confirmationStatus` | [ConfirmationStatus](shapes-1.md#confirmationstatus) | no |  | The status of the intent after the user responds to the confirmation prompt. If the user confirms the intent, Amazon Lex sets this field to `Confirmed`. If the user denies the intent, Amazon Lex sets this value to `Denied`. The possible values are:<br>- `Confirmed` - The user has responded "Yes" to the confirmation prompt, confirming that the intent is complete and that it is ready to be fulfilled.<br>- `Denied` - The user has responded "No" to the confirmation prompt.<br>- `None` - The user has never been prompted for confirmation; or, the user was prompted but did not confirm or deny the prompt. |
| `dialogActionType` | [DialogActionType](shapes-1.md#dialogactiontype) | yes |  | The next action that the bot should take in its interaction with the user. The possible values are:<br>- `ConfirmIntent` - The next action is asking the user if the intent is complete and ready to be fulfilled. This is a yes/no question such as "Place the order?"<br>- `Close` - Indicates that the there will not be a response from the user. For example, the statement "Your order has been placed" does not require a response.<br>- `ElicitIntent` - The next action is to determine the intent that the user wants to fulfill.<br>- `ElicitSlot` - The next action is to elicit a slot value from the user. |
| `fulfillmentState` | [FulfillmentState](shapes-1.md#fulfillmentstate) | no |  | The fulfillment state of the intent. The possible values are:<br>- `Failed` - The Lambda function associated with the intent failed to fulfill the intent.<br>- `Fulfilled` - The intent has fulfilled by the Lambda function associated with the intent.<br>- `ReadyForFulfillment` - All of the information necessary for the intent is present and the intent ready to be fulfilled by the client application. |
| `slotToElicit` | string | no |  | The next slot to elicit from the user. If there is not slot to elicit, the field is blank. |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- Internal service error. Retry the call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- Exceeded a limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | string | no |  |  |
| `message` | string | no |  |  |

### LoopDetectedException

- Kind: structure (error, server, HTTP 508)
- This exception is not used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MessageFormatType

- Kind: enum

| Value | Description |
|---|---|
| `PlainText` |  |
| `CustomPayload` |  |
| `SSML` |  |
| `Composite` |  |

### NotAcceptableException

- Kind: structure (error, client, HTTP 406)
- The accept header in the request does not have a valid value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource (such as the Amazon Lex bot or an alias) that is referred to is not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PredictedIntent

- Kind: structure
- An intent that Amazon Lex suggests satisfies the user's intent. Includes the name of the intent, the confidence that Amazon Lex has that the user's intent is satisfied, and the slots defined for the intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `intentName` | string | no |  | The name of the intent that Amazon Lex suggests satisfies the user's intent. |
| `nluIntentConfidence` | [IntentConfidence](shapes-1.md#intentconfidence) | no |  | Indicates how confident Amazon Lex is that an intent satisfies the user's intent. |
| `slots` | map<string, string> | no | sensitive | The slot and slot values associated with the predicted intent. |

### RequestTimeoutException

- Kind: structure (error, client, HTTP 408)
- The input speech is too long.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResponseCard

- Kind: structure
- If you configure a response card when creating your bots, Amazon Lex substitutes the session attributes and slot values that are available, and then returns it. The response card can also come from a Lambda function ( `dialogCodeHook` and `fulfillmentActivity` on an intent).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no |  | The version of the response card format. |
| `contentType` | [ContentType](shapes-1.md#contenttype) | no |  | The content type of the response. |
| `genericAttachments` | list<[GenericAttachment](shapes-1.md#genericattachment)> | no | length 0..10 | An array of attachment objects representing options. |

### SentimentResponse

- Kind: structure
- The sentiment expressed in an utterance.<br>When the bot is configured to send utterances to Amazon Comprehend for sentiment analysis, this field structure contains the result of the analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sentimentLabel` | string | no |  | The inferred sentiment that Amazon Comprehend has the highest confidence in. |
| `sentimentScore` | string | no |  | The likelihood that the sentiment was correctly inferred. |

### UnsupportedMediaTypeException

- Kind: structure (error, client, HTTP 415)
- The Content-Type header (`PostContent` API) has an invalid value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- End of support: neither the service shape nor the operations of this model carry the `smithy.api#deprecated` trait. The Service Authorization Reference page "Actions, resources, and condition keys for Amazon Lex" (https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, retrieved 2026-12-18) lists the operations of this model (`DeleteSession`, `GetSession`, `PostContent`, `PostText`, `PutSession`) under "API operations defined by Amazon Lex" with the SDK client `lex-runtime`, on the same page as operations of the model `lex-model-building-service` (SDK client `lex-models`); every operation of that model is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08"). The Amazon Connect Customer Administrator Guide page "Add an Amazon Lex bot to Connect Customer" (https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html, retrieved 2026-12-17) states "On September 15, 2025, AWS will discontinue support for Amazon Lex V1. After September 15, 2025, you will no longer be able to access the Amazon Lex V1 console or Amazon Lex V1 resources." Amazon Lex V2 is the separate models `lex-models-v2` (Amazon Lex Model Building V2) and `lex-runtime-v2` (Amazon Lex Runtime V2).
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-service/service/2016-11-28/lex-runtime-service-2016-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
