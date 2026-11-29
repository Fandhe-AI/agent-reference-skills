---
source:
  - https://speech.googleapis.com/$discovery/rest?version=v1
  - https://speech.googleapis.com/$discovery/rest?version=v1p1beta1
---

# Cloud Speech-to-Text API message schemas (speech)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/speech/`.

### `ABNFGrammar`

- Version: v1 (same fields in v1p1beta1)

### `ClassItem`

- An item of the class.
- Version: v1 (same fields in v1p1beta1)

### `CreateCustomClassRequest`

- Message sent by the client for the `CreateCustomClass` method.
- Version: v1 (same fields in v1p1beta1)

### `CreatePhraseSetRequest`

- Message sent by the client for the `CreatePhraseSet` method.
- Version: v1 (same fields in v1p1beta1)

### `CustomClass`

- A set of words or phrases that represents a common concept likely to appear in your audio, for example a list of passenger ship names. CustomClass items can be substituted into placeholders that you set in PhraseSet phrases.
- Version: v1 (same fields in v1p1beta1)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1p1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Entry`

- A single replacement configuration.
- Version: v1 (same fields in v1p1beta1)

### `ListCustomClassesResponse`

- Message returned to the client by the `ListCustomClasses` method.
- Version: v1 (same fields in v1p1beta1)

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1 (same fields in v1p1beta1)

### `ListPhraseSetResponse`

- Message returned to the client by the `ListPhraseSet` method.
- Version: v1 (same fields in v1p1beta1)

### `LongRunningRecognizeMetadata`

- Describes the progress of a long-running `LongRunningRecognize` call. It is included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1

### `LongRunningRecognizeMetadata` (v1p1beta1)

- Describes the progress of a long-running `LongRunningRecognize` call. It is included in the `metadata` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1p1beta1

### `LongRunningRecognizeRequest`

- The top-level message sent by the client for the `LongRunningRecognize` method.
- Version: v1 (same fields in v1p1beta1)

### `LongRunningRecognizeResponse`

- The only message returned to the client by the `LongRunningRecognize` method. It contains the result as zero or more sequential `SpeechRecognitionResult` messages. It is included in the `result.response` field of the `Operation` returned by the `GetOperation` call of the `google::longrunning::Operations` service.
- Version: v1 (same fields in v1p1beta1)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1p1beta1)

### `Phrase`

- A phrases containing words and phrase "hints" so that the speech recognition is more likely to recognize them. This can be used to improve the accuracy for specific words and phrases, for example, if specific commands are typically spoken by the user. This can also be used to add additional words to the vocabulary of the recognizer. See usage limits (https://cloud.google.com/speech-to-text/quotas#content). List items can also include pre-built or custom classes containing groups of words that represent common concepts that occur in natural language. For example, rather than providing a phrase hint for every month of the year (e.g. "i was born in january", "i was born in febuary", ...), use the pre-built `$MONTH` class improves the likelihood of correctly transcribing audio that includes months (e.g. "i was born in $month"). To refer to pre-built classes, use the class' symbol prepended with `$` e.g. `$MONTH`. To refer to custom classes that were defined inline in the request, set the class's `custom_class_id` to a string unique to all class resources and inline classes. Then use the class' id wrapped in $`{...}` e.g. "${my-months}". To refer to custom classes resources, use the class' id wrapped in `${}` (e.g. `${my-months}`). Speech-to-Text supports three locations: `global`, `us` (US North America), and `eu` (Europe). If you are calling the `speech.googleapis.com` endpoint, use the `global` location. To specify a region, use a regional endpoint (https://cloud.google.com/speech-to-text/docs/endpoints) with matching `us` or `eu` location value.
- Version: v1 (same fields in v1p1beta1)

### `PhraseSet`

- Provides "hints" to the speech recognizer to favor specific words and phrases in the results.
- Version: v1 (same fields in v1p1beta1)

### `RecognitionAudio`

- Contains audio data in the encoding specified in the `RecognitionConfig`. Either `content` or `uri` must be supplied. Supplying both or neither returns google.rpc.Code.INVALID_ARGUMENT. See content limits (https://cloud.google.com/speech-to-text/quotas#content).
- Version: v1 (same fields in v1p1beta1)

### `RecognitionConfig`

- Provides information to the recognizer that specifies how to process the request.
- Version: v1

### `RecognitionConfig` (v1p1beta1)

- Provides information to the recognizer that specifies how to process the request.
- Version: v1p1beta1

### `RecognitionMetadata`

- Description of audio data to be recognized.
- Version: v1

### `RecognitionMetadata` (v1p1beta1)

- Description of audio data to be recognized.
- Version: v1p1beta1

### `RecognizeRequest`

- The top-level message sent by the client for the `Recognize` method.
- Version: v1 (same fields in v1p1beta1)

### `RecognizeResponse`

- The only message returned to the client by the `Recognize` method. It contains the result as zero or more sequential `SpeechRecognitionResult` messages.
- Version: v1 (same fields in v1p1beta1)

### `SpeakerDiarizationConfig`

- Config to enable speaker diarization.
- Version: v1 (same fields in v1p1beta1)

### `SpeechAdaptation`

- Speech adaptation configuration.
- Version: v1 (same fields in v1p1beta1)

### `SpeechAdaptationInfo`

- Information on speech adaptation use in results
- Version: v1 (same fields in v1p1beta1)

### `SpeechContext`

- Provides "hints" to the speech recognizer to favor specific words and phrases in the results.
- Version: v1 (same fields in v1p1beta1)

### `SpeechRecognitionAlternative`

- Alternative hypotheses (a.k.a. n-best list).
- Version: v1 (same fields in v1p1beta1)

### `SpeechRecognitionResult`

- A speech recognition result corresponding to a portion of the audio.
- Version: v1 (same fields in v1p1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1p1beta1)

### `TranscriptNormalization`

- Transcription normalization configuration. Use transcription normalization to automatically replace parts of the transcript with phrases of your choosing. For StreamingRecognize, this normalization only applies to stable partial transcripts (stability > 0.8) and final transcripts.
- Version: v1 (same fields in v1p1beta1)

### `TranscriptOutputConfig`

- Specifies an optional destination for the recognition results.
- Version: v1 (same fields in v1p1beta1)

### `WordInfo`

- Word-specific information for recognized words.
- Version: v1 (same fields in v1p1beta1)

### Shape of `ABNFGrammar`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "abnfStrings": "array<string>"
}
```

### Example `ABNFGrammar` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "abnfStrings": []
}
```

## Options / Props

### `ABNFGrammar` fields

| Field | Type | Description |
|---|---|---|
| `abnfStrings` | `array<string>` | All declarations and rules of an ABNF grammar broken up into multiple strings that will end up concatenated. |

### `ClassItem` fields

| Field | Type | Description |
|---|---|---|
| `value` | string | The class item's value. |

### `CreateCustomClassRequest` fields

| Field | Type | Description |
|---|---|---|
| `customClass` | CustomClass | Required. The custom class to create. |
| `customClassId` | string | Required. The ID to use for the custom class, which will become the final component of the custom class' resource name. This value should restrict to letters, numbers, and hyphens, with the first character a letter, the last a letter or a number, and be 4-63 characters. |

### `CreatePhraseSetRequest` fields

| Field | Type | Description |
|---|---|---|
| `phraseSet` | PhraseSet | Required. The phrase set to create. |
| `phraseSetId` | string | Required. The ID to use for the phrase set, which will become the final component of the phrase set's resource name. This value should restrict to letters, numbers, and hyphens, with the first character a letter, the last a letter or a number, and be 4-63 characters. |

### `CustomClass` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Output only. Allows users to store small amounts of arbitrary data. Both the key and the value must be 63 characters or less each. At most 100 annotations. This field is not used. |
| `customClassId` | string | If this custom class is a resource, the custom_class_id is the resource id of the CustomClass. Case sensitive. |
| `deleteTime` | string (google-datetime) | Output only. The time at which this resource was requested for deletion. This field is not used. |
| `displayName` | string | Output only. User-settable, human-readable name for the CustomClass. Must be 63 characters or less. This field is not used. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields. This may be sent on update, undelete, and delete requests to ensure the client has an up-to-date value before proceeding. This field is not used. |
| `expireTime` | string (google-datetime) | Output only. The time at which this resource will be purged. This field is not used. |
| `items` | `array<ClassItem>` | A collection of class items. |
| `kmsKeyName` | string | Output only. The KMS key name (https://cloud.google.com/kms/docs/resource-hierarchy#keys) with which the content of the ClassItem is encrypted. The expected format is `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. |
| `kmsKeyVersionName` | string | Output only. The KMS key version name (https://cloud.google.com/kms/docs/resource-hierarchy#key_versions) with which content of the ClassItem is encrypted. The expected format is `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}/cryptoKeyVersions/{crypto_key_version}`. |
| `name` | string | The resource name of the custom class. |
| `reconciling` | boolean | Output only. Whether or not this CustomClass is in the process of being updated. This field is not used. |
| `state` | string enum | Output only. The CustomClass lifecycle state. This field is not used. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `DELETED`. |
| `uid` | string | Output only. System-assigned unique identifier for the CustomClass. This field is not used. |

### `Entry` fields

| Field | Type | Description |
|---|---|---|
| `caseSensitive` | boolean | Whether the search is case sensitive. |
| `replace` | string | What to replace with. Max length is 100 characters. |
| `search` | string | What to replace. Max length is 100 characters. |

### `ListCustomClassesResponse` fields

| Field | Type | Description |
|---|---|---|
| `customClasses` | `array<CustomClass>` | The custom classes. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `ListPhraseSetResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `phraseSets` | `array<PhraseSet>` | The phrase set. |

### `LongRunningRecognizeMetadata` fields

| Field | Type | Description |
|---|---|---|
| `lastUpdateTime` | string (google-datetime) | Time of the most recent processing update. |
| `progressPercent` | integer (int32) | Approximate percentage of audio processed thus far. Guaranteed to be 100 when the audio is fully processed and the results are available. |
| `startTime` | string (google-datetime) | Time when the request was received. |
| `uri` | string | Output only. The URI of the audio file being transcribed. Empty if the audio was sent as byte content. |

### `LongRunningRecognizeMetadata` (v1p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `lastUpdateTime` | string (google-datetime) | Time of the most recent processing update. |
| `outputConfig` | TranscriptOutputConfig | Output only. A copy of the TranscriptOutputConfig if it was set in the request. |
| `progressPercent` | integer (int32) | Approximate percentage of audio processed thus far. Guaranteed to be 100 when the audio is fully processed and the results are available. |
| `startTime` | string (google-datetime) | Time when the request was received. |
| `uri` | string | Output only. The URI of the audio file being transcribed. Empty if the audio was sent as byte content. |

### `LongRunningRecognizeRequest` fields

| Field | Type | Description |
|---|---|---|
| `audio` | RecognitionAudio | Required. The audio data to be recognized. |
| `config` | RecognitionConfig (definitions by version: [`RecognitionConfig` (v1)](#recognitionconfig), [`RecognitionConfig` (v1p1beta1)](#recognitionconfig-v1p1beta1)) | Required. Provides information to the recognizer that specifies how to process the request. |
| `outputConfig` | TranscriptOutputConfig | Optional. Specifies an optional destination for the recognition results. |

### `LongRunningRecognizeResponse` fields

| Field | Type | Description |
|---|---|---|
| `outputConfig` | TranscriptOutputConfig | Original output config if present in the request. |
| `outputError` | Status | If the transcript output fails this field contains the relevant error. |
| `requestId` | string (int64) | The ID associated with the request. This is a unique ID specific only to the given request. |
| `results` | `array<SpeechRecognitionResult>` | Sequential list of transcription results corresponding to sequential portions of audio. |
| `speechAdaptationInfo` | SpeechAdaptationInfo | Provides information on speech adaptation behavior in response |
| `totalBilledTime` | string (google-duration) | When available, billed audio seconds for the corresponding request. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `Phrase` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Hint Boost. Overrides the boost set at the phrase set level. Positive value will increase the probability that a specific phrase will be recognized over other similar sounding phrases. The higher the boost, the higher the chance of false positive recognition as well. Negative boost will simply be ignored. Though `boost` can accept a wide range of positive values, most use cases are best served with values between 0 and 20. We recommend using a binary search approach to finding the optimal value for your use case as well as adding phrases both with and without boost to your requests. |
| `value` | string | The phrase itself. |

### `PhraseSet` fields

| Field | Type | Description |
|---|---|---|
| `annotations` | `map<string, string>` | Output only. Allows users to store small amounts of arbitrary data. Both the key and the value must be 63 characters or less each. At most 100 annotations. This field is not used. |
| `boost` | number (float) | Hint Boost. Positive value will increase the probability that a specific phrase will be recognized over other similar sounding phrases. The higher the boost, the higher the chance of false positive recognition as well. Negative boost values would correspond to anti-biasing. Anti-biasing is not enabled, so negative boost will simply be ignored. Though `boost` can accept a wide range of positive values, most use cases are best served with values between 0 (exclusive) and 20. We recommend using a binary search approach to finding the optimal value for your use case as well as adding phrases both with and without boost to your requests. |
| `deleteTime` | string (google-datetime) | Output only. The time at which this resource was requested for deletion. This field is not used. |
| `displayName` | string | Output only. User-settable, human-readable name for the PhraseSet. Must be 63 characters or less. This field is not used. |
| `etag` | string | Output only. This checksum is computed by the server based on the value of other fields. This may be sent on update, undelete, and delete requests to ensure the client has an up-to-date value before proceeding. This field is not used. |
| `expireTime` | string (google-datetime) | Output only. The time at which this resource will be purged. This field is not used. |
| `kmsKeyName` | string | Output only. The KMS key name (https://cloud.google.com/kms/docs/resource-hierarchy#keys) with which the content of the PhraseSet is encrypted. The expected format is `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}`. |
| `kmsKeyVersionName` | string | Output only. The KMS key version name (https://cloud.google.com/kms/docs/resource-hierarchy#key_versions) with which content of the PhraseSet is encrypted. The expected format is `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}/cryptoKeyVersions/{crypto_key_version}`. |
| `name` | string | The resource name of the phrase set. |
| `phrases` | `array<Phrase>` | A list of word and phrases. |
| `reconciling` | boolean | Output only. Whether or not this PhraseSet is in the process of being updated. This field is not used. |
| `state` | string enum | Output only. The CustomClass lifecycle state. This field is not used. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `DELETED`. |
| `uid` | string | Output only. System-assigned unique identifier for the PhraseSet. This field is not used. |

### `RecognitionAudio` fields

| Field | Type | Description |
|---|---|---|
| `content` | string (byte) | The audio data bytes encoded as specified in `RecognitionConfig`. Note: as with all bytes fields, proto buffers use a pure binary representation, whereas JSON representations use base64. |
| `uri` | string | URI that points to a file that contains audio data bytes as specified in `RecognitionConfig`. The file must not be compressed (for example, gzip). Currently, only Google Cloud Storage URIs are supported, which must be specified in the following format: `gs://bucket_name/object_name` (other URI formats return google.rpc.Code.INVALID_ARGUMENT). For more information, see Request URIs (https://cloud.google.com/storage/docs/reference-uris). |

### `RecognitionConfig` fields

| Field | Type | Description |
|---|---|---|
| `adaptation` | SpeechAdaptation | Speech adaptation configuration improves the accuracy of speech recognition. For more information, see the speech adaptation (https://cloud.google.com/speech-to-text/docs/adaptation) documentation. When speech adaptation is set it supersedes the `speech_contexts` field. |
| `alternativeLanguageCodes` | `array<string>` | A list of up to 3 additional BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tags, listing possible alternative languages of the supplied audio. See Language Support (https://cloud.google.com/speech-to-text/docs/languages) for a list of the currently supported language codes. If alternative languages are listed, recognition result will contain recognition in the most likely language detected including the main language_code. The recognition result will include the language tag of the language detected in the audio. Note: This feature is only supported for Voice Command and Voice Search use cases and performance may vary for other use cases (e.g., phone call transcription). |
| `audioChannelCount` | integer (int32) | The number of channels in the input audio data. ONLY set this for MULTI-CHANNEL recognition. Valid values for LINEAR16, OGG_OPUS and FLAC are `1`-`8`. Valid value for MULAW, AMR, AMR_WB and SPEEX_WITH_HEADER_BYTE is only `1`. If `0` or omitted, defaults to one channel (mono). Note: We only recognize the first channel by default. To perform independent recognition on each channel set `enable_separate_recognition_per_channel` to 'true'. |
| `diarizationConfig` | SpeakerDiarizationConfig | Config to enable speaker diarization and set additional parameters to make diarization better suited for your application. Note: When this is enabled, we send all the words from the beginning of the audio for the top alternative in every consecutive STREAMING responses. This is done in order to improve our speaker tags as our models learn to identify the speakers in the conversation over time. For non-streaming requests, the diarization results will be provided only in the top alternative of the FINAL SpeechRecognitionResult. |
| `enableAutomaticPunctuation` | boolean | If 'true', adds punctuation to recognition result hypotheses. This feature is only available in select languages. Setting this for requests in other languages has no effect at all. The default 'false' value does not add punctuation to result hypotheses. |
| `enableSeparateRecognitionPerChannel` | boolean | This needs to be set to `true` explicitly and `audio_channel_count` > 1 to get each channel recognized separately. The recognition result will contain a `channel_tag` field to state which channel that result belongs to. If this is not true, we will only recognize the first channel. The request is billed cumulatively for all channels recognized: `audio_channel_count` multiplied by the length of the audio. |
| `enableSpokenEmojis` | boolean | The spoken emoji behavior for the call If not set, uses default behavior based on model of choice If 'true', adds spoken emoji formatting for the request. This will replace spoken emojis with the corresponding Unicode symbols in the final transcript. If 'false', spoken emojis are not replaced. |
| `enableSpokenPunctuation` | boolean | The spoken punctuation behavior for the call If not set, uses default behavior based on model of choice e.g. command_and_search will enable spoken punctuation by default If 'true', replaces spoken punctuation with the corresponding symbols in the request. For example, "how are you question mark" becomes "how are you?". See https://cloud.google.com/speech-to-text/docs/spoken-punctuation for support. If 'false', spoken punctuation is not replaced. |
| `enableWordConfidence` | boolean | If `true`, the top result includes a list of words and the confidence for those words. If `false`, no word-level confidence information is returned. The default is `false`. |
| `enableWordTimeOffsets` | boolean | If `true`, the top result includes a list of words and the start and end time offsets (timestamps) for those words. If `false`, no word-level time offset information is returned. The default is `false`. |
| `encoding` | string enum | Encoding of audio data sent in all `RecognitionAudio` messages. This field is optional for `FLAC` and `WAV` audio files and required for all other audio formats. For details, see AudioEncoding. Values: `ENCODING_UNSPECIFIED`, `LINEAR16`, `FLAC`, `MULAW`, `AMR`, `AMR_WB`, `OGG_OPUS`, `SPEEX_WITH_HEADER_BYTE`, `MP3`, `WEBM_OPUS`, `ALAW`. |
| `languageCode` | string | Required. The language of the supplied audio as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". See Language Support (https://cloud.google.com/speech-to-text/docs/languages) for a list of the currently supported language codes. |
| `maxAlternatives` | integer (int32) | Maximum number of recognition hypotheses to be returned. Specifically, the maximum number of `SpeechRecognitionAlternative` messages within each `SpeechRecognitionResult`. The server may return fewer than `max_alternatives`. Valid values are `0`-`30`. A value of `0` or `1` will return a maximum of one. If omitted, will return a maximum of one. |
| `metadata` | RecognitionMetadata (definition for this version: [`RecognitionMetadata` (v1)](#recognitionmetadata)) | Metadata regarding this request. |
| `model` | string | Which model to select for the given request. Select the model best suited to your domain to get best results. If a model is not explicitly specified, then we auto-select a model based on the parameters in the RecognitionConfig. \*Model\* \*Description\* latest_long Best for long form content like media or conversation. latest_short Best for short form content like commands or single shot directed speech. command_and_search Best for short queries such as voice commands or voice search. phone_call Best for audio that originated from a phone call (typically recorded at an 8khz sampling rate). video Best for audio that originated from video or includes multiple speakers. Ideally the audio is recorded at a 16khz or greater sampling rate. This is a premium model that costs more than the standard rate. default Best for audio that is not one of the specific audio models. For example, long-form audio. Ideally the audio is high-fidelity, recorded at a 16khz or greater sampling rate. medical_conversation Best for audio that originated from a conversation between a medical provider and patient. medical_dictation Best for audio that originated from dictation notes by a medical provider. |
| `profanityFilter` | boolean | If set to `true`, the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks, e.g. "f\*\*\*". If set to `false` or omitted, profanities won't be filtered out. |
| `sampleRateHertz` | integer (int32) | Sample rate in Hertz of the audio data sent in all `RecognitionAudio` messages. Valid values are: 8000-48000. 16000 is optimal. For best results, set the sampling rate of the audio source to 16000 Hz. If that's not possible, use the native sample rate of the audio source (instead of re-sampling). This field is optional for FLAC and WAV audio files, but is required for all other audio formats. For details, see AudioEncoding. |
| `speechContexts` | `array<SpeechContext>` | Array of SpeechContext. A means to provide context to assist the speech recognition. For more information, see speech adaptation (https://cloud.google.com/speech-to-text/docs/adaptation). |
| `transcriptNormalization` | TranscriptNormalization | Optional. Use transcription normalization to automatically replace parts of the transcript with phrases of your choosing. For StreamingRecognize, this normalization only applies to stable partial transcripts (stability > 0.8) and final transcripts. |
| `useEnhanced` | boolean | Set to true to use an enhanced model for speech recognition. If `use_enhanced` is set to true and the `model` field is not set, then an appropriate enhanced model is chosen if an enhanced model exists for the audio. If `use_enhanced` is true and an enhanced version of the specified model does not exist, then the speech is recognized using the standard version of the specified model. |

### `RecognitionConfig` (v1p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `adaptation` | SpeechAdaptation | Speech adaptation configuration improves the accuracy of speech recognition. For more information, see the speech adaptation (https://cloud.google.com/speech-to-text/docs/adaptation) documentation. When speech adaptation is set it supersedes the `speech_contexts` field. |
| `alternativeLanguageCodes` | `array<string>` | A list of up to 3 additional BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tags, listing possible alternative languages of the supplied audio. See Language Support (https://cloud.google.com/speech-to-text/docs/languages) for a list of the currently supported language codes. If alternative languages are listed, recognition result will contain recognition in the most likely language detected including the main language_code. The recognition result will include the language tag of the language detected in the audio. Note: This feature is only supported for Voice Command and Voice Search use cases and performance may vary for other use cases (e.g., phone call transcription). |
| `audioChannelCount` | integer (int32) | The number of channels in the input audio data. ONLY set this for MULTI-CHANNEL recognition. Valid values for LINEAR16, OGG_OPUS and FLAC are `1`-`8`. Valid value for MULAW, AMR, AMR_WB and SPEEX_WITH_HEADER_BYTE is only `1`. If `0` or omitted, defaults to one channel (mono). Note: We only recognize the first channel by default. To perform independent recognition on each channel set `enable_separate_recognition_per_channel` to 'true'. |
| `diarizationConfig` | SpeakerDiarizationConfig | Config to enable speaker diarization and set additional parameters to make diarization better suited for your application. Note: When this is enabled, we send all the words from the beginning of the audio for the top alternative in every consecutive STREAMING responses. This is done in order to improve our speaker tags as our models learn to identify the speakers in the conversation over time. For non-streaming requests, the diarization results will be provided only in the top alternative of the FINAL SpeechRecognitionResult. |
| `diarizationSpeakerCount` | integer (int32) | If set, specifies the estimated number of speakers in the conversation. Defaults to '2'. Ignored unless enable_speaker_diarization is set to true. Note: Use diarization_config instead. Deprecated (`deprecated: true` in the Discovery document; see Notes). REST JSON field name of the replacement (a separate field with its own type; see its row): `diarizationConfig` (`diarization_config` in the description). |
| `enableAutomaticPunctuation` | boolean | If 'true', adds punctuation to recognition result hypotheses. This feature is only available in select languages. Setting this for requests in other languages has no effect at all. The default 'false' value does not add punctuation to result hypotheses. |
| `enableSeparateRecognitionPerChannel` | boolean | This needs to be set to `true` explicitly and `audio_channel_count` > 1 to get each channel recognized separately. The recognition result will contain a `channel_tag` field to state which channel that result belongs to. If this is not true, we will only recognize the first channel. The request is billed cumulatively for all channels recognized: `audio_channel_count` multiplied by the length of the audio. |
| `enableSpeakerDiarization` | boolean | If 'true', enables speaker detection for each recognized word in the top alternative of the recognition result using a speaker_label provided in the WordInfo. Note: Use diarization_config instead. Deprecated (`deprecated: true` in the Discovery document; see Notes). REST JSON field name of the replacement (a separate field with its own type; see its row): `diarizationConfig` (`diarization_config` in the description). |
| `enableSpokenEmojis` | boolean | The spoken emoji behavior for the call If not set, uses default behavior based on model of choice If 'true', adds spoken emoji formatting for the request. This will replace spoken emojis with the corresponding Unicode symbols in the final transcript. If 'false', spoken emojis are not replaced. |
| `enableSpokenPunctuation` | boolean | The spoken punctuation behavior for the call If not set, uses default behavior based on model of choice e.g. command_and_search will enable spoken punctuation by default If 'true', replaces spoken punctuation with the corresponding symbols in the request. For example, "how are you question mark" becomes "how are you?". See https://cloud.google.com/speech-to-text/docs/spoken-punctuation for support. If 'false', spoken punctuation is not replaced. |
| `enableWordConfidence` | boolean | If `true`, the top result includes a list of words and the confidence for those words. If `false`, no word-level confidence information is returned. The default is `false`. |
| `enableWordTimeOffsets` | boolean | If `true`, the top result includes a list of words and the start and end time offsets (timestamps) for those words. If `false`, no word-level time offset information is returned. The default is `false`. |
| `encoding` | string enum | Encoding of audio data sent in all `RecognitionAudio` messages. This field is optional for `FLAC` and `WAV` audio files and required for all other audio formats. For details, see AudioEncoding. Values: `ENCODING_UNSPECIFIED`, `LINEAR16`, `FLAC`, `MULAW`, `AMR`, `AMR_WB`, `OGG_OPUS`, `SPEEX_WITH_HEADER_BYTE`, `MP3`, `WEBM_OPUS`, `ALAW`. |
| `languageCode` | string | Required. The language of the supplied audio as a BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag. Example: "en-US". See Language Support (https://cloud.google.com/speech-to-text/docs/languages) for a list of the currently supported language codes. |
| `maxAlternatives` | integer (int32) | Maximum number of recognition hypotheses to be returned. Specifically, the maximum number of `SpeechRecognitionAlternative` messages within each `SpeechRecognitionResult`. The server may return fewer than `max_alternatives`. Valid values are `0`-`30`. A value of `0` or `1` will return a maximum of one. If omitted, will return a maximum of one. |
| `metadata` | RecognitionMetadata (definition for this version: [`RecognitionMetadata` (v1p1beta1)](#recognitionmetadata-v1p1beta1)) | Metadata regarding this request. |
| `model` | string | Which model to select for the given request. Select the model best suited to your domain to get best results. If a model is not explicitly specified, then we auto-select a model based on the parameters in the RecognitionConfig. \*Model\* \*Description\* latest_long Best for long form content like media or conversation. latest_short Best for short form content like commands or single shot directed speech. command_and_search Best for short queries such as voice commands or voice search. phone_call Best for audio that originated from a phone call (typically recorded at an 8khz sampling rate). video Best for audio that originated from video or includes multiple speakers. Ideally the audio is recorded at a 16khz or greater sampling rate. This is a premium model that costs more than the standard rate. default Best for audio that is not one of the specific audio models. For example, long-form audio. Ideally the audio is high-fidelity, recorded at a 16khz or greater sampling rate. medical_conversation Best for audio that originated from a conversation between a medical provider and patient. medical_dictation Best for audio that originated from dictation notes by a medical provider. |
| `profanityFilter` | boolean | If set to `true`, the server will attempt to filter out profanities, replacing all but the initial character in each filtered word with asterisks, e.g. "f\*\*\*". If set to `false` or omitted, profanities won't be filtered out. |
| `sampleRateHertz` | integer (int32) | Sample rate in Hertz of the audio data sent in all `RecognitionAudio` messages. Valid values are: 8000-48000. 16000 is optimal. For best results, set the sampling rate of the audio source to 16000 Hz. If that's not possible, use the native sample rate of the audio source (instead of re-sampling). This field is optional for FLAC and WAV audio files, but is required for all other audio formats. For details, see AudioEncoding. |
| `speechContexts` | `array<SpeechContext>` | Array of SpeechContext. A means to provide context to assist the speech recognition. For more information, see speech adaptation (https://cloud.google.com/speech-to-text/docs/adaptation). |
| `transcriptNormalization` | TranscriptNormalization | Optional. Use transcription normalization to automatically replace parts of the transcript with phrases of your choosing. For StreamingRecognize, this normalization only applies to stable partial transcripts (stability > 0.8) and final transcripts. |
| `useEnhanced` | boolean | Set to true to use an enhanced model for speech recognition. If `use_enhanced` is set to true and the `model` field is not set, then an appropriate enhanced model is chosen if an enhanced model exists for the audio. If `use_enhanced` is true and an enhanced version of the specified model does not exist, then the speech is recognized using the standard version of the specified model. |

### `RecognitionMetadata` fields

| Field | Type | Description |
|---|---|---|
| `audioTopic` | string | Description of the content. Eg. "Recordings of federal supreme court hearings from 2012". |
| `industryNaicsCodeOfAudio` | integer (uint32) | The industry vertical to which this speech recognition request most closely applies. This is most indicative of the topics contained in the audio. Use the 6-digit NAICS code to identify the industry vertical - see https://www.naics.com/search/. |
| `interactionType` | string enum | The use case most closely describing the audio content to be recognized. Values: `INTERACTION_TYPE_UNSPECIFIED`, `DISCUSSION`, `PRESENTATION`, `PHONE_CALL`, `VOICEMAIL`, `PROFESSIONALLY_PRODUCED`, `VOICE_SEARCH`, `VOICE_COMMAND`, `DICTATION`. |
| `microphoneDistance` | string enum | The audio type that most closely describes the audio being recognized. Values: `MICROPHONE_DISTANCE_UNSPECIFIED`, `NEARFIELD`, `MIDFIELD`, `FARFIELD`. |
| `originalMediaType` | string enum | The original media the speech was recorded on. Values: `ORIGINAL_MEDIA_TYPE_UNSPECIFIED`, `AUDIO`, `VIDEO`. |
| `originalMimeType` | string | Mime type of the original audio file. For example `audio/m4a`, `audio/x-alaw-basic`, `audio/mp3`, `audio/3gpp`. A list of possible audio mime types is maintained at http://www.iana.org/assignments/media-types/media-types.xhtml#audio |
| `recordingDeviceName` | string | The device used to make the recording. Examples 'Nexus 5X' or 'Polycom SoundStation IP 6000' or 'POTS' or 'VoIP' or 'Cardioid Microphone'. |
| `recordingDeviceType` | string enum | The type of device the speech was recorded with. Values: `RECORDING_DEVICE_TYPE_UNSPECIFIED`, `SMARTPHONE`, `PC`, `PHONE_LINE`, `VEHICLE`, `OTHER_OUTDOOR_DEVICE`, `OTHER_INDOOR_DEVICE`. |

### `RecognitionMetadata` (v1p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `audioTopic` | string | Description of the content. Eg. "Recordings of federal supreme court hearings from 2012". |
| `industryNaicsCodeOfAudio` | integer (uint32) | The industry vertical to which this speech recognition request most closely applies. This is most indicative of the topics contained in the audio. Use the 6-digit NAICS code to identify the industry vertical - see https://www.naics.com/search/. |
| `interactionType` | string enum | The use case most closely describing the audio content to be recognized. Values: `INTERACTION_TYPE_UNSPECIFIED`, `DISCUSSION`, `PRESENTATION`, `PHONE_CALL`, `VOICEMAIL`, `PROFESSIONALLY_PRODUCED`, `VOICE_SEARCH`, `VOICE_COMMAND`, `DICTATION`. |
| `microphoneDistance` | string enum | The audio type that most closely describes the audio being recognized. Values: `MICROPHONE_DISTANCE_UNSPECIFIED`, `NEARFIELD`, `MIDFIELD`, `FARFIELD`. |
| `obfuscatedId` | string (int64) | Obfuscated (privacy-protected) ID of the user, to identify number of unique users using the service. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `originalMediaType` | string enum | The original media the speech was recorded on. Values: `ORIGINAL_MEDIA_TYPE_UNSPECIFIED`, `AUDIO`, `VIDEO`. |
| `originalMimeType` | string | Mime type of the original audio file. For example `audio/m4a`, `audio/x-alaw-basic`, `audio/mp3`, `audio/3gpp`. A list of possible audio mime types is maintained at http://www.iana.org/assignments/media-types/media-types.xhtml#audio |
| `recordingDeviceName` | string | The device used to make the recording. Examples 'Nexus 5X' or 'Polycom SoundStation IP 6000' or 'POTS' or 'VoIP' or 'Cardioid Microphone'. |
| `recordingDeviceType` | string enum | The type of device the speech was recorded with. Values: `RECORDING_DEVICE_TYPE_UNSPECIFIED`, `SMARTPHONE`, `PC`, `PHONE_LINE`, `VEHICLE`, `OTHER_OUTDOOR_DEVICE`, `OTHER_INDOOR_DEVICE`. |

### `RecognizeRequest` fields

| Field | Type | Description |
|---|---|---|
| `audio` | RecognitionAudio | Required. The audio data to be recognized. |
| `config` | RecognitionConfig (definitions by version: [`RecognitionConfig` (v1)](#recognitionconfig), [`RecognitionConfig` (v1p1beta1)](#recognitionconfig-v1p1beta1)) | Required. Provides information to the recognizer that specifies how to process the request. |

### `RecognizeResponse` fields

| Field | Type | Description |
|---|---|---|
| `requestId` | string (int64) | The ID associated with the request. This is a unique ID specific only to the given request. |
| `results` | `array<SpeechRecognitionResult>` | Sequential list of transcription results corresponding to sequential portions of audio. |
| `speechAdaptationInfo` | SpeechAdaptationInfo | Provides information on adaptation behavior in response |
| `totalBilledTime` | string (google-duration) | When available, billed audio seconds for the corresponding request. |
| `usingLegacyModels` | boolean | Whether request used legacy asr models (was not automatically migrated to use conformer models). |

### `SpeakerDiarizationConfig` fields

| Field | Type | Description |
|---|---|---|
| `enableSpeakerDiarization` | boolean | If 'true', enables speaker detection for each recognized word in the top alternative of the recognition result using a speaker_label provided in the WordInfo. |
| `maxSpeakerCount` | integer (int32) | Maximum number of speakers in the conversation. This range gives you more flexibility by allowing the system to automatically determine the correct number of speakers. If not set, the default value is 6. |
| `minSpeakerCount` | integer (int32) | Minimum number of speakers in the conversation. This range gives you more flexibility by allowing the system to automatically determine the correct number of speakers. If not set, the default value is 2. |
| `speakerTag` | integer (int32) | Output only. Unused. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `SpeechAdaptation` fields

| Field | Type | Description |
|---|---|---|
| `abnfGrammar` | ABNFGrammar | Augmented Backus-Naur form (ABNF) is a standardized grammar notation comprised by a set of derivation rules. See specifications: https://www.w3.org/TR/speech-grammar |
| `customClasses` | `array<CustomClass>` | A collection of custom classes. To specify the classes inline, leave the class' `name` blank and fill in the rest of its fields, giving it a unique `custom_class_id`. Refer to the inline defined class in phrase hints by its `custom_class_id`. |
| `phraseSetReferences` | `array<string>` | A collection of phrase set resource names to use. |
| `phraseSets` | `array<PhraseSet>` | A collection of phrase sets. To specify the hints inline, leave the phrase set's `name` blank and fill in the rest of its fields. Any phrase set can use any custom class. |

### `SpeechAdaptationInfo` fields

| Field | Type | Description |
|---|---|---|
| `adaptationTimeout` | boolean | Whether there was a timeout when applying speech adaptation. If true, adaptation had no effect in the response transcript. |
| `timeoutMessage` | string | If set, returns a message specifying which part of the speech adaptation request timed out. |

### `SpeechContext` fields

| Field | Type | Description |
|---|---|---|
| `boost` | number (float) | Hint Boost. Positive value will increase the probability that a specific phrase will be recognized over other similar sounding phrases. The higher the boost, the higher the chance of false positive recognition as well. Negative boost values would correspond to anti-biasing. Anti-biasing is not enabled, so negative boost will simply be ignored. Though `boost` can accept a wide range of positive values, most use cases are best served with values between 0 and 20. We recommend using a binary search approach to finding the optimal value for your use case. |
| `phrases` | `array<string>` | A list of strings containing words and phrases "hints" so that the speech recognition is more likely to recognize them. This can be used to improve the accuracy for specific words and phrases, for example, if specific commands are typically spoken by the user. This can also be used to add additional words to the vocabulary of the recognizer. See usage limits (https://cloud.google.com/speech-to-text/quotas#content). List items can also be set to classes for groups of words that represent common concepts that occur in natural language. For example, rather than providing phrase hints for every month of the year, using the $MONTH class improves the likelihood of correctly transcribing audio that includes months. |

### `SpeechRecognitionAlternative` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative of a non-streaming result or, of a streaming result where `is_final=true`. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `transcript` | string | Transcript text representing the words that the user spoke. In languages that use spaces to separate words, the transcript might have a leading space if it isn't the first result. You can concatenate each result to obtain the full transcript without using a separator. |
| `words` | `array<WordInfo>` | A list of word-specific information for each recognized word. Note: When `enable_speaker_diarization` is true, you will see all the words from the beginning of the audio. |

### `SpeechRecognitionResult` fields

| Field | Type | Description |
|---|---|---|
| `alternatives` | `array<SpeechRecognitionAlternative>` | May contain one or more recognition hypotheses (up to the maximum specified in `max_alternatives`). These alternatives are ordered in terms of accuracy, with the top (first) alternative being the most probable, as ranked by the recognizer. |
| `channelTag` | integer (int32) | For multi-channel audio, this is the channel number corresponding to the recognized result for the audio from that channel. For audio_channel_count = N, its output values can range from '1' to 'N'. |
| `languageCode` | string | Output only. The BCP-47 (https://www.rfc-editor.org/rfc/bcp/bcp47.txt) language tag of the language in this result. This language code was detected to have the most likelihood of being spoken in the audio. |
| `resultEndTime` | string (google-duration) | Time offset of the end of this result relative to the beginning of the audio. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TranscriptNormalization` fields

| Field | Type | Description |
|---|---|---|
| `entries` | `array<Entry>` | A list of replacement entries. We will perform replacement with one entry at a time. For example, the second entry in \["cat" => "dog", "mountain cat" => "mountain dog"\] will never be applied because we will always process the first entry before it. At most 100 entries. |

### `TranscriptOutputConfig` fields

| Field | Type | Description |
|---|---|---|
| `gcsUri` | string | Specifies a Cloud Storage URI for the recognition results. Must be specified in the format: `gs://bucket_name/object_name`, and the bucket must already exist. |

### `WordInfo` fields

| Field | Type | Description |
|---|---|---|
| `confidence` | number (float) | The confidence estimate between 0.0 and 1.0. A higher number indicates an estimated greater likelihood that the recognized words are correct. This field is set only for the top alternative of a non-streaming result or, of a streaming result where `is_final=true`. This field is not guaranteed to be accurate and users should not rely on it to be always provided. The default of 0.0 is a sentinel value indicating `confidence` was not set. |
| `endTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the end of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `speakerLabel` | string | Output only. A label value assigned for every unique speaker within the audio. This field specifies which speaker was detected to have spoken this word. For some models, like medical_conversation this can be actual speaker role, for example "patient" or "provider", but generally this would be a number identifying a speaker. This field is only set if enable_speaker_diarization = 'true' and only for the top alternative. |
| `speakerTag` | integer (int32) | Output only. A distinct integer value is assigned for every speaker within the audio. This field specifies which one of those speakers was detected to have spoken this word. Value ranges from '1' to diarization_speaker_count. speaker_tag is set if enable_speaker_diarization = 'true' and only for the top alternative. Note: Use speaker_label instead. Deprecated (`deprecated: true` in the Discovery document; see Notes). REST JSON field name of the replacement (a separate field with its own type; see its row): `speakerLabel` (`speaker_label` in the description). |
| `startTime` | string (google-duration) | Time offset relative to the beginning of the audio, and corresponding to the start of the spoken word. This field is only set if `enable_word_time_offsets=true` and only in the top hypothesis. This is an experimental feature and the accuracy of the time offset can vary. |
| `word` | string | The word corresponding to this set of information. |

## Notes

- Generated from the Discovery document(s) v1, v1p1beta1 of `speech` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/speech.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20251201) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/speech.v1.json, v1p1beta1 (revision 20251201) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/speech.v1p1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `RecognitionConfig.diarizationSpeakerCount` (v1p1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Note: Use diarization_config instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `diarizationConfig` (`diarization_config` in the description).
- Deprecated: `RecognitionConfig.enableSpeakerDiarization` (v1p1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Note: Use diarization_config instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `diarizationConfig` (`diarization_config` in the description).
- Deprecated: `RecognitionMetadata.obfuscatedId` (v1p1beta1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `SpeakerDiarizationConfig.speakerTag` (v1, v1p1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Unused."
- Deprecated: `WordInfo.speakerTag` (v1, v1p1beta1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Note: Use speaker_label instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `speakerLabel` (`speaker_label` in the description).
- Source: https://speech.googleapis.com/$discovery/rest?version=v1, https://speech.googleapis.com/$discovery/rest?version=v1p1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
