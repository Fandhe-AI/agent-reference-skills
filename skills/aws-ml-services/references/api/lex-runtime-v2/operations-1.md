---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json
---

# Amazon Lex Runtime V2 operations (lex-runtime-v2)

## Signature / Usage

Operations of `lex-runtime-v2` (sdkId `Lex Runtime V2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteSession`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /bots/{botId}/botAliases/{botAliasId}/botLocales/{localeId}/sessions/{sessionId} HTTP/1.1
```

## Options / Props

### `DeleteSession`

- Removes session information for a specified bot, alias, and user ID.<br>You can use this operation to restart a conversation with a bot. When you remove a session, the entire history of the session is removed so that you can start again.<br>You don't need to delete a session. Sessions have a time limit and will expire. Set the session time limit when you create the bot. The default is 5 minutes, but you can specify anything between 1 minute and 24 hours.<br>If you specify a bot or alias ID that doesn't exist, you receive a `BadRequestException.`<br>If the locale doesn't exist in the bot, or if the locale hasn't been enables for the alias, you receive a `BadRequestException`.
- HTTP: `DELETE /bots/{botId}/botAliases/{botAliasId}/botLocales/{localeId}/sessions/{sessionId}` (success 200)
- CLI: `aws lexv2-runtime delete-session`
- boto3: `delete_session` (client `lexv2-runtime`)
- IAM actions: `lex:DeleteSession`

Request (`DeleteSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the session data. |
| `botAliasId` | string | uri | yes |  | The alias identifier in use for the bot that contains the session data. |
| `localeId` | string | uri | yes | length 1.. | The locale where the session is in use. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session to delete. |

Response (`DeleteSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `botId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contained the session data. |
| `botAliasId` | string | body |  | The alias identifier in use for the bot that contained the session data. |
| `localeId` | string | body | length 1.. | The locale where the session was used. |
| `sessionId` | string | body | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the deleted session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSession`

- Returns session information for a specified bot, alias, and user.<br>For example, you can use this operation to retrieve session information for a user that has left a long-running session in use.<br>If the bot, alias, or session identifier doesn't exist, Amazon Lex V2 returns a `BadRequestException`. If the locale doesn't exist or is not enabled for the alias, you receive a `BadRequestException`.
- HTTP: `GET /bots/{botId}/botAliases/{botAliasId}/botLocales/{localeId}/sessions/{sessionId}` (success 200)
- CLI: `aws lexv2-runtime get-session`
- boto3: `get_session` (client `lexv2-runtime`)
- IAM actions: `lex:GetSession`

Request (`GetSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that contains the session data. |
| `botAliasId` | string | uri | yes |  | The alias identifier in use for the bot that contains the session data. |
| `localeId` | string | uri | yes | length 1.. | The locale where the session is in use. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session to return. |

Response (`GetSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | length 1.. | The identifier of the returned session. |
| `messages` | list<[Message](shapes-1.md#message)> | body | length 0..10 | A list of messages that were last sent to the user. The messages are ordered based on the order that your returned the messages from your Lambda function or the order that messages are defined in the bot. |
| `interpretations` | list<[Interpretation](shapes-1.md#interpretation)> | body | length 0..5 | A list of intents that Amazon Lex V2 determined might satisfy the user's utterance.<br>Each interpretation includes the intent, a score that indicates how confident Amazon Lex V2 is that the interpretation is the correct one, and an optional sentiment response that indicates the sentiment expressed in the utterance. |
| `sessionState` | [SessionState](shapes-1.md#sessionstate) | body |  | Represents the current state of the dialog between the user and the bot.<br>You can use this to determine the progress of the conversation and what the next action might be. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutSession`

- Creates a new session or modifies an existing session with an Amazon Lex V2 bot. Use this operation to enable your application to set the state of the bot.
- HTTP: `POST /bots/{botId}/botAliases/{botAliasId}/botLocales/{localeId}/sessions/{sessionId}` (success 200)
- CLI: `aws lexv2-runtime put-session`
- boto3: `put_session` (client `lexv2-runtime`)
- IAM actions: `lex:PutSession`

Request (`PutSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that receives the session data. |
| `botAliasId` | string | uri | yes |  | The alias identifier of the bot that receives the session data. |
| `localeId` | string | uri | yes | length 1.. | The locale where the session is in use. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session that receives the session data. |
| `messages` | list<[Message](shapes-1.md#message)> | body | no | length 0..10 | A list of messages to send to the user. Messages are sent in the order that they are defined in the list. |
| `sessionState` | [SessionState](shapes-1.md#sessionstate) | body | yes |  | Sets the state of the session with the user. You can use this to set the current intent, attributes, context, and dialog action. Use the dialog action to determine the next step that Amazon Lex V2 should use in the conversation with the user. |
| `requestAttributes` | map<string, string> | body | no |  | Request-specific information passed between Amazon Lex V2 and the client application.<br>The namespace `x-amz-lex:` is reserved for special attributes. Don't create any request attributes with the prefix `x-amz-lex:`. |
| `responseContentType` | string | header `ResponseContentType` | no | length 1.. | The message that Amazon Lex V2 returns in the response can be either text or speech depending on the value of this parameter.<br>- If the value is `text/plain; charset=utf-8`, Amazon Lex V2 returns text in the response. |

Response (`PutSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `contentType` | string | header `Content-Type` | length 1.. | The type of response. Same as the type specified in the `responseContentType` field in the request. |
| `messages` | string | header `x-amz-lex-messages` | length 1.. | A list of messages that were last sent to the user. The messages are ordered based on how you return the messages from you Lambda function or the order that the messages are defined in the bot. |
| `sessionState` | string | header `x-amz-lex-session-state` | length 1.. | A base-64-encoded gzipped field that represents the current state of the dialog between the user and the bot. Use this to determine the progress of the conversation and what the next action may be. |
| `requestAttributes` | string | header `x-amz-lex-request-attributes` | length 1.. | A base-64-encoded gzipped field that provides request-specific information passed between the client application and Amazon Lex V2. These are the same as the `requestAttribute` parameter in the call to the `PutSession` operation. |
| `sessionId` | string | header `x-amz-lex-session-id` | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session that received the data. |
| `audioStream` | blob | payload | model default `""` | If the requested content type was audio, the audio version of the message to convey to the user. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RecognizeText`

- Sends user input to Amazon Lex V2. Client applications use this API to send requests to Amazon Lex V2 at runtime. Amazon Lex V2 then interprets the user input using the machine learning model that it build for the bot.<br>In response, Amazon Lex V2 returns the next message to convey to the user and an optional response card to display.<br>If the optional post-fulfillment response is specified, the messages are returned as follows. For more information, see [PostFulfillmentStatusSpecification](https://docs.aws.amazon.com/lexv2/latest/dg/API_PostFulfillmentStatusSpecification.html).<br>- Success message - Returned if the Lambda function completes successfully and the intent state is fulfilled or ready fulfillment if the message is present.<br>- Failed message - The failed message is returned if the Lambda function throws an exception or if the Lambda function returns a failed intent state without a message.<br>- Timeout message - If you don't configure a timeout message and a timeout, and the Lambda function doesn't return within 30 seconds, the timeout message is returned. If you configure a timeout, the timeout message is returned when the period times out.<br>For more information, see [Completion message](https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete.html).
- HTTP: `POST /bots/{botId}/botAliases/{botAliasId}/botLocales/{localeId}/sessions/{sessionId}/text` (success 200)
- CLI: `aws lexv2-runtime recognize-text`
- boto3: `recognize_text` (client `lexv2-runtime`)
- IAM actions: `lex:RecognizeText`

Request (`RecognizeTextRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that processes the request. |
| `botAliasId` | string | uri | yes |  | The alias identifier in use for the bot that processes the request. |
| `localeId` | string | uri | yes | length 1.. | The locale where the session is in use. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the user session that is having the conversation. |
| `text` | string | body | yes | length 1..1024; sensitive | The text that the user entered. Amazon Lex V2 interprets this text. |
| `sessionState` | [SessionState](shapes-1.md#sessionstate) | body | no |  | The current state of the dialog between the user and the bot. |
| `requestAttributes` | map<string, string> | body | no |  | Request-specific information passed between the client application and Amazon Lex V2<br>The namespace `x-amz-lex:` is reserved for special attributes. Don't create any request attributes with the prefix `x-amz-lex:`. |

Response (`RecognizeTextResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<[Message](shapes-1.md#message)> | body | length 0..10 | A list of messages last sent to the user. The messages are ordered based on the order that you returned the messages from your Lambda function or the order that the messages are defined in the bot. |
| `sessionState` | [SessionState](shapes-1.md#sessionstate) | body |  | Represents the current state of the dialog between the user and the bot.<br>Use this to determine the progress of the conversation and what the next action may be. |
| `interpretations` | list<[Interpretation](shapes-1.md#interpretation)> | body | length 0..5 | A list of intents that Amazon Lex V2 determined might satisfy the user's utterance.<br>Each interpretation includes the intent, a score that indicates now confident Amazon Lex V2 is that the interpretation is the correct one, and an optional sentiment response that indicates the sentiment expressed in the utterance. |
| `requestAttributes` | map<string, string> | body |  | The attributes sent in the request. |
| `sessionId` | string | body | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session in use. |
| `recognizedBotMember` | [RecognizedBotMember](shapes-1.md#recognizedbotmember) | body |  | The bot member that recognized the text. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RecognizeUtterance`

- Sends user input to Amazon Lex V2. You can send text or speech. Clients use this API to send text and audio requests to Amazon Lex V2 at runtime. Amazon Lex V2 interprets the user input using the machine learning model built for the bot.<br>The following request fields must be compressed with gzip and then base64 encoded before you send them to Amazon Lex V2.<br>- requestAttributes<br>- sessionState<br>The following response fields are compressed using gzip and then base64 encoded by Amazon Lex V2. Before you can use these fields, you must decode and decompress them.<br>- inputTranscript<br>- interpretations<br>- messages<br>- requestAttributes<br>- sessionState<br>The example contains a Java application that compresses and encodes a Java object to send to Amazon Lex V2, and a second that decodes and decompresses a response from Amazon Lex V2.<br>If the optional post-fulfillment response is specified, the messages are returned as follows. For more information, see [PostFulfillmentStatusSpecification](https://docs.aws.amazon.com/lexv2/latest/dg/API_PostFulfillmentStatusSpecification.html).<br>- Success message - Returned if the Lambda function completes successfully and the intent state is fulfilled or ready fulfillment if the message is present.<br>- Failed message - The failed message is returned if the Lambda function throws an exception or if the Lambda function returns a failed intent state without a message.<br>- Timeout message - If you don't configure a timeout message and a timeout, and the Lambda function doesn't return within 30 seconds, the timeout message is returned. If you configure a timeout, the timeout message is returned when the period times out.<br>For more information, see [Completion message](https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete.html).
- HTTP: `POST /bots/{botId}/botAliases/{botAliasId}/botLocales/{localeId}/sessions/{sessionId}/utterance` (success 200)
- CLI: `aws lexv2-runtime recognize-utterance`
- boto3: `recognize_utterance` (client `lexv2-runtime`)
- IAM actions: `lex:RecognizeUtterance`

Request (`RecognizeUtteranceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot that should receive the request. |
| `botAliasId` | string | uri | yes |  | The alias identifier in use for the bot that should receive the request. |
| `localeId` | string | uri | yes | length 1.. | The locale where the session is in use. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session in use. |
| `sessionState` | string | header `x-amz-lex-session-state` | no | sensitive | Sets the state of the session with the user. You can use this to set the current intent, attributes, context, and dialog action. Use the dialog action to determine the next step that Amazon Lex V2 should use in the conversation with the user.<br>The `sessionState` field must be compressed using gzip and then base64 encoded before sending to Amazon Lex V2. |
| `requestAttributes` | string | header `x-amz-lex-request-attributes` | no | sensitive | Request-specific information passed between the client application and Amazon Lex V2<br>The namespace `x-amz-lex:` is reserved for special attributes. Don't create any request attributes for prefix `x-amz-lex:`.<br>The `requestAttributes` field must be compressed using gzip and then base64 encoded before sending to Amazon Lex V2. |
| `requestContentType` | string | header `Content-Type` | yes | length 1.. | Indicates the format for audio input or that the content is text. The header must start with one of the following prefixes:<br>- PCM format, audio data must be in little-endian byte order.<br>- audio/l16; rate=16000; channels=1<br>- audio/x-l16; sample-rate=16000; channel-count=1<br>- audio/lpcm; sample-rate=8000; sample-size-bits=16; channel-count=1; is-big-endian=false<br>- Opus format<br>- audio/x-cbr-opus-with-preamble;preamble-size=0;bit-rate=256000;frame-size-milliseconds=4<br>- Text format<br>- text/plain; charset=utf-8 |
| `responseContentType` | string | header `Response-Content-Type` | no | length 1.. | The message that Amazon Lex V2 returns in the response can be either text or speech based on the `responseContentType` value.<br>- If the value is `text/plain;charset=utf-8`, Amazon Lex V2 returns text in the response.<br>- If the value begins with `audio/`, Amazon Lex V2 returns speech in the response. Amazon Lex V2 uses Amazon Polly to generate the speech using the configuration that you specified in the `responseContentType` parameter. For example, if you specify `audio/mpeg` as the value, Amazon Lex V2 returns speech in the MPEG format.<br>- If the value is `audio/pcm`, the speech returned is `audio/pcm` at 16 KHz in 16-bit, little-endian format.<br>- The following are the accepted values:<br>- audio/mpeg<br>- audio/ogg<br>- audio/pcm (16 KHz)<br>- audio/\* (defaults to mpeg)<br>- text/plain; charset=utf-8 |
| `inputStream` | blob | payload | no | model default `""` | User input in PCM or Opus audio format or text format as described in the `requestContentType` parameter. |

Response (`RecognizeUtteranceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `inputMode` | string | header `x-amz-lex-input-mode` | length 1.. | Indicates whether the input mode to the operation was text, speech, or from a touch-tone keypad. |
| `contentType` | string | header `Content-Type` | length 1.. | Content type as specified in the `responseContentType` in the request. |
| `messages` | string | header `x-amz-lex-messages` | length 1.. | A list of messages that were last sent to the user. The messages are ordered based on the order that you returned the messages from your Lambda function or the order that the messages are defined in the bot.<br>The `messages` field is compressed with gzip and then base64 encoded. Before you can use the contents of the field, you must decode and decompress the contents. See the example for a simple function to decode and decompress the contents. |
| `interpretations` | string | header `x-amz-lex-interpretations` | length 1.. | A list of intents that Amazon Lex V2 determined might satisfy the user's utterance.<br>Each interpretation includes the intent, a score that indicates how confident Amazon Lex V2 is that the interpretation is the correct one, and an optional sentiment response that indicates the sentiment expressed in the utterance.<br>The `interpretations` field is compressed with gzip and then base64 encoded. Before you can use the contents of the field, you must decode and decompress the contents. See the example for a simple function to decode and decompress the contents. |
| `sessionState` | string | header `x-amz-lex-session-state` | length 1.. | Represents the current state of the dialog between the user and the bot.<br>Use this to determine the progress of the conversation and what the next action might be.<br>The `sessionState` field is compressed with gzip and then base64 encoded. Before you can use the contents of the field, you must decode and decompress the contents. See the example for a simple function to decode and decompress the contents. |
| `requestAttributes` | string | header `x-amz-lex-request-attributes` | length 1.. | The attributes sent in the request.<br>The `requestAttributes` field is compressed with gzip and then base64 encoded. Before you can use the contents of the field, you must decode and decompress the contents. |
| `sessionId` | string | header `x-amz-lex-session-id` | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the session in use. |
| `inputTranscript` | string | header `x-amz-lex-input-transcript` | length 1.. | The text used to process the request.<br>If the input was an audio stream, the `inputTranscript` field contains the text extracted from the audio stream. This is the text that is actually processed to recognize intents and slot values. You can use this information to determine if Amazon Lex V2 is correctly processing the audio that you send.<br>The `inputTranscript` field is compressed with gzip and then base64 encoded. Before you can use the contents of the field, you must decode and decompress the contents. See the example for a simple function to decode and decompress the contents. |
| `audioStream` | blob | payload | model default `""` | The prompt or statement to send to the user. This is based on the bot configuration and context. For example, if Amazon Lex V2 did not understand the user intent, it sends the `clarificationPrompt` configured for the bot. If the intent requires confirmation before taking the fulfillment action, it sends the `confirmationPrompt`. Another example: Suppose that the Lambda function successfully fulfilled the intent, and sent a message to convey to the user. Then Amazon Lex V2 sends that message in the response. |
| `recognizedBotMember` | string | header `x-amz-lex-recognized-bot-member` | length 1.. | The bot member that recognized the utterance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadGatewayException`](shapes-1.md#badgatewayexception), [`ConflictException`](shapes-1.md#conflictexception), [`DependencyFailedException`](shapes-1.md#dependencyfailedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartConversation`

- Starts an HTTP/2 bidirectional event stream that enables you to send audio, text, or DTMF input in real time. After your application starts a conversation, users send input to Amazon Lex V2 as a stream of events. Amazon Lex V2 processes the incoming events and responds with streaming text or audio events.<br>Audio input must be in the following format: `audio/lpcm sample-rate=8000 sample-size-bits=16 channel-count=1; is-big-endian=false`.<br>If the optional post-fulfillment response is specified, the messages are returned as follows. For more information, see [PostFulfillmentStatusSpecification](https://docs.aws.amazon.com/lexv2/latest/dg/API_PostFulfillmentStatusSpecification.html).<br>- Success message - Returned if the Lambda function completes successfully and the intent state is fulfilled or ready fulfillment if the message is present.<br>- Failed message - The failed message is returned if the Lambda function throws an exception or if the Lambda function returns a failed intent state without a message.<br>- Timeout message - If you don't configure a timeout message and a timeout, and the Lambda function doesn't return within 30 seconds, the timeout message is returned. If you configure a timeout, the timeout message is returned when the period times out.<br>For more information, see [Completion message](https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete.html).<br>If the optional update message is configured, it is played at the specified frequency while the Lambda function is running and the update message state is active. If the fulfillment update message is not active, the Lambda function runs with a 30 second timeout.<br>For more information, see [Update message](https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-update.html)<br>The `StartConversation` operation is supported only in the following SDKs:<br>- [AWS SDK for C++](https://docs.aws.amazon.com/goto/SdkForCpp/runtime.lex.v2-2020-08-07/StartConversation)<br>- [AWS SDK for Java V2](https://docs.aws.amazon.com/goto/SdkForJavaV2/runtime.lex.v2-2020-08-07/StartConversation)<br>- [AWS SDK for Ruby V3](https://docs.aws.amazon.com/goto/SdkForRubyV3/runtime.lex.v2-2020-08-07/StartConversation)
- HTTP: `POST /bots/{botId}/botAliases/{botAliasId}/botLocales/{localeId}/sessions/{sessionId}/conversation` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: not listed (botocore 1.44.15 removes the client method `start_conversation` (client `lexv2-runtime`); see Notes)
- IAM actions: `lex:StartConversation`

Request (`StartConversationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `botId` | string | uri | yes | length 10..10; pattern `^[0-9a-zA-Z]+$` | The identifier of the bot to process the request. |
| `botAliasId` | string | uri | yes |  | The alias identifier in use for the bot that processes the request. |
| `localeId` | string | uri | yes | length 1.. | The locale where the session is in use. |
| `sessionId` | string | uri | yes | length 2..100; pattern `^[0-9a-zA-Z._:-]+$` | The identifier of the user session that is having the conversation. |
| `conversationMode` | [ConversationMode](shapes-1.md#conversationmode) | header `x-amz-lex-conversation-mode` | no |  | The conversation type that you are using the Amazon Lex V2. If the conversation mode is `AUDIO` you can send both audio and DTMF information. If the mode is `TEXT` you can only send text. |
| `requestEventStream` | [StartConversationRequestEventStream](shapes-1.md#startconversationrequesteventstream) | payload | yes |  | Represents the stream of events to Amazon Lex V2 from your application. The events are encoded as HTTP/2 data frames. |

Response (`StartConversationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `responseEventStream` | [StartConversationResponseEventStream](shapes-1.md#startconversationresponseeventstream) | payload |  | Represents the stream of events from Amazon Lex V2 to your application. The events are encoded as HTTP/2 data frames. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-runtime-v2/service/2020-08-07/lex-runtime-v2-2020-08-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lexv2-runtime/2020-08-07/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- boto3: `StartConversation`: botocore 1.44.15 `botocore/handlers.py` (https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/handlers.py) deletes the client method `start_conversation` when the client class is created (`remove_lex_v2_start_conversation`, registered for `creating-client-class.lex-runtime-v2`; docstring "Operation requires h2 which is currently unsupported in Python"), so the operation is in `service-2.json` but the boto3 client has no such method.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
