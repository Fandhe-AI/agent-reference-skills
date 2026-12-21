---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json
---

# Amazon Lex Runtime V2 data types (lex-runtime-v2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lex-runtime-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json#L1807-L1820 (shape `HeartbeatEvent`, lines 1807-1820 of the model file, verbatim):

```json
    "com.amazonaws.lexruntimev2#HeartbeatEvent": {
      "type": "structure",
      "members": {
        "eventId": {
          "target": "com.amazonaws.lexruntimev2#EventId",
          "traits": {
            "smithy.api#documentation": "<p>A unique identifier of the event sent by Amazon Lex V2. The identifier is in\n         the form <code>RESPONSE-N</code>, where N is a number starting with one\n         and incremented for each event sent by Amazon Lex V2 in the current\n         session.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Event that Amazon Lex V2 sends to indicate that the stream is still open\n         between the client application and Amazon Lex V2 </p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ActiveContext

- Kind: structure
- Contains information about the contexts that a user is using in a session. You can configure Amazon Lex V2 to set a context when an intent is fulfilled, or you can set a context using the , , or operations.<br>Use a context to indicate to Amazon Lex V2 intents that should be used as follow-up intents. For example, if the active context is `order-fulfilled`, only intents that have `order-fulfilled` configured as a trigger are considered for follow up.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..100; pattern `^([A-Za-z0-9]_?)+$` | The name of the context. |
| `timeToLive` | [ActiveContextTimeToLive](shapes-1.md#activecontexttimetolive) | yes |  | Indicates the number of turns or seconds that the context is active. Once the time to live expires, the context is no longer returned in a response. |
| `contextAttributes` | map<string, string> | yes | length 0..10 | A list of contexts active for the request. A context can be activated when a previous intent is fulfilled, or by including the context in the request.<br>If you don't specify a list of contexts, Amazon Lex V2 will use the current list of contexts for the session. If you specify an empty list, all contexts for the session are cleared. |

### ActiveContextTimeToLive

- Kind: structure
- The time that a context is active. You can specify the time to live in seconds or in conversation turns.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeToLiveInSeconds` | integer | yes | range 5..86400 | The number of seconds that the context is active. You can specify between 5 and 86400 seconds (24 hours). |
| `turnsToLive` | integer | yes | range 1..20 | The number of turns that the context is active. You can specify up to 20 turns. Each request and response from the bot is a turn. |

### AudioInputEvent

- Kind: structure
- Represents a chunk of audio sent from the client application to Amazon Lex V2. The audio is all or part of an utterance from the user.<br>Amazon Lex V2 accumulates audio chunks until it recognizes a natural pause in speech before processing the input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audioChunk` | blob | no |  | An encoded stream of audio. |
| `contentType` | string | yes | length 1.. | The encoding used for the audio chunk. You must use 8 KHz PCM 16-bit mono-channel little-endian format. The value of the field should be:<br>`audio/lpcm; sample-rate=8000; sample-size-bits=16; channel-count=1; is-big-endian=false` |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier that your application assigns to the event. You can use this to identify events in logs. |
| `clientTimestampMillis` | long | no | model default `0` | A timestamp set by the client of the date and time that the event was sent to Amazon Lex V2. |

### AudioResponseEvent

- Kind: structure
- An event sent from Amazon Lex V2 to your client application containing audio to play to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `audioChunk` | blob | no |  | A chunk of the audio to play. |
| `contentType` | string | no | length 1.. | The encoding of the audio chunk. This is the same as the encoding configure in the `contentType` field of the `ConfigurationEvent`. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form `RESPONSE-N`, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session. |

### BadGatewayException

- Kind: structure (error, server, HTTP 502)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Button

- Kind: structure
- A button that appears on a response card show to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..50 | The text that is displayed on the button. |
| `value` | string | yes | length 1..50 | The value returned to Amazon Lex V2 when a user chooses the button. |

### ConfidenceScore

- Kind: structure
- Provides a score that indicates the confidence that Amazon Lex V2 has that an intent is the one that satisfies the user's intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `score` | double | no | model default `0` | A score that indicates how confident Amazon Lex V2 is that an intent satisfies the user's intent. Ranges between 0.00 and 1.00. Higher scores indicate higher confidence. |

### ConfigurationEvent

- Kind: structure
- The initial event sent from the application to Amazon Lex V2 to configure the conversation, including session and request attributes and the response content type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestAttributes` | map<string, string> | no |  | Request-specific information passed between the client application and Amazon Lex V2.<br>The namespace `x-amz-lex:` is reserved for special attributes. Don't create any request attributes for prefix `x-amz-lex:`. |
| `responseContentType` | string | yes | length 1.. | The message that Amazon Lex V2 returns in the response can be either text or speech based on the `responseContentType` value.<br>- If the value is `text/plain;charset=utf-8`, Amazon Lex V2 returns text in the response.<br>- If the value begins with `audio/`, Amazon Lex V2 returns speech in the response. Amazon Lex V2 uses Amazon Polly to generate the speech using the configuration that you specified in the `requestContentType` parameter. For example, if you specify `audio/mpeg` as the value, Amazon Lex V2 returns speech in the MPEG format.<br>- If the value is `audio/pcm`, the speech returned is audio/pcm in 16-bit, little-endian format.<br>- The following are the accepted values:<br>- audio/mpeg<br>- audio/ogg<br>- audio/pcm<br>- audio/\* (defaults to mpeg)<br>- text/plain; charset=utf-8 |
| `sessionState` | [SessionState](shapes-1.md#sessionstate) | no |  |  |
| `welcomeMessages` | list<[Message](shapes-1.md#message)> | no | length 0..10 | A list of messages to send to the user.<br>If you set the `welcomeMessage` field, you must also set the [`DialogAction`](https://docs.aws.amazon.com/lexv2/latest/dg/API_runtime_DialogAction.html) structure's [`type`](https://docs.aws.amazon.com/lexv2/latest/dg/API_runtime_DialogAction.html#lexv2-Type-runtime_DialogAction-type) field. |
| `disablePlayback` | boolean | no | model default `false` | Determines whether Amazon Lex V2 should send audio responses to the client application.<br>Set this field to false when the client is operating in a playback mode where audio responses are played to the user. If the client isn't operating in playback mode, such as a text chat application, set this to true so that Amazon Lex V2 doesn't wait for the prompt to finish playing on the client. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier that your application assigns to the event. You can use this to identify events in logs. |
| `clientTimestampMillis` | long | no | model default `0` | A timestamp set by the client of the date and time that the event was sent to Amazon Lex V2. |

### ConfirmationState

- Kind: enum

| Value | Description |
|---|---|
| `Confirmed` |  |
| `Denied` |  |
| `None` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ConversationMode

- Kind: enum

| Value | Description |
|---|---|
| `AUDIO` |  |
| `TEXT` |  |

### DTMFInputEvent

- Kind: structure
- A DTMF character sent from the client application. DTMF characters are typically sent from a phone keypad to represent numbers. For example, you can have Amazon Lex V2 process a credit card number input from a phone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputCharacter` | string | yes | length 1..1; pattern `^[A-D0-9#*]{1}$`; sensitive | The DTMF character that the user pressed. The allowed characters are A - D, 0 - 9, # and \*. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier that your application assigns to the event. You can use this to identify events in logs. |
| `clientTimestampMillis` | long | no | model default `0` | A timestamp set by the client of the date and time that the event was sent to Amazon Lex V2. |

### DependencyFailedException

- Kind: structure (error, client, HTTP 424)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### DialogAction

- Kind: structure
- The next action that Amazon Lex V2 should take.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DialogActionType](shapes-1.md#dialogactiontype) | yes |  | The next action that the bot should take in its interaction with the user. The following values are possible:<br>- `Close` – Indicates that there will not be a response from the user. For example, the statement "Your order has been placed" does not require a response.<br>- `ConfirmIntent` – The next action is asking the user if the intent is complete and ready to be fulfilled. This is a yes/no question such as "Place the order?"<br>- `Delegate` – The next action is determined by Amazon Lex V2.<br>- `ElicitIntent` – The next action is to elicit an intent from the user.<br>- `ElicitSlot` – The next action is to elicit a slot value from the user. |
| `slotToElicit` | string | no | length 1.. | The name of the slot that should be elicited from the user. |
| `slotElicitationStyle` | [StyleType](shapes-1.md#styletype) | no |  | Configures the slot to use spell-by-letter or spell-by-word style. When you use a style on a slot, users can spell out their input to make it clear to your bot.<br>- Spell by letter - "b" "o" "b"<br>- Spell by word - "b as in boy" "o as in oscar" "b as in boy"<br>For more information, see [Using spelling to enter slot values](https://docs.aws.amazon.com/lexv2/latest/dg/spelling-styles.html). |
| `subSlotToElicit` | [ElicitSubSlot](shapes-1.md#elicitsubslot) | no |  | The name of the constituent sub slot of the composite slot specified in slotToElicit that should be elicited from the user. |

### DialogActionType

- Kind: enum

| Value | Description |
|---|---|
| `Close` |  |
| `ConfirmIntent` |  |
| `Delegate` |  |
| `ElicitIntent` |  |
| `ElicitSlot` |  |
| `None` |  |

### DisconnectionEvent

- Kind: structure
- A notification from the client that it is disconnecting from Amazon Lex V2. Sending a `DisconnectionEvent` event is optional, but can help identify a conversation in logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier that your application assigns to the event. You can use this to identify events in logs. |
| `clientTimestampMillis` | long | no | model default `0` | A timestamp set by the client of the date and time that the event was sent to Amazon Lex V2. |

### ElicitSubSlot

- Kind: structure
- The specific constituent sub slot of the composite slot to elicit in dialog action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1.. | The name of the slot that should be elicited from the user. |
| `subSlotToElicit` | [ElicitSubSlot](shapes-1.md#elicitsubslot) | no |  | The field is not supported. |

### HeartbeatEvent

- Kind: structure
- Event that Amazon Lex V2 sends to indicate that the stream is still open between the client application and Amazon Lex V2

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form `RESPONSE-N`, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session. |

### ImageResponseCard

- Kind: structure
- A card that is shown to the user by a messaging platform. You define the contents of the card, the card is displayed by the platform.<br>When you use a response card, the response from the user is constrained to the text associated with a button on the card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length 1..250 | The title to display on the response card. The format of the title is determined by the platform displaying the response card. |
| `subtitle` | string | no | length 1..250 | The subtitle to display on the response card. The format of the subtitle is determined by the platform displaying the response card. |
| `imageUrl` | string | no | length 1..250 | The URL of an image to display on the response card. The image URL must be publicly available so that the platform displaying the response card has access to the image. |
| `buttons` | list<[Button](shapes-1.md#button)> | no | length 0..5 | A list of buttons that should be displayed on the response card. The arrangement of the buttons is determined by the platform that displays the button. |

### InputMode

- Kind: enum

| Value | Description |
|---|---|
| `Text` |  |
| `Speech` |  |
| `DTMF` |  |

### Intent

- Kind: structure
- The current intent that Amazon Lex V2 is attempting to fulfill.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1.. | The name of the intent. |
| `slots` | map<string, [Slot](shapes-1.md#slot)> | no |  | A map of all of the slots for the intent. The name of the slot maps to the value of the slot. If a slot has not been filled, the value is null. |
| `state` | [IntentState](shapes-1.md#intentstate) | no |  | Indicates the fulfillment state for the intent. The meanings of each value are as follows:<br>- `Failed` – The bot failed to fulfill the intent.<br>- `Fulfilled` – The bot has completed fulfillment of the intent.<br>- `FulfillmentInProgress` – The bot is in the middle of fulfilling the intent.<br>- `InProgress` – The bot is in the middle of eliciting the slot values that are necessary to fulfill the intent.<br>- `ReadyForFulfillment` – The bot has elicited all the slot values for the intent and is ready to fulfill the intent.<br>- `Waiting` – The bot is waiting for a response from the user (limited to streaming conversations). |
| `confirmationState` | [ConfirmationState](shapes-1.md#confirmationstate) | no |  | Indicates whether the intent has been `Confirmed`, `Denied`, or `None` if the confirmation stage has not yet been reached. |

### IntentResultEvent

- Kind: structure
- Contains the current state of the conversation between the client application and Amazon Lex V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inputMode` | [InputMode](shapes-1.md#inputmode) | no |  | Indicates whether the input to the operation was text, speech, or from a touch-tone keypad. |
| `interpretations` | list<[Interpretation](shapes-1.md#interpretation)> | no | length 0..5 | A list of intents that Amazon Lex V2 determined might satisfy the user's utterance.<br>Each interpretation includes the intent, a score that indicates how confident Amazon Lex V2 is that the interpretation is the correct one, and an optional sentiment response that indicates the sentiment expressed in the utterance. |
| `sessionState` | [SessionState](shapes-1.md#sessionstate) | no |  |  |
| `requestAttributes` | map<string, string> | no |  | The attributes sent in the request. |
| `sessionId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session in use. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form `RESPONSE-N`, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session. |
| `recognizedBotMember` | [RecognizedBotMember](shapes-1.md#recognizedbotmember) | no |  | The bot member that is processing the intent. |

### IntentState

- Kind: enum

| Value | Description |
|---|---|
| `Failed` |  |
| `Fulfilled` |  |
| `InProgress` |  |
| `ReadyForFulfillment` |  |
| `Waiting` |  |
| `FulfillmentInProgress` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Interpretation

- Kind: structure
- An object containing information about an intent that Amazon Lex V2 determined might satisfy the user's utterance. The intents are ordered by the confidence score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nluConfidence` | [ConfidenceScore](shapes-1.md#confidencescore) | no |  | Determines the threshold where Amazon Lex V2 will insert the `AMAZON.FallbackIntent`, `AMAZON.KendraSearchIntent`, or both when returning alternative intents in a response. `AMAZON.FallbackIntent` and `AMAZON.KendraSearchIntent` are only inserted if they are configured for the bot. |
| `sentimentResponse` | [SentimentResponse](shapes-1.md#sentimentresponse) | no |  | The sentiment expressed in an utterance.<br>When the bot is configured to send utterances to Amazon Comprehend for sentiment analysis, this field contains the result of the analysis. |
| `intent` | [Intent](shapes-1.md#intent) | no |  | A list of intents that might satisfy the user's utterance. The intents are ordered by the confidence score. |
| `interpretationSource` | [InterpretationSource](shapes-1.md#interpretationsource) | no |  | Specifies the service that interpreted the input. |

### InterpretationSource

- Kind: enum

| Value | Description |
|---|---|
| `Bedrock` |  |
| `Lex` |  |

### Message

- Kind: structure
- Container for text that is returned to the customer..

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | no | length 1..1024; sensitive | The text of the message. |
| `contentType` | [MessageContentType](shapes-1.md#messagecontenttype) | yes |  | Indicates the type of response. |
| `imageResponseCard` | [ImageResponseCard](shapes-1.md#imageresponsecard) | no |  |  |

### MessageContentType

- Kind: enum

| Value | Description |
|---|---|
| `CustomPayload` |  |
| `ImageResponseCard` |  |
| `PlainText` |  |
| `SSML` |  |

### PlaybackCompletionEvent

- Kind: structure
- Event sent from the client application to Amazon Lex V2 to indicate that playback of audio is complete and that Amazon Lex V2 should start processing the user's input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier that your application assigns to the event. You can use this to identify events in logs. |
| `clientTimestampMillis` | long | no | model default `0` | A timestamp set by the client of the date and time that the event was sent to Amazon Lex V2. |

### PlaybackInterruptionEvent

- Kind: structure
- Event sent from Amazon Lex V2 to indicate to the client application should stop playback of audio. For example, if the client is playing a prompt that asks for the user's telephone number, the user might start to say the phone number before the prompt is complete. Amazon Lex V2 sends this event to the client application to indicate that the user is responding and that Amazon Lex V2 is processing their input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventReason` | [PlaybackInterruptionReason](shapes-1.md#playbackinterruptionreason) | no |  | Indicates the type of user input that Amazon Lex V2 detected. |
| `causedByEventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the event that contained the audio, DTMF, or text that caused the interruption. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form `RESPONSE-N`, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session. |

### PlaybackInterruptionReason

- Kind: enum

| Value | Description |
|---|---|
| `DTMF_START_DETECTED` |  |
| `TEXT_DETECTED` |  |
| `VOICE_START_DETECTED` |  |

### RecognizedBotMember

- Kind: structure
- The bot member that processes the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot member that processes the request. |
| `botName` | string | no | length 1..100; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the bot member that processes the request. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### RuntimeHintDetails

- Kind: structure
- Provides an array of phrases that should be given preference when resolving values for a slot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtimeHintValues` | list<[RuntimeHintValue](shapes-1.md#runtimehintvalue)> | no | length 1..100 | One or more strings that Amazon Lex V2 should look for in the input to the bot. Each phrase is given preference when deciding on slot values. |
| `subSlotHints` | map<string, [RuntimeHintDetails](shapes-1.md#runtimehintdetails)> | no |  | A map of constituent sub slot names inside a composite slot in the intent and the phrases that should be added for each sub slot. Inside each composite slot hints, this structure provides a mechanism to add granular sub slot phrases. Only sub slot hints are supported for composite slots. The intent name, composite slot name and the constituent sub slot names must exist. |

### RuntimeHintValue

- Kind: structure
- Provides the phrase that Amazon Lex V2 should look for in the user's input to the bot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `phrase` | string | yes | length 1..140 | The phrase that Amazon Lex V2 should look for in the user's input to the bot. |

### RuntimeHints

- Kind: structure
- You can provide Amazon Lex V2 with hints to the phrases that a customer is likely to use for a slot. When a slot with hints is resolved, the phrases in the runtime hints are preferred in the resolution. You can provide hints for a maximum of 100 intents. You can provide a maximum of 100 slots.<br>Before you can use runtime hints with an existing bot, you must first rebuild the bot.<br>For more information, see [Using runtime hints to improve recognition of slot values](https://docs.aws.amazon.com/lexv2/latest/dg/using-hints.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `slotHints` | map<string, map<string, [RuntimeHintDetails](shapes-1.md#runtimehintdetails)>> | no |  | A list of the slots in the intent that should have runtime hints added, and the phrases that should be added for each slot.<br>The first level of the `slotHints` map is the name of the intent. The second level is the name of the slot within the intent. For more information, see [Using hints to improve accuracy](https://docs.aws.amazon.com/lexv2/latest/dg/using-hints.html).<br>The intent name and slot name must exist. |

### SentimentResponse

- Kind: structure
- Provides information about the sentiment expressed in a user's response in a conversation. Sentiments are determined using Amazon Comprehend. Sentiments are only returned if they are enabled for the bot.<br>For more information, see [Determine Sentiment](https://docs.aws.amazon.com/comprehend/latest/dg/how-sentiment.html) in the Amazon Comprehend developer guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sentiment` | [SentimentType](shapes-1.md#sentimenttype) | no |  | The overall sentiment expressed in the user's response. This is the sentiment most likely expressed by the user based on the analysis by Amazon Comprehend. |
| `sentimentScore` | [SentimentScore](shapes-1.md#sentimentscore) | no |  |  |

### SentimentScore

- Kind: structure
- The individual sentiment responses for the utterance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `positive` | double | no | model default `0` | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `POSITIVE` sentiment. |
| `negative` | double | no | model default `0` | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `NEGATIVE` sentiment. |
| `neutral` | double | no | model default `0` | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `NEUTRAL` sentiment. |
| `mixed` | double | no | model default `0` | The level of confidence that Amazon Comprehend has in the accuracy of its detection of the `MIXED` sentiment. |

### SentimentType

- Kind: enum

| Value | Description |
|---|---|
| `MIXED` |  |
| `NEGATIVE` |  |
| `NEUTRAL` |  |
| `POSITIVE` |  |

### SessionState

- Kind: structure
- The state of the user's session with Amazon Lex V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dialogAction` | [DialogAction](shapes-1.md#dialogaction) | no |  | The next step that Amazon Lex V2 should take in the conversation with a user. |
| `intent` | [Intent](shapes-1.md#intent) | no |  | The active intent that Amazon Lex V2 is processing. |
| `activeContexts` | list<[ActiveContext](shapes-1.md#activecontext)> | no | length 0..20 | One or more contexts that indicate to Amazon Lex V2 the context of a request. When a context is active, Amazon Lex V2 considers intents with the matching context as a trigger as the next intent in a session. |
| `sessionAttributes` | map<string, string> | no |  | Map of key/value pairs representing session-specific context information. It contains application information passed between Amazon Lex V2 and a client application. |
| `originatingRequestId` | string | no | length 1.. | A unique identifier for a specific request. |
| `runtimeHints` | [RuntimeHints](shapes-1.md#runtimehints) | no |  | Hints for phrases that a customer is likely to use for a slot. Amazon Lex V2 uses the hints to help determine the correct value of a slot. |

### Shape

- Kind: enum

| Value | Description |
|---|---|
| `Scalar` |  |
| `List` |  |
| `Composite` |  |

### Slot

- Kind: structure
- A value that Amazon Lex V2 uses to fulfill an intent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [Value](shapes-1.md#value) | no |  | The current value of the slot. |
| `shape` | [Shape](shapes-1.md#shape) | no |  | When the `shape` value is `List`, it indicates that the `values` field contains a list of slot values. When the value is `Scalar`, it indicates that the `value` field contains a single value. |
| `values` | list<[Slot](shapes-1.md#slot)> | no |  | A list of one or more values that the user provided for the slot. For example, if a for a slot that elicits pizza toppings, the values might be "pepperoni" and "pineapple." |
| `subSlots` | map<string, [Slot](shapes-1.md#slot)> | no |  | The constituent sub slots of a composite slot. |

### StartConversationRequestEventStream

- Kind: union
- Represents a stream of events between your application and Amazon Lex V2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationEvent` | [ConfigurationEvent](shapes-1.md#configurationevent) | no |  | Configuration information sent from your client application to Amazon Lex V2 |
| `AudioInputEvent` | [AudioInputEvent](shapes-1.md#audioinputevent) | no |  | Speech audio sent from your client application to Amazon Lex V2. Audio starts accumulating when Amazon Lex V2 identifies a voice and continues until a natural pause in the speech is found before processing. |
| `DTMFInputEvent` | [DTMFInputEvent](shapes-1.md#dtmfinputevent) | no |  | DTMF information sent to Amazon Lex V2 by your application. Amazon Lex V2 accumulates the DMTF information from when the user sends the first character and ends<br>- when there's a pause longer that the value configured for the end timeout.<br>- when there's a digit that is the configured end character.<br>- when Amazon Lex V2 accumulates characters equal to the maximum DTMF character configuration. |
| `TextInputEvent` | [TextInputEvent](shapes-1.md#textinputevent) | no |  | Text sent from your client application to Amazon Lex V2. Each `TextInputEvent` is processed individually. |
| `PlaybackCompletionEvent` | [PlaybackCompletionEvent](shapes-1.md#playbackcompletionevent) | no |  | Event sent from the client application to Amazon Lex V2 to indicate that it has finished playing audio and that Amazon Lex V2 should start listening for user input. |
| `DisconnectionEvent` | [DisconnectionEvent](shapes-1.md#disconnectionevent) | no |  | Event sent from the client application to indicate to Amazon Lex V2 that the conversation is over. |

### StartConversationResponseEventStream

- Kind: union
- Represents a stream of events between Amazon Lex V2 and your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PlaybackInterruptionEvent` | [PlaybackInterruptionEvent](shapes-1.md#playbackinterruptionevent) | no |  |  |
| `TranscriptEvent` | [TranscriptEvent](shapes-1.md#transcriptevent) | no |  |  |
| `IntentResultEvent` | [IntentResultEvent](shapes-1.md#intentresultevent) | no |  | Event sent from Amazon Lex V2 to the client application containing the current state of the conversation between the user and Amazon Lex V2. |
| `TextResponseEvent` | [TextResponseEvent](shapes-1.md#textresponseevent) | no |  |  |
| `AudioResponseEvent` | [AudioResponseEvent](shapes-1.md#audioresponseevent) | no |  |  |
| `HeartbeatEvent` | [HeartbeatEvent](shapes-1.md#heartbeatevent) | no |  |  |
| `AccessDeniedException` | [AccessDeniedException](shapes-1.md#accessdeniedexception) | no |  | Exception thrown when the credentials passed with the request are invalid or expired. Also thrown when the credentials in the request do not have permission to access the `StartConversation` operation. |
| `ResourceNotFoundException` | [ResourceNotFoundException](shapes-1.md#resourcenotfoundexception) | no |  | Exception thrown if one of the input parameters points to a resource that does not exist. For example, if the bot ID specified does not exist. |
| `ValidationException` | [ValidationException](shapes-1.md#validationexception) | no |  | Exception thrown when one or more parameters could not be validated. The `message` contains the name of the field that isn't valid. |
| `ThrottlingException` | [ThrottlingException](shapes-1.md#throttlingexception) | no |  | Exception thrown when your application exceeds the maximum number of concurrent requests. |
| `InternalServerException` | [InternalServerException](shapes-1.md#internalserverexception) | no |  | An error occurred with Amazon Lex V2. |
| `ConflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  | Exception thrown when two clients are using the same AWS account, Amazon Lex V2 bot, and session ID. |
| `DependencyFailedException` | [DependencyFailedException](shapes-1.md#dependencyfailedexception) | no |  |  |
| `BadGatewayException` | [BadGatewayException](shapes-1.md#badgatewayexception) | no |  |  |

### StyleType

- Kind: enum

| Value | Description |
|---|---|
| `Default` |  |
| `SpellByLetter` |  |
| `SpellByWord` |  |

### TextInputEvent

- Kind: structure
- The event sent from your client application to Amazon Lex V2 with text input from the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | yes | length 1..1024; sensitive | The text from the user. Amazon Lex V2 processes this as a complete statement. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier that your application assigns to the event. You can use this to identify events in logs. |
| `clientTimestampMillis` | long | no | model default `0` | A timestamp set by the client of the date and time that the event was sent to Amazon Lex V2. |

### TextResponseEvent

- Kind: structure
- The event sent from Amazon Lex V2 to your application with text to present to the user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-1.md#message)> | no | length 0..10 | A list of messages to send to the user. Messages are ordered based on the order that you returned the messages from your Lambda function or the order that the messages are defined in the bot. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form `RESPONSE-N`, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### TranscriptEvent

- Kind: structure
- Event sent from Amazon Lex V2 to your client application that contains a transcript of voice audio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `transcript` | string | no |  | The transcript of the voice audio from the user. |
| `eventId` | string | no | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | A unique identifier of the event sent by Amazon Lex V2. The identifier is in the form `RESPONSE-N`, where N is a number starting with one and incremented for each event sent by Amazon Lex V2 in the current session. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- 

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### Value

- Kind: structure
- Information about the value provided for a slot and Amazon Lex V2's interpretation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `originalValue` | string | no | length 1.. | The part of the user's response to the slot elicitation that Amazon Lex V2 determines is relevant to the slot value. |
| `interpretedValue` | string | yes | length 1.. | The value that Amazon Lex V2 determines for the slot, given the user input. The actual value depends on the setting of the value selection strategy for the bot. You can choose to use the value entered by the user, or you can have Amazon Lex V2 choose the first value in the `resolvedValues` list. |
| `resolvedValues` | list<string> | no |  | A list of values that Amazon Lex V2 determines are possible resolutions for the user input. The first value matches the `interpretedValue`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Source inconsistency: the model documentation of `ActiveContext` says "you can set a context using the , , or  operations."; the names of the three operations that the sentence refers to are empty in the model text (`the , , or  operations`), so the model does not say which operations are meant. This page does not fill them in. The table keeps the model text.

## Related

- [README](README.md)
