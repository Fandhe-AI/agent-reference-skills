---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/polly/service/2016-06-10/polly-2016-06-10.json
---

# Amazon Polly data types (polly)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `polly`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/polly/service/2016-06-10/polly-2016-06-10.json#L127-L133 (shape `CloseStreamEvent`, lines 127-133 of the model file, verbatim):

```json
    "com.amazonaws.polly#CloseStreamEvent": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Indicates the end of the input stream. After sending this event, the input stream\n     will be closed and all audio will be returned.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permissions to perform this action. For a custom voice that uses a customer managed key, Amazon Polly also returns this exception if you don't have the required Amazon Web Services KMS permissions on the key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AudioEvent

- Kind: structure
- Contains a chunk of synthesized audio data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AudioChunk` | blob | no |  | A chunk of synthesized audio data encoded in the format specified by the `OutputFormat` parameter. |

### AudioFormat

- Kind: enum

| Value | Description |
|---|---|
| `wav` |  |
| `flac` |  |
| `ogg_vorbis` |  |
| `mp3` |  |

### CloseStreamEvent

- Kind: structure
- Indicates the end of the input stream. After sending this event, the input stream will be closed and all audio will be returned.

(no members)

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. For a custom voice, the voice isn't in the status that the operation requires. Check the status with `GetVoice`, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource that the request conflicts with. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | yes |  | The type of the resource that the request conflicts with. |

### CustomVoiceLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `de-DE` |  |
| `en-US` |  |
| `es-US` |  |
| `fr-FR` |  |
| `hi-IN` |  |
| `it-IT` |  |
| `pt-BR` |  |

### CustomerManagedEncryption

- Kind: structure
- The customer managed key that encrypts your custom voice. If you don't specify a key, Amazon Polly encrypts the voice with an Amazon Web Services owned key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyArn` | string | yes | length 20..2048; pattern `^arn:aws(-(cn\|iso(-b)?\|us-gov\|eusc))?:kms:[a-z0-9_-]{1,50}:\d{12}:key/[a-zA-Z0-9-]+$` | The Amazon Resource Name (ARN) of the key. The key must be a symmetric encryption key in the same Amazon Web Services Region as the voice. To create the voice, you need `kms:DescribeKey`, `kms:GenerateDataKey`, and `kms:Decrypt` permissions on the key. To synthesize speech with the voice, you need `kms:Decrypt` permission on the key. |
| `EncryptionContext` | map<string, string> | no | length 0..10 | The key-value pairs that Amazon Polly includes as the encryption context when it encrypts or decrypts the voice with the key. You can use these pairs in key policy conditions. Don't use keys that start with `aws:`, which are reserved. |

### Engine

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `neural` |  |
| `long-form` |  |
| `generative` |  |

### EngineNotSupportedException

- Kind: structure (error, client, HTTP 400)
- This engine is not compatible with the voice that you have designated. Choose a new voice that is compatible with the engine or change the engine and restart the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### FlushStreamConfiguration

- Kind: structure
- Configuration that controls when synthesized audio data is sent on the output stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Force` | boolean | no | model default `false` | Specifies whether to force the synthesis engine to immediately write buffered audio data to the output stream. |

### Gender

- Kind: enum

| Value | Description |
|---|---|
| `Female` |  |
| `Male` |  |

### InvalidLexiconException

- Kind: structure (error, client, HTTP 400)
- Amazon Polly can't find the specified lexicon. Verify that the lexicon's name is spelled correctly, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The NextToken is invalid. Verify that it's spelled correctly, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidS3BucketException

- Kind: structure (error, client, HTTP 400)
- The provided Amazon S3 bucket name is invalid. Please check your input with S3 bucket naming requirements and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidS3KeyException

- Kind: structure (error, client, HTTP 400)
- The provided Amazon S3 key prefix is invalid. Please provide a valid S3 object key name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSampleRateException

- Kind: structure (error, client, HTTP 400)
- The specified sample rate is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSnsTopicArnException

- Kind: structure (error, client, HTTP 400)
- The provided SNS topic ARN is invalid. Please provide a valid SNS topic ARN and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidSsmlException

- Kind: structure (error, client, HTTP 400)
- The SSML you provided is invalid. Verify the SSML syntax, spelling of tags and values, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTagParameterException

- Kind: structure (error, client, HTTP 400)
- The resource ARN or a tag in the request isn't valid. Specify the ARN of a supported resource in the Amazon Web Services account and Region of the request. Tag keys can have a maximum length of 128 characters, and tag values can have a maximum length of 256 characters. Correct the ARN or the tags, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTaskIdException

- Kind: structure (error, client, HTTP 400)
- The provided Task ID is not valid. Please provide a valid Task ID and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `arb` |  |
| `cmn-CN` |  |
| `cy-GB` |  |
| `da-DK` |  |
| `de-DE` |  |
| `en-AU` |  |
| `en-GB` |  |
| `en-GB-WLS` |  |
| `en-IN` |  |
| `en-US` |  |
| `es-ES` |  |
| `es-MX` |  |
| `es-US` |  |
| `fr-CA` |  |
| `fr-FR` |  |
| `is-IS` |  |
| `it-IT` |  |
| `ja-JP` |  |
| `hi-IN` |  |
| `ko-KR` |  |
| `nb-NO` |  |
| `nl-NL` |  |
| `pl-PL` |  |
| `pt-BR` |  |
| `pt-PT` |  |
| `ro-RO` |  |
| `ru-RU` |  |
| `sv-SE` |  |
| `tr-TR` |  |
| `en-NZ` |  |
| `en-ZA` |  |
| `ca-ES` |  |
| `de-AT` |  |
| `yue-CN` |  |
| `ar-AE` |  |
| `fi-FI` |  |
| `en-IE` |  |
| `nl-BE` |  |
| `fr-BE` |  |
| `cs-CZ` |  |
| `de-CH` |  |
| `en-SG` |  |

### LanguageNotSupportedException

- Kind: structure (error, client, HTTP 400)
- The language specified is not currently supported by Amazon Polly in this capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Lexicon

- Kind: structure
- Provides lexicon name and lexicon content in string format. For more information, see [Pronunciation Lexicon Specification (PLS) Version 1.0](https://www.w3.org/TR/pronunciation-lexicon/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | no | sensitive | Lexicon content in string format. The content of a lexicon must be in PLS format. |
| `Name` | string | no | pattern `^[0-9A-Za-z]{1,20}$` | Name of the lexicon. |

### LexiconAttributes

- Kind: structure
- Contains metadata describing the lexicon such as the number of lexemes, language code, and so on. For more information, see [Managing Lexicons](https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Alphabet` | string | no |  | Phonetic alphabet used in the lexicon. Valid values are `ipa`, `x-sampa`, `x-amazon-pinyin`, `x-amazon-jyutping`, `x-amazon-pron-kana`, and `x-amazon-yomigana`. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | Language code that the lexicon applies to. A lexicon with a language code such as "en" would be applied to all English languages (en-GB, en-US, en-AUS, en-WLS, and so on. |
| `LastModified` | timestamp | no |  | Date lexicon was last modified (a timestamp value). |
| `LexiconArn` | string | no |  | Amazon Resource Name (ARN) of the lexicon. |
| `LexemesCount` | integer | no | model default `0` | Number of lexemes in the lexicon. |
| `Size` | integer | no | model default `0` | Total size of the lexicon, in characters. |

### LexiconDescription

- Kind: structure
- Describes the content of the lexicon.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[0-9A-Za-z]{1,20}$` | Name of the lexicon. |
| `Attributes` | [LexiconAttributes](shapes-1.md#lexiconattributes) | no |  | Provides lexicon metadata. |

### LexiconNotFoundException

- Kind: structure (error, client, HTTP 404)
- Amazon Polly can't find the specified lexicon. This could be caused by a lexicon that is missing, its name is misspelled or specifying a lexicon that is in a different region.<br>Verify that the lexicon exists, is in the region (see ListLexicons) and that you spelled its name is spelled correctly. Then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LexiconSizeExceededException

- Kind: structure (error, client, HTTP 400)
- The maximum size of the specified lexicon would be exceeded by this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MarksNotSupportedForFormatException

- Kind: structure (error, client, HTTP 400)
- Speech marks are not supported for the `OutputFormat` selected. Speech marks are only available for content in `json` format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MaxLexemeLengthExceededException

- Kind: structure (error, client, HTTP 400)
- The maximum size of the lexeme would be exceeded by this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MaxLexiconsNumberExceededException

- Kind: structure (error, client, HTTP 400)
- The maximum number of lexicons would be exceeded by this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OutputFormat

- Kind: enum

| Value | Description |
|---|---|
| `json` |  |
| `mp3` |  |
| `ogg_opus` |  |
| `ogg_vorbis` |  |
| `pcm` |  |
| `mulaw` |  |
| `alaw` |  |

### QuotaCode

- Kind: enum

| Value | Description |
|---|---|
| `input-stream-inbound-event-timeout` |  |
| `input-stream-timeout` |  |
| `custom-voice-max-count` |  |

### Recording

- Kind: structure
- A recording of the speaker whose voice you want to create. The recording specifies its audio format and its audio source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Format` | [AudioFormat](shapes-1.md#audioformat) | yes |  | The audio format of the recording: `wav`, `flac`, `ogg_vorbis`, or `mp3`. The format must match the audio data. |
| `Data` | [RecordingData](shapes-1.md#recordingdata) | yes |  | The audio source of the recording. Specify either an Amazon S3 object or the audio data. |

### RecordingData

- Kind: structure
- The audio source of a recording. In a `CreateVoice` request, specify exactly one of `S3Url` and `Bytes`. In a response, a recording that Amazon Polly read from Amazon S3 includes its `S3Url`. A recording that you passed as `Bytes` includes neither field, because Amazon Polly doesn't return the audio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Url` | string | no | length 0..1024; pattern `^s3://[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]/.+$` | The Amazon S3 URL of the audio object, in the form `s3://bucket/key`. You need `s3:GetObject` permission on the object. |
| `Bytes` | blob | no | length 0..5242880; sensitive | The audio data, passed directly in the request. The data must be in the format that `Format` specifies and can be up to 5 MB. Amazon Polly doesn't store the audio after it creates the voice, and doesn't return this field in responses. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Amazon Polly can't find the specified resource. Verify that the resource exists in the Amazon Web Services account and Region of the request and that its ARN or ID is spelled correctly, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that wasn't found. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | yes |  | The type of the resource that wasn't found. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `lexicon` |  |
| `voice` |  |

### ServiceCode

- Kind: enum

| Value | Description |
|---|---|
| `polly` |  |

### ServiceFailureException

- Kind: structure (error, server, HTTP 500)
- An unknown condition has caused a service failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `quotaCode` | [QuotaCode](shapes-1.md#quotacode) | yes |  | The quota code identifying the specific quota. |
| `serviceCode` | [ServiceCode](shapes-1.md#servicecode) | yes |  | The service code identifying the originating service. |

### SpeechMarkType

- Kind: enum

| Value | Description |
|---|---|
| `sentence` |  |
| `ssml` |  |
| `viseme` |  |
| `word` |  |

### SsmlMarksNotSupportedForTextTypeException

- Kind: structure (error, client, HTTP 400)
- SSML speech marks are not supported for plain text-type input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StartSpeechSynthesisStreamActionStream

- Kind: union
- Inbound event stream for sending input and control events to manage bidirectional speech synthesis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextEvent` | [TextEvent](shapes-1.md#textevent) | no |  | A text event containing content to be synthesized. |
| `CloseStreamEvent` | [CloseStreamEvent](shapes-1.md#closestreamevent) | no |  | An event indicating the end of the input stream. |

### StartSpeechSynthesisStreamEventStream

- Kind: union
- Outbound event stream that contains synthesized audio data and stream status events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AudioEvent` | [AudioEvent](shapes-1.md#audioevent) | no |  | An audio event containing synthesized speech. |
| `StreamClosedEvent` | [StreamClosedEvent](shapes-1.md#streamclosedevent) | no |  | An event, with summary information, indicating the stream has closed. |
| `ValidationException` | [ValidationException](shapes-1.md#validationexception) | no |  | An exception indicating the input failed validation. |
| `ServiceQuotaExceededException` | [ServiceQuotaExceededException](shapes-1.md#servicequotaexceededexception) | no |  | An exception indicating a service quota would be exceeded. |
| `ServiceFailureException` | [ServiceFailureException](shapes-1.md#servicefailureexception) | no |  |  |
| `ThrottlingException` | [ThrottlingException](shapes-1.md#throttlingexception) | no |  | An exception indicating the request was throttled. |

### StreamClosedEvent

- Kind: structure
- Indicates that the synthesis stream is closed and provides summary information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestCharacters` | integer | no | model default `0` | The total number of characters synthesized during the streaming session. |

### SynthesisTask

- Kind: structure
- SynthesisTask object that provides information about a speech synthesis task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Engine` | [Engine](shapes-1.md#engine) | no |  | Specifies the engine (`standard`, `neural`, `long-form` or `generative`) for Amazon Polly to use when processing input text for speech synthesis. Using a voice that is not supported for the engine selected will result in an error. |
| `TaskId` | string | no | pattern `^[a-zA-Z0-9_-]{1,100}$` | The Amazon Polly generated identifier for a speech synthesis task. |
| `TaskStatus` | [TaskStatus](shapes-1.md#taskstatus) | no |  | Current status of the individual speech synthesis task. |
| `TaskStatusReason` | string | no |  | Reason for the current status of a specific speech synthesis task, including errors if the task has failed. |
| `OutputUri` | string | no |  | Pathway for the output speech file. |
| `CreationTime` | timestamp | no |  | Timestamp for the time the synthesis task was started. |
| `RequestCharacters` | integer | no | model default `0` | Number of billable characters synthesized. |
| `SnsTopicArn` | string | no | pattern `^arn:aws(-(cn\|iso(-b)?\|us-gov\|eusc))?:sns:[a-z0-9_-]{1,50}:\d{12}:[a-zA-Z0-9_-]{1,251}([a-zA-Z0-9_-]{0,5}\|\.fifo)$` | ARN for the SNS topic optionally used for providing status notification for a speech synthesis task. |
| `LexiconNames` | list<string> | no | length 0..5 | List of one or more pronunciation lexicon names you want the service to apply during synthesis. Lexicons are applied only if the language of the lexicon is the same as the language of the voice. |
| `OutputFormat` | [OutputFormat](shapes-1.md#outputformat) | no |  | The format in which the returned output will be encoded. For audio stream, this will be mp3, ogg_vorbis, ogg_opus, mu-law, a-law, or pcm. For speech marks, this will be json. |
| `SampleRate` | string | no |  | The audio frequency specified in Hz.<br>The valid values for mp3 and ogg_vorbis are "8000", "16000", "22050", and "24000". The default value for standard voices is "22050". The default value for neural voices is "24000". The default value for long-form voices is "24000". The default value for generative voices is "24000".<br>Valid values for pcm are "8000" and "16000" The default value is "16000".<br>Valid value for ogg_opus is "48000".<br>Valid value for mu-law and a-law is "8000". |
| `SpeechMarkTypes` | list<[SpeechMarkType](shapes-1.md#speechmarktype)> | no | length 0..4 | The type of speech marks returned for the input text. |
| `TextType` | [TextType](shapes-1.md#texttype) | no |  | Specifies whether the input text is plain text or SSML. The default value is plain text. |
| `VoiceId` | [VoiceId](shapes-1.md#voiceid) | no |  | Voice ID to use for the synthesis. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | Optional language code for a synthesis task. This is only necessary if using a bilingual voice, such as Aditi, which can be used for either Indian English (en-IN) or Hindi (hi-IN).<br>If a bilingual voice is used and no language code is specified, Amazon Polly uses the default language of the bilingual voice. The default language for any voice is the one returned by the [DescribeVoices](https://docs.aws.amazon.com/polly/latest/dg/API_DescribeVoices.html) operation for the `LanguageCode` parameter. For example, if no language code is specified, Aditi will use Indian English rather than Hindi. |

### SynthesisTaskNotFoundException

- Kind: structure (error, client, HTTP 400)
- The Speech Synthesis task with requested Task ID cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TaskStatus

- Kind: enum

| Value | Description |
|---|---|
| `scheduled` |  |
| `inProgress` |  |
| `completed` |  |
| `failed` |  |

### TextEvent

- Kind: structure
- Contains text content to be synthesized into speech.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes |  | The text content to synthesize. If you specify `ssml` as the `TextType`, follow the SSML format for the input text. |
| `TextType` | [TextType](shapes-1.md#texttype) | no |  | Specifies whether the input text is plain text or SSML. Default: plain text. |
| `FlushStreamConfiguration` | [FlushStreamConfiguration](shapes-1.md#flushstreamconfiguration) | no |  | Configuration for controlling when synthesized audio flushes to the output stream. |

### TextLengthExceededException

- Kind: structure (error, client, HTTP 400)
- The value of the "Text" parameter is longer than the accepted limits. For the `SynthesizeSpeech` API, the limit for input text is a maximum of 6000 characters total, of which no more than 3000 can be billed characters. For the `StartSpeechSynthesisTask` API, the maximum is 200,000 characters, of which no more than 100,000 can be billed characters. SSML tags are not counted as billed characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TextType

- Kind: enum

| Value | Description |
|---|---|
| `ssml` |  |
| `text` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 400)
- The request was denied because of request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |
| `throttlingReasons` | list<[ThrottlingReason](shapes-1.md#throttlingreason)> | no |  | A list of reasons explaining why the request was throttled. |

### ThrottlingReason

- Kind: structure
- Provides information about a specific throttling reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reason` | string | no |  | The reason code explaining why the request was throttled. |
| `resource` | string | no |  | The resource that caused the throttling. |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- The list of tags on the resource is over the limit. The maximum number of tags that can be applied to a resource is 50. Remove unused tags or reduce the number of tags in the request, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedPlsAlphabetException

- Kind: structure (error, client, HTTP 400)
- The alphabet specified by the lexicon is not a supported alphabet. Valid values are `ipa`, `x-sampa`, `x-amazon-pinyin`, `x-amazon-jyutping`, `x-amazon-pron-kana`, and `x-amazon-yomigana`. Replace the unsupported alphabet with one of the valid values and resubmit your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedPlsLanguageException

- Kind: structure (error, client, HTTP 400)
- The language specified in the lexicon is unsupported. For a list of supported languages, see [Lexicon Attributes](https://docs.aws.amazon.com/polly/latest/dg/API_LexiconAttributes.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason the request failed validation. If Amazon Polly can't use the Amazon Web Services KMS key that you specified in `CreateVoice`, `fields` names `CustomerManagedEncryption.KmsKeyArn` and the reason is one of the following:<br>kmsKeyNotFound<br>No key with the specified ARN exists.<br>kmsKeyUnusable<br>The key is disabled, scheduled for deletion, or missing its key material, or it isn't a symmetric encryption key. |
| `fields` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The fields that caused the validation error. |

### ValidationExceptionField

- Kind: structure
- Information about a field that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the field that failed validation. |
| `message` | string | yes |  | A message describing why the field failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `unsupportedOperation` |  |
| `fieldValidationFailed` |  |
| `other` |  |
| `invalidInboundEvent` |  |
| `kmsKeyNotFound` |  |
| `kmsKeyUnusable` |  |

### Voice

- Kind: structure
- Describes a voice. Amazon Polly provides voices, and you can create custom voices with `CreateVoice`. `Origin` indicates whether Amazon Polly provides the voice or you created it. `DescribeVoices` returns a subset of the fields for each voice. `GetVoice` returns all fields of a custom voice.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | pattern `^arn:aws(-(cn\|iso(-b)?\|us-gov\|eusc))?:polly:[a-z0-9_-]{1,50}:\d{12}:voice/[a-zA-Z0-9_-]+$` | The Amazon Resource Name (ARN) of a custom voice, in the form `arn:partition:polly:region:account-id:voice/voice-id`. `CreateVoice` and `GetVoice` return this field. Voices that Amazon Polly provides don't have an ARN. |
| `Gender` | [Gender](shapes-1.md#gender) | no |  | The gender of the voice. Custom voices don't include this field. |
| `Id` | [VoiceId](shapes-1.md#voiceid) | no |  | The voice ID that Amazon Polly assigns. You specify this ID when you call the `SynthesizeSpeech` operation. For a custom voice, Amazon Polly assigns an ID that consists of `vc-` followed by hexadecimal characters, for example, `vc-9a8fa85dd3`. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | Language code of the voice. |
| `LanguageName` | string | no |  | Human readable name of the language in English. |
| `Name` | string | no |  | The name of the voice, for example, Salli or Kendra. The name is human-readable, and you might display it in your application. For a custom voice, this is the `Name` that you specified in `CreateVoice`. |
| `Origin` | [VoiceOrigin](shapes-1.md#voiceorigin) | no |  | Indicates who provides the voice. The origin is one of the following:<br>aws<br>A voice that Amazon Polly provides.<br>customer<br>A custom voice that you created with `CreateVoice`. |
| `Status` | [VoiceStatus](shapes-1.md#voicestatus) | no |  | The status of a custom voice. Voices that Amazon Polly provides don't include this field. The status is one of the following:<br>pending<br>Amazon Polly is creating the voice.<br>active<br>The voice is ready for speech synthesis.<br>failed<br>Amazon Polly couldn't create the voice. `StatusReason` describes why. |
| `StatusReason` | string | no |  | Additional information about the status of a custom voice. When the status is `failed`, this field describes why Amazon Polly couldn't create the voice. |
| `AdditionalLanguageCodes` | list<[LanguageCode](shapes-1.md#languagecode)> | no |  | Additional codes for languages available for the specified voice in addition to its default language.<br>For example, the default language for Aditi is Indian English (en-IN) because it was first used for that language. Since Aditi is bilingual and fluent in both Indian English and Hindi, this parameter would show the code `hi-IN`. |
| `SupportedEngines` | list<[Engine](shapes-1.md#engine)> | no |  | Specifies which engines (`standard`, `neural`, `long-form` or `generative`) are supported by a given voice. |
| `VoiceCreationData` | [VoiceCreationData](shapes-1.md#voicecreationdata) | no |  | The data from which you created the custom voice. `CreateVoice` and `GetVoice` return this field. The response doesn't include the audio: a recording that Amazon Polly read from Amazon S3 includes its `S3Url`, and a recording that you passed as `Bytes` has no fields in `Data`. |
| `CustomerManagedEncryption` | [CustomerManagedEncryption](shapes-1.md#customermanagedencryption) | no |  | The customer managed key that encrypts your custom voice. `CreateVoice` and `GetVoice` return this field if you specified a key in `CreateVoice`. |
| `CreationTime` | timestamp | no |  | The date and time when you created the custom voice. Voices that Amazon Polly provides don't include this field. |

### VoiceCreationData

- Kind: structure
- The audio that you provide to create a custom voice.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Recordings` | list<[Recording](shapes-1.md#recording)> | yes | length 1..10 | The recordings of the speaker. Each recording specifies its audio format and its audio source. |

### VoiceId

- Kind: enum

| Value | Description |
|---|---|
| `Aditi` |  |
| `Amy` |  |
| `Astrid` |  |
| `Bianca` |  |
| `Brian` |  |
| `Camila` |  |
| `Carla` |  |
| `Carmen` |  |
| `Celine` |  |
| `Chantal` |  |
| `Conchita` |  |
| `Cristiano` |  |
| `Dora` |  |
| `Emma` |  |
| `Enrique` |  |
| `Ewa` |  |
| `Filiz` |  |
| `Gabrielle` |  |
| `Geraint` |  |
| `Giorgio` |  |
| `Gwyneth` |  |
| `Hans` |  |
| `Ines` |  |
| `Ivy` |  |
| `Jacek` |  |
| `Jan` |  |
| `Joanna` |  |
| `Joey` |  |
| `Justin` |  |
| `Karl` |  |
| `Kendra` |  |
| `Kevin` |  |
| `Kimberly` |  |
| `Lea` |  |
| `Liv` |  |
| `Lotte` |  |
| `Lucia` |  |
| `Lupe` |  |
| `Mads` |  |
| `Maja` |  |
| `Marlene` |  |
| `Mathieu` |  |
| `Matthew` |  |
| `Maxim` |  |
| `Mia` |  |
| `Miguel` |  |
| `Mizuki` |  |
| `Naja` |  |
| `Nicole` |  |
| `Olivia` |  |
| `Penelope` |  |
| `Raveena` |  |
| `Ricardo` |  |
| `Ruben` |  |
| `Russell` |  |
| `Salli` |  |
| `Seoyeon` |  |
| `Takumi` |  |
| `Tatyana` |  |
| `Vicki` |  |
| `Vitoria` |  |
| `Zeina` |  |
| `Zhiyu` |  |
| `Aria` |  |
| `Ayanda` |  |
| `Arlet` |  |
| `Hannah` |  |
| `Arthur` |  |
| `Daniel` |  |
| `Liam` |  |
| `Pedro` |  |
| `Kajal` |  |
| `Hiujin` |  |
| `Laura` |  |
| `Elin` |  |
| `Ida` |  |
| `Suvi` |  |
| `Ola` |  |
| `Hala` |  |
| `Andres` |  |
| `Sergio` |  |
| `Remi` |  |
| `Adriano` |  |
| `Thiago` |  |
| `Ruth` |  |
| `Stephen` |  |
| `Kazuha` |  |
| `Tomoko` |  |
| `Niamh` |  |
| `Sofie` |  |
| `Lisa` |  |
| `Isabelle` |  |
| `Zayd` |  |
| `Danielle` |  |
| `Gregory` |  |
| `Burcu` |  |
| `Jitka` |  |
| `Sabrina` |  |
| `Jasmine` |  |
| `Jihye` |  |
| `Ambre` |  |
| `Beatrice` |  |
| `Florian` |  |
| `Lennart` |  |
| `Lorenzo` |  |
| `Tiffany` |  |
| `Arjun` |  |
| `Carlos` |  |
| `Carolina` |  |
| `Curtis` |  |
| `Hyunduk` |  |
| `Kenneth` |  |
| `Kiara` |  |
| `Leo` |  |
| `Nate` |  |
| `Tina` |  |
| `Gergely` |  |
| `Kieran` |  |
| `Lubomir` |  |
| `Maitane` |  |
| `Nick` |  |
| `Sadie` |  |
| `Spencer` |  |
| `Tereixa` |  |

### VoiceOrigin

- Kind: enum

| Value | Description |
|---|---|
| `aws` |  |
| `customer` |  |

### VoiceStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `active` |  |
| `failed` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/polly/service/2016-06-10/polly-2016-06-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
