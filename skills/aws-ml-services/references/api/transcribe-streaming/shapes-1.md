---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe-streaming/service/2017-10-26/transcribe-streaming-2017-10-26.json
---

# Amazon Transcribe Streaming Service data types (transcribe-streaming)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `transcribe-streaming`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe-streaming/service/2017-10-26/transcribe-streaming-2017-10-26.json#L558-L568 (shape `ContentIdentificationType`, lines 558-568 of the model file, verbatim):

```json
    "com.amazonaws.transcribestreaming#ContentIdentificationType": {
      "type": "enum",
      "members": {
        "PII": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PII"
          }
        }
      }
    },
```

## Options / Props

### Alternative

- Kind: structure
- A list of possible alternative transcriptions for the input audio. Each alternative may contain one or more of `Items`, `Entities`, or `Transcript`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transcript` | string | no |  | Contains transcribed text. |
| `Items` | list<[Item](shapes-1.md#item)> | no |  | Contains words, phrases, or punctuation marks in your transcription output. |
| `Entities` | list<[Entity](shapes-1.md#entity)> | no |  | Contains entities identified as personally identifiable information (PII) in your transcription output. |

### AudioEvent

- Kind: structure
- A wrapper for your audio chunks. Your audio stream consists of one or more audio events, which consist of one or more audio chunks.<br>For more information, see [Event stream encoding](https://docs.aws.amazon.com/transcribe/latest/dg/event-stream.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AudioChunk` | blob | no |  | An audio blob containing the next segment of audio from your application, with a maximum duration of 1 second. The maximum size in bytes varies based on audio properties.<br>Find recommended size in [Transcribing streaming best practices](https://docs.aws.amazon.com/transcribe/latest/dg/streaming.html#best-practices).<br>Size calculation: `Duration (s) * Sample Rate (Hz) * Number of Channels * 2 (Bytes per Sample)`<br>For example, a 1-second chunk of 16 kHz, 2-channel, 16-bit audio would be `1 * 16000 * 2 * 2 = 64000 bytes`.<br>For 8 kHz, 1-channel, 16-bit audio, a 1-second chunk would be `1 * 8000 * 1 * 2 = 16000 bytes`. |

### AudioStream

- Kind: union
- An encoded stream of audio blobs. Audio streams are encoded as either HTTP/2 or WebSocket data frames.<br>For more information, see [Transcribing streaming audio](https://docs.aws.amazon.com/transcribe/latest/dg/streaming.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AudioEvent` | [AudioEvent](shapes-1.md#audioevent) | no |  | A blob of audio from your application. Your audio stream consists of one or more audio events.<br>For more information, see [Event stream encoding](https://docs.aws.amazon.com/transcribe/latest/dg/event-stream.html). |
| `ConfigurationEvent` | [ConfigurationEvent](shapes-1.md#configurationevent) | no |  | Contains audio channel definitions and post-call analytics settings. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- One or more arguments to the `StartStreamTranscription`, `StartMedicalStreamTranscription`, or `StartCallAnalyticsStreamTranscription` operation was not valid. For example, `MediaEncoding` or `LanguageCode` used unsupported values. Check the specified parameters and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CallAnalyticsEntity

- Kind: structure
- Contains entities identified as personally identifiable information (PII) in your transcription output, along with various associated attributes. Examples include category, confidence score, content, type, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the start of the identified entity. |
| `EndOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the end of the identified entity. |
| `Category` | string | no |  | The category of information identified. For example, `PII`. |
| `Type` | string | no |  | The type of PII identified. For example, `NAME` or `CREDIT_DEBIT_NUMBER`. |
| `Content` | string | no |  | The word or words that represent the identified entity. |
| `Confidence` | double | no |  | The confidence score associated with the identification of an entity in your transcript.<br>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified entity correctly matches the entity spoken in your media. |

### CallAnalyticsItem

- Kind: structure
- A word, phrase, or punctuation mark in your Call Analytics transcription output, along with various associated attributes, such as confidence score, type, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the start of the identified item. |
| `EndOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the end of the identified item. |
| `Type` | [ItemType](shapes-1.md#itemtype) | no |  | The type of item identified. Options are: `PRONUNCIATION` (spoken words) and `PUNCTUATION`. |
| `Content` | string | no |  | The word or punctuation that was transcribed. |
| `Confidence` | double | no |  | The confidence score associated with a word or phrase in your transcript.<br>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified item correctly matches the item spoken in your media. |
| `VocabularyFilterMatch` | boolean | no | model default `false` | Indicates whether the specified item matches a word in the vocabulary filter included in your Call Analytics request. If `true`, there is a vocabulary filter match. |
| `Stable` | boolean | no |  | If partial result stabilization is enabled, `Stable` indicates whether the specified item is stable (`true`) or if it may change when the segment is complete (`false`). |

### CallAnalyticsLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en-US` |  |
| `en-GB` |  |
| `es-US` |  |
| `fr-CA` |  |
| `fr-FR` |  |
| `en-AU` |  |
| `it-IT` |  |
| `de-DE` |  |
| `pt-BR` |  |

### CallAnalyticsLanguageWithScore

- Kind: structure
- The language code that represents the language identified in your audio, including the associated confidence score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | [CallAnalyticsLanguageCode](shapes-1.md#callanalyticslanguagecode) | no |  | The language code of the identified language. |
| `Score` | double | no | model default `0` | The confidence score associated with the identified language code. Confidence scores are values between zero and one; larger values indicate a higher confidence in the identified language. |

### CallAnalyticsTranscriptResultStream

- Kind: union
- Contains detailed information about your real-time Call Analytics session. These details are provided in the `UtteranceEvent` and `CategoryEvent` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UtteranceEvent` | [UtteranceEvent](shapes-1.md#utteranceevent) | no |  | Contains set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to channel definitions, partial result stabilization, sentiment, issue detection, and other transcription-related data. |
| `CategoryEvent` | [CategoryEvent](shapes-1.md#categoryevent) | no |  | Provides information on matched categories that were used to generate real-time supervisor alerts. |
| `BadRequestException` | [BadRequestException](shapes-1.md#badrequestexception) | no |  |  |
| `LimitExceededException` | [LimitExceededException](shapes-1.md#limitexceededexception) | no |  |  |
| `InternalFailureException` | [InternalFailureException](shapes-1.md#internalfailureexception) | no |  |  |
| `ConflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  |  |
| `ServiceUnavailableException` | [ServiceUnavailableException](shapes-1.md#serviceunavailableexception) | no |  |  |

### CategoryEvent

- Kind: structure
- Provides information on any `TranscriptFilterType` categories that matched your transcription output. Matches are identified for each segment upon completion of that segment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MatchedCategories` | list<string> | no |  | Lists the categories that were matched in your audio segment. |
| `MatchedDetails` | map<string, [PointsOfInterest](shapes-1.md#pointsofinterest)> | no |  | Contains information about the matched categories, including category names and timestamps. |

### ChannelDefinition

- Kind: structure
- Makes it possible to specify which speaker is on which audio channel. For example, if your agent is the first participant to speak, you would set `ChannelId` to `0` (to indicate the first channel) and `ParticipantRole` to `AGENT` (to indicate that it's the agent speaking).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelId` | integer | yes | range 0..1; model default `0` | Specify the audio channel you want to define. |
| `ParticipantRole` | [ParticipantRole](shapes-1.md#participantrole) | yes |  | Specify the speaker you want to define. Omitting this parameter is equivalent to specifying both participants. |

### CharacterOffsets

- Kind: structure
- Provides the location, using character count, in your transcript where a match is identified. For example, the location of an issue or a category match within a segment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Begin` | integer | no |  | Provides the character count of the first character where a match is identified. For example, the first character associated with an issue or a category match in a segment transcript. |
| `End` | integer | no |  | Provides the character count of the last character where a match is identified. For example, the last character associated with an issue or a category match in a segment transcript. |

### ClinicalNoteGenerationResult

- Kind: structure
- The details for clinical note generation, including status, and output locations for clinical note and aggregated transcript if the analytics completed, or failure reason if the analytics failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClinicalNoteOutputLocation` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | Holds the Amazon S3 URI for the output Clinical Note. |
| `TranscriptOutputLocation` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | Holds the Amazon S3 URI for the output Transcript. |
| `Status` | [ClinicalNoteGenerationStatus](shapes-1.md#clinicalnotegenerationstatus) | no |  | The status of the clinical note generation.<br>Possible Values:<br>- `IN_PROGRESS`<br>- `FAILED`<br>- `COMPLETED`<br>After audio streaming finishes, and you send a `MedicalScribeSessionControlEvent` event (with END_OF_SESSION as the Type), the status is set to `IN_PROGRESS`. If the status is `COMPLETED`, the analytics completed successfully, and you can find the results at the locations specified in `ClinicalNoteOutputLocation` and `TranscriptOutputLocation`. If the status is `FAILED`, `FailureReason` provides details about the failure. |
| `FailureReason` | string | no |  | If `ClinicalNoteGenerationResult` is `FAILED`, information about why it failed. |

### ClinicalNoteGenerationSettings

- Kind: structure
- The output configuration for aggregated transcript and clinical note generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputBucketName` | string | yes | length 0..64; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the Amazon S3 bucket where you want the output of Amazon Web Services HealthScribe post-stream analytics stored. Don't include the `S3://` prefix of the specified bucket.<br>HealthScribe outputs transcript and clinical note files under the prefix: `S3://$output-bucket-name/healthscribe-streaming/session-id/post-stream-analytics/clinical-notes`<br>The role `ResourceAccessRoleArn` specified in the `MedicalScribeConfigurationEvent` must have permission to use the specified location. You can change Amazon S3 permissions using the [Amazon Web Services Management Console](https://console.aws.amazon.com/s3). See also [Permissions Required for IAM User Roles](https://docs.aws.amazon.com/transcribe/latest/dg/security_iam_id-based-policy-examples.html#auth-role-iam-user) . |
| `NoteTemplate` | [MedicalScribeNoteTemplate](shapes-1.md#medicalscribenotetemplate) | no |  | Specify one of the following templates to use for the clinical note summary. The default is `HISTORY_AND_PHYSICAL`.<br>- HISTORY_AND_PHYSICAL: Provides summaries for key sections of the clinical documentation. Examples of sections include Chief Complaint, History of Present Illness, Review of Systems, Past Medical History, Assessment, and Plan.<br>- GIRPP: Provides summaries based on the patients progress toward goals. Examples of sections include Goal, Intervention, Response, Progress, and Plan.<br>- BIRP: Focuses on the patient's behavioral patterns and responses. Examples of sections include Behavior, Intervention, Response, and Plan.<br>- SIRP: Emphasizes the situational context of therapy. Examples of sections include Situation, Intervention, Response, and Plan.<br>- DAP: Provides a simplified format for clinical documentation. Examples of sections include Data, Assessment, and Plan.<br>- BEHAVIORAL_SOAP: Behavioral health focused documentation format. Examples of sections include Subjective, Objective, Assessment, and Plan.<br>- PHYSICAL_SOAP: Physical health focused documentation format. Examples of sections include Subjective, Objective, Assessment, and Plan. |

### ClinicalNoteGenerationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### ConfigurationEvent

- Kind: structure
- Allows you to set audio channel definitions and post-call analytics settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelDefinitions` | list<[ChannelDefinition](shapes-1.md#channeldefinition)> | no | length 2..2 | Indicates which speaker is on which audio channel. |
| `PostCallAnalyticsSettings` | [PostCallAnalyticsSettings](shapes-1.md#postcallanalyticssettings) | no |  | Provides additional optional settings for your Call Analytics post-call request, including encryption and output locations for your redacted transcript.<br>`PostCallAnalyticsSettings` provides you with the same insights as a Call Analytics post-call transcription. Refer to [Post-call analytics](https://docs.aws.amazon.com/transcribe/latest/dg/tca-post-call.html) for more information on this feature. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A new stream started with the same session ID. The current stream has been terminated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ContentIdentificationType

- Kind: enum

| Value | Description |
|---|---|
| `PII` |  |

### ContentRedactionOutput

- Kind: enum

| Value | Description |
|---|---|
| `redacted` |  |
| `redacted_and_unredacted` |  |

### ContentRedactionType

- Kind: enum

| Value | Description |
|---|---|
| `PII` |  |

### Entity

- Kind: structure
- Contains entities identified as personally identifiable information (PII) in your transcription output, along with various associated attributes. Examples include category, confidence score, type, stability score, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | double | no | model default `0` | The start time of the utterance that was identified as PII in seconds, with millisecond precision (e.g., 1.056) |
| `EndTime` | double | no | model default `0` | The end time of the utterance that was identified as PII in seconds, with millisecond precision (e.g., 1.056) |
| `Category` | string | no |  | The category of information identified. The only category is `PII`. |
| `Type` | string | no |  | The type of PII identified. For example, `NAME` or `CREDIT_DEBIT_NUMBER`. |
| `Content` | string | no |  | The word or words identified as PII. |
| `Confidence` | double | no |  | The confidence score associated with the identified PII entity in your audio.<br>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified entity correctly matches the entity spoken in your media. |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- A problem occurred while processing the audio. Amazon Transcribe terminated processing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### IssueDetected

- Kind: structure
- Lists the issues that were identified in your audio segment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CharacterOffsets` | [CharacterOffsets](shapes-1.md#characteroffsets) | no |  | Provides the timestamps that identify when in an audio segment the specified issue occurs. |

### Item

- Kind: structure
- A word, phrase, or punctuation mark in your transcription output, along with various associated attributes, such as confidence score, type, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | double | no | model default `0` | The start time of the transcribed item in seconds, with millisecond precision (e.g., 1.056) |
| `EndTime` | double | no | model default `0` | The end time of the transcribed item in seconds, with millisecond precision (e.g., 1.056) |
| `Type` | [ItemType](shapes-1.md#itemtype) | no |  | The type of item identified. Options are: `PRONUNCIATION` (spoken words) and `PUNCTUATION`. |
| `Content` | string | no |  | The word or punctuation that was transcribed. |
| `VocabularyFilterMatch` | boolean | no | model default `false` | Indicates whether the specified item matches a word in the vocabulary filter included in your request. If `true`, there is a vocabulary filter match. |
| `Speaker` | string | no |  | If speaker partitioning is enabled, `Speaker` labels the speaker of the specified item. |
| `Confidence` | double | no |  | The confidence score associated with a word or phrase in your transcript.<br>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified item correctly matches the item spoken in your media. |
| `Stable` | boolean | no |  | If partial result stabilization is enabled, `Stable` indicates whether the specified item is stable (`true`) or if it may change when the segment is complete (`false`). |

### ItemType

- Kind: enum

| Value | Description |
|---|---|
| `pronunciation` |  |
| `punctuation` |  |

### LanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en-US` |  |
| `en-GB` |  |
| `es-US` |  |
| `fr-CA` |  |
| `fr-FR` |  |
| `en-AU` |  |
| `it-IT` |  |
| `de-DE` |  |
| `pt-BR` |  |
| `ja-JP` |  |
| `ko-KR` |  |
| `zh-CN` |  |
| `th-TH` |  |
| `es-ES` |  |
| `ar-SA` |  |
| `pt-PT` |  |
| `ca-ES` |  |
| `ar-AE` |  |
| `hi-IN` |  |
| `zh-HK` |  |
| `nl-NL` |  |
| `no-NO` |  |
| `sv-SE` |  |
| `pl-PL` |  |
| `fi-FI` |  |
| `zh-TW` |  |
| `en-IN` |  |
| `en-IE` |  |
| `en-NZ` |  |
| `en-AB` |  |
| `en-ZA` |  |
| `en-WL` |  |
| `de-CH` |  |
| `af-ZA` |  |
| `eu-ES` |  |
| `hr-HR` |  |
| `cs-CZ` |  |
| `da-DK` |  |
| `fa-IR` |  |
| `gl-ES` |  |
| `el-GR` |  |
| `he-IL` |  |
| `id-ID` |  |
| `lv-LV` |  |
| `ms-MY` |  |
| `ro-RO` |  |
| `ru-RU` |  |
| `sr-RS` |  |
| `sk-SK` |  |
| `so-SO` |  |
| `tl-PH` |  |
| `uk-UA` |  |
| `vi-VN` |  |
| `zu-ZA` |  |
| `am-ET` |  |
| `be-BY` |  |
| `bg-BG` |  |
| `bn-IN` |  |
| `bs-BA` |  |
| `ckb-IQ` |  |
| `ckb-IR` |  |
| `cy-WL` |  |
| `es-MX` |  |
| `et-ET` |  |
| `fa-AF` |  |
| `gu-IN` |  |
| `ht-HT` |  |
| `hu-HU` |  |
| `hy-AM` |  |
| `is-IS` |  |
| `jv-ID` |  |
| `ka-GE` |  |
| `kab-DZ` |  |
| `kk-KZ` |  |
| `km-KH` |  |
| `kn-IN` |  |
| `lg-IN` |  |
| `lt-LT` |  |
| `mk-MK` |  |
| `ml-IN` |  |
| `mr-IN` |  |
| `my-MM` |  |
| `ne-NP` |  |
| `or-IN` |  |
| `pa-IN` |  |
| `ps-AF` |  |
| `si-LK` |  |
| `sl-SI` |  |
| `sq-AL` |  |
| `su-ID` |  |
| `sw-BI` |  |
| `sw-KE` |  |
| `sw-RW` |  |
| `sw-TZ` |  |
| `sw-UG` |  |
| `ta-IN` |  |
| `te-IN` |  |
| `tr-TR` |  |
| `uz-UZ` |  |

### LanguageWithScore

- Kind: structure
- The language code that represents the language identified in your audio, including the associated confidence score. If you enabled channel identification in your request and each channel contained a different language, you will have more than one `LanguageWithScore` result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code of the identified language. |
| `Score` | double | no | model default `0` | The confidence score associated with the identified language code. Confidence scores are values between zero and one; larger values indicate a higher confidence in the identified language. |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- Your client has exceeded one of the Amazon Transcribe limits, typically the concurrent stream service quota. This error can also occur if a stream exceeds the maximum session duration. In rare cases, this error can also occur if you increase your number of concurrent streams too quickly. Reduce your number of concurrent streams and try your request again using an exponential backoff strategy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MediaEncoding

- Kind: enum

| Value | Description |
|---|---|
| `pcm` |  |
| `ogg-opus` |  |
| `flac` |  |
| `g711-alaw` |  |
| `g711-ulaw` |  |
| `g729` |  |

### MedicalAlternative

- Kind: structure
- A list of possible alternative transcriptions for the input audio. Each alternative may contain one or more of `Items`, `Entities`, or `Transcript`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transcript` | string | no |  | Contains transcribed text. |
| `Items` | list<[MedicalItem](shapes-1.md#medicalitem)> | no |  | Contains words, phrases, or punctuation marks in your transcription output. |
| `Entities` | list<[MedicalEntity](shapes-1.md#medicalentity)> | no |  | Contains entities identified as personal health information (PHI) in your transcription output. |

### MedicalContentIdentificationType

- Kind: enum

| Value | Description |
|---|---|
| `PHI` |  |

### MedicalEntity

- Kind: structure
- Contains entities identified as personal health information (PHI) in your transcription output, along with various associated attributes. Examples include category, confidence score, type, stability score, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | double | no | model default `0` | The start time, in seconds, of the utterance that was identified as PHI. |
| `EndTime` | double | no | model default `0` | The end time, in seconds, of the utterance that was identified as PHI. |
| `Category` | string | no |  | The category of information identified. The only category is `PHI`. |
| `Content` | string | no |  | The word or words identified as PHI. |
| `Confidence` | double | no |  | The confidence score associated with the identified PHI entity in your audio.<br>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified entity correctly matches the entity spoken in your media. |

### MedicalItem

- Kind: structure
- A word, phrase, or punctuation mark in your transcription output, along with various associated attributes, such as confidence score, type, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | double | no | model default `0` | The start time, in seconds, of the transcribed item. |
| `EndTime` | double | no | model default `0` | The end time, in seconds, of the transcribed item. |
| `Type` | [ItemType](shapes-1.md#itemtype) | no |  | The type of item identified. Options are: `PRONUNCIATION` (spoken words) and `PUNCTUATION`. |
| `Content` | string | no |  | The word or punctuation that was transcribed. |
| `Confidence` | double | no |  | The confidence score associated with a word or phrase in your transcript.<br>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified item correctly matches the item spoken in your media. |
| `Speaker` | string | no |  | If speaker partitioning is enabled, `Speaker` labels the speaker of the specified item. |

### MedicalResult

- Kind: structure
- The `Result` associated with a .<br>Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | no |  | Provides a unique identifier for the `Result`. |
| `StartTime` | double | no | model default `0` | The start time, in seconds, of the `Result`. |
| `EndTime` | double | no | model default `0` | The end time, in seconds, of the `Result`. |
| `IsPartial` | boolean | no | model default `false` | Indicates if the segment is complete.<br>If `IsPartial` is `true`, the segment is not complete. If `IsPartial` is `false`, the segment is complete. |
| `Alternatives` | list<[MedicalAlternative](shapes-1.md#medicalalternative)> | no |  | A list of possible alternative transcriptions for the input audio. Each alternative may contain one or more of `Items`, `Entities`, or `Transcript`. |
| `ChannelId` | string | no |  | Indicates the channel identified for the `Result`. |

### MedicalScribeAudioEvent

- Kind: structure
- A wrapper for your audio chunks<br>For more information, see [Event stream encoding](https://docs.aws.amazon.com/transcribe/latest/dg/event-stream.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AudioChunk` | blob | yes |  | An audio blob containing the next segment of audio from your application, with a maximum duration of 1 second. The maximum size in bytes varies based on audio properties.<br>Find recommended size in [Transcribing streaming best practices](https://docs.aws.amazon.com/transcribe/latest/dg/streaming.html#best-practices).<br>Size calculation: `Duration (s) * Sample Rate (Hz) * Number of Channels * 2 (Bytes per Sample)`<br>For example, a 1-second chunk of 16 kHz, 2-channel, 16-bit audio would be `1 * 16000 * 2 * 2 = 64000 bytes`.<br>For 8 kHz, 1-channel, 16-bit audio, a 1-second chunk would be `1 * 8000 * 1 * 2 = 16000 bytes`. |

### MedicalScribeChannelDefinition

- Kind: structure
- Makes it possible to specify which speaker is on which channel. For example, if the clinician is the first participant to speak, you would set the `ChannelId` of the first `ChannelDefinition` in the list to `0` (to indicate the first channel) and `ParticipantRole` to `CLINICIAN` (to indicate that it's the clinician speaking). Then you would set the `ChannelId` of the second `ChannelDefinition` in the list to `1` (to indicate the second channel) and `ParticipantRole` to `PATIENT` (to indicate that it's the patient speaking).<br>If you don't specify a channel definition, HealthScribe will diarize the transcription and identify speaker roles for each speaker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelId` | integer | yes | range 0..1; model default `0` | Specify the audio channel you want to define. |
| `ParticipantRole` | [MedicalScribeParticipantRole](shapes-1.md#medicalscribeparticipantrole) | yes |  | Specify the participant that you want to flag. The allowed options are `CLINICIAN` and `PATIENT`. |

### MedicalScribeConfigurationEvent

- Kind: structure
- Specify details to configure the streaming session, including channel definitions, encryption settings, post-stream analytics settings, resource access role ARN and vocabulary settings.<br>Whether you are starting a new session or resuming an existing session, your first event must be a `MedicalScribeConfigurationEvent`. If you are resuming a session, then this event must have the same configurations that you provided to start the session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Specify the name of the custom vocabulary you want to use for your streaming session. Custom vocabulary names are case-sensitive. |
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | Specify the name of the custom vocabulary filter you want to include in your streaming session. Custom vocabulary filter names are case-sensitive.<br>If you include `VocabularyFilterName` in the `MedicalScribeConfigurationEvent`, you must also include `VocabularyFilterMethod`. |
| `VocabularyFilterMethod` | [MedicalScribeVocabularyFilterMethod](shapes-1.md#medicalscribevocabularyfiltermethod) | no |  | Specify how you want your custom vocabulary filter applied to the streaming session.<br>To replace words with `***`, specify `mask`.<br>To delete words, specify `remove`.<br>To flag words without changing them, specify `tag`. |
| `ResourceAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 output bucket you specified, and use your KMS key if supplied. If the role that you specify doesn’t have the appropriate permissions, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [Amazon Web Services HealthScribe](https://docs.aws.amazon.com/transcribe/latest/dg/health-scribe-streaming.html). |
| `ChannelDefinitions` | list<[MedicalScribeChannelDefinition](shapes-1.md#medicalscribechanneldefinition)> | no | length 2..2 | Specify which speaker is on which audio channel. |
| `EncryptionSettings` | [MedicalScribeEncryptionSettings](shapes-1.md#medicalscribeencryptionsettings) | no |  | Specify the encryption settings for your streaming session. |
| `PostStreamAnalyticsSettings` | [MedicalScribePostStreamAnalyticsSettings](shapes-1.md#medicalscribepoststreamanalyticssettings) | yes |  | Specify settings for post-stream analytics. |
| `MedicalScribeContext` | [MedicalScribeContext](shapes-1.md#medicalscribecontext) | no |  | The `MedicalScribeContext` object that contains contextual information used to generate customized clinical notes. |

### MedicalScribeContext

- Kind: structure
- The `MedicalScribeContext` object that contains contextual information which is used during clinical note generation to add relevant context to the note.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatientContext` | [MedicalScribePatientContext](shapes-1.md#medicalscribepatientcontext) | no |  | Contains patient-specific information used to customize the clinical note generation. |

### MedicalScribeEncryptionSettings

- Kind: structure
- Contains encryption related settings to be used for data encryption with Key Management Service, including KmsEncryptionContext and KmsKeyId. The KmsKeyId is required, while KmsEncryptionContext is optional for additional layer of security.<br>By default, Amazon Web Services HealthScribe provides encryption at rest to protect sensitive customer data using Amazon S3-managed keys. HealthScribe uses the KMS key you specify as a second layer of encryption.<br>Your `ResourceAccessRoleArn` must permission to use your KMS key. For more information, see [Data Encryption at rest for Amazon Web Services HealthScribe](https://docs.aws.amazon.com/transcribe/latest/dg/health-scribe-encryption.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsEncryptionContext` | map<string, string> | no | length 1..10 | A map of plain text, non-secret key:value pairs, known as encryption context pairs, that provide an added layer of security for your data. For more information, see [KMSencryption context](https://docs.aws.amazon.com/transcribe/latest/dg/key-management.html#kms-context) and [Asymmetric keys in KMS](https://docs.aws.amazon.com/transcribe/latest/dg/symmetric-asymmetric.html). |
| `KmsKeyId` | string | yes | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The ID of the KMS key you want to use for your streaming session. You can specify its KMS key ID, key Amazon Resource Name (ARN), alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: 1234abcd-12ab-34cd-56ef-1234567890ab<br>- Key ARN: arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab<br>- Alias name: alias/ExampleAlias<br>- Alias ARN: arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias<br>To get the key ID and key ARN for a KMS key, use the [ListKeys](https://docs.aws.amazon.com/kms/latest/APIReference/API_ListKeys.html) or [DescribeKey](https://docs.aws.amazon.com/kms/latest/APIReference/API_DescribeKey.html) KMS API operations. To get the alias name and alias ARN, use [ListKeys](https://docs.aws.amazon.com/kms/latest/APIReference/API_ListAliases.html) API operation. |

### MedicalScribeInputStream

- Kind: union
- An encoded stream of events. The stream is encoded as HTTP/2 data frames.<br>An input stream consists of the following types of events. The first element of the input stream must be the `MedicalScribeConfigurationEvent` event type.<br>- `MedicalScribeConfigurationEvent`<br>- `MedicalScribeAudioEvent`<br>- `MedicalScribeSessionControlEvent`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AudioEvent` | [MedicalScribeAudioEvent](shapes-1.md#medicalscribeaudioevent) | no |  |  |
| `SessionControlEvent` | [MedicalScribeSessionControlEvent](shapes-1.md#medicalscribesessioncontrolevent) | no |  | Specify the lifecycle of your streaming session, such as ending the session. |
| `ConfigurationEvent` | [MedicalScribeConfigurationEvent](shapes-1.md#medicalscribeconfigurationevent) | no |  | Specify additional streaming session configurations beyond those provided in your initial start request headers. For example, specify channel definitions, encryption settings, and post-stream analytics settings.<br>Whether you are starting a new session or resuming an existing session, your first event must be a `MedicalScribeConfigurationEvent`. |

### MedicalScribeLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en-US` |  |

### MedicalScribeMediaEncoding

- Kind: enum

| Value | Description |
|---|---|
| `pcm` |  |
| `ogg-opus` |  |
| `flac` |  |

### MedicalScribeNoteTemplate

- Kind: enum

| Value | Description |
|---|---|
| `HISTORY_AND_PHYSICAL` |  |
| `GIRPP` |  |
| `DAP` |  |
| `SIRP` |  |
| `BIRP` |  |
| `BEHAVIORAL_SOAP` |  |
| `PHYSICAL_SOAP` |  |

### MedicalScribeParticipantRole

- Kind: enum

| Value | Description |
|---|---|
| `PATIENT` |  |
| `CLINICIAN` |  |

### MedicalScribePatientContext

- Kind: structure
- Contains patient-specific information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pronouns` | [Pronouns](shapes-1.md#pronouns) | no | sensitive | The patient's preferred pronouns that the user wants to provide as a context for clinical note generation . |

### MedicalScribePostStreamAnalyticsResult

- Kind: structure
- Contains details for the result of post-stream analytics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClinicalNoteGenerationResult` | [ClinicalNoteGenerationResult](shapes-1.md#clinicalnotegenerationresult) | no |  | Provides the Clinical Note Generation result for post-stream analytics. |

### MedicalScribePostStreamAnalyticsSettings

- Kind: structure
- The settings for post-stream analytics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClinicalNoteGenerationSettings` | [ClinicalNoteGenerationSettings](shapes-1.md#clinicalnotegenerationsettings) | yes |  | Specify settings for the post-stream clinical note generation. |

### MedicalScribeResultStream

- Kind: union
- Result stream where you will receive the output events. The details are provided in the `MedicalScribeTranscriptEvent` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptEvent` | [MedicalScribeTranscriptEvent](shapes-1.md#medicalscribetranscriptevent) | no |  | The transcript event that contains real-time transcription results. |
| `BadRequestException` | [BadRequestException](shapes-1.md#badrequestexception) | no |  |  |
| `LimitExceededException` | [LimitExceededException](shapes-1.md#limitexceededexception) | no |  |  |
| `InternalFailureException` | [InternalFailureException](shapes-1.md#internalfailureexception) | no |  |  |
| `ConflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  |  |
| `ServiceUnavailableException` | [ServiceUnavailableException](shapes-1.md#serviceunavailableexception) | no |  |  |

### MedicalScribeSessionControlEvent

- Kind: structure
- Specify the lifecycle of your streaming session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [MedicalScribeSessionControlEventType](shapes-1.md#medicalscribesessioncontroleventtype) | yes |  | The type of `MedicalScribeSessionControlEvent`.<br>Possible Values:<br>- `END_OF_SESSION` - Indicates the audio streaming is complete. After you send an END_OF_SESSION event, Amazon Web Services HealthScribe starts the post-stream analytics. The session can't be resumed after this event is sent. After Amazon Web Services HealthScribe processes the event, the real-time `StreamStatus` is `COMPLETED`. You get the `StreamStatus` and other stream details with the [GetMedicalScribeStream](https://docs.aws.amazon.com/transcribe/latest/APIReference/API_streaming_GetMedicalScribeStream.html) API operation. For more information about different streaming statuses, see the `StreamStatus` description in the [MedicalScribeStreamDetails](https://docs.aws.amazon.com/transcribe/latest/APIReference/API_streaming_MedicalScribeStreamDetails.html). |

### MedicalScribeSessionControlEventType

- Kind: enum

| Value | Description |
|---|---|
| `END_OF_SESSION` |  |

### MedicalScribeStreamDetails

- Kind: structure
- Contains details about a Amazon Web Services HealthScribe streaming session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The identifier of the HealthScribe streaming session. |
| `StreamCreatedAt` | timestamp | no |  | The date and time when the HealthScribe streaming session was created. |
| `StreamEndedAt` | timestamp | no |  | The date and time when the HealthScribe streaming session was ended. |
| `LanguageCode` | [MedicalScribeLanguageCode](shapes-1.md#medicalscribelanguagecode) | no |  | The Language Code of the HealthScribe streaming session. |
| `MediaSampleRateHertz` | integer | no | range 16000..48000 | The sample rate (in hertz) of the HealthScribe streaming session. |
| `MediaEncoding` | [MedicalScribeMediaEncoding](shapes-1.md#medicalscribemediaencoding) | no |  | The Media Encoding of the HealthScribe streaming session. |
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The vocabulary name of the HealthScribe streaming session. |
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the vocabulary filter used for the HealthScribe streaming session . |
| `VocabularyFilterMethod` | [MedicalScribeVocabularyFilterMethod](shapes-1.md#medicalscribevocabularyfiltermethod) | no |  | The method of the vocabulary filter for the HealthScribe streaming session. |
| `ResourceAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of the role used in the HealthScribe streaming session. |
| `ChannelDefinitions` | list<[MedicalScribeChannelDefinition](shapes-1.md#medicalscribechanneldefinition)> | no | length 2..2 | The Channel Definitions of the HealthScribe streaming session. |
| `EncryptionSettings` | [MedicalScribeEncryptionSettings](shapes-1.md#medicalscribeencryptionsettings) | no |  | The Encryption Settings of the HealthScribe streaming session. |
| `StreamStatus` | [MedicalScribeStreamStatus](shapes-1.md#medicalscribestreamstatus) | no |  | The streaming status of the HealthScribe streaming session.<br>Possible Values:<br>- `IN_PROGRESS`<br>- `PAUSED`<br>- `FAILED`<br>- `COMPLETED`<br>Note:<br>This status is specific to real-time streaming. A `COMPLETED` status doesn't mean that the post-stream analytics is complete. To get status of an analytics result, check the `Status` field for the analytics result within the `MedicalScribePostStreamAnalyticsResult`. For example, you can view the status of the `ClinicalNoteGenerationResult`. |
| `PostStreamAnalyticsSettings` | [MedicalScribePostStreamAnalyticsSettings](shapes-1.md#medicalscribepoststreamanalyticssettings) | no |  | The post-stream analytics settings of the HealthScribe streaming session. |
| `PostStreamAnalyticsResult` | [MedicalScribePostStreamAnalyticsResult](shapes-1.md#medicalscribepoststreamanalyticsresult) | no |  | The result of post-stream analytics for the HealthScribe streaming session. |
| `MedicalScribeContextProvided` | boolean | no |  | Indicates whether the `MedicalScribeContext` object was provided when the stream was started. |

### MedicalScribeStreamStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `PAUSED` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### MedicalScribeTranscriptEvent

- Kind: structure
- The event associated with `MedicalScribeResultStream`.<br>Contains `MedicalScribeTranscriptSegment`, which contains segment related information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptSegment` | [MedicalScribeTranscriptSegment](shapes-1.md#medicalscribetranscriptsegment) | no |  | The `TranscriptSegment` associated with a `MedicalScribeTranscriptEvent`. |

### MedicalScribeTranscriptItem

- Kind: structure
- A word, phrase, or punctuation mark in your transcription output, along with various associated attributes, such as confidence score, type, and start and end times.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginAudioTime` | double | no | model default `0` | The start time, in milliseconds, of the transcribed item. |
| `EndAudioTime` | double | no | model default `0` | The end time, in milliseconds, of the transcribed item. |
| `Type` | [MedicalScribeTranscriptItemType](shapes-1.md#medicalscribetranscriptitemtype) | no |  | The type of item identified. Options are: `PRONUNCIATION` (spoken words) and `PUNCTUATION`. |
| `Confidence` | double | no |  | The confidence score associated with a word or phrase in your transcript.<br>Confidence scores are values between 0 and 1. A larger value indicates a higher probability that the identified item correctly matches the item spoken in your media. |
| `Content` | string | no |  | The word, phrase or punctuation mark that was transcribed. |
| `VocabularyFilterMatch` | boolean | no |  | Indicates whether the specified item matches a word in the vocabulary filter included in your configuration event. If `true`, there is a vocabulary filter match. |

### MedicalScribeTranscriptItemType

- Kind: enum

| Value | Description |
|---|---|
| `pronunciation` |  |
| `punctuation` |  |

### MedicalScribeTranscriptSegment

- Kind: structure
- Contains a set of transcription results, along with additional information of the segment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SegmentId` | string | no |  | The identifier of the segment. |
| `BeginAudioTime` | double | no | model default `0` | The start time, in milliseconds, of the segment. |
| `EndAudioTime` | double | no | model default `0` | The end time, in milliseconds, of the segment. |
| `Content` | string | no |  | Contains transcribed text of the segment. |
| `Items` | list<[MedicalScribeTranscriptItem](shapes-1.md#medicalscribetranscriptitem)> | no |  | Contains words, phrases, or punctuation marks in your segment. |
| `IsPartial` | boolean | no | model default `false` | Indicates if the segment is complete.<br>If `IsPartial` is `true`, the segment is not complete. If `IsPartial` is `false`, the segment is complete. |
| `ChannelId` | string | no |  | Indicates which audio channel is associated with the `MedicalScribeTranscriptSegment`.<br>If `MedicalScribeChannelDefinition` is not provided in the `MedicalScribeConfigurationEvent`, then this field will not be included. |

### MedicalScribeVocabularyFilterMethod

- Kind: enum

| Value | Description |
|---|---|
| `remove` |  |
| `mask` |  |
| `tag` |  |

### MedicalTranscript

- Kind: structure
- The `MedicalTranscript` associated with a .<br>`MedicalTranscript` contains `Results`, which contains a set of transcription results from one or more audio segments, along with additional information per your request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[MedicalResult](shapes-1.md#medicalresult)> | no |  | Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data. |

### MedicalTranscriptEvent

- Kind: structure
- The `MedicalTranscriptEvent` associated with a `MedicalTranscriptResultStream`.<br>Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transcript` | [MedicalTranscript](shapes-1.md#medicaltranscript) | no |  | Contains `Results`, which contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data. |

### MedicalTranscriptResultStream

- Kind: union
- Contains detailed information about your streaming session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptEvent` | [MedicalTranscriptEvent](shapes-1.md#medicaltranscriptevent) | no |  | The `MedicalTranscriptEvent` associated with a `MedicalTranscriptResultStream`.<br>Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data. |
| `BadRequestException` | [BadRequestException](shapes-1.md#badrequestexception) | no |  |  |
| `LimitExceededException` | [LimitExceededException](shapes-1.md#limitexceededexception) | no |  |  |
| `InternalFailureException` | [InternalFailureException](shapes-1.md#internalfailureexception) | no |  |  |
| `ConflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  |  |
| `ServiceUnavailableException` | [ServiceUnavailableException](shapes-1.md#serviceunavailableexception) | no |  |  |

### PartialResultsStability

- Kind: enum

| Value | Description |
|---|---|
| `high` |  |
| `medium` |  |
| `low` |  |

### ParticipantRole

- Kind: enum

| Value | Description |
|---|---|
| `AGENT` |  |
| `CUSTOMER` |  |

### PointsOfInterest

- Kind: structure
- Contains the timestamps of matched categories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimestampRanges` | list<[TimestampRange](shapes-1.md#timestamprange)> | no |  | Contains the timestamp ranges (start time through end time) of matched categories and rules. |

### PostCallAnalyticsSettings

- Kind: structure
- Allows you to specify additional settings for your Call Analytics post-call request, including output locations for your redacted transcript, which IAM role to use, and which encryption key to use.<br>`DataAccessRoleArn` and `OutputLocation` are required fields.<br>`PostCallAnalyticsSettings` provides you with the same insights as a Call Analytics post-call transcription. Refer to [Post-call analytics](https://docs.aws.amazon.com/transcribe/latest/dg/tca-post-call.html) for more information on this feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputLocation` | string | yes |  | The Amazon S3 location where you want your Call Analytics post-call transcription output stored. You can use any of the following formats to specify the output location:<br>- s3://DOC-EXAMPLE-BUCKET<br>- s3://DOC-EXAMPLE-BUCKET/my-output-folder/<br>- s3://DOC-EXAMPLE-BUCKET/my-output-folder/my-call-analytics-job.json |
| `DataAccessRoleArn` | string | yes |  | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files. If the role that you specify doesn’t have the appropriate permissions to access the specified Amazon S3 location, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`. For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `ContentRedactionOutput` | [ContentRedactionOutput](shapes-1.md#contentredactionoutput) | no |  | Specify whether you want only a redacted transcript or both a redacted and an unredacted transcript. If you choose redacted and unredacted, two JSON files are generated and stored in the Amazon S3 output location you specify.<br>Note that to include `ContentRedactionOutput` in your request, you must enable content redaction (`ContentRedactionType`). |
| `OutputEncryptionKMSKeyId` | string | no |  | The KMS key you want to use to encrypt your Call Analytics post-call output.<br>If using a key located in the current Amazon Web Services account, you can specify your KMS key in one of four ways:<br>- Use the KMS key ID itself. For example, `1234abcd-12ab-34cd-56ef-1234567890ab`.<br>- Use an alias for the KMS key ID. For example, `alias/ExampleAlias`.<br>- Use the Amazon Resource Name (ARN) for the KMS key ID. For example, `arn:aws:kms:region:account-ID:key/1234abcd-12ab-34cd-56ef-1234567890ab`.<br>- Use the ARN for the KMS key alias. For example, `arn:aws:kms:region:account-ID:alias/ExampleAlias`.<br>If using a key located in a different Amazon Web Services account than the current Amazon Web Services account, you can specify your KMS key in one of two ways:<br>- Use the ARN for the KMS key ID. For example, `arn:aws:kms:region:account-ID:key/1234abcd-12ab-34cd-56ef-1234567890ab`.<br>- Use the ARN for the KMS key alias. For example, `arn:aws:kms:region:account-ID:alias/ExampleAlias`.<br>Note that the role making the request must have permission to use the specified KMS key. |

### Pronouns

- Kind: enum

| Value | Description |
|---|---|
| `HE_HIM` |  |
| `SHE_HER` |  |
| `THEY_THEM` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource which doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Result

- Kind: structure
- The `Result` associated with a .<br>Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | no |  | Provides a unique identifier for the `Result`. |
| `StartTime` | double | no | model default `0` | The start time of the `Result` in seconds, with millisecond precision (e.g., 1.056). |
| `EndTime` | double | no | model default `0` | The end time of the `Result` in seconds, with millisecond precision (e.g., 1.056). |
| `IsPartial` | boolean | no | model default `false` | Indicates if the segment is complete.<br>If `IsPartial` is `true`, the segment is not complete. If `IsPartial` is `false`, the segment is complete. |
| `Alternatives` | list<[Alternative](shapes-1.md#alternative)> | no |  | A list of possible alternative transcriptions for the input audio. Each alternative may contain one or more of `Items`, `Entities`, or `Transcript`. |
| `ChannelId` | string | no |  | Indicates which audio channel is associated with the `Result`. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code that represents the language spoken in your audio stream. |
| `LanguageIdentification` | list<[LanguageWithScore](shapes-1.md#languagewithscore)> | no |  | The language code of the dominant language identified in your stream.<br>If you enabled channel identification and each channel of your audio contains a different language, you may have more than one result. |

### Sentiment

- Kind: enum

| Value | Description |
|---|---|
| `POSITIVE` |  |
| `NEGATIVE` |  |
| `MIXED` |  |
| `NEUTRAL` |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service is currently unavailable. Try your request later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Specialty

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARYCARE` |  |
| `CARDIOLOGY` |  |
| `NEUROLOGY` |  |
| `ONCOLOGY` |  |
| `RADIOLOGY` |  |
| `UROLOGY` |  |

### TimestampRange

- Kind: structure
- Contains the timestamp range (start time through end time) of a matched category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the start of the category match. |
| `EndOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the end of the category match. |

### Transcript

- Kind: structure
- The `Transcript` associated with a .<br>`Transcript` contains `Results`, which contains a set of transcription results from one or more audio segments, along with additional information per your request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[Result](shapes-1.md#result)> | no |  | Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data. |

### TranscriptEvent

- Kind: structure
- The `TranscriptEvent` associated with a `TranscriptResultStream`.<br>Contains a set of transcription results from one or more audio segments, along with additional information per your request parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transcript` | [Transcript](shapes-1.md#transcript) | no |  | Contains `Results`, which contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. This can include information relating to alternative transcriptions, channel identification, partial result stabilization, language identification, and other transcription-related data. |

### TranscriptFormat

- Kind: enum

| Value | Description |
|---|---|
| `spoken` |  |
| `written` |  |

### TranscriptResultStream

- Kind: union
- Contains detailed information about your streaming session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptEvent` | [TranscriptEvent](shapes-1.md#transcriptevent) | no |  | Contains `Transcript`, which contains `Results`. The  object contains a set of transcription results from one or more audio segments, along with additional information per your request parameters. |
| `BadRequestException` | [BadRequestException](shapes-1.md#badrequestexception) | no |  | A client error occurred when the stream was created. Check the parameters of the request and try your request again. |
| `LimitExceededException` | [LimitExceededException](shapes-1.md#limitexceededexception) | no |  | Your client has exceeded one of the Amazon Transcribe limits, typically the concurrent stream service quota. This error can also occur if a stream exceeds the maximum session duration. In rare cases, this error can also occur if you increase your number of concurrent streams too quickly. Reduce your number of concurrent streams and try your request again using an exponential backoff strategy. |
| `InternalFailureException` | [InternalFailureException](shapes-1.md#internalfailureexception) | no |  | A problem occurred while processing the audio. Amazon Transcribe terminated processing. |
| `ConflictException` | [ConflictException](shapes-1.md#conflictexception) | no |  | A new stream started with the same session ID. The current stream has been terminated. |
| `ServiceUnavailableException` | [ServiceUnavailableException](shapes-1.md#serviceunavailableexception) | no |  | The service is currently unavailable. Try your request later. |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `CONVERSATION` |  |
| `DICTATION` |  |

### UtteranceEvent

- Kind: structure
- Contains set of transcription results from one or more audio segments, along with additional information about the parameters included in your request. For example, channel definitions, partial result stabilization, sentiment, and issue detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UtteranceId` | string | no |  | The unique identifier that is associated with the specified `UtteranceEvent`. |
| `IsPartial` | boolean | no | model default `false` | Indicates whether the segment in the `UtteranceEvent` is complete (`FALSE`) or partial (`TRUE`). |
| `ParticipantRole` | [ParticipantRole](shapes-1.md#participantrole) | no |  | Provides the role of the speaker for each audio channel, either `CUSTOMER` or `AGENT`. |
| `BeginOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the start of the `UtteranceEvent`. |
| `EndOffsetMillis` | long | no |  | The time, in milliseconds, from the beginning of the audio stream to the start of the `UtteranceEvent`. |
| `Transcript` | string | no |  | Contains transcribed text. |
| `Items` | list<[CallAnalyticsItem](shapes-1.md#callanalyticsitem)> | no |  | Contains words, phrases, or punctuation marks that are associated with the specified `UtteranceEvent`. |
| `Entities` | list<[CallAnalyticsEntity](shapes-1.md#callanalyticsentity)> | no |  | Contains entities identified as personally identifiable information (PII) in your transcription output. |
| `Sentiment` | [Sentiment](shapes-1.md#sentiment) | no |  | Provides the sentiment that was detected in the specified segment. |
| `IssuesDetected` | list<[IssueDetected](shapes-1.md#issuedetected)> | no |  | Provides the issue that was detected in the specified segment. |
| `LanguageCode` | [CallAnalyticsLanguageCode](shapes-1.md#callanalyticslanguagecode) | no |  | The language code that represents the language spoken in your audio stream. |
| `LanguageIdentification` | list<[CallAnalyticsLanguageWithScore](shapes-1.md#callanalyticslanguagewithscore)> | no |  | The language code of the dominant language identified in your stream. |

### VocabularyFilterMethod

- Kind: enum

| Value | Description |
|---|---|
| `remove` |  |
| `mask` |  |
| `tag` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe-streaming/service/2017-10-26/transcribe-streaming-2017-10-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
