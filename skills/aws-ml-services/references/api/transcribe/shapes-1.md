---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe/service/2017-10-26/transcribe-2017-10-26.json
---

# Amazon Transcribe Service data types (transcribe)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `transcribe`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe/service/2017-10-26/transcribe-2017-10-26.json#L197-L207 (shape `CallAnalyticsFeature`, lines 197-207 of the model file, verbatim):

```json
    "com.amazonaws.transcribe#CallAnalyticsFeature": {
      "type": "enum",
      "members": {
        "GENERATIVE_SUMMARIZATION": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "GENERATIVE_SUMMARIZATION"
          }
        }
      }
    },
```

## Options / Props

### AbsoluteTimeRange

- Kind: structure
- A time range, in milliseconds, between two points in your media file.<br>You can use `StartTime` and `EndTime` to search a custom segment. For example, setting `StartTime` to 10000 and `EndTime` to 50000 only searches for your specified criteria in the audio contained between the 10,000 millisecond mark and the 50,000 millisecond mark of your media file. You must use `StartTime` and `EndTime` as a set; that is, if you include one, you must include both.<br>You can use also `First` to search from the start of the audio until the time that you specify, or `Last` to search from the time that you specify until the end of the audio. For example, setting `First` to 50000 only searches for your specified criteria in the audio contained between the start of the media file to the 50,000 millisecond mark. You can use `First` and `Last` independently of each other.<br>If you prefer to use percentage instead of milliseconds, see .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | long | no | range 0..14400000 | The time, in milliseconds, when Amazon Transcribe starts searching for the specified criteria in your audio. If you include `StartTime` in your request, you must also include `EndTime`. |
| `EndTime` | long | no | range 0..14400000 | The time, in milliseconds, when Amazon Transcribe stops searching for the specified criteria in your audio. If you include `EndTime` in your request, you must also include `StartTime`. |
| `First` | long | no | range 0..14400000 | The time, in milliseconds, from the start of your media file until the specified value. Amazon Transcribe searches for your specified criteria in this time segment. |
| `Last` | long | no | range 0..14400000 | The time, in milliseconds, from the specified value until the end of your media file. Amazon Transcribe searches for your specified criteria in this time segment. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- Your request didn't pass one or more validation tests. This can occur when a parameter has an invalid value, when you combine parameters in a way that isn't supported, when the entity you're trying to delete doesn't exist, or if it's in a non-terminal state (such as `IN PROGRESS`). See the exception message field for more information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `Reason` | [BadRequestExceptionReason](shapes-1.md#badrequestexceptionreason) | no |  | A code that identifies why the audio in your request was rejected. Currently, `TranscribeAudio` returns this field, and only for problems with your audio. It isn't returned for other validation errors.<br>Possible values:<br>- `audioTooLong`: The audio is longer than the maximum duration of 1 hour.<br>- `audioTooShort`: The audio is shorter than 0.5 seconds.<br>- `audioFileTooLarge`: The audio is larger than the maximum size.<br>- `unsupportedAudioFormat`: The media format isn't supported.<br>- `unsupportedChannelCount`: You enabled `ChannelIdentification` and the audio has more than two channels.<br>- `invalidAudio`: Amazon Transcribe couldn't decode the audio.<br>- `mediaDownloadFailed`: Amazon Transcribe couldn't download the audio at your `MediaFileUri`. |

### BadRequestExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `audioTooLong` |  |
| `audioTooShort` |  |
| `unsupportedAudioFormat` |  |
| `unsupportedChannelCount` |  |
| `invalidAudio` |  |
| `audioFileTooLarge` |  |
| `mediaDownloadFailed` |  |

### BaseModelName

- Kind: enum

| Value | Description |
|---|---|
| `NarrowBand` |  |
| `WideBand` |  |

### CLMLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en-US` |  |
| `hi-IN` |  |
| `es-US` |  |
| `en-GB` |  |
| `en-AU` |  |
| `de-DE` |  |
| `ja-JP` |  |

### CallAnalyticsFeature

- Kind: enum

| Value | Description |
|---|---|
| `GENERATIVE_SUMMARIZATION` |  |

### CallAnalyticsJob

- Kind: structure
- Provides detailed information about a Call Analytics job.<br>To view the job's status, refer to `CallAnalyticsJobStatus`. If the status is `COMPLETED`, the job is finished. You can find your completed transcript at the URI specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed.<br>If you enabled personally identifiable information (PII) redaction, the redacted transcript appears at the location specified in `RedactedTranscriptFileUri`.<br>If you chose to redact the audio in your media file, you can find your redacted media file at the location specified in the `RedactedMediaFileUri` field of your response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallAnalyticsJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `CallAnalyticsJobStatus` | [CallAnalyticsJobStatus](shapes-1.md#callanalyticsjobstatus) | no |  | Provides the status of the specified Call Analytics job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri` (or `RedactedTranscriptFileUri`, if you requested transcript redaction). If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed. |
| `CallAnalyticsJobDetails` | [CallAnalyticsJobDetails](shapes-1.md#callanalyticsjobdetails) | no |  | Provides detailed information about a call analytics job, including information about skipped analytics features. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to create your Call Analytics job. For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table.<br>If you do not know the language spoken in your media file, you can omit this field and let Amazon Transcribe automatically identify the language of your media. To improve the accuracy of language identification, you can include several language codes and Amazon Transcribe chooses the closest match for your transcription. |
| `MediaSampleRateHertz` | integer | no | range 8000..48000 | The sample rate, in hertz, of the audio track in your input media file. |
| `MediaFormat` | [MediaFormat](shapes-1.md#mediaformat) | no |  | The format of the input media file. |
| `Media` | [Media](shapes-1.md#media) | no |  | Provides the Amazon S3 location of the media file you used in your Call Analytics request. |
| `Transcript` | [Transcript](shapes-1.md#transcript) | no |  |  |
| `StartTime` | timestamp | no |  | The date and time the specified Call Analytics job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CreationTime` | timestamp | no |  | The date and time the specified Call Analytics job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified Call Analytics job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:33:13.922000-07:00` represents a transcription job that started processing at 12:33 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string | no |  | If `CallAnalyticsJobStatus` is `FAILED`, `FailureReason` contains information about why the Call Analytics job request failed.<br>The `FailureReason` field contains one of the following values:<br>- `Unsupported media format`.<br>The media format specified in `MediaFormat` isn't valid. Refer to refer to the `MediaFormat` parameter for a list of supported formats.<br>- `The media format provided does not match the detected media format`.<br>The media format specified in `MediaFormat` doesn't match the format of the input file. Check the media format of your media file and correct the specified value.<br>- `Invalid sample rate for audio file`.<br>The sample rate specified in `MediaSampleRateHertz` isn't valid. The sample rate must be between 8,000 and 48,000 hertz.<br>- `The sample rate provided does not match the detected sample rate`.<br>The sample rate specified in `MediaSampleRateHertz` doesn't match the sample rate detected in your input media file. Check the sample rate of your media file and correct the specified value.<br>- `Invalid file size: file size too large`.<br>The size of your media file is larger than what Amazon Transcribe can process. For more information, refer to [Service quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe).<br>- `Invalid number of channels: number of channels too large`.<br>Your audio contains more channels than Amazon Transcribe is able to process. For more information, refer to [Service quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe). |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) you included in your request. |
| `IdentifiedLanguageScore` | float | no |  | The confidence score associated with the language identified in your media file.<br>Confidence scores are values between 0 and 1; a larger value indicates a higher probability that the identified language correctly matches the language spoken in your media. |
| `Settings` | [CallAnalyticsJobSettings](shapes-1.md#callanalyticsjobsettings) | no |  | Provides information on any additional settings that were included in your request. Additional settings include content redaction and language identification settings. |
| `ChannelDefinitions` | list<[ChannelDefinition](shapes-1.md#channeldefinition)> | no | length 2..2 | Indicates which speaker is on which channel. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | The tags, each in the form of a key:value pair, assigned to the specified call analytics job. |

### CallAnalyticsJobDetails

- Kind: structure
- Contains details about a call analytics job, including information about skipped analytics features.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Skipped` | list<[CallAnalyticsSkippedFeature](shapes-1.md#callanalyticsskippedfeature)> | no |  | Contains information about any skipped analytics features during the analysis of a call analytics job.<br>This array lists all the analytics features that were skipped, along with their corresponding reason code and message. |

### CallAnalyticsJobSettings

- Kind: structure
- Provides additional optional settings for your request, including content redaction, automatic language identification; allows you to apply custom language models, custom vocabulary filters, and custom vocabularies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want to include in your Call Analytics transcription request. Custom vocabulary names are case sensitive. |
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you want to include in your Call Analytics transcription request. Custom vocabulary filter names are case sensitive.<br>Note that if you include `VocabularyFilterName` in your request, you must also include `VocabularyFilterMethod`. |
| `VocabularyFilterMethod` | [VocabularyFilterMethod](shapes-1.md#vocabularyfiltermethod) | no |  | Specify how you want your custom vocabulary filter applied to your transcript.<br>To replace words with `***`, choose `mask`.<br>To delete words, choose `remove`.<br>To flag words without changing them, choose `tag`. |
| `LanguageModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom language model you want to use when processing your Call Analytics job. Note that custom language model names are case sensitive.<br>The language of the specified custom language model must match the language code that you specify in your transcription request. If the languages do not match, the custom language model isn't applied. There are no errors or warnings associated with a language mismatch. |
| `ContentRedaction` | [ContentRedaction](shapes-1.md#contentredaction) | no |  |  |
| `LanguageOptions` | list<[LanguageCode](shapes-1.md#languagecode)> | no | length 1.. | You can specify two or more language codes that represent the languages you think may be present in your media. Including more than five is not recommended. If you're unsure what languages are present, do not include this parameter.<br>Including language options can improve the accuracy of language identification.<br>For a list of languages supported with Call Analytics, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table.<br>To transcribe speech in Modern Standard Arabic (`ar-SA`) in Amazon Web Services GovCloud (US) (US-West, us-gov-west-1), Amazon Web Services GovCloud (US) (US-East, us-gov-east-1), Canada (Calgary) ca-west-1 and Africa (Cape Town) af-south-1, your media file must be encoded at a sample rate of 16,000 Hz or higher. |
| `LanguageIdSettings` | map<[LanguageCode](shapes-1.md#languagecode), [LanguageIdSettings](shapes-1.md#languageidsettings)> | no | length 1..5 | If using automatic language identification in your request and you want to apply a custom language model, a custom vocabulary, or a custom vocabulary filter, include `LanguageIdSettings` with the relevant sub-parameters (`VocabularyName`, `LanguageModelName`, and `VocabularyFilterName`).<br>`LanguageIdSettings` supports two to five language codes. Each language code you include can have an associated custom language model, custom vocabulary, and custom vocabulary filter. The language codes that you specify must match the languages of the associated custom language models, custom vocabularies, and custom vocabulary filters.<br>It's recommended that you include `LanguageOptions` when using `LanguageIdSettings` to ensure that the correct language dialect is identified. For example, if you specify a custom vocabulary that is in `en-US` but Amazon Transcribe determines that the language spoken in your media is `en-AU`, your custom vocabulary is not applied to your transcription. If you include `LanguageOptions` and include `en-US` as the only English language dialect, your custom vocabulary is applied to your transcription.<br>If you want to include a custom language model, custom vocabulary, or custom vocabulary filter with your request but do not want to use automatic language identification, use instead the  parameter with the `LanguageModelName`, `VocabularyName`, or `VocabularyFilterName` sub-parameters.<br>For a list of languages supported with Call Analytics, refer to [Supported languages and language-specific features](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html). |
| `Summarization` | [Summarization](shapes-1.md#summarization) | no |  | Contains `GenerateAbstractiveSummary`, which is a required parameter if you want to enable Generative call summarization in your Call Analytics request. |

### CallAnalyticsJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### CallAnalyticsJobSummary

- Kind: structure
- Provides detailed information about a specific Call Analytics job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallAnalyticsJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `CreationTime` | timestamp | no |  | The date and time the specified Call Analytics job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `StartTime` | timestamp | no |  | The date and time your Call Analytics job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified Call Analytics job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:33:13.922000-07:00` represents a transcription job that started processing at 12:33 PM UTC-7 on May 4, 2022. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to create your Call Analytics transcription. |
| `CallAnalyticsJobStatus` | [CallAnalyticsJobStatus](shapes-1.md#callanalyticsjobstatus) | no |  | Provides the status of your Call Analytics job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri` (or `RedactedTranscriptFileUri`, if you requested transcript redaction). If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed. |
| `CallAnalyticsJobDetails` | [CallAnalyticsJobDetails](shapes-1.md#callanalyticsjobdetails) | no |  | Provides detailed information about a call analytics job, including information about skipped analytics features. |
| `FailureReason` | string | no |  | If `CallAnalyticsJobStatus` is `FAILED`, `FailureReason` contains information about why the Call Analytics job failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |

### CallAnalyticsSkippedFeature

- Kind: structure
- Represents a skipped analytics feature during the analysis of a call analytics job.<br>The `Feature` field indicates the type of analytics feature that was skipped.<br>The `Message` field contains additional information or a message explaining why the analytics feature was skipped.<br>The `ReasonCode` field provides a code indicating the reason why the analytics feature was skipped.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | [CallAnalyticsFeature](shapes-1.md#callanalyticsfeature) | no |  | Indicates the type of analytics feature that was skipped during the analysis of a call analytics job. |
| `ReasonCode` | [CallAnalyticsSkippedReasonCode](shapes-1.md#callanalyticsskippedreasoncode) | no |  | Provides a code indicating the reason why a specific analytics feature was skipped during the analysis of a call analytics job. |
| `Message` | string | no |  | Contains additional information or a message explaining why a specific analytics feature was skipped during the analysis of a call analytics job. |

### CallAnalyticsSkippedReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INSUFFICIENT_CONVERSATION_CONTENT` |  |
| `FAILED_SAFETY_GUIDELINES` |  |

### CategoryProperties

- Kind: structure
- Provides you with the properties of the Call Analytics category you specified in your request. This includes the list of rules that define the specified category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CategoryName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Call Analytics category. Category names are case sensitive and must be unique within an Amazon Web Services account. |
| `Rules` | list<[Rule](shapes-1.md#rule)> | no | length 1..20 | The rules used to define a Call Analytics category. Each category can have between 1 and 20 rules. |
| `CreateTime` | timestamp | no |  | The date and time the specified Call Analytics category was created.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `LastUpdateTime` | timestamp | no |  | The date and time the specified Call Analytics category was last updated.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-05T12:45:32.691000-07:00` represents 12:45 PM UTC-7 on May 5, 2022. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | The tags, each in the form of a key:value pair, assigned to the specified call analytics category. |
| `InputType` | [InputType](shapes-1.md#inputtype) | no |  | The input type associated with the specified category. `POST_CALL` refers to a category that is applied to batch transcriptions; `REAL_TIME` refers to a category that is applied to streaming transcriptions. |

### ChannelDefinition

- Kind: structure
- Makes it possible to specify which speaker is on which channel. For example, if your agent is the first participant to speak, you would set `ChannelId` to `0` (to indicate the first channel) and `ParticipantRole` to `AGENT` (to indicate that it's the agent speaking).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelId` | integer | no | range 0..1; model default `0` | Specify the audio channel you want to define. |
| `ParticipantRole` | [ParticipantRole](shapes-1.md#participantrole) | no |  | Specify the speaker you want to define. Omitting this parameter is equivalent to specifying both participants. |

### ClinicalNoteGenerationSettings

- Kind: structure
- The output configuration for clinical note generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NoteTemplate` | [MedicalScribeNoteTemplate](shapes-1.md#medicalscribenotetemplate) | no |  | Specify one of the following templates to use for the clinical note summary. The default is `HISTORY_AND_PHYSICAL`.<br>- HISTORY_AND_PHYSICAL: Provides summaries for key sections of the clinical documentation. Examples of sections include Chief Complaint, History of Present Illness, Review of Systems, Past Medical History, Assessment, and Plan.<br>- GIRPP: Provides summaries based on the patients progress toward goals. Examples of sections include Goal, Intervention, Response, Progress, and Plan.<br>- BIRP: Focuses on the patient's behavioral patterns and responses. Examples of sections include Behavior, Intervention, Response, and Plan.<br>- SIRP: Emphasizes the situational context of therapy. Examples of sections include Situation, Intervention, Response, and Plan.<br>- DAP: Provides a simplified format for clinical documentation. Examples of sections include Data, Assessment, and Plan.<br>- BEHAVIORAL_SOAP: Behavioral health focused documentation format. Examples of sections include Subjective, Objective, Assessment, and Plan.<br>- PHYSICAL_SOAP: Physical health focused documentation format. Examples of sections include Subjective, Objective, Assessment, and Plan. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A resource already exists with this name. Resource names must be unique within an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ContentRedaction

- Kind: structure
- Makes it possible to redact specified personally identifiable information (PII) in your transcript. If you use `ContentRedaction`, you must also include the sub-parameters: `RedactionOutput` and `RedactionType`. You can optionally include `PiiEntityTypes` to choose which types of PII you want to redact.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RedactionType` | [RedactionType](shapes-1.md#redactiontype) | yes |  | Specify the category of information you want to redact; `PII` (personally identifiable information) is the only valid value. You can use `PiiEntityTypes` to choose which types of PII you want to redact. If you do not include `PiiEntityTypes` in your request, all PII is redacted. |
| `RedactionOutput` | [RedactionOutput](shapes-1.md#redactionoutput) | yes |  | Specify if you want only a redacted transcript, or if you want a redacted and an unredacted transcript.<br>When you choose `redacted` Amazon Transcribe creates only a redacted transcript.<br>When you choose `redacted_and_unredacted` Amazon Transcribe creates a redacted and an unredacted transcript. For batch jobs, Amazon Transcribe creates two separate files. For `TranscribeAudio`, Amazon Transcribe returns them in `RedactedResults` and `Results`, or writes them as two separate files if you use `OutputConfiguration`. |
| `PiiEntityTypes` | list<[PiiEntityType](shapes-1.md#piientitytype)> | no | length 0..29 | Specify which types of personally identifiable information (PII) you want to redact in your transcript. You can include as many types as you'd like, or you can select `ALL`. If you do not include `PiiEntityTypes` in your request, all PII is redacted. |

### EncryptionConfiguration

- Kind: structure
- The encryption configuration for your custom resource. Specify a customer managed KMS key, and optionally an encryption context, to encrypt your custom vocabulary, custom vocabulary filter, or custom language model artifacts at rest. If you do not provide a key, your artifacts are encrypted with an Amazon Web Services owned key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSEncryptionContext` | map<string, string> | no | length 1..10 | A map of plain text, non-secret key:value pairs, known as encryption context pairs, that provide an added layer of security for your data. For more information, see [KMS encryption context](https://docs.aws.amazon.com/transcribe/latest/dg/key-management.html#kms-context). |
| `KMSKey` | string | yes | length 1..2048; pattern `^[A-Za-z0-9][A-Za-z0-9:_/+=,@.-]{0,2048}$` | The Amazon Resource Name (ARN) of the KMS key you want to use to encrypt your resource artifacts. Only full KMS key ARN format is supported.<br>KMS key ARNs have the format `arn:partition:kms:region:account:key/key-id`. For example: `arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`.<br>For more information, see [KMS key ARNs](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN). |

### InputDataConfig

- Kind: structure
- Contains the Amazon S3 location of the training data you want to use to create a new custom language model, and permissions to access this location.<br>When using `InputDataConfig`, you must include these sub-parameters: `S3Uri` and `DataAccessRoleArn`. You can optionally include `TuningDataS3Uri`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location (URI) of the text files you want to use to train your custom language model.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-model-training-data/` |
| `TuningDataS3Uri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location (URI) of the text files you want to use to tune your custom language model.<br>Here's an example URI path: `s3://DOC-EXAMPLE-BUCKET/my-model-tuning-data/` |
| `DataAccessRoleArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files. If the role that you specify doesn’t have the appropriate permissions to access the specified Amazon S3 location, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |

### InputType

- Kind: enum

| Value | Description |
|---|---|
| `REAL_TIME` |  |
| `POST_CALL` |  |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- There was an internal error. Check the error message, correct the issue, and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InterruptionFilter

- Kind: structure
- Flag the presence or absence of interruptions in your Call Analytics transcription output.<br>Rules using `InterruptionFilter` are designed to match:<br>- Instances where an agent interrupts a customer<br>- Instances where a customer interrupts an agent<br>- Either participant interrupting the other<br>- A lack of interruptions<br>See [Rule criteria for post-call categories](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-batch.html#tca-rules-batch) for usage examples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Threshold` | long | no | range 0..14400000 | Specify the duration of the interruptions in milliseconds. For example, you can flag speech that contains more than 10,000 milliseconds of interruptions. |
| `ParticipantRole` | [ParticipantRole](shapes-1.md#participantrole) | no |  | Specify the interrupter that you want to flag. Omitting this parameter is equivalent to specifying both participants. |
| `AbsoluteTimeRange` | [AbsoluteTimeRange](shapes-1.md#absolutetimerange) | no |  | Makes it possible to specify a time range (in milliseconds) in your audio, during which you want to search for an interruption. See for more detail. |
| `RelativeTimeRange` | [RelativeTimeRange](shapes-1.md#relativetimerange) | no |  | Makes it possible to specify a time range (in percentage) in your media file, during which you want to search for an interruption. See for more detail. |
| `Negate` | boolean | no |  | Set to `TRUE` to flag speech that does not contain interruptions. Set to `FALSE` to flag speech that contains interruptions. |

### JobExecutionSettings

- Kind: structure
- Makes it possible to control how your transcription job is processed. Currently, the only `JobExecutionSettings` modification you can choose is enabling job queueing using the `AllowDeferredExecution` sub-parameter.<br>If you include `JobExecutionSettings` in your request, you must also include the sub-parameters: `AllowDeferredExecution` and `DataAccessRoleArn`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowDeferredExecution` | boolean | no |  | Makes it possible to enable job queuing when your concurrent request limit is exceeded. When `AllowDeferredExecution` is set to `true`, transcription job requests are placed in a queue until the number of jobs falls below the concurrent request limit. If `AllowDeferredExecution` is set to `false` and the number of transcription job requests exceed the concurrent request limit, you get a `LimitExceededException` error.<br>If you include `AllowDeferredExecution` in your request, you must also include `DataAccessRoleArn`. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files. If the role that you specify doesn’t have the appropriate permissions to access the specified Amazon S3 location, your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`. For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns).<br>Note that if you include `DataAccessRoleArn` in your request, you must also include `AllowDeferredExecution`. |

### LanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `af-ZA` |  |
| `ar-AE` |  |
| `ar-SA` |  |
| `am-ET` |  |
| `cy-GB` |  |
| `da-DK` |  |
| `de-CH` |  |
| `de-DE` |  |
| `en-AB` |  |
| `en-AU` |  |
| `en-GB` |  |
| `en-IE` |  |
| `en-IN` |  |
| `en-US` |  |
| `en-WL` |  |
| `es-ES` |  |
| `es-MX` |  |
| `es-US` |  |
| `fa-AF` |  |
| `fa-IR` |  |
| `fr-CA` |  |
| `fr-FR` |  |
| `ga-IE` |  |
| `gd-GB` |  |
| `he-IL` |  |
| `hi-IN` |  |
| `ht-HT` |  |
| `id-ID` |  |
| `it-IT` |  |
| `ja-JP` |  |
| `jv-ID` |  |
| `km-KH` |  |
| `ko-KR` |  |
| `my-MM` |  |
| `ms-MY` |  |
| `nl-NL` |  |
| `pt-BR` |  |
| `pt-PT` |  |
| `ru-RU` |  |
| `ta-IN` |  |
| `te-IN` |  |
| `tr-TR` |  |
| `zh-CN` |  |
| `zh-TW` |  |
| `th-TH` |  |
| `en-ZA` |  |
| `en-NZ` |  |
| `vi-VN` |  |
| `sv-SE` |  |
| `ab-GE` |  |
| `ast-ES` |  |
| `az-AZ` |  |
| `ba-RU` |  |
| `be-BY` |  |
| `bg-BG` |  |
| `bn-IN` |  |
| `bs-BA` |  |
| `ca-ES` |  |
| `ckb-IQ` |  |
| `ckb-IR` |  |
| `cs-CZ` |  |
| `cy-WL` |  |
| `el-GR` |  |
| `et-EE` |  |
| `et-ET` |  |
| `eu-ES` |  |
| `fi-FI` |  |
| `gl-ES` |  |
| `gu-IN` |  |
| `ha-NG` |  |
| `hr-HR` |  |
| `hu-HU` |  |
| `hy-AM` |  |
| `is-IS` |  |
| `ka-GE` |  |
| `kab-DZ` |  |
| `kk-KZ` |  |
| `kn-IN` |  |
| `ky-KG` |  |
| `lg-IN` |  |
| `lt-LT` |  |
| `lv-LV` |  |
| `mhr-RU` |  |
| `mi-NZ` |  |
| `mk-MK` |  |
| `ml-IN` |  |
| `mn-MN` |  |
| `mr-IN` |  |
| `mt-MT` |  |
| `no-NO` |  |
| `ne-NP` |  |
| `or-IN` |  |
| `pa-IN` |  |
| `pl-PL` |  |
| `ps-AF` |  |
| `ro-RO` |  |
| `rw-RW` |  |
| `si-LK` |  |
| `sk-SK` |  |
| `sl-SI` |  |
| `so-SO` |  |
| `sq-AL` |  |
| `sr-RS` |  |
| `su-ID` |  |
| `sw-BI` |  |
| `sw-KE` |  |
| `sw-RW` |  |
| `sw-TZ` |  |
| `sw-UG` |  |
| `tl-PH` |  |
| `tt-RU` |  |
| `ug-CN` |  |
| `uk-UA` |  |
| `uz-UZ` |  |
| `wo-SN` |  |
| `zh-HK` |  |
| `zu-ZA` |  |

### LanguageCodeItem

- Kind: structure
- Provides information on the speech contained in a discreet utterance when multi-language identification is enabled in your request. This utterance represents a block of speech consisting of one language, preceded or followed by a block of speech in a different language.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | Provides the language code for each language identified in your media. |
| `DurationInSeconds` | float | no |  | Provides the total time, in seconds, each identified language is spoken in your media. |

### LanguageDetectionMode

- Kind: enum

| Value | Description |
|---|---|
| `IDENTIFY_LANGUAGE` |  |

### LanguageIdSettings

- Kind: structure
- If using automatic language identification in your request and you want to apply a custom language model, a custom vocabulary, or a custom vocabulary filter, include `LanguageIdSettings` with the relevant sub-parameters (`VocabularyName`, `LanguageModelName`, and `VocabularyFilterName`). Note that multi-language identification (`IdentifyMultipleLanguages`) doesn't support custom language models.<br>`LanguageIdSettings` supports two to five language codes. Each language code you include can have an associated custom language model, custom vocabulary, and custom vocabulary filter. The language codes that you specify must match the languages of the associated custom language models, custom vocabularies, and custom vocabulary filters.<br>It's recommended that you include `LanguageOptions` when using `LanguageIdSettings` to ensure that the correct language dialect is identified. For example, if you specify a custom vocabulary that is in `en-US` but Amazon Transcribe determines that the language spoken in your media is `en-AU`, your custom vocabulary is not applied to your transcription. If you include `LanguageOptions` and include `en-US` as the only English language dialect, your custom vocabulary is applied to your transcription.<br>If you want to include a custom language model with your request but do not want to use automatic language identification, use instead the  parameter with the `LanguageModelName` sub-parameter. If you want to include a custom vocabulary or a custom vocabulary filter (or both) with your request but do not want to use automatic language identification, use instead the  parameter with the `VocabularyName` or `VocabularyFilterName` (or both) sub-parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want to use when processing your transcription job. Custom vocabulary names are case sensitive.<br>The language of the specified custom vocabulary must match the language code that you specify in your transcription request. If the languages do not match, the custom vocabulary isn't applied. There are no errors or warnings associated with a language mismatch. |
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you want to use when processing your transcription job. Custom vocabulary filter names are case sensitive.<br>The language of the specified custom vocabulary filter must match the language code that you specify in your transcription request. If the languages do not match, the custom vocabulary filter isn't applied. There are no errors or warnings associated with a language mismatch.<br>Note that if you include `VocabularyFilterName` in your request, you must also include `VocabularyFilterMethod`. |
| `LanguageModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom language model you want to use when processing your transcription job. Note that custom language model names are case sensitive.<br>The language of the specified custom language model must match the language code that you specify in your transcription request. If the languages do not match, the custom language model isn't applied. There are no errors or warnings associated with a language mismatch. |

### LanguageModel

- Kind: structure
- Provides information about a custom language model, including:<br>- The base model name<br>- When the model was created<br>- The location of the files used to train the model<br>- When the model was last modified<br>- The name you chose for the model<br>- The model's language<br>- The model's processing state<br>- Any available upgrades for the base model

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your custom language model.<br>This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. |
| `CreateTime` | timestamp | no |  | The date and time the specified custom language model was created.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `LastModifiedTime` | timestamp | no |  | The date and time the specified custom language model was last modified.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `LanguageCode` | [CLMLanguageCode](shapes-1.md#clmlanguagecode) | no |  | The language code used to create your custom language model. Each custom language model must contain terms in only one language, and the language you select for your custom language model must match the language of your training and tuning data.<br>For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table. Note that US English (`en-US`) is the only language supported with Amazon Transcribe Medical. |
| `BaseModelName` | [BaseModelName](shapes-1.md#basemodelname) | no |  | The Amazon Transcribe standard language model, or base model, used to create your custom language model. |
| `ModelStatus` | [ModelStatus](shapes-1.md#modelstatus) | no |  | The status of the specified custom language model. When the status displays as `COMPLETED` the model is ready for use. |
| `UpgradeAvailability` | boolean | no |  | Shows if a more current base model is available for use with the specified custom language model.<br>If `false`, your custom language model is using the most up-to-date base model.<br>If `true`, there is a newer base model available than the one your language model is using.<br>Note that to update a base model, you must recreate the custom language model using the new base model. Base model upgrades for existing custom language models are not supported. |
| `FailureReason` | string | no |  | If `ModelStatus` is `FAILED`, `FailureReason` contains information about why the custom language model request failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |
| `InputDataConfig` | [InputDataConfig](shapes-1.md#inputdataconfig) | no |  | The Amazon S3 location of the input files used to train and tune your custom language model, in addition to the data access role ARN (Amazon Resource Name) that has permissions to access these data. |
| `EncryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | The encryption configuration used for your custom language model. |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- You've either sent too many requests or your input file is too long. Wait before retrying your request, or use a smaller file and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Media

- Kind: structure
- Describes the Amazon S3 location of the media file you want to use in your request.<br>For information on supported media formats, refer to the `MediaFormat` parameter or the [Media formats](https://docs.aws.amazon.com/transcribe/latest/dg/how-input.html#how-input-audio) section in the Amazon S3 Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MediaFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the media file you want to transcribe. For example:<br>- `s3://DOC-EXAMPLE-BUCKET/my-media-file.flac`<br>- `s3://DOC-EXAMPLE-BUCKET/media-files/my-media-file.flac`<br>Note that the Amazon S3 bucket that contains your input media must be located in the same Amazon Web Services Region where you're making your transcription request. |
| `RedactedMediaFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the media file you want to redact. For example:<br>- `s3://DOC-EXAMPLE-BUCKET/my-media-file.flac`<br>- `s3://DOC-EXAMPLE-BUCKET/media-files/my-media-file.flac`<br>Note that the Amazon S3 bucket that contains your input media must be located in the same Amazon Web Services Region where you're making your transcription request.<br>Important:<br>`RedactedMediaFileUri` produces a redacted audio file in addition to a redacted transcript. It is only supported for Call Analytics (`StartCallAnalyticsJob`) transcription requests. |

### MediaFormat

- Kind: enum

| Value | Description |
|---|---|
| `mp3` |  |
| `mp4` |  |
| `wav` |  |
| `flac` |  |
| `ogg` |  |
| `amr` |  |
| `webm` |  |
| `m4a` |  |

### MedicalContentIdentificationType

- Kind: enum

| Value | Description |
|---|---|
| `PHI` |  |

### MedicalScribeChannelDefinition

- Kind: structure
- Indicates which speaker is on which channel. The options are `CLINICIAN` and `PATIENT`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChannelId` | integer | yes | range 0..1; model default `0` | Specify the audio channel you want to define. |
| `ParticipantRole` | [MedicalScribeParticipantRole](shapes-1.md#medicalscribeparticipantrole) | yes |  | Specify the participant that you want to flag. The options are `CLINICIAN` and `PATIENT` |

### MedicalScribeContext

- Kind: structure
- The `MedicalScribeContext` object that contains contextual information used to generate customized clinical notes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatientContext` | [MedicalScribePatientContext](shapes-1.md#medicalscribepatientcontext) | no |  | Contains patient-specific information. |

### MedicalScribeJob

- Kind: structure
- Provides detailed information about a Medical Scribe job.<br>To view the status of the specified Medical Scribe job, check the `MedicalScribeJobStatus` field. If the status is `COMPLETED`, the job is finished and you can find the results at the locations specified in `MedicalScribeOutput`. If the status is `FAILED`, `FailureReason` provides details on why your Medical Scribe job failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalScribeJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Medical Scribe job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `MedicalScribeJobStatus` | [MedicalScribeJobStatus](shapes-1.md#medicalscribejobstatus) | no |  | Provides the status of the specified Medical Scribe job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `MedicalScribeOutput` If the status is `FAILED`, `FailureReason` provides details on why your Medical Scribe job failed. |
| `LanguageCode` | [MedicalScribeLanguageCode](shapes-1.md#medicalscribelanguagecode) | no |  | The language code used to create your Medical Scribe job. US English (`en-US`) is the only supported language for Medical Scribe jobs. |
| `Media` | [Media](shapes-1.md#media) | no |  |  |
| `MedicalScribeOutput` | [MedicalScribeOutput](shapes-1.md#medicalscribeoutput) | no |  | The location of the output of your Medical Scribe job. `ClinicalDocumentUri` holds the Amazon S3 URI for the Clinical Document and `TranscriptFileUri` holds the Amazon S3 URI for the Transcript. |
| `StartTime` | timestamp | no |  | The date and time your Medical Scribe job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a Medical Scribe job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CreationTime` | timestamp | no |  | The date and time the specified Medical Scribe job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a Medical Scribe job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified Medical Scribe job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a Medical Scribe job that finished processing at 12:32 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string | no |  | If `MedicalScribeJobStatus` is `FAILED`, `FailureReason` contains information about why the transcription job failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |
| `Settings` | [MedicalScribeSettings](shapes-1.md#medicalscribesettings) | no |  | Makes it possible to control how your Medical Scribe job is processed using a `MedicalScribeSettings` object. Specify `ChannelIdentification` if `ChannelDefinitions` are set. Enabled `ShowSpeakerLabels` if `ChannelIdentification` and `ChannelDefinitions` are not set. One and only one of `ChannelIdentification` and `ShowSpeakerLabels` must be set. If `ShowSpeakerLabels` is set, `MaxSpeakerLabels` must also be set. Use `Settings` to specify a vocabulary or vocabulary filter or both using `VocabularyName`, `VocabularyFilterName`. `VocabularyFilterMethod` must be specified if `VocabularyFilterName` is set. |
| `DataAccessRoleArn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov\|aws-iso-{0,1}[a-z]{0,1}):iam::[0-9]{0,63}:role/[A-Za-z0-9:_/+=,@.-]{0,1024}$` | The Amazon Resource Name (ARN) of an IAM role that has permissions to access the Amazon S3 bucket that contains your input files, write to the output bucket, and use your KMS key if supplied. If the role that you specify doesn’t have the appropriate permissions your request fails.<br>IAM role ARNs have the format `arn:partition:iam::account:role/role-name-with-path`. For example: `arn:aws:iam::111122223333:role/Admin`.<br>For more information, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns). |
| `ChannelDefinitions` | list<[MedicalScribeChannelDefinition](shapes-1.md#medicalscribechanneldefinition)> | no | length 2..2 | Makes it possible to specify which speaker is on which channel. For example, if the clinician is the first participant to speak, you would set `ChannelId` of the first `ChannelDefinition` in the list to `0` (to indicate the first channel) and `ParticipantRole` to `CLINICIAN` (to indicate that it's the clinician speaking). Then you would set the `ChannelId` of the second `ChannelDefinition` in the list to `1` (to indicate the second channel) and `ParticipantRole` to `PATIENT` (to indicate that it's the patient speaking). |
| `MedicalScribeContextProvided` | boolean | no |  | Indicates whether the `MedicalScribeContext` object was provided when the Medical Scribe job was started. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | Adds one or more custom tags, each in the form of a key:value pair, to the Medical Scribe job.<br>To learn more about using tags with Amazon Transcribe, refer to [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html). |

### MedicalScribeJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### MedicalScribeJobSummary

- Kind: structure
- Provides detailed information about a specific Medical Scribe job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalScribeJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the Medical Scribe job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `CreationTime` | timestamp | no |  | The date and time the specified Medical Scribe job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a Medical Scribe job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `StartTime` | timestamp | no |  | The date and time your Medical Scribe job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a Medical Scribe job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified Medical Scribe job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a Medical Scribe job that finished processing at 12:32 PM UTC-7 on May 4, 2022. |
| `LanguageCode` | [MedicalScribeLanguageCode](shapes-1.md#medicalscribelanguagecode) | no |  | The language code used to create your Medical Scribe job. US English (`en-US`) is the only supported language for Medical Scribe jobs. |
| `MedicalScribeJobStatus` | [MedicalScribeJobStatus](shapes-1.md#medicalscribejobstatus) | no |  | Provides the status of the specified Medical Scribe job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `MedicalScribeOutput` If the status is `FAILED`, `FailureReason` provides details on why your Medical Scribe job failed. |
| `FailureReason` | string | no |  | If `MedicalScribeJobStatus` is `FAILED`, `FailureReason` contains information about why the transcription job failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |

### MedicalScribeLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en-US` |  |

### MedicalScribeNoteTemplate

- Kind: enum

| Value | Description |
|---|---|
| `HISTORY_AND_PHYSICAL` |  |
| `GIRPP` |  |
| `BIRP` |  |
| `SIRP` |  |
| `DAP` |  |
| `BEHAVIORAL_SOAP` |  |
| `PHYSICAL_SOAP` |  |

### MedicalScribeOutput

- Kind: structure
- The location of the output of your Medical Scribe job. `ClinicalDocumentUri` holds the Amazon S3 URI for the Clinical Document and `TranscriptFileUri` holds the Amazon S3 URI for the Transcript.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptFileUri` | string | yes | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | Holds the Amazon S3 URI for the Transcript. |
| `ClinicalDocumentUri` | string | yes | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | Holds the Amazon S3 URI for the Clinical Document. |

### MedicalScribeParticipantRole

- Kind: enum

| Value | Description |
|---|---|
| `PATIENT` |  |
| `CLINICIAN` |  |

### MedicalScribePatientContext

- Kind: structure
- Contains patient-specific information used to customize the clinical note generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Pronouns` | [Pronouns](shapes-1.md#pronouns) | no | sensitive | The patient's preferred pronouns that the user wants to provide as a context for clinical note generation. |

### MedicalScribeSettings

- Kind: structure
- Makes it possible to control how your Medical Scribe job is processed using a `MedicalScribeSettings` object. Specify `ChannelIdentification` if `ChannelDefinitions` are set. Enabled `ShowSpeakerLabels` if `ChannelIdentification` and `ChannelDefinitions` are not set. One and only one of `ChannelIdentification` and `ShowSpeakerLabels` must be set. If `ShowSpeakerLabels` is set, `MaxSpeakerLabels` must also be set. Use `Settings` to specify a vocabulary or vocabulary filter or both using `VocabularyName`, `VocabularyFilterName`. `VocabularyFilterMethod` must be specified if `VocabularyFilterName` is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShowSpeakerLabels` | boolean | no |  | Enables speaker partitioning (diarization) in your Medical Scribe output. Speaker partitioning labels the speech from individual speakers in your media file.<br>If you enable `ShowSpeakerLabels` in your request, you must also include `MaxSpeakerLabels`.<br>For more information, see [Partitioning speakers (diarization)](https://docs.aws.amazon.com/transcribe/latest/dg/diarization.html). |
| `MaxSpeakerLabels` | integer | no | range 2..30 | Specify the maximum number of speakers you want to partition in your media.<br>Note that if your media contains more speakers than the specified number, multiple speakers are treated as a single speaker.<br>If you specify the `MaxSpeakerLabels` field, you must set the `ShowSpeakerLabels` field to true. |
| `ChannelIdentification` | boolean | no |  | Enables channel identification in multi-channel audio.<br>Channel identification transcribes the audio on each channel independently, then appends the output for each channel into one transcript.<br>For more information, see [Transcribing multi-channel audio](https://docs.aws.amazon.com/transcribe/latest/dg/channel-id.html). |
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want to include in your Medical Scribe request. Custom vocabulary names are case sensitive. |
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you want to include in your Medical Scribe request. Custom vocabulary filter names are case sensitive.<br>Note that if you include `VocabularyFilterName` in your request, you must also include `VocabularyFilterMethod`. |
| `VocabularyFilterMethod` | [VocabularyFilterMethod](shapes-1.md#vocabularyfiltermethod) | no |  | Specify how you want your custom vocabulary filter applied to your transcript.<br>To replace words with `***`, choose `mask`.<br>To delete words, choose `remove`.<br>To flag words without changing them, choose `tag`. |
| `ClinicalNoteGenerationSettings` | [ClinicalNoteGenerationSettings](shapes-1.md#clinicalnotegenerationsettings) | no |  | Specify settings for the clinical note generation. |

### MedicalTranscript

- Kind: structure
- Provides you with the Amazon S3 URI you can use to access your transcript.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of your transcript. You can use this URI to access or download your transcript.<br>Note that this is the Amazon S3 location you specified in your request using the `OutputBucketName` parameter. |

### MedicalTranscriptionJob

- Kind: structure
- Provides detailed information about a medical transcription job.<br>To view the status of the specified medical transcription job, check the `TranscriptionJobStatus` field. If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalTranscriptionJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the medical transcription job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `TranscriptionJobStatus` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) | no |  | Provides the status of the specified medical transcription job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to create your medical transcription job. US English (`en-US`) is the only supported language for medical transcriptions. |
| `MediaSampleRateHertz` | integer | no | range 16000..48000 | The sample rate, in hertz, of the audio track in your input media file. |
| `MediaFormat` | [MediaFormat](shapes-1.md#mediaformat) | no |  | The format of the input media file. |
| `Media` | [Media](shapes-1.md#media) | no |  |  |
| `Transcript` | [MedicalTranscript](shapes-1.md#medicaltranscript) | no |  | Provides you with the Amazon S3 URI you can use to access your transcript. |
| `StartTime` | timestamp | no |  | The date and time the specified medical transcription job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CreationTime` | timestamp | no |  | The date and time the specified medical transcription job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified medical transcription job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:33:13.922000-07:00` represents a transcription job that started processing at 12:33 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string | no |  | If `TranscriptionJobStatus` is `FAILED`, `FailureReason` contains information about why the transcription job request failed.<br>The `FailureReason` field contains one of the following values:<br>- `Unsupported media format`.<br>The media format specified in `MediaFormat` isn't valid. Refer to refer to the `MediaFormat` parameter for a list of supported formats.<br>- `The media format provided does not match the detected media format`.<br>The media format specified in `MediaFormat` doesn't match the format of the input file. Check the media format of your media file and correct the specified value.<br>- `Invalid sample rate for audio file`.<br>The sample rate specified in `MediaSampleRateHertz` isn't valid. The sample rate must be between 16,000 and 48,000 hertz.<br>- `The sample rate provided does not match the detected sample rate`.<br>The sample rate specified in `MediaSampleRateHertz` doesn't match the sample rate detected in your input media file. Check the sample rate of your media file and correct the specified value.<br>- `Invalid file size: file size too large`.<br>The size of your media file is larger than what Amazon Transcribe can process. For more information, refer to [Service quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe).<br>- `Invalid number of channels: number of channels too large`.<br>Your audio contains more channels than Amazon Transcribe is able to process. For more information, refer to [Service quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe). |
| `Settings` | [MedicalTranscriptionSetting](shapes-1.md#medicaltranscriptionsetting) | no |  | Provides information on any additional settings that were included in your request. Additional settings include channel identification, alternative transcriptions, speaker partitioning, custom vocabularies, and custom vocabulary filters. |
| `ContentIdentificationType` | [MedicalContentIdentificationType](shapes-1.md#medicalcontentidentificationtype) | no |  | Indicates whether content identification was enabled for your transcription request. |
| `Specialty` | [Specialty](shapes-1.md#specialty) | no |  | Describes the medical specialty represented in your media. |
| `Type` | [Type](shapes-1.md#type) | no |  | Indicates whether the input media is a dictation or a conversation, as specified in the `StartMedicalTranscriptionJob` request. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | The tags, each in the form of a key:value pair, assigned to the specified medical transcription job. |

### MedicalTranscriptionJobSummary

- Kind: structure
- Provides detailed information about a specific medical transcription job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MedicalTranscriptionJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the medical transcription job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `CreationTime` | timestamp | no |  | The date and time the specified medical transcription job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `StartTime` | timestamp | no |  | The date and time your medical transcription job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified medical transcription job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:33:13.922000-07:00` represents a transcription job that started processing at 12:33 PM UTC-7 on May 4, 2022. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to create your medical transcription. US English (`en-US`) is the only supported language for medical transcriptions. |
| `TranscriptionJobStatus` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) | no |  | Provides the status of your medical transcription job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed. |
| `FailureReason` | string | no |  | If `TranscriptionJobStatus` is `FAILED`, `FailureReason` contains information about why the transcription job failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |
| `OutputLocationType` | [OutputLocationType](shapes-1.md#outputlocationtype) | no |  | Indicates where the specified medical transcription output is stored.<br>If the value is `CUSTOMER_BUCKET`, the location is the Amazon S3 bucket you specified using the `OutputBucketName` parameter in your request. If you also included `OutputKey` in your request, your output is located in the path you specified in your request.<br>If the value is `SERVICE_BUCKET`, the location is a service-managed Amazon S3 bucket. To access a transcript stored in a service-managed bucket, use the URI shown in the `TranscriptFileUri` field. |
| `Specialty` | [Specialty](shapes-1.md#specialty) | no |  | Provides the medical specialty represented in your media. |
| `ContentIdentificationType` | [MedicalContentIdentificationType](shapes-1.md#medicalcontentidentificationtype) | no |  | Labels all personal health information (PHI) identified in your transcript. For more information, see [Identifying personal health information (PHI) in a transcription](https://docs.aws.amazon.com/transcribe/latest/dg/phi-id.html). |
| `Type` | [Type](shapes-1.md#type) | no |  | Indicates whether the input media is a dictation or a conversation, as specified in the `StartMedicalTranscriptionJob` request. |

### MedicalTranscriptionSetting

- Kind: structure
- Allows additional optional settings in your request, including channel identification, alternative transcriptions, and speaker partitioning. You can use that to apply custom vocabularies to your medical transcription job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ShowSpeakerLabels` | boolean | no |  | Enables speaker partitioning (diarization) in your transcription output. Speaker partitioning labels the speech from individual speakers in your media file.<br>If you enable `ShowSpeakerLabels` in your request, you must also include `MaxSpeakerLabels`.<br>For more information, see [Partitioning speakers (diarization)](https://docs.aws.amazon.com/transcribe/latest/dg/diarization.html). |
| `MaxSpeakerLabels` | integer | no | range 2..30 | Specify the maximum number of speakers you want to partition in your media.<br>Note that if your media contains more speakers than the specified number, multiple speakers are treated as a single speaker.<br>If you specify the `MaxSpeakerLabels` field, you must set the `ShowSpeakerLabels` field to true. |
| `ChannelIdentification` | boolean | no |  | Enables channel identification in multi-channel audio.<br>Channel identification transcribes the audio on each channel independently, then appends the output for each channel into one transcript.<br>If you have multi-channel audio and do not enable channel identification, your audio is transcribed in a continuous manner and your transcript does not separate the speech by channel.<br>For more information, see [Transcribing multi-channel audio](https://docs.aws.amazon.com/transcribe/latest/dg/channel-id.html). |
| `ShowAlternatives` | boolean | no |  | To include alternative transcriptions within your transcription output, include `ShowAlternatives` in your transcription request.<br>If you include `ShowAlternatives`, you must also include `MaxAlternatives`, which is the maximum number of alternative transcriptions you want Amazon Transcribe Medical to generate.<br>For more information, see [Alternative transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/how-alternatives.html). |
| `MaxAlternatives` | integer | no | range 2..10 | Indicate the maximum number of alternative transcriptions you want Amazon Transcribe Medical to include in your transcript.<br>If you select a number greater than the number of alternative transcriptions generated by Amazon Transcribe Medical, only the actual number of alternative transcriptions are included.<br>If you include `MaxAlternatives` in your request, you must also include `ShowAlternatives` with a value of `true`.<br>For more information, see [Alternative transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/how-alternatives.html). |
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want to use when processing your medical transcription job. Custom vocabulary names are case sensitive.<br>The language of the specified custom vocabulary must match the language code that you specify in your transcription request. If the languages do not match, the custom vocabulary isn't applied. There are no errors or warnings associated with a language mismatch. US English (`en-US`) is the only valid language for Amazon Transcribe Medical. |

### ModelSettings

- Kind: structure
- Provides the name of the custom language model that was included in the specified transcription job.<br>Only use `ModelSettings` with the `LanguageModelName` sub-parameter if you're not using automatic language identification (). If using `LanguageIdSettings` in your request, this parameter contains a `LanguageModelName` sub-parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageModelName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom language model you want to use when processing your transcription job. Note that custom language model names are case sensitive.<br>The language of the specified custom language model must match the language code that you specify in your transcription request. If the languages do not match, the custom language model isn't applied. There are no errors or warnings associated with a language mismatch. |

### ModelStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### NonTalkTimeFilter

- Kind: structure
- Flag the presence or absence of periods of silence in your Call Analytics transcription output.<br>Rules using `NonTalkTimeFilter` are designed to match:<br>- The presence of silence at specified periods throughout the call<br>- The presence of speech at specified periods throughout the call<br>See [Rule criteria for post-call categories](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-batch.html#tca-rules-batch) for usage examples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Threshold` | long | no | range 0..14400000 | Specify the duration, in milliseconds, of the period of silence that you want to flag. For example, you can flag a silent period that lasts 30,000 milliseconds. |
| `AbsoluteTimeRange` | [AbsoluteTimeRange](shapes-1.md#absolutetimerange) | no |  | Makes it possible to specify a time range (in milliseconds) in your audio, during which you want to search for a period of silence. See for more detail. |
| `RelativeTimeRange` | [RelativeTimeRange](shapes-1.md#relativetimerange) | no |  | Makes it possible to specify a time range (in percentage) in your media file, during which you want to search for a period of silence. See for more detail. |
| `Negate` | boolean | no |  | Set to `TRUE` to flag periods of speech. Set to `FALSE` to flag periods of silence |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find the requested resource. Check that the specified name is correct and try your request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OutputLocationType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER_BUCKET` |  |
| `SERVICE_BUCKET` |  |

### ParticipantRole

- Kind: enum

| Value | Description |
|---|---|
| `AGENT` |  |
| `CUSTOMER` |  |

### PiiEntityType

- Kind: enum

| Value | Description |
|---|---|
| `BANK_ACCOUNT_NUMBER` |  |
| `BANK_ROUTING` |  |
| `CREDIT_DEBIT_NUMBER` |  |
| `CREDIT_DEBIT_CVV` |  |
| `CREDIT_DEBIT_EXPIRY` |  |
| `PIN` |  |
| `EMAIL` |  |
| `ADDRESS` |  |
| `NAME` |  |
| `PHONE` |  |
| `SSN` |  |
| `DATE_TIME` |  |
| `PASSPORT_NUMBER` |  |
| `DRIVER_ID` |  |
| `URL` |  |
| `AGE` |  |
| `USERNAME` |  |
| `PASSWORD` |  |
| `AWS_ACCESS_KEY` |  |
| `AWS_SECRET_KEY` |  |
| `IP_ADDRESS` |  |
| `MAC_ADDRESS` |  |
| `LICENSE_PLATE` |  |
| `VEHICLE_IDENTIFICATION_NUMBER` |  |
| `US_INDIVIDUAL_TAX_IDENTIFICATION_NUMBER` |  |
| `CA_HEALTH_NUMBER` |  |
| `CA_SOCIAL_INSURANCE_NUMBER` |  |
| `INTERNATIONAL_BANK_ACCOUNT_NUMBER` |  |
| `SWIFT_CODE` |  |
| `ALL` |  |

### Pronouns

- Kind: enum

| Value | Description |
|---|---|
| `HE_HIM` |  |
| `SHE_HER` |  |
| `THEY_THEM` |  |

### RedactionOutput

- Kind: enum

| Value | Description |
|---|---|
| `redacted` |  |
| `redacted_and_unredacted` |  |

### RedactionType

- Kind: enum

| Value | Description |
|---|---|
| `PII` |  |

### RelativeTimeRange

- Kind: structure
- A time range, in percentage, between two points in your media file.<br>You can use `StartPercentage` and `EndPercentage` to search a custom segment. For example, setting `StartPercentage` to 10 and `EndPercentage` to 50 only searches for your specified criteria in the audio contained between the 10 percent mark and the 50 percent mark of your media file.<br>You can use also `First` to search from the start of the media file until the time that you specify. Or use `Last` to search from the time that you specify until the end of the media file. For example, setting `First` to 10 only searches for your specified criteria in the audio contained in the first 10 percent of the media file.<br>If you prefer to use milliseconds instead of percentage, see .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartPercentage` | integer | no | range 0..100 | The time, in percentage, when Amazon Transcribe starts searching for the specified criteria in your media file. If you include `StartPercentage` in your request, you must also include `EndPercentage`. |
| `EndPercentage` | integer | no | range 0..100 | The time, in percentage, when Amazon Transcribe stops searching for the specified criteria in your media file. If you include `EndPercentage` in your request, you must also include `StartPercentage`. |
| `First` | integer | no | range 0..100 | The time, in percentage, from the start of your media file until the specified value. Amazon Transcribe searches for your specified criteria in this time segment. |
| `Last` | integer | no | range 0..100 | The time, in percentage, from the specified value until the end of your media file. Amazon Transcribe searches for your specified criteria in this time segment. |

### Rule

- Kind: union
- A rule is a set of criteria that you can specify to flag an attribute in your Call Analytics output. Rules define a Call Analytics category.<br>Rules can include these parameters: , , , and .<br>To learn more about Call Analytics rules and categories, see [Creating categories for post-call transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-batch.html) and [Creating categories for real-time transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-stream.html).<br>To learn more about Call Analytics, see [Analyzing call center audio with Call Analytics](https://docs.aws.amazon.com/transcribe/latest/dg/call-analytics.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NonTalkTimeFilter` | [NonTalkTimeFilter](shapes-1.md#nontalktimefilter) | no |  | Flag the presence or absence of periods of silence in your Call Analytics transcription output. Refer to for more detail. |
| `InterruptionFilter` | [InterruptionFilter](shapes-1.md#interruptionfilter) | no |  | Flag the presence or absence of interruptions in your Call Analytics transcription output. Refer to for more detail. |
| `TranscriptFilter` | [TranscriptFilter](shapes-1.md#transcriptfilter) | no |  | Flag the presence or absence of specific words or phrases in your Call Analytics transcription output. Refer to for more detail. |
| `SentimentFilter` | [SentimentFilter](shapes-1.md#sentimentfilter) | no |  | Flag the presence or absence of specific sentiments in your Call Analytics transcription output. Refer to for more detail. |

### SentimentFilter

- Kind: structure
- Flag the presence or absence of specific sentiments detected in your Call Analytics transcription output.<br>Rules using `SentimentFilter` are designed to match:<br>- The presence or absence of a positive sentiment felt by the customer, agent, or both at specified points in the call<br>- The presence or absence of a negative sentiment felt by the customer, agent, or both at specified points in the call<br>- The presence or absence of a neutral sentiment felt by the customer, agent, or both at specified points in the call<br>- The presence or absence of a mixed sentiment felt by the customer, the agent, or both at specified points in the call<br>See [Rule criteria for post-call categories](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-batch.html#tca-rules-batch) for usage examples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Sentiments` | list<[SentimentValue](shapes-1.md#sentimentvalue)> | yes | length 1..1 | Specify the sentiments that you want to flag. |
| `AbsoluteTimeRange` | [AbsoluteTimeRange](shapes-1.md#absolutetimerange) | no |  | Makes it possible to specify a time range (in milliseconds) in your audio, during which you want to search for the specified sentiments. See for more detail. |
| `RelativeTimeRange` | [RelativeTimeRange](shapes-1.md#relativetimerange) | no |  | Makes it possible to specify a time range (in percentage) in your media file, during which you want to search for the specified sentiments. See for more detail. |
| `ParticipantRole` | [ParticipantRole](shapes-1.md#participantrole) | no |  | Specify the participant that you want to flag. Omitting this parameter is equivalent to specifying both participants. |
| `Negate` | boolean | no |  | Set to `TRUE` to flag the sentiments that you didn't include in your request. Set to `FALSE` to flag the sentiments that you specified in your request. |

### SentimentValue

- Kind: enum

| Value | Description |
|---|---|
| `POSITIVE` |  |
| `NEGATIVE` |  |
| `NEUTRAL` |  |
| `MIXED` |  |

### Settings

- Kind: structure
- Allows additional optional settings in your request, including channel identification, alternative transcriptions, and speaker partitioning. You can use that to apply custom vocabularies to your transcription job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary you want to use in your transcription job request. This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. |
| `ShowSpeakerLabels` | boolean | no |  | Enables speaker partitioning (diarization) in your transcription output. Speaker partitioning labels the speech from individual speakers in your media file.<br>If you enable `ShowSpeakerLabels` in your request, you must also include `MaxSpeakerLabels`.<br>For more information, see [Partitioning speakers (diarization)](https://docs.aws.amazon.com/transcribe/latest/dg/diarization.html). |
| `MaxSpeakerLabels` | integer | no | range 2..30 | Specify the maximum number of speakers you want to partition in your media.<br>Note that if your media contains more speakers than the specified number, multiple speakers are treated as a single speaker.<br>If you specify the `MaxSpeakerLabels` field, you must set the `ShowSpeakerLabels` field to true. |
| `ChannelIdentification` | boolean | no |  | Enables channel identification in multi-channel audio.<br>Channel identification transcribes the audio on each channel independently, then appends the output for each channel into one transcript.<br>For more information, see [Transcribing multi-channel audio](https://docs.aws.amazon.com/transcribe/latest/dg/channel-id.html). |
| `ShowAlternatives` | boolean | no |  | To include alternative transcriptions within your transcription output, include `ShowAlternatives` in your transcription request.<br>If you have multi-channel audio and do not enable channel identification, your audio is transcribed in a continuous manner and your transcript does not separate the speech by channel.<br>If you include `ShowAlternatives`, you must also include `MaxAlternatives`, which is the maximum number of alternative transcriptions you want Amazon Transcribe to generate.<br>For more information, see [Alternative transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/how-alternatives.html). |
| `MaxAlternatives` | integer | no | range 2..10 | Indicate the maximum number of alternative transcriptions you want Amazon Transcribe to include in your transcript.<br>If you select a number greater than the number of alternative transcriptions generated by Amazon Transcribe, only the actual number of alternative transcriptions are included.<br>If you include `MaxAlternatives` in your request, you must also include `ShowAlternatives` with a value of `true`.<br>For more information, see [Alternative transcriptions](https://docs.aws.amazon.com/transcribe/latest/dg/how-alternatives.html). |
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the custom vocabulary filter you want to use in your transcription job request. This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account.<br>Note that if you include `VocabularyFilterName` in your request, you must also include `VocabularyFilterMethod`. |
| `VocabularyFilterMethod` | [VocabularyFilterMethod](shapes-1.md#vocabularyfiltermethod) | no |  | Specify how you want your custom vocabulary filter applied to your transcript.<br>To replace words with `***`, choose `mask`.<br>To delete words, choose `remove`.<br>To flag words without changing them, choose `tag`. |

### Specialty

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARYCARE` |  |

### SubtitleFormat

- Kind: enum

| Value | Description |
|---|---|
| `vtt` |  |
| `srt` |  |

### Subtitles

- Kind: structure
- Generate subtitles for your media file with your transcription request.<br>You can choose a start index of 0 or 1, and you can specify either WebVTT or SubRip (or both) as your output format.<br>Note that your subtitle files are placed in the same location as your transcription output.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Formats` | list<[SubtitleFormat](shapes-1.md#subtitleformat)> | no |  | Specify the output format for your subtitle file; if you select both WebVTT (`vtt`) and SubRip (`srt`) formats, two output files are generated. |
| `OutputStartIndex` | integer | no | range 0..1 | Specify the starting value that is assigned to the first subtitle segment.<br>The default start index for Amazon Transcribe is `0`, which differs from the more widely used standard of `1`. If you're uncertain which value to use, we recommend choosing `1`, as this may improve compatibility with other services. |

### SubtitlesOutput

- Kind: structure
- Provides information about your subtitle file, including format, start index, and Amazon S3 location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Formats` | list<[SubtitleFormat](shapes-1.md#subtitleformat)> | no |  | Provides the format of your subtitle files. If your request included both WebVTT (`vtt`) and SubRip (`srt`) formats, both formats are shown. |
| `SubtitleFileUris` | list<string> | no |  | The Amazon S3 location of your transcript. You can use this URI to access or download your subtitle file. Your subtitle file is stored in the same location as your transcript. If you specified both WebVTT and SubRip subtitle formats, two URIs are provided.<br>If you included `OutputBucketName` in your transcription job request, this is the URI of that bucket. If you also included `OutputKey` in your request, your output is located in the path you specified in your request.<br>If you didn't include `OutputBucketName` in your transcription job request, your subtitle file is stored in a service-managed bucket, and `TranscriptFileUri` provides you with a temporary URI you can use for secure access to your subtitle file.<br>Note:<br>Temporary URIs for service-managed Amazon S3 buckets are only valid for 15 minutes. If you get an `AccesDenied` error, you can get a new temporary URI by running a `GetTranscriptionJob` or `ListTranscriptionJob` request. |
| `OutputStartIndex` | integer | no | range 0..1 | Provides the start index value for your subtitle files. If you did not specify a value in your request, the default value of `0` is used. |

### Summarization

- Kind: structure
- Contains `GenerateAbstractiveSummary`, which is a required parameter if you want to enable Generative call summarization in your Call Analytics request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GenerateAbstractiveSummary` | boolean | yes |  | Enables Generative call summarization in your Call Analytics request<br>Generative call summarization provides a summary of the transcript including important components discussed in the conversation.<br>For more information, see [Enabling generative call summarization](https://docs.aws.amazon.com/transcribe/latest/dg/tca-enable-summarization.html). |

### SyncItem

- Kind: structure
- A word or punctuation mark in your transcript. Labels such as `SpeakerLabel` and `ChannelLabel` are present only if you enabled the related feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | integer | no |  | The position of this item in the transcript, starting at 0. |
| `Content` | string | no |  | The word or punctuation mark. In `RedactedResults`, Amazon Transcribe replaces redacted words with `[PII]`. |
| `StartTime` | double | no |  | The time, in seconds from the start of your audio, when this item starts. |
| `EndTime` | double | no |  | The time, in seconds from the start of your audio, when this item ends. |
| `LanguageCode` | [SyncLanguageCode](shapes-1.md#synclanguagecode) | no |  | The language of this item, as a locale (for example, `en-US`). |
| `ChannelLabel` | string | no |  | The audio channel this item came from (`ch_0` or `ch_1`). Present if you enabled `ChannelIdentification`.<br>Item start and end times are measured from the start of the audio, separately for each channel. |
| `SpeakerLabel` | string | no |  | The speaker of this item (for example, `spk_0`). Present if you enabled `ShowSpeakerLabels`. |
| `VocabularyFilterMatch` | boolean | no |  | Indicates whether this item matched a word in your custom vocabulary filter. Present if you included `VocabularyFilterSettings`. |
| `Redactions` | list<[SyncRedaction](shapes-1.md#syncredaction)> | no |  | The types of personally identifiable information (PII) that Amazon Transcribe redacted from this item. Present only on redacted items in `RedactedResults`. |

### SyncLanguage

- Kind: enum

| Value | Description |
|---|---|
| `en` |  |
| `es` |  |
| `fr` |  |
| `it` |  |
| `de` |  |
| `ja` |  |
| `pt` |  |
| `ko` |  |
| `zh-CN` |  |
| `zh-TW` |  |
| `zh-HK` |  |

### SyncLanguageCode

- Kind: enum

| Value | Description |
|---|---|
| `en-US` |  |
| `en-AB` |  |
| `en-AU` |  |
| `en-GB` |  |
| `en-IE` |  |
| `en-IN` |  |
| `en-WL` |  |
| `en-ZA` |  |
| `en-NZ` |  |
| `es-US` |  |
| `es-ES` |  |
| `es-MX` |  |
| `fr-FR` |  |
| `fr-CA` |  |
| `it-IT` |  |
| `de-DE` |  |
| `de-CH` |  |
| `ja-JP` |  |
| `pt-BR` |  |
| `pt-PT` |  |
| `zh-CN` |  |
| `zh-TW` |  |
| `zh-HK` |  |
| `ko-KR` |  |

### SyncLanguageCodeItem

- Kind: structure
- A language identified in your audio, and how long it's spoken.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | [SyncLanguageCode](shapes-1.md#synclanguagecode) | no |  | The identified language, as a locale (for example, `en-US`). |
| `DurationInSeconds` | float | no |  | The total time, in seconds, the identified language is spoken in your audio. |

### SyncMedia

- Kind: union
- The audio to transcribe. Specify exactly one of `MediaBytes` or `MediaFileUri`.<br>Audio sent in the request (`MediaBytes`) can be up to 25 MB. Audio in Amazon S3 (`MediaFileUri`) can be up to 500 MB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MediaBytes` | blob | no | length 1..26214400 | Your audio file, provided inline in the request. The maximum size is 25 MB (26,214,400 bytes) of audio, measured before base64 encoding.<br>If you use an Amazon Web Services SDK, the SDK base64-encodes the bytes for you. If you call the API directly, base64-encode the bytes yourself. |
| `MediaFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of the media file you want to transcribe. For example:<br>- `s3://amzn-s3-demo-bucket/my-media-file.flac`<br>- `s3://amzn-s3-demo-bucket/media-files/my-media-file.flac`<br>The maximum file size is 500 MB. You must have read permission for the file.<br>The Amazon S3 bucket that contains your input media must be located in the same Amazon Web Services Region where you're making your transcription request. |

### SyncOutputConfiguration

- Kind: structure
- The Amazon S3 location where your transcript is written.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputMediaFileUri` | string | yes | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location where you want your transcript written. For example:<br>- `s3://amzn-s3-demo-bucket/my-transcript.json`<br>- `s3://amzn-s3-demo-bucket/transcripts/`<br>If the location ends with an object key, Amazon Transcribe writes the transcript to that key. If it is a bucket or ends with a forward slash (`/`), it's treated as a prefix, and Amazon Transcribe writes the transcript under it to a file named with the request ID of your call and a `.json` extension.<br>If you use `ContentRedaction`, Amazon Transcribe writes the redacted transcript to the same location and adds `redacted-` before the file name (for example, `redacted-my-transcript.json`). With `redacted_and_unredacted`, Amazon Transcribe writes both files.<br>If an object already exists at that key, Amazon Transcribe overwrites it.<br>In a response, this is the location where Amazon Transcribe wrote your transcript. If you requested `redacted_and_unredacted` output, this is the location of the unredacted transcript. |

### SyncRedaction

- Kind: structure
- A type of personally identifiable information (PII) redacted from an item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [PiiEntityType](shapes-1.md#piientitytype) | no |  | The type of PII that was redacted, for example `NAME` or `SSN`. |

### Tag

- Kind: structure
- Adds metadata, in the form of a key:value pair, to the specified resource.<br>For example, you could add the tag `Department:Sales` to a resource to indicate that it pertains to your organization's sales department. You can also use tags for tag-based access control.<br>To learn more about tagging, see [Tagging resources](https://docs.aws.amazon.com/transcribe/latest/dg/tagging.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The first part of a key:value pair that forms a tag associated with a given resource. For example, in the tag `Department:Sales`, the key is 'Department'. |
| `Value` | string | yes | length 0..256 | The second part of a key:value pair that forms a tag associated with a given resource. For example, in the tag `Department:Sales`, the value is 'Sales'.<br>Note that you can set the value of a tag to an empty string, but you can't set the value of a tag to null. Omitting the tag value is the same as using an empty string. |

### ToxicityCategory

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |

### ToxicityDetectionSettings

- Kind: structure
- Contains `ToxicityCategories`, which is a required parameter if you want to enable toxicity detection (`ToxicityDetection`) in your transcription request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ToxicityCategories` | list<[ToxicityCategory](shapes-1.md#toxicitycategory)> | yes | length 1..1 | If you include `ToxicityDetection` in your transcription request, you must also include `ToxicityCategories`. The only accepted value for this parameter is `ALL`. |

### TranscribeAudioMetadata

- Kind: structure
- Information about your audio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LanguageCode` | [SyncLanguageCode](shapes-1.md#synclanguagecode) | no |  | The language of your transcript, as a locale (for example, `en-US`). Present if you used `LanguageDetectionMode`. |
| `LanguageCodes` | list<[SyncLanguageCodeItem](shapes-1.md#synclanguagecodeitem)> | no |  | The language identified in your audio, and how long it's spoken. Present if you used `LanguageDetectionMode`. |
| `MediaFormat` | [MediaFormat](shapes-1.md#mediaformat) | no |  | The format of your audio, as detected by Amazon Transcribe. |
| `MediaSampleRateHertz` | integer | no | range 8000..48000 | The sample rate of your audio, in hertz, as detected by Amazon Transcribe. |
| `SpeakersCount` | integer | no |  | The number of speakers identified in your audio. Present if you enabled `ShowSpeakerLabels`. |
| `NumberOfChannels` | integer | no |  | The number of audio channels in your media. Present if you enabled `ChannelIdentification`. |

### TranscribeAudioResults

- Kind: structure
- A transcript of your audio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transcript` | string | no |  | The full text of your transcript.<br>If you enabled `ChannelIdentification`, the text of channel `ch_0` is followed by the text of channel `ch_1`. |
| `Items` | list<[SyncItem](shapes-1.md#syncitem)> | no |  | The words and punctuation in your transcript, with timing and any labels you requested. |

### Transcript

- Kind: structure
- Provides you with the Amazon S3 URI you can use to access your transcript.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of your transcript. You can use this URI to access or download your transcript.<br>If you included `OutputBucketName` in your transcription job request, this is the URI of that bucket. If you also included `OutputKey` in your request, your output is located in the path you specified in your request.<br>If you didn't include `OutputBucketName` in your transcription job request, your transcript is stored in a service-managed bucket, and `TranscriptFileUri` provides you with a temporary URI you can use for secure access to your transcript.<br>Note:<br>Temporary URIs for service-managed Amazon S3 buckets are only valid for 15 minutes. If you get an `AccesDenied` error, you can get a new temporary URI by running a `GetTranscriptionJob` or `ListTranscriptionJob` request. |
| `RedactedTranscriptFileUri` | string | no | length 1..2000; pattern `^(s3://\|http(s*)://).+$` | The Amazon S3 location of your redacted transcript. You can use this URI to access or download your transcript.<br>If you included `OutputBucketName` in your transcription job request, this is the URI of that bucket. If you also included `OutputKey` in your request, your output is located in the path you specified in your request.<br>If you didn't include `OutputBucketName` in your transcription job request, your transcript is stored in a service-managed bucket, and `RedactedTranscriptFileUri` provides you with a temporary URI you can use for secure access to your transcript.<br>Note:<br>Temporary URIs for service-managed Amazon S3 buckets are only valid for 15 minutes. If you get an `AccesDenied` error, you can get a new temporary URI by running a `GetTranscriptionJob` or `ListTranscriptionJob` request. |

### TranscriptFilter

- Kind: structure
- Flag the presence or absence of specific words or phrases detected in your Call Analytics transcription output.<br>Rules using `TranscriptFilter` are designed to match:<br>- Custom words or phrases spoken by the agent, the customer, or both<br>- Custom words or phrases not spoken by the agent, the customer, or either<br>- Custom words or phrases that occur at a specific time frame<br>See [Rule criteria for post-call categories](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-batch.html#tca-rules-batch) and [Rule criteria for streaming categories](https://docs.aws.amazon.com/transcribe/latest/dg/tca-categories-stream.html#tca-rules-stream) for usage examples.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptFilterType` | [TranscriptFilterType](shapes-1.md#transcriptfiltertype) | yes |  | Flag the presence or absence of an exact match to the phrases that you specify. For example, if you specify the phrase "speak to a manager" as your `Targets` value, only that exact phrase is flagged.<br>Note that semantic matching is not supported. For example, if your customer says "speak to the manager", instead of "speak to a manager", your content is not flagged. |
| `AbsoluteTimeRange` | [AbsoluteTimeRange](shapes-1.md#absolutetimerange) | no |  | Makes it possible to specify a time range (in milliseconds) in your audio, during which you want to search for the specified key words or phrases. See for more detail. |
| `RelativeTimeRange` | [RelativeTimeRange](shapes-1.md#relativetimerange) | no |  | Makes it possible to specify a time range (in percentage) in your media file, during which you want to search for the specified key words or phrases. See for more detail. |
| `ParticipantRole` | [ParticipantRole](shapes-1.md#participantrole) | no |  | Specify the participant that you want to flag. Omitting this parameter is equivalent to specifying both participants. |
| `Negate` | boolean | no |  | Set to `TRUE` to flag the absence of the phrase that you specified in your request. Set to `FALSE` to flag the presence of the phrase that you specified in your request. |
| `Targets` | list<string> | yes | length 1.. | Specify the phrases that you want to flag. |

### TranscriptFilterType

- Kind: enum

| Value | Description |
|---|---|
| `EXACT` |  |

### TranscriptResponse

- Kind: structure
- Your transcript and information about your audio.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metadata` | [TranscribeAudioMetadata](shapes-1.md#transcribeaudiometadata) | no |  | Information about your audio, such as the detected language, format, and sample rate. |
| `Results` | [TranscribeAudioResults](shapes-1.md#transcribeaudioresults) | no |  | Your unredacted transcript.<br>If you set `RedactionOutput` to `redacted`, Amazon Transcribe doesn't return this field. Use `RedactedResults` instead. |
| `RedactedResults` | [TranscribeAudioResults](shapes-1.md#transcribeaudioresults) | no |  | Your transcript with personally identifiable information (PII) redacted. Present only if you included `ContentRedaction` in your request. |

### TranscriptionJob

- Kind: structure
- Provides detailed information about a transcription job.<br>To view the status of the specified transcription job, check the `TranscriptionJobStatus` field. If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri`. If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed.<br>If you enabled content redaction, the redacted transcript can be found at the location specified in `RedactedTranscriptFileUri`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptionJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the transcription job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `TranscriptionJobStatus` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) | no |  | Provides the status of the specified transcription job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri` (or `RedactedTranscriptFileUri`, if you requested transcript redaction). If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to create your transcription job. This parameter is used with single-language identification. For multi-language identification requests, refer to the plural version of this parameter, `LanguageCodes`. |
| `MediaSampleRateHertz` | integer | no | range 8000..48000 | The sample rate, in hertz, of the audio track in your input media file. |
| `MediaFormat` | [MediaFormat](shapes-1.md#mediaformat) | no |  | The format of the input media file. |
| `Media` | [Media](shapes-1.md#media) | no |  | Provides the Amazon S3 location of the media file you used in your request. |
| `Transcript` | [Transcript](shapes-1.md#transcript) | no |  | Provides you with the Amazon S3 URI you can use to access your transcript. |
| `StartTime` | timestamp | no |  | The date and time the specified transcription job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CreationTime` | timestamp | no |  | The date and time the specified transcription job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified transcription job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:33:13.922000-07:00` represents a transcription job that started processing at 12:33 PM UTC-7 on May 4, 2022. |
| `FailureReason` | string | no |  | If `TranscriptionJobStatus` is `FAILED`, `FailureReason` contains information about why the transcription job request failed.<br>The `FailureReason` field contains one of the following values:<br>- `Unsupported media format`.<br>The media format specified in `MediaFormat` isn't valid. Refer to refer to the `MediaFormat` parameter for a list of supported formats.<br>- `The media format provided does not match the detected media format`.<br>The media format specified in `MediaFormat` doesn't match the format of the input file. Check the media format of your media file and correct the specified value.<br>- `Invalid sample rate for audio file`.<br>The sample rate specified in `MediaSampleRateHertz` isn't valid. The sample rate must be between 8,000 and 48,000 hertz.<br>- `The sample rate provided does not match the detected sample rate`.<br>The sample rate specified in `MediaSampleRateHertz` doesn't match the sample rate detected in your input media file. Check the sample rate of your media file and correct the specified value.<br>- `Invalid file size: file size too large`.<br>The size of your media file is larger than what Amazon Transcribe can process. For more information, refer to [Service quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe).<br>- `Invalid number of channels: number of channels too large`.<br>Your audio contains more channels than Amazon Transcribe is able to process. For more information, refer to [Service quotas](https://docs.aws.amazon.com/general/latest/gr/transcribe.html#limits-amazon-transcribe). |
| `Settings` | [Settings](shapes-1.md#settings) | no |  | Provides information on any additional settings that were included in your request. Additional settings include channel identification, alternative transcriptions, speaker partitioning, custom vocabularies, and custom vocabulary filters. |
| `ModelSettings` | [ModelSettings](shapes-1.md#modelsettings) | no |  | Provides information on the custom language model you included in your request. |
| `JobExecutionSettings` | [JobExecutionSettings](shapes-1.md#jobexecutionsettings) | no |  | Provides information about how your transcription job was processed. This parameter shows if your request was queued and what data access role was used. |
| `ContentRedaction` | [ContentRedaction](shapes-1.md#contentredaction) | no |  | Indicates whether redaction was enabled in your transcript. |
| `IdentifyLanguage` | boolean | no |  | Indicates whether automatic language identification was enabled (`TRUE`) for the specified transcription job. |
| `IdentifyMultipleLanguages` | boolean | no |  | Indicates whether automatic multi-language identification was enabled (`TRUE`) for the specified transcription job. |
| `LanguageOptions` | list<[LanguageCode](shapes-1.md#languagecode)> | no | length 1.. | Provides the language codes you specified in your request. |
| `IdentifiedLanguageScore` | float | no |  | The confidence score associated with the language identified in your media file.<br>Confidence scores are values between 0 and 1; a larger value indicates a higher probability that the identified language correctly matches the language spoken in your media. |
| `LanguageCodes` | list<[LanguageCodeItem](shapes-1.md#languagecodeitem)> | no |  | The language codes used to create your transcription job. This parameter is used with multi-language identification. For single-language identification requests, refer to the singular version of this parameter, `LanguageCode`. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..200 | The tags, each in the form of a key:value pair, assigned to the specified transcription job. |
| `Subtitles` | [SubtitlesOutput](shapes-1.md#subtitlesoutput) | no |  | Indicates whether subtitles were generated with your transcription. |
| `LanguageIdSettings` | map<[LanguageCode](shapes-1.md#languagecode), [LanguageIdSettings](shapes-1.md#languageidsettings)> | no | length 1..5 | Provides the name and language of all custom language models, custom vocabularies, and custom vocabulary filters that you included in your request. |
| `ToxicityDetection` | list<[ToxicityDetectionSettings](shapes-1.md#toxicitydetectionsettings)> | no | length 1..1 | Provides information about the toxicity detection settings applied to your transcription. |

### TranscriptionJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `FAILED` |  |
| `COMPLETED` |  |

### TranscriptionJobSummary

- Kind: structure
- Provides detailed information about a specific transcription job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TranscriptionJobName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of the transcription job. Job names are case sensitive and must be unique within an Amazon Web Services account. |
| `CreationTime` | timestamp | no |  | The date and time the specified transcription job request was made.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `StartTime` | timestamp | no |  | The date and time your transcription job began processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.789000-07:00` represents a transcription job that started processing at 12:32 PM UTC-7 on May 4, 2022. |
| `CompletionTime` | timestamp | no |  | The date and time the specified transcription job finished processing.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:33:13.922000-07:00` represents a transcription job that started processing at 12:33 PM UTC-7 on May 4, 2022. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to create your transcription. |
| `TranscriptionJobStatus` | [TranscriptionJobStatus](shapes-1.md#transcriptionjobstatus) | no |  | Provides the status of your transcription job.<br>If the status is `COMPLETED`, the job is finished and you can find the results at the location specified in `TranscriptFileUri` (or `RedactedTranscriptFileUri`, if you requested transcript redaction). If the status is `FAILED`, `FailureReason` provides details on why your transcription job failed. |
| `FailureReason` | string | no |  | If `TranscriptionJobStatus` is `FAILED`, `FailureReason` contains information about why the transcription job failed. See also: [Common Errors](https://docs.aws.amazon.com/transcribe/latest/APIReference/CommonErrors.html). |
| `OutputLocationType` | [OutputLocationType](shapes-1.md#outputlocationtype) | no |  | Indicates where the specified transcription output is stored.<br>If the value is `CUSTOMER_BUCKET`, the location is the Amazon S3 bucket you specified using the `OutputBucketName` parameter in your request. If you also included `OutputKey` in your request, your output is located in the path you specified in your request.<br>If the value is `SERVICE_BUCKET`, the location is a service-managed Amazon S3 bucket. To access a transcript stored in a service-managed bucket, use the URI shown in the `TranscriptFileUri` or `RedactedTranscriptFileUri` field. |
| `ContentRedaction` | [ContentRedaction](shapes-1.md#contentredaction) | no |  | The content redaction settings of the transcription job. |
| `ModelSettings` | [ModelSettings](shapes-1.md#modelsettings) | no |  |  |
| `IdentifyLanguage` | boolean | no |  | Indicates whether automatic language identification was enabled (`TRUE`) for the specified transcription job. |
| `IdentifyMultipleLanguages` | boolean | no |  | Indicates whether automatic multi-language identification was enabled (`TRUE`) for the specified transcription job. |
| `IdentifiedLanguageScore` | float | no |  | The confidence score associated with the language identified in your media file.<br>Confidence scores are values between 0 and 1; a larger value indicates a higher probability that the identified language correctly matches the language spoken in your media. |
| `LanguageCodes` | list<[LanguageCodeItem](shapes-1.md#languagecodeitem)> | no |  | The language codes used to create your transcription job. This parameter is used with multi-language identification. For single-language identification, the singular version of this parameter, `LanguageCode`, is present. |
| `ToxicityDetection` | list<[ToxicityDetectionSettings](shapes-1.md#toxicitydetectionsettings)> | no | length 1..1 | Indicates whether toxicity detection was enabled for the specified transcription job. |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `CONVERSATION` |  |
| `DICTATION` |  |

### VocabularyFilterEntry

- Kind: structure
- A custom vocabulary filter for one language. Specify exactly one of `VocabularyFilterName` or `Words`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Language` | [SyncLanguage](shapes-1.md#synclanguage) | yes |  | The language this custom vocabulary filter applies to, as a base language code (for example, `en`). Each language can appear in only one entry. |
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of a custom vocabulary filter you created. The filter's language must match this entry's `Language`.<br>Vocabulary filter names are case sensitive.<br>Include either `VocabularyFilterName` or `Words` in each entry, but not both. |
| `Words` | list<string> | no | length 1.. | The words to filter, provided inline. You don't need to create the vocabulary filter first.<br>Include either `Words` or `VocabularyFilterName` in each entry, but not both. |

### VocabularyFilterInfo

- Kind: structure
- Provides information about a custom vocabulary filter, including the language of the filter, when it was last modified, and its name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyFilterName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your custom vocabulary filter. This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code that represents the language of the entries in your vocabulary filter. Each custom vocabulary filter must contain terms in only one language.<br>A custom vocabulary filter can only be used to transcribe files in the same language as the filter. For example, if you create a custom vocabulary filter using US English (`en-US`), you can only apply this filter to files that contain English audio.<br>For a list of supported languages and their associated language codes, refer to the [Supported languages](https://docs.aws.amazon.com/transcribe/latest/dg/supported-languages.html) table. |
| `LastModifiedTime` | timestamp | no |  | The date and time the specified custom vocabulary filter was last modified.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |

### VocabularyFilterMethod

- Kind: enum

| Value | Description |
|---|---|
| `remove` |  |
| `mask` |  |
| `tag` |  |

### VocabularyFilterSettings

- Kind: structure
- Custom vocabulary filters to apply to your transcript, and how to apply them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyFilterMethod` | [VocabularyFilterMethod](shapes-1.md#vocabularyfiltermethod) | yes |  | Specify how you want your custom vocabulary filter applied to your transcript.<br>To replace words with `***`, choose `mask`.<br>To delete words, choose `remove`.<br>To flag words without changing them, choose `tag`. |
| `Filters` | list<[VocabularyFilterEntry](shapes-1.md#vocabularyfilterentry)> | yes | length 1..5 | Custom vocabulary filters, with one entry per language. In each entry, you can reference a custom vocabulary filter you created or provide words inline. All entries must use the same type, either all by name or all inline.<br>If you specify `Language`, include exactly one entry, and its `Language` must match. If you use `LanguageDetectionMode`, you can include one entry for each language in `LanguageOptions`. |

### VocabularyInfo

- Kind: structure
- Provides information about a custom vocabulary, including the language of the custom vocabulary, when it was last modified, its name, and the processing state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | A unique name, chosen by you, for your custom vocabulary. This name is case sensitive, cannot contain spaces, and must be unique within an Amazon Web Services account. |
| `LanguageCode` | [LanguageCode](shapes-1.md#languagecode) | no |  | The language code used to create your custom vocabulary. Each custom vocabulary must contain terms in only one language.<br>A custom vocabulary can only be used to transcribe files in the same language as the custom vocabulary. For example, if you create a custom vocabulary using US English (`en-US`), you can only apply this custom vocabulary to files that contain English audio. |
| `LastModifiedTime` | timestamp | no |  | The date and time the specified custom vocabulary was last modified.<br>Timestamps are in the format `YYYY-MM-DD'T'HH:MM:SS.SSSSSS-UTC`. For example, `2022-05-04T12:32:58.761000-07:00` represents 12:32 PM UTC-7 on May 4, 2022. |
| `VocabularyState` | [VocabularyState](shapes-1.md#vocabularystate) | no |  | The processing state of your custom vocabulary. If the state is `READY`, you can use the custom vocabulary in a `StartTranscriptionJob` request. |

### VocabularyPhrase

- Kind: structure
- A phrase in an inline custom vocabulary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | length 1..256 | The phrase to recognize in your audio. |
| `DisplayAs` | string | no | length 1..256 | How the phrase is written in your transcript. If you don't include `DisplayAs`, the phrase is written as it appears in `Text`. |

### VocabularySettingsEntry

- Kind: structure
- A custom vocabulary for one language. Specify exactly one of `VocabularyName` or `Phrases`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Language` | [SyncLanguage](shapes-1.md#synclanguage) | yes |  | The language this custom vocabulary applies to, as a base language code (for example, `en`). Each language can appear in only one entry. |
| `VocabularyName` | string | no | length 1..200; pattern `^[0-9a-zA-Z._-]+$` | The name of a custom vocabulary you created. The vocabulary must be in the `READY` state, and its language must match this entry's `Language`.<br>Vocabulary names are case sensitive.<br>Include either `VocabularyName` or `Phrases` in each entry, but not both. |
| `Phrases` | list<[VocabularyPhrase](shapes-1.md#vocabularyphrase)> | no | length 1..100 | Up to 100 phrases to use as a custom vocabulary, provided inline. You don't need to create the vocabulary first.<br>Include either `Phrases` or `VocabularyName` in each entry, but not both. |

### VocabularyState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `READY` |  |
| `FAILED` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe/service/2017-10-26/transcribe-2017-10-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Source inconsistency: the model documentation of `AbsoluteTimeRange` and `RelativeTimeRange` each ends with a sentence that points to another page but gives no name: `AbsoluteTimeRange` says "If you prefer to use percentage instead of milliseconds, see ." and `RelativeTimeRange` says "If you prefer to use milliseconds instead of percentage, see ."; the text of the reference after "see" is empty in the model, so the model does not say which page is meant. This page does not fill it in. The table keeps the model text.

## Related

- [README](README.md)
